#!/usr/bin/env python3
"""Unit tests for scripts/check_secret_leaks.py and scripts/validate_api_config.py."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECK_SECRETS = ROOT / "scripts" / "check_secret_leaks.py"
VALIDATE_CFG = ROOT / "scripts" / "validate_api_config.py"


class TestSecretScannerAndConfigValidator(unittest.TestCase):
    def test_validate_api_config_valid_fixture(self) -> None:
        fixture = ROOT / "tests" / "fixtures" / "valid_profile.json"
        proc = subprocess.run(
            [sys.executable, str(VALIDATE_CFG), "--input", str(fixture)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        out = json.loads(proc.stdout)
        self.assertTrue(out["valid"])
        self.assertEqual(out["error_count"], 0)

    def test_validate_api_config_conflict_fixture(self) -> None:
        fixture = ROOT / "tests" / "fixtures" / "conflict_profile.json"
        proc = subprocess.run(
            [sys.executable, str(VALIDATE_CFG), "--input", str(fixture)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 1)
        out = json.loads(proc.stdout)
        self.assertFalse(out["valid"])
        error_codes = {e["code"] for e in out["errors"]}
        warn_codes = {w["code"] for w in out["warnings"]}
        self.assertIn("PLAINTEXT_KEY_IN_CONFIG", error_codes)
        self.assertIn("CAPABILITY_CONFLICT", error_codes)
        self.assertIn("SERVER_KEY_EXPOSED_TO_FRONTEND", error_codes)
        self.assertIn("UNTRUSTED_OR_THIRD_PARTY_ENDPOINT", warn_codes)
        self.assertIn("REASONING_TEMPERATURE_CAUTION", warn_codes)
        self.assertIn("STREAM_TERMINATOR_MISMATCH", warn_codes)

    def test_validate_api_config_nan_root_key_and_url_userinfo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            # 1. NaN timeout rejected
            nan_cfg = Path(tmp) / "nan.json"
            nan_cfg.write_text(
                '{"provider":"p","protocol_type":"openai_compatible","endpoint":{"base_url":"https://api.example.com/v1"},'
                '"model":{"model_id":"m"},"capabilities":{"text_generation":true},"requested_features":["text_generation"],'
                '"runtime_parameters":{"timeout_ms":NaN}}',
                encoding="utf-8",
            )
            proc_nan = subprocess.run(
                [sys.executable, str(VALIDATE_CFG), "--input", str(nan_cfg)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc_nan.returncode, 1)

            # 2. Root-level plaintext api_key + URL embedded credentials rejected
            bad_sec = Path(tmp) / "sec.json"
            bad_sec.write_text(
                json.dumps(
                    {
                        "provider": "p",
                        "protocol_type": "openai_compatible",
                        "api_key": "raw-root-secret-value",  # secret-scan: ignore
                        "endpoint": {"base_url": "https://user:pass@api.example.com/v1", "endpoint_trust": "official"},
                        "model": {"model_id": "m"},
                        "capabilities": {"text_generation": True},
                        "requested_features": ["text_generation"],
                    }
                ),
                encoding="utf-8",
            )
            proc_sec = subprocess.run(
                [sys.executable, str(VALIDATE_CFG), "--input", str(bad_sec)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc_sec.returncode, 1)
            codes = {e["code"] for e in json.loads(proc_sec.stdout)["errors"]}
            self.assertIn("PLAINTEXT_KEY_IN_CONFIG", codes)
            self.assertIn("URL_EMBEDDED_CREDENTIALS", codes)

    def test_validate_api_config_malformed_json_graceful_stderr(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.json"
            bad.write_text("{not-json", encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(VALIDATE_CFG), "--input", str(bad)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 1)
            err = json.loads(proc.stderr)
            self.assertFalse(err["valid"])
            self.assertEqual(err["errors"][0]["code"], "INPUT_READ_OR_PARSE_ERROR")

    def test_secret_scanner_detects_leaks_json_and_unquoted_headers_and_redacts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            leaked = Path(tmp) / "app.ts"
            fake_sk = "sk-proj-" + "AbCdEfGhIjKlMnOpQrStUvWxYz123456"
            fake_google = "AIza" + "SyD1234567890abcdefghijklmnopqrstuv"
            pub_var = "NEXT_PUBLIC_" + "OPENAI_API_KEY"
            bearer_tok = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9" + "_demo"
            leaked.write_text(
                f'const k1 = "{fake_sk}";\n'
                f'const k2 = "{fake_google}";\n'
                f"const pub = process.env.{pub_var};\n"
                f"Authorization: Bearer {bearer_tok}\n"
                f'{{"x-api-key": "mysecretvalue1234567890abcdef"}}\n'  # secret-scan: ignore
                f"x-api-key: abcd1234efgh5678ijkl9012\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, str(CHECK_SECRETS), "--path", tmp],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 1)
            out = json.loads(proc.stdout)
            self.assertFalse(out["clean"])
            rules = {f["rule_id"] for f in out["findings"]}
            self.assertIn("OPENAI_OR_COMPAT_SK_KEY", rules)
            self.assertIn("GOOGLE_API_KEY", rules)
            self.assertIn("FRONTEND_PUBLIC_API_KEY_ENV", rules)
            self.assertIn("AUTH_BEARER_HEADER", rules)
            self.assertIn("HARDCODED_API_KEY_ASSIGNMENT", rules)
            self.assertIn("UNQUOTED_API_KEY_HEADER_OR_ENV", rules)
            self.assertNotIn(fake_sk, proc.stdout)
            self.assertNotIn(fake_google, proc.stdout)
            self.assertIn("不构成绝对安全证明", out["disclaimer"])

    def test_secret_scanner_self_scan_clean_with_fixture_exclude(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                str(CHECK_SECRETS),
                "--path",
                str(ROOT),
                "--exclude",
                "tests/fixtures/conflict_profile.json",
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        out = json.loads(proc.stdout)
        self.assertTrue(out["clean"])

    def test_secret_scanner_passes_env_example_placeholders(self) -> None:
        env_example = ROOT / "templates" / "env.example.txt"
        proc = subprocess.run(
            [sys.executable, str(CHECK_SECRETS), "--path", str(env_example)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        out = json.loads(proc.stdout)
        self.assertTrue(out["clean"])


if __name__ == "__main__":
    unittest.main()
