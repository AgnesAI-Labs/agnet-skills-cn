#!/usr/bin/env python3
"""Unit and local mock contract tests for S015 example clients."""

from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import threading
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_module(name: str, rel_path: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel_path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


mock_server_mod = _load_module("s015_mock_server", "tests/mock-provider/mock_server.py")
client_mod = _load_module("s015_minimal_client", "examples/minimal-client/client.py")
stream_mod = _load_module("s015_stream_client", "examples/streaming-client/stream_client.py")
async_mod = _load_module("s015_async_client", "examples/async-task-client/async_job_client.py")
mm_mod = _load_module("s015_multimodal_helper", "examples/multimodal-request/multimodal_helper.py")


class TestClientsAgainstMockProvider(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.server, cls.state, cls.base_host = mock_server_mod.start_mock_server()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()

    def test_openai_compatible_sync_success(self) -> None:
        cfg = client_mod.ClientConfig(
            base_url=f"{self.base_host}/v1",
            api_key="mock-valid-key",
            model="deepseek-chat",
            protocol="openai_compatible",
        )
        res = client_mod.call_model(cfg, "hi")
        self.assertEqual(res.content, "Mock OpenAI-compatible reply")
        self.assertEqual(res.finish_reason, "stop")
        self.assertEqual(res.usage["total_tokens"], 20)
        self.assertEqual(res.attempts, 1)

    def test_gemini_native_rest_sync_success_and_v1beta_dedup(self) -> None:
        for base in (self.base_host, f"{self.base_host}/v1beta"):
            cfg = client_mod.ClientConfig(
                base_url=base,
                api_key="mock-gemini-key",
                model="gemini-2.5-flash",
                protocol="gemini_native_rest",
            )
            res = client_mod.call_model(cfg, "describe image")
            self.assertEqual(res.content, "Mock Gemini native REST reply")
            self.assertEqual(res.finish_reason, "STOP")
            self.assertEqual(res.usage["totalTokenCount"], 17)

    def test_auth_401_no_retry(self) -> None:
        cfg = client_mod.ClientConfig(
            base_url=f"{self.base_host}/v1",
            api_key="bad-key",
            model="demo",
            max_retries=2,
        )
        with self.assertRaises(client_mod.APIError) as ctx:
            client_mod.call_model(cfg, "hi", sleep_fn=lambda _: None)
        self.assertEqual(ctx.exception.status_code, 401)
        self.assertEqual(ctx.exception.error_category, "AUTH_ERROR")
        self.assertFalse(ctx.exception.retryable)

    def test_429_rate_limit_retries_with_retry_after(self) -> None:
        sleeps: list[float] = []
        cfg = client_mod.ClientConfig(
            base_url=f"{self.base_host}/v1",
            api_key="mock-valid-key",
            model="demo",
            max_retries=2,
        )
        res = client_mod.call_model(
            cfg,
            "hi",
            extra_params={"mock_mode": "rate_limit_once"},
            sleep_fn=sleeps.append,
        )
        self.assertEqual(res.attempts, 2)
        self.assertEqual(len(sleeps), 1)
        self.assertAlmostEqual(sleeps[0], 0.02, places=3)

    def test_429_quota_exhausted_does_not_retry(self) -> None:
        sleeps: list[float] = []
        cfg = client_mod.ClientConfig(
            base_url=f"{self.base_host}/v1",
            api_key="mock-valid-key",
            model="demo",
            max_retries=3,
        )
        with self.assertRaises(client_mod.APIError) as ctx:
            client_mod.call_model(
                cfg,
                "hi",
                extra_params={"mock_mode": "quota_exhausted"},
                sleep_fn=sleeps.append,
            )
        self.assertEqual(ctx.exception.error_category, "QUOTA_EXHAUSTED")
        self.assertFalse(ctx.exception.retryable)
        self.assertEqual(sleeps, [])

    def test_500_recovers_on_retry(self) -> None:
        cfg = client_mod.ClientConfig(
            base_url=f"{self.base_host}/v1",
            api_key="mock-valid-key",
            model="demo",
            max_retries=2,
        )
        res = client_mod.call_model(
            cfg,
            "hi",
            extra_params={"mock_mode": "server_500_once"},
            sleep_fn=lambda _: None,
        )
        self.assertEqual(res.attempts, 2)

    def test_timeout_non_idempotent_does_not_blind_retry(self) -> None:
        before = self.state.counters.get("slow_timeout", 0)
        cfg = client_mod.ClientConfig(
            base_url=f"{self.base_host}/v1",
            api_key="mock-valid-key",
            model="demo",
            timeout_s=0.05,
            max_retries=2,
            idempotent_request=False,
        )
        with self.assertRaises(client_mod.APIError) as ctx:
            client_mod.call_model(
                cfg,
                "hi",
                extra_params={"mock_mode": "slow_timeout"},
                sleep_fn=lambda _: None,
            )
        self.assertEqual(ctx.exception.error_category, "TIMEOUT_NO_BLIND_RETRY")
        after = self.state.counters.get("slow_timeout", 0)
        self.assertEqual(after - before, 1)

    def test_corrupted_json_detected_as_transport_corruption(self) -> None:
        cfg = client_mod.ClientConfig(
            base_url=f"{self.base_host}/v1",
            api_key="mock-valid-key",
            model="demo",
        )
        with self.assertRaises(client_mod.APIError) as ctx:
            client_mod.call_model(cfg, "hi", extra_params={"mock_mode": "corrupted_json"})
        self.assertEqual(ctx.exception.error_category, "TRANSPORT_CORRUPTION")

    def test_structured_output_3_levels_strict_and_lenient(self) -> None:
        l1 = client_mod.validate_structured_output('{"title": "broken')
        self.assertFalse(l1["ok"])
        self.assertEqual(l1["level"], "L1_SYNTAX")

        l2 = client_mod.validate_structured_output('{"title": "ok"}', required_fields=["title", "score"])
        self.assertFalse(l2["ok"])
        self.assertEqual(l2["level"], "L2_BASIC_FIELDS")

        l3_bad = client_mod.validate_structured_output(
            '{"title": "ok", "score": true}',
            required_fields=["title", "score"],
            field_types={"title": str, "score": int},
        )
        self.assertFalse(l3_bad["ok"])
        self.assertEqual(l3_bad["level"], "L3_SCHEMA_TYPES")

        # Strict mode rejects markdown fence by default
        fenced = '```json\n{"title": "ok", "score": 95}\n```'
        strict_res = client_mod.validate_structured_output(
            fenced,
            required_fields=["title", "score"],
            field_types={"title": str, "score": int},
        )
        self.assertFalse(strict_res["ok"])
        self.assertEqual(strict_res["level"], "L1_SYNTAX")

        # Lenient mode strips markdown fence when explicitly enabled
        lenient_res = client_mod.validate_structured_output(
            fenced,
            required_fields=["title", "score"],
            field_types={"title": str, "score": int},
            allow_markdown_fence=True,
        )
        self.assertTrue(lenient_res["ok"])
        self.assertEqual(lenient_res["data"]["score"], 95)

    def test_sse_protocols_truncation_cancel_and_invalid_protocol(self) -> None:
        headers = {"Content-Type": "application/json", "Authorization": "Bearer mock-valid-key"}
        with self.assertRaises(ValueError):
            stream_mod.stream_sse(
                f"{self.base_host}/v1/stream/complete",
                headers=headers,
                payload={"stream": True},
                protocol="invalid_proto",
            )

        ok_res = stream_mod.stream_sse(
            f"{self.base_host}/v1/stream/complete",
            headers=headers,
            payload={"stream": True},
            protocol="openai_compatible",
        )
        self.assertTrue(ok_res.complete)
        self.assertEqual(ok_res.text, "Hello world!")
        self.assertEqual(ok_res.finish_reason, "stop")

        anth_res = stream_mod.stream_sse(
            f"{self.base_host}/v1/stream/anthropic",
            headers=headers,
            payload={"stream": True},
            protocol="anthropic_native",
        )
        self.assertTrue(anth_res.complete)
        self.assertEqual(anth_res.text, "Claude stream ok")
        self.assertEqual(anth_res.finish_reason, "end_turn")

        gem_res = stream_mod.stream_sse(
            f"{self.base_host}/v1/stream/gemini",
            headers=headers,
            payload={"stream": True},
            protocol="gemini_native_rest",
        )
        self.assertTrue(gem_res.complete)
        self.assertEqual(gem_res.text, "Gemini native stream")
        self.assertEqual(gem_res.finish_reason, "STOP")

        trunc_res = stream_mod.stream_sse(
            f"{self.base_host}/v1/stream/truncated",
            headers=headers,
            payload={"stream": True},
            protocol="openai_compatible",
        )
        self.assertFalse(trunc_res.complete)
        self.assertEqual(trunc_res.error_type, "STREAM_TRUNCATED")

        cancel_ev = threading.Event()
        seen: list[str] = []

        def on_delta(tok: str) -> None:
            seen.append(tok)
            if len(seen) >= 2:
                cancel_ev.set()

        cancel_res = stream_mod.stream_sse(
            f"{self.base_host}/v1/stream/slow",
            headers=headers,
            payload={"stream": True},
            protocol="openai_compatible",
            cancel_event=cancel_ev,
            on_delta=on_delta,
        )
        self.assertTrue(cancel_res.canceled)
        self.assertFalse(cancel_res.complete)
        self.assertEqual(cancel_res.error_type, "USER_CANCELED")

    def test_async_job_idempotency_backoff_expired_and_flaky_poll(self) -> None:
        task1, idem1 = async_mod.submit_async_job(
            f"{self.base_host}/v1/async/videos",
            api_key="mock-valid-key",
            payload={"prompt": "ocean waves"},
            idempotency_key="fixed-idem-001",
        )
        task2, _ = async_mod.submit_async_job(
            f"{self.base_host}/v1/async/videos",
            api_key="mock-valid-key",
            payload={"prompt": "ocean waves"},
            idempotency_key="fixed-idem-001",
        )
        self.assertEqual(task1, task2)

        sleeps: list[float] = []
        result = async_mod.poll_async_job(
            f"{self.base_host}/v1/async/videos/{{task_id}}",
            task_id=task1,
            idempotency_key=idem1,
            api_key="mock-valid-key",
            poll_interval_s=0.1,
            backoff_factor=2.0,
            max_interval_s=1.0,
            max_wait_s=5.0,
            sleep_fn=sleeps.append,
        )
        self.assertEqual(result.status, "succeeded")
        self.assertEqual(sleeps, [0.1, 0.2])

        # Transient 503 during idempotent GET polling recovers cleanly
        flaky_task, flaky_idem = async_mod.submit_async_job(
            f"{self.base_host}/v1/async/videos",
            api_key="mock-valid-key",
            payload={"prompt": "flaky", "mock_mode": "flaky_poll"},
            idempotency_key="fixed-idem-flaky",
            auth_header_name="x-goog-api-key",
            auth_scheme="",
        )
        flaky_res = async_mod.poll_async_job(
            f"{self.base_host}/v1/async/videos/{{task_id}}",
            task_id=flaky_task,
            idempotency_key=flaky_idem,
            api_key="mock-valid-key",
            poll_interval_s=0.01,
            max_wait_s=5.0,
            auth_header_name="x-goog-api-key",
            auth_scheme="",
            sleep_fn=lambda _: None,
        )
        self.assertEqual(flaky_res.status, "succeeded")

        # Expired terminal state returns immediately without waiting for timeout
        exp_task, exp_idem = async_mod.submit_async_job(
            f"{self.base_host}/v1/async/videos",
            api_key="mock-valid-key",
            payload={"prompt": "exp", "mock_mode": "expired"},
            idempotency_key="fixed-idem-exp",
        )
        exp_res = async_mod.poll_async_job(
            f"{self.base_host}/v1/async/videos/{{task_id}}",
            task_id=exp_task,
            idempotency_key=exp_idem,
            api_key="mock-valid-key",
            poll_interval_s=0.01,
            max_wait_s=5.0,
            sleep_fn=lambda _: None,
        )
        self.assertEqual(exp_res.status, "expired")
        self.assertEqual(exp_res.polls, 1)

    def test_multimodal_magic_bytes_embedding_chunks_and_rerank_map(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            img = Path(tmp) / "sample.png"
            img.write_bytes(b"\x89PNG\r\n\x1a\nfake-png-bytes")
            oai_payload, oai_log = mm_mod.build_image_understanding_payload(
                protocol="openai_compatible",
                model="vision-model",
                prompt="Describe",
                image_path=img,
            )
            self.assertIn("data:image/png;base64,", oai_payload["messages"][0]["content"][1]["image_url"]["url"])
            self.assertTrue(oai_log["base64_omitted_in_log"])

            gem_payload, _ = mm_mod.build_image_understanding_payload(
                protocol="gemini_native_rest",
                model="gemini-2.5-flash",
                prompt="Describe",
                image_path=img,
            )
            self.assertEqual(gem_payload["contents"][0]["parts"][1]["inline_data"]["mime_type"], "image/png")

            # Spoofed .png with plain text must fail magic-byte validation
            spoof = Path(tmp) / "spoof.png"
            spoof.write_text("not really a png", encoding="utf-8")
            with self.assertRaises(ValueError):
                mm_mod.encode_image_file(spoof)

            wav = Path(tmp) / "sample.wav"
            wav.write_bytes(b"RIFF\x00\x00\x00\x00WAVEfmt ")
            body, headers, audio_log = mm_mod.build_audio_transcription_request(
                model="whisper-mock", audio_path=wav, language="zh"
            )
            self.assertIn("multipart/form-data; boundary=", headers["Content-Type"])
            self.assertIn(b'name="model"', body)
            self.assertIn(b'name="file"', body)
            self.assertTrue(audio_log["audio_bytes_omitted_in_log"])
            self.assertEqual(mm_mod.build_audio_speech_payload(model="tts-mock", text="hello", voice="alloy")["response_format"], "wav")

            spoof_audio = Path(tmp) / "spoof.wav"
            spoof_audio.write_text("not really audio", encoding="utf-8")
            with self.assertRaises(ValueError):
                mm_mod.build_audio_transcription_request(model="whisper-mock", audio_path=spoof_audio)

            direct = urllib.request.build_opener(urllib.request.ProxyHandler({}))
            transcription_req = urllib.request.Request(
                f"{self.base_host}/v1/audio/transcriptions",
                data=body,
                headers=headers,
                method="POST",
            )
            with direct.open(transcription_req, timeout=5) as resp:
                self.assertIn("Mock transcription", resp.read().decode("utf-8"))

            speech_req = urllib.request.Request(
                f"{self.base_host}/v1/audio/speech",
                data=json.dumps(mm_mod.build_audio_speech_payload(model="tts-mock", text="hello", voice="alloy")).encode("utf-8"),
                headers={"Content-Type": "application/json", "Authorization": "Bearer mock-valid-key"},
                method="POST",
            )
            with direct.open(speech_req, timeout=5) as resp:
                self.assertTrue(resp.read().startswith(b"RIFF"))

        emb = mm_mod.build_embedding_batch_payload(model="text-embedding-3-small", texts=["a", "b"], dimensions=512)
        self.assertEqual(emb["dimensions"], 512)
        batches = mm_mod.chunk_embedding_batches(["t0", "t1", "t2"], batch_size=2)
        self.assertEqual(batches, [[(0, "t0"), (1, "t1")], [(2, "t2")]])

        rerank = mm_mod.build_rerank_payload(model="bge-reranker", query="refund policy", documents=["doc1", "doc2"], top_n=5)
        self.assertEqual(rerank["top_n"], 2)
        mapped = mm_mod.map_rerank_results(["doc1", "doc2"], [{"index": 1, "relevance_score": 0.92}])
        self.assertEqual(mapped[0]["document"], "doc2")


if __name__ == "__main__":
    unittest.main()
