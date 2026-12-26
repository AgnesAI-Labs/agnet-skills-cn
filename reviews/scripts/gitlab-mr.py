#!/usr/bin/env python3
from __future__ import annotations

import argparse
import contextlib
import io
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import quote, urlparse

PROVIDER = "gitlab"
DEFAULT_TIMEOUT_S = 60
PER_PAGE = 100


class HelperError(Exception):
    def __init__(self, code, message, details=None):
        super().__init__(message)
        self.code = code
        self.message = message
        self.details = details if isinstance(details, dict) else {}


def emit_error(
    err: HelperError,
    host: str | None = None,
    project: str | None = None,
    iid: int | str | None = None,
) -> None:
    payload = {"error": err.code, "message": err.message}
    if host is not None:
        payload["host"] = host
    if project is not None:
        payload["project"] = project
    if iid is not None:
        payload["iid"] = iid
    payload.update(err.details)
    print(json.dumps(payload, indent=2, sort_keys=True), file=sys.stderr)


def check_host(raw: str | None) -> str:
    host = (raw or "").strip()
    if not host:
        raise HelperError("usage", "host must not be empty")
    if "://" in host or "/" in host or "@" in host:
        raise HelperError(
            "usage", f"host must be a bare hostname, not a URL or path: {raw!r}"
        )
    if any(ch.isspace() for ch in host):
        raise HelperError("usage", f"host must not contain whitespace: {raw!r}")
    return host


def _check_project_segment(segment, raw):
    if not segment:
        raise HelperError("usage", f"project has an empty path segment: {raw!r}")
    for ch in segment:
        if not (ch.isalnum() or ch in "._-"):
            raise HelperError(
                "usage", f"project segment has an illegal character: {segment!r}"
            )


def check_project(raw: str | None) -> str:
    project = (raw or "").strip()
    if not project or "/" not in project:
        raise HelperError("usage", f"project must look like GROUP/PROJECT: {raw!r}")
    if project.startswith("/") or project.endswith("/"):
        raise HelperError("usage", f"project must not start or end with '/': {raw!r}")
    for segment in project.split("/"):
        _check_project_segment(segment, raw)
    return project


def check_iid(raw: object) -> int:
    if type(raw) is bool:
        raise HelperError("usage", f"mr IID must be a positive integer: {raw!r}")
    try:
        iid = int(raw)
    except (TypeError, ValueError) as err:
        raise HelperError(
            "usage", f"mr IID must be a positive integer: {raw!r}"
        ) from err
    if iid <= 0:
        raise HelperError("usage", f"mr IID must be a positive integer: {raw!r}")
    return iid


def check_note_id(raw: object) -> int:
    if type(raw) is bool:
        raise HelperError("usage", f"note id must be a positive integer: {raw!r}")
    try:
        note_id = int(raw)
    except (TypeError, ValueError) as err:
        raise HelperError(
            "usage", f"note id must be a positive integer: {raw!r}"
        ) from err
    if note_id <= 0:
        raise HelperError("usage", f"note id must be a positive integer: {raw!r}")
    return note_id


def check_discussion(raw: str | None) -> str:
    discussion_id = (raw or "").strip()
    if not discussion_id:
        raise HelperError("usage", "discussion id must not be empty")
    if any(ch.isspace() for ch in discussion_id) or "/" in discussion_id:
        raise HelperError(
            "usage", f"discussion id is not a single path segment: {raw!r}"
        )
    return discussion_id


def check_expected_head(raw: object) -> str:
    if type(raw) is bool or not isinstance(raw, str):
        raise HelperError(
            "usage",
            f"expected head must be a full 40- or 64-character hex SHA: {raw!r}",
        )
    head = raw.strip()
    if not head:
        raise HelperError("usage", "expected head must not be empty")
    if len(head) not in (40, 64) or not all(
        c in "0123456789abcdefABCDEF" for c in head
    ):
        raise HelperError(
            "usage",
            f"expected head must be a full 40- or 64-character hex SHA: {raw!r}",
        )
    return head.lower()


def check_timeout(raw: object) -> float:
    try:
        timeout_s = float(raw)
    except (TypeError, ValueError) as err:
        raise HelperError(
            "usage", f"timeout must be a positive number of seconds: {raw!r}"
        ) from err
    if not math.isfinite(timeout_s) or timeout_s <= 0:
        raise HelperError(
            "usage", f"timeout must be a positive finite number of seconds: {raw!r}"
        )
    return timeout_s


def _invoke(argv, timeout_s):
    label = argv[4] if len(argv) > 4 and argv[0] == "glab" else "glab"
    return _run(argv, timeout_s, label)


def _run(argv, timeout_s, label):
    try:
        return subprocess.run(
            argv, capture_output=True, text=True, timeout=timeout_s, check=False
        )
    except subprocess.TimeoutExpired as err:
        raise HelperError(
            "timeout",
            f"glab call timed out after {timeout_s:g}s: {label}",
            {"endpoint": label},
        ) from err
    except UnicodeDecodeError as err:
        raise HelperError(
            "subprocess_failed",
            f"glab output could not be decoded as text for {label}",
            {"endpoint": label},
        ) from err
    except OSError as err:
        raise HelperError(
            "subprocess_failed",
            f"could not execute glab for {label}: {err}",
            {"endpoint": label},
        ) from err


def _parse_json(stdout, label):
    try:
        return json.loads(stdout)
    except json.JSONDecodeError as err:
        raise HelperError(
            "malformed_payload",
            f"glab returned unparseable JSON for {label}: {err}",
            {"endpoint": label},
        ) from err


def _refuse_failed(proc, label):
    if proc.returncode != 0:
        raise HelperError(
            "subprocess_failed",
            f"glab call failed (exit {proc.returncode}): {label}",
            {
                "endpoint": label,
                "exit": proc.returncode,
                "stderr": (proc.stderr or "")[:2000],
            },
        )


def fetch_single_object(host: str, endpoint: str, timeout_s: float) -> dict:
    argv = [
        "glab",
        "api",
        "--hostname",
        host,
        endpoint,
        "-X",
        "GET",
        "--output",
        "json",
    ]
    proc = _invoke(argv, timeout_s)
    _refuse_failed(proc, endpoint)
    if not (proc.stdout or "").strip():
        raise HelperError(
            "malformed_payload",
            f"glab returned an empty body for {endpoint}; never an empty success",
            {"endpoint": endpoint},
        )
    payload = _parse_json(proc.stdout, endpoint)
    if not isinstance(payload, dict):
        raise HelperError(
            "malformed_payload",
            f"expected a JSON object for {endpoint}, got {type(payload).__name__}",
            {"endpoint": endpoint},
        )
    return payload


def fetch_complete_list(host: str, endpoint: str, timeout_s: float) -> list:
    argv = [
        "glab",
        "api",
        "--hostname",
        host,
        endpoint,
        "-X",
        "GET",
        "--paginate",
        "--output",
        "json",
    ]
    proc = _invoke(argv, timeout_s)
    _refuse_failed(proc, endpoint)
    if not (proc.stdout or "").strip():
        raise HelperError(
            "malformed_payload",
            f"glab returned an empty body for {endpoint}; never an empty success",
            {"endpoint": endpoint},
        )
    payload = _parse_json(proc.stdout, endpoint)
    if not isinstance(payload, list):
        raise HelperError(
            "malformed_payload",
            f"expected a JSON array for {endpoint}, got {type(payload).__name__}",
            {"endpoint": endpoint},
        )
    return payload


def _check_mr_identity(obj, iid, endpoint):
    if type(obj.get("iid")) is not int or obj.get("iid") != iid:
        raise HelperError(
            "wrong_identity",
            f"MR identity mismatch: asked for iid {iid}, got {obj.get('iid')!r}",
            {"endpoint": endpoint, "returned_iid": obj.get("iid")},
        )


def _check_mr_web_url(web_url, host, endpoint, iid):
    if not isinstance(web_url, str) or not web_url.strip():
        raise HelperError(
            "malformed_payload",
            f"MR {iid} response carries no web_url string",
            {"endpoint": endpoint},
        )
    parsed = urlparse(web_url)
    want_host, _, want_port = host.lower().partition(":")
    if not parsed.hostname or parsed.hostname.lower() != want_host:
        raise HelperError(
            "wrong_identity",
            f"MR web_url host {parsed.hostname!r} does not match requested host {host!r}",
            {"endpoint": endpoint, "web_url": web_url},
        )
    try:
        got_port = parsed.port
    except ValueError as err:
        raise HelperError(
            "wrong_identity",
            f"MR web_url {web_url!r} carries an unparsable port",
            {"endpoint": endpoint, "web_url": web_url},
        ) from err
    if want_port and str(got_port or "") != want_port:
        raise HelperError(
            "wrong_identity",
            f"MR web_url port {got_port!r} does not match requested host {host!r}",
            {"endpoint": endpoint, "web_url": web_url},
        )


def _check_mr_references(references, project, iid, endpoint):
    full_ref = references.get("full") if isinstance(references, dict) else None
    if not isinstance(full_ref, str) or not full_ref.strip():
        raise HelperError(
            "malformed_payload",
            f"MR {iid} response carries no references.full string",
            {"endpoint": endpoint, "references": references},
        )
    if full_ref.lower() != f"{project}!{iid}".lower():
        raise HelperError(
            "wrong_identity",
            f"MR full reference {full_ref!r} does not match requested project {project!r}",
            {"endpoint": endpoint, "full_reference": full_ref},
        )


def _check_mr_payload_fields(obj, iid, endpoint):
    if type(obj.get("id")) is not int:
        raise HelperError(
            "malformed_payload",
            f"MR {iid} response carries no integer id",
            {"endpoint": endpoint, "id": obj.get("id")},
        )
    if type(obj.get("project_id")) is not int:
        raise HelperError(
            "malformed_payload",
            f"MR {iid} response carries no integer project_id",
            {"endpoint": endpoint, "project_id": obj.get("project_id")},
        )
    head_sha = obj.get("sha")
    if not isinstance(head_sha, str) or not head_sha:
        raise HelperError(
            "malformed_payload",
            f"MR {iid} response carries no head sha",
            {"endpoint": endpoint},
        )
    return head_sha


def get_mr(host: str, project: str, iid: int, timeout_s: float) -> tuple[dict, str]:
    endpoint = f"projects/{quote(project, safe='')}/merge_requests/{iid}"
    obj = fetch_single_object(host, endpoint, timeout_s)
    _check_mr_identity(obj, iid, endpoint)
    _check_mr_web_url(obj.get("web_url"), host, endpoint, iid)
    _check_mr_references(obj.get("references"), project, iid, endpoint)
    head_sha = _check_mr_payload_fields(obj, iid, endpoint)
    return obj, head_sha


def check_thread_notes(thread_notes: list, discuss_id: str) -> None:
    for note in thread_notes:
        if not isinstance(note, dict) or type(note.get("id")) is not int:
            raise HelperError(
                "malformed_payload",
                f"discussion {discuss_id!r} holds a note without an integer id; census unusable",
                {"discussion_id": discuss_id},
            )


def check_census(discussions: list, notes: list) -> None:
    for index, discussion in enumerate(discussions):
        discuss_id = discussion.get("id") if isinstance(discussion, dict) else None
        if not isinstance(discuss_id, str) or not discuss_id:
            raise HelperError(
                "malformed_payload",
                f"discussion #{index} has no string id; census unusable",
                {"index": index},
            )
        thread_notes = discussion.get("notes")
        if not isinstance(thread_notes, list):
            raise HelperError(
                "malformed_payload",
                f"discussion {discuss_id!r} carries no notes array; census unusable",
                {"discussion_id": discuss_id},
            )
        check_thread_notes(thread_notes, discuss_id)
    for index, note in enumerate(notes):
        if not isinstance(note, dict) or type(note.get("id")) is not int:
            raise HelperError(
                "malformed_payload",
                f"root note #{index} has no integer id; census unusable",
                {"index": index},
            )


def read_census(
    host: str, project: str, iid: int, timeout_s: float
) -> tuple[str, list, list]:
    _, head_before = get_mr(host, project, iid, timeout_s)
    base = f"projects/{quote(project, safe='')}/merge_requests/{iid}"
    discussions = fetch_complete_list(
        host, f"{base}/discussions?per_page={PER_PAGE}", timeout_s
    )
    notes = fetch_complete_list(host, f"{base}/notes?per_page={PER_PAGE}", timeout_s)
    _, head_after = get_mr(host, project, iid, timeout_s)
    if head_before != head_after:
        raise HelperError(
            "head_changed",
            f"MR head changed during census ({head_before} -> {head_after}); prior evidence is stale",
            {
                "head_before": head_before,
                "head_after": head_after,
                "discussions_fetched": len(discussions),
                "notes_fetched": len(notes),
            },
        )
    check_census(discussions, notes)
    return head_before, discussions, notes


def _extract_thread_note_ids(discussions):
    thread_note_ids = set()
    for d in discussions:
        for n in d.get("notes", []):
            if isinstance(n, dict) and type(n.get("id")) is int:
                thread_note_ids.add(n["id"])
    return thread_note_ids


def _collect_unique_note(note, thread_note_ids, seen_note_ids, normalized_notes):
    if isinstance(note, dict) and type(note.get("id")) is int:
        nid = note["id"]
        if nid not in thread_note_ids and nid not in seen_note_ids:
            seen_note_ids.add(nid)
            normalized_notes.append(note)


def normalize_census_notes(
    discussions: list, notes: list, thread_note_ids: set[int]
) -> list:
    normalized_notes = []
    seen_note_ids = set()
    for n in notes:
        _collect_unique_note(n, thread_note_ids, seen_note_ids, normalized_notes)
    for d in discussions:
        if d.get("individual_note") is True:
            for n in d.get("notes", []):
                _collect_unique_note(
                    n, thread_note_ids, seen_note_ids, normalized_notes
                )
    return normalized_notes


def cmd_list(host: str, project: str, iid: int, timeout_s: float) -> None:
    head_sha, discussions, notes = read_census(host, project, iid, timeout_s)
    real_discussions = [d for d in discussions if not d.get("individual_note", False)]
    thread_note_ids = _extract_thread_note_ids(real_discussions)
    normalized_notes = normalize_census_notes(discussions, notes, thread_note_ids)
    print(
        json.dumps(
            {
                "provider": PROVIDER,
                "host": host,
                "project": project,
                "iid": iid,
                "head_sha": head_sha,
                "discussions": real_discussions,
                "notes": normalized_notes,
                "coverage": {
                    "discussions_fetched": len(real_discussions),
                    "notes_fetched": len(normalized_notes),
                    "raw_discussions_fetched": len(discussions),
                    "raw_notes_fetched": len(notes),
                    "discussions_complete": True,
                    "notes_complete": True,
                    "head_stable": True,
                    "complete": True,
                },
            },
            indent=2,
            sort_keys=True,
        )
    )


def cmd_thread(
    host: str, project: str, iid: int, timeout_s: float, note_id: int
) -> None:
    head_sha, discussions, _ = read_census(host, project, iid, timeout_s)
    matches = []
    for discussion in discussions:
        for note in discussion.get("notes", []):
            if (
                isinstance(note, dict)
                and type(note.get("id")) is int
                and note.get("id") == note_id
            ):
                matches.append(discussion)
                break
    if not matches:
        raise HelperError(
            "note_not_found",
            f"note {note_id} is in no discussion of this census (root notes live outside threads)",
            {"note_id": note_id, "discussions_searched": len(discussions)},
        )
    if len(matches) > 1:
        raise HelperError(
            "ambiguous_note",
            f"note {note_id} appears in {len(matches)} discussions; refusing to guess",
            {
                "note_id": note_id,
                "discussion_ids": [d.get("id") for d in matches if isinstance(d, dict)],
            },
        )
    discussion = matches[0]
    print(
        json.dumps(
            {
                "provider": PROVIDER,
                "host": host,
                "project": project,
                "iid": iid,
                "head_sha": head_sha,
                "note_id": note_id,
                "discussion_id": discussion.get("id"),
                "discussion": discussion,
            },
            indent=2,
            sort_keys=True,
        )
    )


def read_body_file(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as handle:
            body_text = handle.read()
    except OSError as err:
        raise HelperError(
            "body_read_failed",
            f"cannot read body file {path}: {err}",
            {"body_file": path},
        ) from err
    except UnicodeDecodeError as err:
        raise HelperError(
            "body_read_failed",
            f"body file {path} is not valid UTF-8",
            {"body_file": path},
        ) from err
    if not body_text.strip():
        raise HelperError(
            "empty_body",
            f"body file {path} is empty; refusing to post an empty reply",
            {"body_file": path},
        )
    return body_text


def _raise_head_mismatch(current_head, expected_head):
    raise HelperError(
        "head_mismatch",
        f"MR head {current_head} does not match expected head {expected_head}; refusing to write",
        {"head_before": current_head, "expected_head": expected_head},
    )


def _fetch_discussion(host, endpoint, discussion_id, timeout_s):
    obj = fetch_single_object(host, endpoint, timeout_s)
    if obj.get("id") != discussion_id:
        raise HelperError(
            "wrong_identity",
            f"discussion identity mismatch: asked for {discussion_id!r}, got {obj.get('id')!r}",
            {"endpoint": endpoint, "discussion_id": discussion_id},
        )
    return obj


def _execute_mutation(argv, timeout_s, endpoint, discussion_id, op_name):
    action_verb = "re-post" if "POST" in op_name else "re-resolve"
    try:
        proc = _invoke(argv, timeout_s)
        _refuse_failed(proc, endpoint)
        return _parse_json(proc.stdout, endpoint)
    except HelperError as err:
        raise HelperError(
            err.code,
            f"{err.message}; {op_name} was attempted; outcome unknown; do not {action_verb}",
            {
                "endpoint": endpoint,
                "discussion_id": discussion_id,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
                **err.details,
            },
        ) from err


def _cleanup_temp_file(path):
    if path:
        try:
            os.unlink(path)
        except OSError as err:
            print(f"warning: could not remove temp file {path}: {err}", file=sys.stderr)


def _validate_reply_receipt(receipt, endpoint, discussion_id, mr_obj):
    if not isinstance(receipt, dict) or type(receipt.get("id")) is not int:
        raise HelperError(
            "missing_receipt",
            f"reply POST returned no note id for discussion {discussion_id!r}; "
            f"mutation attempt was made, outcome unknown; do not re-post",
            {
                "endpoint": endpoint,
                "discussion_id": discussion_id,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
            },
        )
    for key, want in (
        ("project_id", mr_obj.get("project_id")),
        ("noteable_id", mr_obj.get("id")),
    ):
        got = receipt.get(key)
        if type(got) is not int or type(want) is not int or got != want:
            raise HelperError(
                "wrong_identity",
                f"reply POST receipt {key} {got!r} is outside the requested scope ({want!r}); do not re-post",
                {
                    "endpoint": endpoint,
                    "discussion_id": discussion_id,
                    "note_id": receipt.get("id"),
                    "mutation_attempted": True,
                    "outcome_unknown": True,
                    "retryable": False,
                },
            )
    return receipt["id"]


def _verify_readback_reply(host, single, timeout_s, discussion_id, note_id):
    try:
        after = fetch_single_object(host, single, timeout_s)
    except HelperError as err:
        raise HelperError(
            err.code,
            f"{err.message}; reply was accepted as note {note_id}, do not re-post",
            {
                "discussion_id": discussion_id,
                "note_id": note_id,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
                **err.details,
            },
        ) from err
    if after.get("id") != discussion_id:
        raise HelperError(
            "wrong_identity",
            f"read-back discussion identity mismatch: asked for {discussion_id!r}, "
            f"got {after.get('id')!r}; reply was accepted as note {note_id}, do not re-post",
            {
                "endpoint": single,
                "discussion_id": discussion_id,
                "note_id": note_id,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
            },
        )
    after_notes = after.get("notes")
    if not isinstance(after_notes, list) or not any(
        isinstance(n, dict) and type(n.get("id")) is int and n.get("id") == note_id
        for n in after_notes
    ):
        raise HelperError(
            "readback_mismatch",
            f"reply was accepted as note {note_id} but is absent on read-back; do not re-post",
            {
                "discussion_id": discussion_id,
                "note_id": note_id,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
            },
        )


def _verify_post_mutation_head(mr_target, head_before, discussion_id, note_id=None):
    host, project, iid, timeout_s = mr_target
    action = (
        f"reply was accepted as note {note_id}"
        if note_id is not None
        else f"resolve was accepted for {discussion_id!r}"
    )
    verb = "do not re-post" if note_id is not None else "do not re-resolve"
    details = {
        "discussion_id": discussion_id,
        "mutation_attempted": True,
        "outcome_unknown": True,
        "retryable": False,
    }
    if note_id is not None:
        details["note_id"] = note_id
    try:
        _, head_after = get_mr(host, project, iid, timeout_s)
    except HelperError as err:
        raise HelperError(
            err.code,
            f"{err.message}; {action}, {verb}",
            {**details, **err.details},
        ) from err
    if head_before != head_after:
        raise HelperError(
            "head_changed",
            f"{action} but MR head moved ({head_before} -> {head_after}); {verb}",
            {**details, "head_before": head_before, "head_after": head_after},
        )
    return head_after


def cmd_reply(
    host: str,
    project: str,
    iid: int,
    timeout_s: float,
    discussion_id: str,
    body_file: str,
    expected_head: str,
) -> None:
    body_text = read_body_file(body_file)
    mr_obj, head_before = get_mr(host, project, iid, timeout_s)
    if head_before != expected_head:
        _raise_head_mismatch(head_before, expected_head)
    base = f"projects/{quote(project, safe='')}/merge_requests/{iid}"
    single = f"{base}/discussions/{quote(discussion_id, safe='')}"
    _fetch_discussion(host, single, discussion_id, timeout_s)
    endpoint = f"{single}/notes"
    tmp_path = ""
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".json", delete=False, encoding="utf-8"
        ) as tmp:
            json.dump({"body": body_text}, tmp)
            tmp_path = tmp.name
        argv = [
            "glab",
            "api",
            "--hostname",
            host,
            endpoint,
            "-X",
            "POST",
            "--input",
            tmp_path,
            "--output",
            "json",
        ]
        receipt = _execute_mutation(
            argv, timeout_s, endpoint, discussion_id, "reply POST"
        )
    finally:
        _cleanup_temp_file(tmp_path)
    note_id = _validate_reply_receipt(receipt, endpoint, discussion_id, mr_obj)
    _verify_readback_reply(host, single, timeout_s, discussion_id, note_id)
    mr_target = (host, project, iid, timeout_s)
    head_after = _verify_post_mutation_head(
        mr_target, head_before, discussion_id, note_id
    )
    print(
        json.dumps(
            {
                "provider": PROVIDER,
                "host": host,
                "project": project,
                "iid": iid,
                "head_sha": head_after,
                "discussion_id": discussion_id,
                "note_id": note_id,
                "accepted": True,
                "readback": True,
                "note": receipt,
            },
            indent=2,
            sort_keys=True,
        )
    )


def _is_unusable_note_entry(entry):
    if not isinstance(entry, dict) or type(entry.get("id")) is not int:
        return True
    if type(entry.get("resolvable")) is not bool:
        return True
    return entry.get("resolvable") is True and type(entry.get("resolved")) is not bool


def _check_pre_resolve_notes(current, endpoint, discussion_id):
    thread_notes = current.get("notes")
    if not isinstance(thread_notes, list) or not thread_notes:
        raise HelperError(
            "malformed_payload",
            f"discussion {discussion_id!r} carries no notes array; resolvability unknown",
            {"endpoint": endpoint, "discussion_id": discussion_id},
        )
    for entry in thread_notes:
        if _is_unusable_note_entry(entry):
            raise HelperError(
                "malformed_payload",
                f"discussion {discussion_id!r} holds an unusable note entry; resolvability unknown",
                {"endpoint": endpoint, "discussion_id": discussion_id},
            )
    return thread_notes


def _validate_resolve_receipt(updated, endpoint, discussion_id):
    if not isinstance(updated, dict):
        raise HelperError(
            "missing_receipt",
            f"resolve PUT returned no discussion object for {discussion_id!r}; "
            f"mutation attempt was made, outcome unknown; do not re-resolve",
            {
                "endpoint": endpoint,
                "discussion_id": discussion_id,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
            },
        )
    if updated.get("id") != discussion_id:
        raise HelperError(
            "wrong_identity",
            f"resolve PUT returned discussion {updated.get('id')!r}, not {discussion_id!r}; "
            f"mutation attempt was made, outcome unknown; do not re-resolve",
            {
                "endpoint": endpoint,
                "discussion_id": discussion_id,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
            },
        )
    updated_notes = updated.get("notes")
    if not isinstance(updated_notes, list) or not updated_notes:
        raise HelperError(
            "missing_receipt",
            f"resolve PUT response for {discussion_id!r} carries no notes array to confirm; "
            f"mutation attempt was made, outcome unknown; do not re-resolve",
            {
                "endpoint": endpoint,
                "discussion_id": discussion_id,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
            },
        )
    for entry in updated_notes:
        if _is_unusable_note_entry(entry):
            raise HelperError(
                "malformed_payload",
                f"resolve PUT response for {discussion_id!r} holds an unusable note entry; "
                f"mutation attempt was made, outcome unknown; do not re-resolve",
                {
                    "endpoint": endpoint,
                    "discussion_id": discussion_id,
                    "mutation_attempted": True,
                    "outcome_unknown": True,
                    "retryable": False,
                },
            )
    resolvable_updated = [
        entry for entry in updated_notes if entry.get("resolvable") is True
    ]
    if not resolvable_updated or not all(
        entry.get("resolved") is True for entry in resolvable_updated
    ):
        raise HelperError(
            "missing_receipt",
            f"resolve PUT response does not confirm resolution of {discussion_id!r}; "
            f"mutation attempt was made, outcome unknown; do not re-resolve",
            {
                "endpoint": endpoint,
                "discussion_id": discussion_id,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
            },
        )


def _verify_readback_resolve(host, single, timeout_s, discussion_id):
    try:
        after = fetch_single_object(host, single, timeout_s)
    except HelperError as err:
        raise HelperError(
            err.code,
            f"{err.message}; resolve was accepted for {discussion_id!r}, do not re-resolve",
            {
                "discussion_id": discussion_id,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
                **err.details,
            },
        ) from err
    if after.get("id") != discussion_id:
        raise HelperError(
            "wrong_identity",
            f"read-back discussion identity mismatch: asked for {discussion_id!r}, "
            f"got {after.get('id')!r}; resolve was accepted; do not re-resolve",
            {
                "endpoint": single,
                "discussion_id": discussion_id,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
            },
        )
    after_notes = after.get("notes")
    if not isinstance(after_notes, list) or not after_notes:
        raise HelperError(
            "malformed_payload",
            f"read-back discussion {discussion_id!r} carries no notes array; do not re-resolve",
            {
                "endpoint": single,
                "discussion_id": discussion_id,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
            },
        )
    for entry in after_notes:
        if _is_unusable_note_entry(entry):
            raise HelperError(
                "malformed_payload",
                f"read-back discussion {discussion_id!r} holds an unusable note entry; do not re-resolve",
                {
                    "endpoint": single,
                    "discussion_id": discussion_id,
                    "mutation_attempted": True,
                    "outcome_unknown": True,
                    "retryable": False,
                },
            )
    resolvable_after = [
        entry for entry in after_notes if entry.get("resolvable") is True
    ]
    if not resolvable_after or not all(
        entry.get("resolved") is True for entry in resolvable_after
    ):
        raise HelperError(
            "readback_mismatch",
            f"resolve was accepted for {discussion_id!r} but read-back is unresolved; do not re-resolve",
            {
                "discussion_id": discussion_id,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
            },
        )


def cmd_resolve(
    host: str,
    project: str,
    iid: int,
    timeout_s: float,
    discussion_id: str,
    expected_head: str,
) -> None:
    _, head_before = get_mr(host, project, iid, timeout_s)
    if head_before != expected_head:
        _raise_head_mismatch(head_before, expected_head)
    base = f"projects/{quote(project, safe='')}/merge_requests/{iid}"
    single = f"{base}/discussions/{quote(discussion_id, safe='')}"
    current = _fetch_discussion(host, single, discussion_id, timeout_s)
    thread_notes = _check_pre_resolve_notes(current, single, discussion_id)
    resolvable = [entry for entry in thread_notes if entry.get("resolvable") is True]
    if not resolvable:
        raise HelperError(
            "nonresolvable",
            f"discussion {discussion_id!r} has no resolvable notes; refusing to resolve",
            {"endpoint": single, "discussion_id": discussion_id},
        )
    if all(n.get("resolved") is True for n in resolvable):
        print(
            json.dumps(
                {
                    "provider": PROVIDER,
                    "host": host,
                    "project": project,
                    "iid": iid,
                    "head_sha": head_before,
                    "discussion_id": discussion_id,
                    "resolved": True,
                    "mutated": False,
                },
                indent=2,
                sort_keys=True,
            )
        )
        return
    endpoint = f"{single}?resolved=true"
    argv = [
        "glab",
        "api",
        "--hostname",
        host,
        endpoint,
        "-X",
        "PUT",
        "--output",
        "json",
    ]
    updated = _execute_mutation(argv, timeout_s, endpoint, discussion_id, "resolve PUT")
    _validate_resolve_receipt(updated, endpoint, discussion_id)
    _verify_readback_resolve(host, single, timeout_s, discussion_id)
    mr_target = (host, project, iid, timeout_s)
    head_after = _verify_post_mutation_head(mr_target, head_before, discussion_id)
    print(
        json.dumps(
            {
                "provider": PROVIDER,
                "host": host,
                "project": project,
                "iid": iid,
                "head_sha": head_after,
                "discussion_id": discussion_id,
                "resolved": True,
                "mutated": True,
            },
            indent=2,
            sort_keys=True,
        )
    )


def check_new_line(raw):
    if type(raw) is bool:
        raise HelperError("usage", f"new_line must be a positive integer: {raw!r}")
    try:
        line = int(raw)
    except (TypeError, ValueError) as err:
        raise HelperError(
            "usage", f"new_line must be a positive integer: {raw!r}"
        ) from err
    if line <= 0:
        raise HelperError("usage", f"new_line must be a positive integer: {raw!r}")
    return line


def check_new_path(raw):
    path = (raw or "").strip()
    if (
        not path
        or path.startswith("/")
        or any(part in ("", ".", "..") for part in path.split("/"))
    ):
        raise HelperError(
            "usage", f"new_path must be a repository-relative file path: {raw!r}"
        )
    return path


_HUNK_HEADER_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@(?: .*)?$")
_EXTENDED_DIFF_PREFIXES = (
    "diff --git ",
    "index ",
    "--- ",
    "+++ ",
    "similarity index ",
    "dissimilarity index ",
    "rename from ",
    "rename to ",
    "new file mode ",
    "deleted file mode ",
    "old mode ",
    "new mode ",
    "Binary files ",
)


def _parse_hunk_header(source, new_path):
    match = _HUNK_HEADER_RE.match(source)
    if not match:
        raise HelperError(
            "malformed_payload",
            f"diff for {new_path!r} has a malformed hunk header: {source[:80]!r}",
        )
    old_count = int(match.group(2)) if match.group(2) is not None else 1
    new_start = int(match.group(3))
    new_count = int(match.group(4)) if match.group(4) is not None else 1
    return old_count, new_start, new_count


def _hunk_added_lines(diff, new_path):
    rows = diff.get("diff")
    if not isinstance(rows, str) or not rows:
        raise HelperError(
            "malformed_payload", f"diff for {new_path!r} carries no diff text"
        )
    lines = rows.splitlines()
    if not lines:
        raise HelperError("malformed_payload", f"diff for {new_path!r} is empty")
    added = set()
    in_hunk = False
    old_left = new_left = old_seen = new_seen = new_line = 0
    for index, source in enumerate(lines):
        if not in_hunk:
            if source.startswith("@@"):
                old_left, new_line, new_left = _parse_hunk_header(source, new_path)
                old_seen = new_seen = 0
                in_hunk = True
                continue
            if source.startswith(_EXTENDED_DIFF_PREFIXES):
                continue
            raise HelperError(
                "malformed_payload",
                f"diff for {new_path!r} has a malformed row at line {index + 1}: {source[:80]!r}",
            )
        if source.startswith(_EXTENDED_DIFF_PREFIXES) and (
            old_seen == old_left and new_seen == new_left
        ):
            in_hunk = False
            continue
        if source.startswith("@@"):
            if old_seen != old_left or new_seen != new_left:
                raise HelperError(
                    "malformed_payload",
                    f"diff for {new_path!r} has a truncated hunk before line {index + 1}",
                )
            old_left, new_line, new_left = _parse_hunk_header(source, new_path)
            old_seen = new_seen = 0
            continue
        if not source:
            raise HelperError(
                "malformed_payload",
                f"diff for {new_path!r} has an empty row at line {index + 1}",
            )
        prefix = source[0]
        if prefix == " ":
            if old_seen >= old_left or new_seen >= new_left:
                raise HelperError(
                    "malformed_payload",
                    f"diff for {new_path!r} has extra rows at line {index + 1}",
                )
            old_seen += 1
            new_seen += 1
            new_line += 1
        elif prefix == "+":
            if new_seen >= new_left:
                raise HelperError(
                    "malformed_payload",
                    f"diff for {new_path!r} has extra rows at line {index + 1}",
                )
            new_seen += 1
            added.add(new_line)
            new_line += 1
        elif prefix == "-":
            if old_seen >= old_left:
                raise HelperError(
                    "malformed_payload",
                    f"diff for {new_path!r} has extra rows at line {index + 1}",
                )
            old_seen += 1
        elif prefix == "\\":
            continue
        else:
            raise HelperError(
                "malformed_payload",
                f"diff for {new_path!r} has a malformed row at line {index + 1}: {source[:80]!r}",
            )
    if in_hunk and (old_seen != old_left or new_seen != new_left):
        raise HelperError(
            "malformed_payload", f"diff for {new_path!r} has a truncated final hunk"
        )
    return added


def _validate_added_line(diffs, new_path, new_line):
    if not isinstance(diffs, list):
        raise HelperError("malformed_payload", "MR diff version diffs is not an array")
    for diff in diffs:
        if not isinstance(diff, dict):
            raise HelperError(
                "malformed_payload",
                f"MR diff entry is not an object: {type(diff).__name__}",
            )
        if diff.get("new_path") != new_path or diff.get("deleted_file") is True:
            continue
        if diff.get("too_large") is True or diff.get("collapsed") is True:
            raise HelperError(
                "malformed_payload",
                f"diff for {new_path!r} is too_large or collapsed; cannot verify position",
            )
        old_path = diff.get("old_path")
        if not isinstance(old_path, str) or not old_path:
            raise HelperError(
                "malformed_payload", f"diff for {new_path!r} has no old_path"
            )
        added = _hunk_added_lines(diff, new_path)
        if new_line in added:
            return old_path
        raise HelperError(
            "invalid_position",
            f"new_line {new_line} is not an added line in {new_path!r}",
        )
    raise HelperError(
        "invalid_position", f"no changed file matches new_path {new_path!r}"
    )


def _check_version_payload(version, refs, endpoint):
    if not isinstance(version, dict):
        raise HelperError(
            "malformed_payload",
            f"MR diff version payload is not an object for {endpoint}",
            {"endpoint": endpoint},
        )
    state = version.get("state")
    if state not in ("collected", "empty"):
        raise HelperError(
            "malformed_payload",
            f"MR diff version state {state!r} is not collected for {endpoint}",
            {"endpoint": endpoint, "state": state},
        )
    if version.get("overflow") is True:
        raise HelperError(
            "malformed_payload",
            f"MR diff version reports overflow for {endpoint}",
            {"endpoint": endpoint},
        )
    for field, want in (
        ("base_commit_sha", refs["base_sha"]),
        ("start_commit_sha", refs["start_sha"]),
        ("head_commit_sha", refs["head_sha"]),
    ):
        got = version.get(field)
        try:
            got_sha = check_expected_head(got)
        except HelperError as err:
            raise HelperError(
                "malformed_payload",
                f"MR diff version {field} is not a full commit SHA: {got!r}",
                {"endpoint": endpoint, "field": field},
            ) from err
        if got_sha != want:
            raise HelperError(
                "head_changed",
                f"MR diff version {field} {got!r} no longer matches latest version "
                f"{want!r}; refusing to write against a stale diff",
                {
                    "endpoint": endpoint,
                    "field": field,
                    "version_sha": got,
                    "latest_sha": want,
                },
            )


def _mr_diff_refs(mr_obj):
    raw = mr_obj.get("diff_refs")
    if not isinstance(raw, dict):
        raise HelperError(
            "malformed_payload", "MR response carries no diff_refs object"
        )
    refs = {}
    for key in ("base_sha", "start_sha", "head_sha"):
        value = raw.get(key)
        try:
            refs[key] = check_expected_head(value)
        except HelperError as err:
            raise HelperError(
                "malformed_payload",
                f"MR diff_refs {key} is not a full commit SHA: {value!r}",
                {"field": key},
            ) from err
    return refs


def _diff_refs(host, project, iid, timeout_s):
    base = f"projects/{quote(project, safe='')}/merge_requests/{iid}"
    versions = fetch_complete_list(host, f"{base}/versions", timeout_s)
    if not versions:
        raise HelperError("malformed_payload", "MR has no diff versions")
    latest = versions[0]
    if not isinstance(latest, dict):
        raise HelperError(
            "malformed_payload", "latest MR diff version entry is not an object"
        )
    version_id = latest.get("id")
    if type(version_id) is not int or version_id <= 0:
        raise HelperError(
            "malformed_payload",
            f"latest MR diff version id is not a positive integer: {version_id!r}",
        )
    refs = {}
    for field, key in (
        ("base_commit_sha", "base_sha"),
        ("start_commit_sha", "start_sha"),
        ("head_commit_sha", "head_sha"),
    ):
        value = latest.get(field)
        try:
            refs[key] = check_expected_head(value)
        except HelperError as err:
            raise HelperError(
                "malformed_payload",
                f"MR diff version {field} is not a full commit SHA: {value!r}",
                {"field": field},
            ) from err
    return version_id, refs


def _fetch_version_diff(host, base, iid, version_id, refs, timeout_s):
    endpoint = f"{base}/versions/{version_id}"
    version = fetch_single_object(host, endpoint, timeout_s)
    returned_id = version.get("id")
    if type(returned_id) is not int or returned_id != version_id:
        raise HelperError(
            "wrong_identity",
            f"MR diff version response id {returned_id!r} does not match requested version {version_id}",
            {
                "endpoint": endpoint,
                "expected_version_id": version_id,
                "returned_version_id": returned_id,
            },
        )
    _check_version_payload(version, refs, endpoint)
    diffs = version.get("diffs")
    if not isinstance(diffs, list):
        raise HelperError(
            "malformed_payload",
            f"MR diff version {version_id} carries no diffs array",
            {"endpoint": endpoint},
        )
    return diffs


def _require_mr_and_refs_unchanged(mr_target, head_before, version_id, refs):
    host, project, iid, timeout_s = mr_target
    mr_now, head_now = get_mr(host, project, iid, timeout_s)
    if head_now.lower() != head_before.lower():
        raise HelperError(
            "head_changed",
            f"MR head moved from {head_before} to {head_now} before comment POST; refusing to write",
            {"head_before": head_before, "head_after": head_now},
        )
    mr_refs_now = _mr_diff_refs(mr_now)
    if mr_refs_now != refs:
        raise HelperError(
            "head_changed",
            f"MR diff_refs changed before comment POST ({refs} -> {mr_refs_now}); refusing to write",
            {"diff_refs_before": refs, "diff_refs_after": mr_refs_now},
        )
    version_id_now, refs_now = _diff_refs(host, project, iid, timeout_s)
    if version_id_now != version_id or refs_now != refs:
        raise HelperError(
            "head_changed",
            f"MR diff version refs changed before comment POST ({refs} -> {refs_now}); refusing to write",
            {
                "diff_refs_before": refs,
                "diff_refs_after": refs_now,
                "version_before": version_id,
                "version_after": version_id_now,
            },
        )


_ALLOWED_RESPONSE_HEADERS = {"retry-after", "ratelimit-limit", "ratelimit-remaining", "ratelimit-reset", "x-ratelimit-limit", "x-ratelimit-remaining", "x-ratelimit-reset", "x-poll-interval", "ratelimit-resettime"}
_HTTP_STATUS_LINE_RE = re.compile(r"^HTTP/\S+\s+(\d{3})\b")
_HTTP_HEADER_NAME_RE = re.compile(r"^[!#$%&'*+\-.^_`|~0-9A-Za-z]+$")
_HTTP_DIAGNOSTIC_STATUS_RE = re.compile(r"HTTP(?:/\d+(?:\.\d+)?)?\s+(\d{3})\b|\b(401|403|404|409|422|429)\s+(?:Unauthorized|Forbidden|Not Found|Conflict|Unprocessable(?: Entity)?|Too Many Requests)\b", re.IGNORECASE)


def _parse_include_output(stdout):
    if not stdout or not stdout.startswith("HTTP/"):
        return (None, {}, stdout or "")
    remaining = stdout
    while True:
        crlf_pos = remaining.find("\r\n\r\n")
        lf_pos = remaining.find("\n\n")
        if crlf_pos == -1 and lf_pos == -1:
            head, body = remaining, ""
            clipped_head = True
        elif crlf_pos != -1 and (lf_pos == -1 or crlf_pos < lf_pos):
            head, _, body = remaining.partition("\r\n\r\n")
            clipped_head = False
        else:
            head, _, body = remaining.partition("\n\n")
            clipped_head = False
        lines = head.splitlines()
        status = None
        if lines:
            match = _HTTP_STATUS_LINE_RE.match(lines[0])
            if match:
                status = int(match.group(1))
        if (
            status is not None
            and 100 <= status < 200
            and not clipped_head
            and body.startswith("HTTP/")
        ):
            remaining = body
            continue
        headers = {}
        for line in lines[1:]:
            if ":" not in line:
                if clipped_head:
                    break
                continue
            name, value = line.split(":", 1)
            key = name.strip().lower()
            if clipped_head and not _HTTP_HEADER_NAME_RE.match(name.strip()):
                break
            if key not in _ALLOWED_RESPONSE_HEADERS or key in headers:
                continue
            headers[key] = value.strip()[:200]
        return (status, headers, body)


def _diagnostic_http_statuses(text):
    codes = []
    for match in _HTTP_DIAGNOSTIC_STATUS_RE.finditer(text or ""):
        code = match.group(1) or match.group(2)
        if not code:
            continue
        value = int(code)
        if value not in codes:
            codes.append(value)
    return codes


def _diagnostic_http_status(text):
    codes = _diagnostic_http_statuses(text)
    return codes[0] if len(codes) == 1 else None


def _post_json(host, endpoint, payload, timeout_s, discussion_id):
    tmp_path = ""
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".json", delete=False, encoding="utf-8"
        ) as tmp:
            json.dump(payload, tmp)
            tmp_path = tmp.name
        argv = [
            "glab",
            "api",
            "--hostname",
            host,
            endpoint,
            "-X",
            "POST",
            "--input",
            tmp_path,
            "--include",
            "--output",
            "json",
        ]
        try:
            proc = _invoke(argv, timeout_s)
        except HelperError as err:
            raise HelperError(
                err.code,
                f"{err.message}; comment POST was attempted; outcome unknown; do not re-post",
                {
                    "endpoint": endpoint,
                    "discussion_id": discussion_id,
                    "mutation_attempted": True,
                    "outcome_unknown": True,
                    "retryable": False,
                    **err.details,
                },
            ) from err
    finally:
        _cleanup_temp_file(tmp_path)
    stdout = getattr(proc, "stdout", "") or ""
    stderr = getattr(proc, "stderr", "") or ""
    status, headers, body_text = _parse_include_output(stdout)
    diagnostic_statuses = []
    if status is None and proc.returncode != 0:
        diagnostic_statuses = _diagnostic_http_statuses(stderr)
        if len(diagnostic_statuses) == 1:
            status = diagnostic_statuses[0]
    details = {
        "endpoint": endpoint,
        "discussion_id": discussion_id,
        "mutation_attempted": True,
        "retryable": False,
    }
    if status is not None:
        details["http_status"] = status
    if headers:
        details["headers"] = headers
        if "retry-after" in headers:
            details["retry_after"] = headers["retry-after"]
    if len(diagnostic_statuses) > 1:
        details["diagnostic_http_statuses"] = diagnostic_statuses
        details["ambiguous_diagnostic"] = True
        details["confirmed_rejection"] = False
        if 429 in diagnostic_statuses:
            details["throttled"] = True
            details["http_status"] = 429
        if any(400 <= code < 500 for code in diagnostic_statuses):
            details["no_reconcile"] = True
    if status is not None and 400 <= status < 500:
        raise HelperError(
            "http_denied",
            f"comment POST was rejected with HTTP {status}; do not re-post",
            {**details, "outcome_unknown": False, "confirmed_rejection": True},
        )
    if proc.returncode != 0 or (status is not None and status >= 500):
        raise HelperError(
            "subprocess_failed",
            f"glab comment POST call failed (exit {proc.returncode}); comment POST was attempted; outcome unknown; do not re-post",
            {**details, "exit": proc.returncode, "outcome_unknown": True},
        )
    try:
        return _parse_json(body_text, endpoint)
    except HelperError as err:
        raise HelperError(
            err.code,
            f"{err.message}; comment POST was attempted; outcome unknown; do not re-post",
            {**details, "outcome_unknown": True, **err.details},
        ) from err


def _fetch_expected_actor(host, timeout_s):
    obj = fetch_single_object(host, "user", timeout_s)
    if type(obj.get("id")) is not int:
        raise HelperError(
            "malformed_payload",
            f"current actor from 'user' carries no integer id: {obj.get('id')!r}; refusing to post without a known actor",
            {"endpoint": "user"},
        )
    actor = {"id": obj["id"]}
    username = obj.get("username")
    if isinstance(username, str) and username:
        actor["username"] = username
    return actor


def _actor_matches(note, expected_actor):
    author = note.get("author") if isinstance(note, dict) else None
    return (
        isinstance(expected_actor, dict)
        and type(expected_actor.get("id")) is int
        and isinstance(author, dict)
        and type(author.get("id")) is int
        and author.get("id") == expected_actor.get("id")
        and (
            "username" not in expected_actor
            or author.get("username") == expected_actor.get("username")
        )
    )


def _summary_notes(discussions, notes):
    real_discussions = [d for d in discussions if not d.get("individual_note", False)]
    thread_note_ids = _extract_thread_note_ids(real_discussions)
    return normalize_census_notes(discussions, notes, thread_note_ids)


def _snapshot_summary_ids(host, base, timeout_s):
    discussions = fetch_complete_list(host, f"{base}/discussions?per_page={PER_PAGE}", timeout_s)
    notes = fetch_complete_list(host, f"{base}/notes?per_page={PER_PAGE}", timeout_s)
    check_census(discussions, notes)
    prior_ids = {note["id"] for note in _summary_notes(discussions, notes)}
    prior_ids.update(note["id"] for note in notes)
    prior_ids.update(
        note["id"]
        for discussion in discussions
        for note in discussion.get("notes", [])
    )
    return prior_ids


def _snapshot_discussion_ids(host, base, timeout_s):
    discussions = fetch_complete_list(host, f"{base}/discussions?per_page={PER_PAGE}", timeout_s)
    check_census(discussions, [])
    pairs = set()
    note_ids = set()
    for discussion in discussions:
        for note in discussion.get("notes", []):
            pairs.add((discussion.get("id"), note.get("id")))
            note_ids.add(note.get("id"))
    return pairs, note_ids


def _readback_note_id(host, base, timeout_s, note_id, expected):
    body_text = expected["body_text"]
    mr_obj = expected["mr_obj"]
    expected_actor = expected.get("actor")
    single = f"{base}/notes/{note_id}"
    details = {
        "endpoint": single,
        "note_id": note_id,
        "mutation_attempted": True,
        "outcome_unknown": True,
        "retryable": False,
    }
    try:
        note = fetch_single_object(host, single, timeout_s)
    except HelperError as err:
        raise HelperError(
            err.code,
            f"{err.message}; comment was accepted as note {note_id}, do not re-post",
            {**err.details, **details},
        ) from err
    if type(note.get("id")) is not int or note.get("id") != note_id:
        raise HelperError(
            "wrong_identity",
            f"read-back note identity mismatch: asked for {note_id}, got {note.get('id')!r}; do not re-post",
            details,
        )
    for key, want in (
        ("project_id", mr_obj.get("project_id")),
        ("noteable_id", mr_obj.get("id")),
    ):
        if (
            type(note.get(key)) is not int
            or type(want) is not int
            or note.get(key) != want
        ):
            raise HelperError(
                "wrong_identity",
                f"read-back note {key} {note.get(key)!r} is outside requested scope ({want!r}); do not re-post",
                details,
            )
    if note.get("body") != body_text:
        raise HelperError(
            "readback_mismatch",
            f"comment note {note_id} exists on read-back but its body does not match the posted body; do not re-post",
            details,
        )
    if not _actor_matches(note, expected_actor):
        raise HelperError(
            "readback_mismatch",
            f"comment note {note_id} exists on read-back but its author does not match the expected actor; do not re-post",
            {**details, "expected_actor": expected_actor},
        )
    return note


def _position_matches(note_position, expected_position):
    if not isinstance(note_position, dict):
        return False
    for key, want in expected_position.items():
        got = note_position.get(key)
        if type(want) is int:
            if type(got) is not int or got != want:
                return False
        elif isinstance(want, str):
            if not isinstance(got, str) or isinstance(got, bool) or got != want:
                return False
        else:
            if got != want:
                return False
    return note_position.get("old_line") is None


def _readback_discussion_note(host, base, timeout_s, discussion_id, note_id, expected):
    body_text = expected["body"]
    position = expected["position"]
    single = f"{base}/discussions/{quote(discussion_id, safe='')}"
    details = {
        "endpoint": single,
        "discussion_id": discussion_id,
        "note_id": note_id,
        "mutation_attempted": True,
        "outcome_unknown": True,
        "retryable": False,
    }
    try:
        after = fetch_single_object(host, single, timeout_s)
    except HelperError as err:
        raise HelperError(
            err.code,
            f"{err.message}; comment was accepted as note {note_id}, do not re-post",
            {**err.details, **details},
        ) from err
    if after.get("id") != discussion_id:
        raise HelperError(
            "wrong_identity",
            f"read-back discussion identity mismatch: asked for {discussion_id!r}, "
            f"got {after.get('id')!r}; comment was accepted as note {note_id}, do not re-post",
            details,
        )
    after_notes = after.get("notes")
    matches = [
        n
        for n in (after_notes if isinstance(after_notes, list) else [])
        if isinstance(n, dict) and type(n.get("id")) is int and n.get("id") == note_id
    ]
    if len(matches) != 1:
        raise HelperError(
            "readback_mismatch",
            f"comment was accepted as note {note_id} but read-back matched {len(matches)} notes; do not re-post",
            details,
        )
    note = matches[0]
    mr_obj = expected["mr_obj"]
    for key, want in (
        ("project_id", mr_obj.get("project_id")),
        ("noteable_id", mr_obj.get("id")),
    ):
        if (
            type(note.get(key)) is not int
            or type(want) is not int
            or note.get(key) != want
        ):
            raise HelperError(
                "wrong_identity",
                f"read-back note {key} {note.get(key)!r} is outside requested scope ({want!r}); do not re-post",
                details,
            )
    if note.get("body") != body_text:
        raise HelperError(
            "readback_mismatch",
            f"comment note {note_id} exists on read-back but its body does not match the posted body; do not re-post",
            details,
        )
    if not _actor_matches(note, expected.get("actor")):
        raise HelperError(
            "readback_mismatch",
            f"comment note {note_id} exists on read-back but its author does not match the expected actor; do not re-post",
            {**details, "expected_actor": expected.get("actor")},
        )
    note_position = note.get("position")
    if not _position_matches(note_position, position):
        raise HelperError(
            "readback_mismatch",
            f"comment note {note_id} exists on read-back but its position does not match the posted position; do not re-post",
            {
                **details,
                "expected_position": position,
                "returned_position": note_position,
            },
        )
    return after


def _matching_summary_notes(notes, expected):
    mr_obj = expected["mr_obj"]
    return [
        note
        for note in notes
        if isinstance(note, dict)
        and type(note.get("id")) is int
        and note.get("id") not in (expected.get("prior_ids") or set())
        and note.get("body") == expected["body_text"]
        and _actor_matches(note, expected.get("actor"))
        and type(note.get("project_id")) is int
        and type(mr_obj.get("project_id")) is int
        and note.get("project_id") == mr_obj.get("project_id")
        and type(note.get("noteable_id")) is int
        and type(mr_obj.get("id")) is int
        and note.get("noteable_id") == mr_obj.get("id")
    ]


def _matching_discussion_notes(discussions, expected):
    mr_obj = expected["mr_obj"]
    matches = []
    for discussion in discussions:
        if not isinstance(discussion, dict) or not isinstance(
            discussion.get("id"), str
        ):
            continue
        if discussion.get("individual_note") is True:
            continue
        notes = discussion.get("notes")
        if not isinstance(notes, list):
            continue
        for note in notes:
            if (
                isinstance(note, dict)
                and type(note.get("id")) is int
                and (discussion["id"], note["id"])
                not in (expected.get("prior_pairs") or set())
                and note["id"] not in (expected.get("prior_note_ids") or set())
                and note.get("body") == expected["body_text"]
                and _actor_matches(note, expected.get("actor"))
                and type(note.get("project_id")) is int
                and type(mr_obj.get("project_id")) is int
                and note.get("project_id") == mr_obj.get("project_id")
                and type(note.get("noteable_id")) is int
                and type(mr_obj.get("id")) is int
                and note.get("noteable_id") == mr_obj.get("id")
                and _position_matches(note.get("position"), expected["position"])
            ):
                matches.append((discussion["id"], note["id"]))
    return matches


def _reconcile_summary_post(host, base, timeout_s, expected, err):
    details = {
        "endpoint": f"{base}/notes",
        "mutation_attempted": True,
        "outcome_unknown": True,
        "retryable": False,
    }
    try:
        discussions = fetch_complete_list(
            host, f"{base}/discussions?per_page={PER_PAGE}", timeout_s
        )
        notes = fetch_complete_list(
            host, f"{base}/notes?per_page={PER_PAGE}", timeout_s
        )
        check_census(discussions, notes)
    except HelperError as fetch_err:
        raise HelperError(
            err.code,
            f"{err.message}; reconciliation read failed: {fetch_err.message}; do not re-post",
            {**fetch_err.details, **err.details, **details},
        ) from fetch_err
    matches = _matching_summary_notes(_summary_notes(discussions, notes), expected)
    if len(matches) != 1:
        raise HelperError(
            "readback_mismatch",
            f"summary POST outcome uncertain and reconciliation matched {len(matches)} notes; do not re-post",
            {**details, "matched_note_ids": [n["id"] for n in matches]},
        )
    return matches[0]


def _reconcile_discussion_post(host, base, timeout_s, expected, err):
    details = {
        "endpoint": f"{base}/discussions",
        "mutation_attempted": True,
        "outcome_unknown": True,
        "retryable": False,
    }
    try:
        discussions = fetch_complete_list(
            host, f"{base}/discussions?per_page={PER_PAGE}", timeout_s
        )
        check_census(discussions, [])
    except HelperError as fetch_err:
        raise HelperError(
            err.code,
            f"{err.message}; reconciliation read failed: {fetch_err.message}; do not re-post",
            {**fetch_err.details, **err.details, **details},
        ) from fetch_err
    matches = _matching_discussion_notes(discussions, expected)
    if len(matches) != 1:
        raise HelperError(
            "readback_mismatch",
            f"inline POST outcome uncertain and reconciliation matched {len(matches)} notes; do not re-post",
            {
                **details,
                "matched": [{"discussion_id": d, "note_id": n} for d, n in matches],
            },
        )
    return matches[0]


def cmd_comment_summary(host, project, iid, timeout_s, body_file, expected_head):
    body_text = read_body_file(body_file)
    mr_obj, head_before = get_mr(host, project, iid, timeout_s)
    if head_before != expected_head:
        _raise_head_mismatch(head_before, expected_head)
    base = f"projects/{quote(project, safe='')}/merge_requests/{iid}"
    actor = _fetch_expected_actor(host, timeout_s)
    prior_ids = _snapshot_summary_ids(host, base, timeout_s)
    _, head_now = get_mr(host, project, iid, timeout_s)
    if head_now != head_before:
        raise HelperError(
            "head_changed",
            f"MR head moved from {head_before} to {head_now} before summary POST; refusing to write",
            {"head_before": head_before, "head_after": head_now},
        )
    reconciled = False
    try:
        receipt = _post_json(
            host, f"{base}/notes", {"body": body_text}, timeout_s, "summary"
        )
    except HelperError as err:
        if not err.details.get("outcome_unknown") or err.details.get("no_reconcile"):
            raise
        receipt = _reconcile_summary_post(
            host,
            base,
            timeout_s,
            {
                "body_text": body_text,
                "mr_obj": mr_obj,
                "prior_ids": prior_ids,
                "actor": actor,
            },
            err,
        )
        note_id = receipt["id"]
        reconciled = True
    else:
        try:
            note_id = _validate_reply_receipt(
                receipt, f"{base}/notes", "summary", mr_obj
            )
        except HelperError as validation_err:
            if validation_err.code != "missing_receipt":
                raise
            receipt = _reconcile_summary_post(
                host,
                base,
                timeout_s,
                {
                    "body_text": body_text,
                    "mr_obj": mr_obj,
                    "prior_ids": prior_ids,
                    "actor": actor,
                },
                validation_err,
            )
            note_id = receipt["id"]
            reconciled = True
        else:
            if note_id in prior_ids:
                raise HelperError(
                    "wrong_identity",
                    f"summary POST returned pre-existing note id {note_id}; do not re-post",
                    {
                        "endpoint": f"{base}/notes",
                        "discussion_id": "summary",
                        "note_id": note_id,
                        "mutation_attempted": True,
                        "outcome_unknown": True,
                        "retryable": False,
                    },
                )
    verified_note = _readback_note_id(
        host,
        base,
        timeout_s,
        note_id,
        {"body_text": body_text, "mr_obj": mr_obj, "actor": actor},
    )
    head_after = _verify_post_mutation_head(
        (host, project, iid, timeout_s), head_before, "summary", note_id
    )
    print(
        json.dumps(
            {
                "provider": PROVIDER,
                "host": host,
                "project": project,
                "iid": iid,
                "head_sha": head_after,
                "note_id": note_id,
                "accepted": True,
                "readback": True,
                "reconciled": reconciled,
                "note": verified_note,
            },
            indent=2,
            sort_keys=True,
        )
    )


def _select_inline_receipt(receipt, host, base, timeout_s, expected):
    body_text = expected["body_text"]
    position = expected["position"]
    mr_obj = expected["mr_obj"]
    prior_pairs = expected["prior_pairs"]
    prior_note_ids = expected["prior_note_ids"]
    actor = expected["actor"]
    receipt_discussion_id = receipt.get("id") if isinstance(receipt, dict) else None
    thread_notes = receipt.get("notes") if isinstance(receipt, dict) else None
    int_notes = [
        entry
        for entry in (thread_notes if isinstance(thread_notes, list) else [])
        if isinstance(entry, dict) and type(entry.get("id")) is int
    ]
    if (
        not isinstance(receipt_discussion_id, str)
        or not receipt_discussion_id
        or not int_notes
    ):
        lost_receipt = HelperError(
            "missing_receipt",
            "discussion POST returned no usable discussion/note id; mutation attempt was made, outcome unknown; do not re-post",
            {
                "endpoint": f"{base}/discussions",
                "discussion_id": receipt_discussion_id
                if isinstance(receipt_discussion_id, str)
                else None,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
            },
        )
        reconciled_discussion_id, note_id = _reconcile_discussion_post(
            host,
            base,
            timeout_s,
            expected,
            lost_receipt,
        )
        if (
            isinstance(receipt_discussion_id, str)
            and receipt_discussion_id
            and reconciled_discussion_id != receipt_discussion_id
        ):
            raise HelperError(
                "wrong_identity",
                f"discussion POST receipt discussion {receipt_discussion_id!r} contradicts reconciled discussion {reconciled_discussion_id!r}; do not re-post",
                {
                    "endpoint": f"{base}/discussions",
                    "discussion_id": receipt_discussion_id,
                    "note_id": note_id,
                    "reconciled_discussion_id": reconciled_discussion_id,
                    "mutation_attempted": True,
                    "outcome_unknown": True,
                    "retryable": False,
                },
            )
        given_note_ids = [entry["id"] for entry in int_notes]
        eligible_note_ids = [
            entry["id"]
            for entry in int_notes
            if entry["id"] not in prior_note_ids
            and entry["id"]
            not in {prior_pair_note_id for _, prior_pair_note_id in prior_pairs}
            and entry.get("body") == body_text
            and _actor_matches(entry, actor)
            and type(entry.get("project_id")) is int
            and type(mr_obj.get("project_id")) is int
            and entry.get("project_id") == mr_obj.get("project_id")
            and type(entry.get("noteable_id")) is int
            and type(mr_obj.get("id")) is int
            and entry.get("noteable_id") == mr_obj.get("id")
            and _position_matches(entry.get("position"), position)
        ]
        if given_note_ids and note_id not in eligible_note_ids:
            raise HelperError(
                "wrong_identity",
                f"discussion POST receipt note ids {given_note_ids!r} (eligible {eligible_note_ids!r}) do not include reconciled note {note_id} for discussion {reconciled_discussion_id!r}; do not re-post",
                {
                    "endpoint": f"{base}/discussions",
                    "discussion_id": receipt_discussion_id
                    if isinstance(receipt_discussion_id, str)
                    and receipt_discussion_id
                    else reconciled_discussion_id,
                    "note_id": note_id,
                    "given_note_ids": given_note_ids,
                    "eligible_note_ids": eligible_note_ids,
                    "reconciled_discussion_id": reconciled_discussion_id,
                    "mutation_attempted": True,
                    "outcome_unknown": True,
                    "retryable": False,
                },
            )
        return (reconciled_discussion_id, note_id, True)
    discussion_id = receipt_discussion_id
    candidates = [
        entry
        for entry in int_notes
        if (discussion_id, entry["id"]) not in prior_pairs
        and entry["id"] not in prior_note_ids
        and entry.get("body") == body_text
        and _actor_matches(entry, actor)
        and type(entry.get("project_id")) is int
        and type(mr_obj.get("project_id")) is int
        and entry.get("project_id") == mr_obj.get("project_id")
        and type(entry.get("noteable_id")) is int
        and type(mr_obj.get("id")) is int
        and entry.get("noteable_id") == mr_obj.get("id")
        and _position_matches(entry.get("position"), position)
    ]
    if len(candidates) != 1:
        stale_id = None
        for entry in int_notes:
            if (discussion_id, entry["id"]) in prior_pairs or entry[
                "id"
            ] in prior_note_ids:
                stale_id = entry["id"]
                break
        if stale_id is not None:
            raise HelperError(
                "wrong_identity",
                f"discussion POST returned pre-existing note id {stale_id} for discussion {discussion_id!r}; do not re-post",
                {
                    "endpoint": f"{base}/discussions",
                    "discussion_id": discussion_id,
                    "note_id": stale_id,
                    "mutation_attempted": True,
                    "outcome_unknown": True,
                    "retryable": False,
                },
            )
        raise HelperError(
            "wrong_identity",
            f"discussion POST receipt for {discussion_id!r} matched {len(candidates)} notes by project, actor, body and position; do not re-post",
            {
                "endpoint": f"{base}/discussions",
                "discussion_id": discussion_id,
                "note_id": int_notes[0]["id"],
                "matched_note_ids": [e["id"] for e in candidates],
                "expected_actor": actor,
                "mutation_attempted": True,
                "outcome_unknown": True,
                "retryable": False,
            },
        )
    return (receipt_discussion_id, candidates[0]["id"], False)


def cmd_comment_diff(
    host, project, iid, timeout_s, body_file, expected_head, new_path, new_line
):
    body_text = read_body_file(body_file)
    new_path = check_new_path(new_path)
    new_line = check_new_line(new_line)
    mr_obj, head_before = get_mr(host, project, iid, timeout_s)
    if head_before != expected_head:
        _raise_head_mismatch(head_before, expected_head)
    mr_refs = _mr_diff_refs(mr_obj)
    if mr_refs["head_sha"] != head_before.lower():
        raise HelperError(
            "head_changed",
            f"MR diff_refs head {mr_refs['head_sha']} does not match MR head {head_before}; refusing to write",
            {"head_before": head_before, "diff_refs_head": mr_refs["head_sha"]},
        )
    base = f"projects/{quote(project, safe='')}/merge_requests/{iid}"
    version_id, refs = _diff_refs(host, project, iid, timeout_s)
    if refs != mr_refs:
        raise HelperError(
            "head_changed",
            f"latest MR diff version refs {refs} do not match MR diff_refs {mr_refs}; refusing to write against a stale diff",
            {"diff_refs": mr_refs, "version_refs": refs},
        )
    if refs["head_sha"] != head_before.lower():
        raise HelperError(
            "head_changed",
            f"latest MR diff version head {refs['head_sha']} does not match MR head "
            f"{head_before}; refusing to write against a stale diff",
            {"head_before": head_before, "diff_head": refs["head_sha"]},
        )
    diffs = _fetch_version_diff(host, base, iid, version_id, refs, timeout_s)
    old_path = _validate_added_line(diffs, new_path, new_line)
    position = {
        "position_type": "text",
        **refs,
        "old_path": old_path,
        "new_path": new_path,
        "new_line": new_line,
    }
    actor = _fetch_expected_actor(host, timeout_s)
    prior_pairs, prior_note_ids = _snapshot_discussion_ids(host, base, timeout_s)
    _require_mr_and_refs_unchanged(
        (host, project, iid, timeout_s), head_before, version_id, refs
    )
    reconciled = False
    try:
        receipt = _post_json(
            host,
            f"{base}/discussions",
            {"body": body_text, "position": position},
            timeout_s,
            "inline",
        )
    except HelperError as err:
        if not err.details.get("outcome_unknown") or err.details.get("no_reconcile"):
            raise
        discussion_id, note_id = _reconcile_discussion_post(
            host,
            base,
            timeout_s,
            {
                "body_text": body_text,
                "position": position,
                "mr_obj": mr_obj,
                "prior_pairs": prior_pairs,
                "prior_note_ids": prior_note_ids,
                "actor": actor,
            },
            err,
        )
        reconciled = True
    else:
        discussion_id, note_id, reconciled = _select_inline_receipt(
            receipt,
            host,
            base,
            timeout_s,
            {
                "body_text": body_text,
                "position": position,
                "mr_obj": mr_obj,
                "prior_pairs": prior_pairs,
                "prior_note_ids": prior_note_ids,
                "actor": actor,
            },
        )
    discussion = _readback_discussion_note(
        host,
        base,
        timeout_s,
        discussion_id,
        note_id,
        {"body": body_text, "position": position, "mr_obj": mr_obj, "actor": actor},
    )
    head_after = _verify_post_mutation_head(
        (host, project, iid, timeout_s), head_before, discussion_id, note_id
    )
    print(
        json.dumps(
            {
                "provider": PROVIDER,
                "host": host,
                "project": project,
                "iid": iid,
                "head_sha": head_after,
                "discussion_id": discussion_id,
                "note_id": note_id,
                "accepted": True,
                "readback": True,
                "reconciled": reconciled,
                "position": position,
                "discussion": discussion,
            },
            indent=2,
            sort_keys=True,
        )
    )


def _self_check() -> int:
    checks = 0

    def expect_error(fn, code):
        nonlocal checks
        checks += 1
        try:
            fn()
        except HelperError as err:
            assert err.code == code, f"expected {code}, got {err.code}: {err.message}"
            return
        raise AssertionError(f"expected HelperError({code})")

    expect_error(lambda: check_new_line("0"), "usage")
    expect_error(lambda: check_new_line("-3"), "usage")
    expect_error(lambda: check_new_line("x"), "usage")
    expect_error(lambda: check_new_line(True), "usage")
    assert check_new_line("7") == 7
    checks += 1

    expect_error(lambda: check_new_path(""), "usage")
    expect_error(lambda: check_new_path("/abs.py"), "usage")
    expect_error(lambda: check_new_path("a/../b"), "usage")
    expect_error(lambda: check_new_path("a//b"), "usage")
    assert check_new_path("src/b.py") == "src/b.py"
    checks += 1

    diffs = [
        {
            "old_path": "old.js",
            "new_path": "renamed.js",
            "deleted_file": False,
            "diff": "@@ -1,2 +1,4 @@\n context\n+added one\n+added two\n tail",
        },
        {
            "old_path": "gone.py",
            "new_path": "gone.py",
            "deleted_file": True,
            "diff": "@@ -1 +0,0 @@\n-x",
        },
    ]
    assert _validate_added_line(diffs, "renamed.js", 2) == "old.js"
    checks += 1
    assert _validate_added_line(diffs, "renamed.js", 3) == "old.js"
    checks += 1
    expect_error(
        lambda: _validate_added_line(diffs, "renamed.js", 1), "invalid_position"
    )
    checks += 1
    expect_error(
        lambda: _validate_added_line(diffs, "renamed.js", 5), "invalid_position"
    )
    checks += 1
    expect_error(lambda: _validate_added_line(diffs, "gone.py", 1), "invalid_position")
    checks += 1
    expect_error(
        lambda: _validate_added_line(diffs, "missing.js", 1), "invalid_position"
    )
    checks += 1

    strict_diff = [
        {
            "old_path": "x.py",
            "new_path": "x.py",
            "deleted_file": False,
            "diff": "@@ -1,2 +1,3 @@\n context\n+added\n tail",
        }
    ]
    assert _validate_added_line(strict_diff, "x.py", 2) == "x.py"
    checks += 1
    tricky_diff = [
        {
            "old_path": "t.py",
            "new_path": "t.py",
            "deleted_file": False,
            "diff": "@@ -1,2 +1,2 @@\n context\n+++ content\n--- gone",
        }
    ]
    assert _validate_added_line(tricky_diff, "t.py", 2) == "t.py"
    checks += 1
    expect_error(
        lambda: _validate_added_line(strict_diff, "x.py", 1), "invalid_position"
    )
    expect_error(
        lambda: _validate_added_line(strict_diff, "x.py", 3), "invalid_position"
    )
    checks += 1
    truncated_diff = [
        {
            "old_path": "x.py",
            "new_path": "x.py",
            "deleted_file": False,
            "diff": "@@ -1,2 +1,4 @@\n context\n+added\n",
        }
    ]
    expect_error(
        lambda: _validate_added_line(truncated_diff, "x.py", 2), "malformed_payload"
    )
    malformed_row_diff = [
        {
            "old_path": "x.py",
            "new_path": "x.py",
            "deleted_file": False,
            "diff": "@@ -1,2 +1,3 @@\n context\n?oops\n+added\n tail\n",
        }
    ]
    expect_error(
        lambda: _validate_added_line(malformed_row_diff, "x.py", 2),
        "malformed_payload",
    )
    empty_diff = [
        {
            "old_path": "x.py",
            "new_path": "x.py",
            "deleted_file": False,
            "diff": "",
        }
    ]
    expect_error(
        lambda: _validate_added_line(empty_diff, "x.py", 2), "malformed_payload"
    )
    checks += 1

    refs_versions = [
        {
            "id": 11,
            "head_commit_sha": "a" * 40,
            "base_commit_sha": "b" * 40,
            "start_commit_sha": "c" * 40,
        }
    ]
    captured = {}

    def fake_fetch(host, endpoint, timeout_s):
        captured["endpoint"] = endpoint
        return refs_versions

    global fetch_complete_list
    orig = fetch_complete_list
    fetch_complete_list = fake_fetch
    try:
        version_id, refs = _diff_refs("h", "g/p", 7, 1.0)
    finally:
        fetch_complete_list = orig
    assert version_id == 11
    assert refs == {"base_sha": "b" * 40, "start_sha": "c" * 40, "head_sha": "a" * 40}
    checks += 1

    bad_versions = [
        {
            "id": 1,
            "head_commit_sha": "a" * 40,
            "base_commit_sha": None,
            "start_commit_sha": "c" * 40,
        }
    ]
    fetch_complete_list = lambda h, e, t: bad_versions
    try:
        expect_error(lambda: _diff_refs("h", "g/p", 7, 1.0), "malformed_payload")
    finally:
        fetch_complete_list = orig
    checks += 1

    fetch_complete_list = lambda h, e, t: []
    try:
        expect_error(lambda: _diff_refs("h", "g/p", 7, 1.0), "malformed_payload")
    finally:
        fetch_complete_list = orig
    checks += 1

    garbage_versions = [
        {
            "id": 1,
            "head_commit_sha": "a" * 40,
            "base_commit_sha": "not-a-sha",
            "start_commit_sha": "c" * 40,
        }
    ]
    fetch_complete_list = lambda h, e, t: garbage_versions
    try:
        expect_error(lambda: _diff_refs("h", "g/p", 7, 1.0), "malformed_payload")
    finally:
        fetch_complete_list = orig
    checks += 1

    nonobject_versions = ["not-an-object"]
    fetch_complete_list = lambda h, e, t: nonobject_versions
    try:
        expect_error(lambda: _diff_refs("h", "g/p", 7, 1.0), "malformed_payload")
    finally:
        fetch_complete_list = orig
    checks += 1

    _self_check_cli(checks)
    print(f"PASS: gitlab-mr self-check ({checks} checks + cli cases)")
    return 0


class _FakeTransport:
    HEAD = "a" * 40
    BASE = "b" * 40
    START = "c" * 40

    def __init__(self):
        self.requests = []
        self.notes = []
        self.discussions = []
        self.mr_head = self.HEAD
        self.mr_base = self.BASE
        self.mr_start = self.START
        self.on_version_diff_get = None
        self.version_payload_patch = None
        self.versions: list[dict[str, object]] = [
            {
                "id": 1,
                "state": "collected",
                "head_commit_sha": self.HEAD,
                "base_commit_sha": self.BASE,
                "start_commit_sha": self.START,
            }
        ]
        self.diffs: list[object] = [
            {
                "old_path": "old.js",
                "new_path": "renamed.js",
                "new_file": False,
                "deleted_file": False,
                "diff": "@@ -1,2 +1,4 @@\n context\n+added one\n+added two\n tail",
            },
        ]
        self.drop_response_once = False
        self.readback_override = None
        self.readback_error = None
        self.note_readback_override = None
        self.note_readback_error = None
        self.author = {"id": 77, "username": "reviewer-bot"}
        self.lose_without_create_once = False
        self.create_extra_match_once = False
        self.denial_status = None
        self.denial_headers = {}
        self.denial_route = None
        self.actor_payload = None
        self.actor_lookup_failed = False

    def _json(self, obj, returncode=0, stderr=""):
        return type(
            "P", (), {"returncode": returncode, "stdout": json.dumps(obj), "stderr": stderr}
        )()

    def _include_json(self, obj, status, headers=None, returncode=0, stderr=""):
        reasons = {200: "OK", 201: "Created", 401: "Unauthorized", 403: "Forbidden", 404: "Not Found", 409: "Conflict", 422: "Unprocessable Entity", 429: "Too Many Requests", 500: "Internal Server Error"}
        lines = [f"HTTP/2.0 {status} {reasons.get(status, 'Status')}"]
        for name, value in (headers or {}).items():
            lines.append(f"{name}: {value}")
        stdout = "\r\n".join(lines) + "\r\n\r\n" + json.dumps(obj)
        return type("P", (), {"returncode": returncode, "stdout": stdout, "stderr": stderr})()

    def _denial_proc(self, include):
        headers = self.denial_headers or {}
        retry = headers.get("Retry-After") or headers.get("retry-after") or ""
        stderr = f"glab: HTTP {self.denial_status} denied"
        if retry:
            stderr += f"; retry after {retry} seconds"
        body = {"message": "denied"}
        if include:
            return self._include_json(body, self.denial_status, headers, returncode=1, stderr=stderr)
        return self._json(body, returncode=1, stderr=stderr)


    def _mr(self):
        return {
            "id": 42,
            "iid": 7,
            "project_id": 99,
            "sha": self.mr_head,
            "diff_refs": {
                "head_sha": self.mr_head,
                "base_sha": self.mr_base,
                "start_sha": self.mr_start,
            },
            "web_url": "https://gitlab.test/group/proj/-/merge_requests/7",
            "references": {"full": "group/proj!7"},
        }

    def handle(self, argv, timeout_s):
        method = argv[argv.index("-X") + 1]
        endpoint = argv[4]
        body = None
        if "--input" in argv:
            body = json.loads(Path(argv[argv.index("--input") + 1]).read_text())
        self.requests.append((method, endpoint, body))
        base = "projects/group%2Fproj/merge_requests/7"
        if method == "GET" and endpoint == base:
            return self._json(self._mr())
        if method == "GET" and endpoint == "user":
            if self.actor_lookup_failed:
                return self._json({"message": "unauthorized"}, returncode=1, stderr="glab: HTTP 401 Unauthorized")
            return self._json(self.actor_payload if self.actor_payload is not None else self.author)
        if method == "GET" and endpoint == f"{base}/versions":
            return self._json(self.versions)
        if method == "GET" and endpoint.startswith(f"{base}/versions/"):
            vid = int(endpoint.rsplit("/", 1)[-1])
            payload = None
            for v in self.versions:
                if v.get("id") == vid:
                    payload = {**v, "diffs": self.diffs}
                    if self.version_payload_patch:
                        payload.update(self.version_payload_patch)
                    break
            if payload is None:
                raise HelperError("malformed_payload", f"unknown version {vid}")
            if self.on_version_diff_get is not None:
                self.on_version_diff_get(self, vid)
            return self._json(payload)
        if method == "GET" and endpoint.startswith(f"{base}/diffs"):
            raise AssertionError("unpinned /diffs endpoint must not be read")
        if method == "GET" and endpoint.startswith(f"{base}/notes/"):
            if self.note_readback_error is not None:
                raise self.note_readback_error
            nid = int(endpoint.rsplit("/", 1)[-1])
            if self.note_readback_override is not None:
                return self._json(self.note_readback_override(self) if callable(self.note_readback_override) else self.note_readback_override)
            for n in self.notes:
                if n.get("id") == nid:
                    return self._json(n)
            raise HelperError("malformed_payload", f"unknown note {nid}")
        if method == "GET" and endpoint.split("?")[0] == f"{base}/notes":
            return self._json(self.notes)
        if method == "GET" and "/discussions/" in endpoint and "notes" not in endpoint:
            did = endpoint.rsplit("/", 1)[-1]
            if self.readback_error is not None:
                raise self.readback_error
            if self.readback_override is not None:
                return self._json(self.readback_override(self) if callable(self.readback_override) else self.readback_override)
            for d in self.discussions:
                if d["id"] == did:
                    return self._json(d)
            raise KeyError(did)
        if method == "GET" and endpoint.startswith(f"{base}/discussions"):
            return self._json(self.discussions)
        if method == "POST" and endpoint == f"{base}/notes":
            return self._post_note(body, "--include" in argv)
        if method == "POST" and endpoint == f"{base}/discussions":
            return self._post_discussion(body, "--include" in argv)
        raise AssertionError(f"unexpected argv {argv}")

    def _post_note(self, body, include=False):
        if self.denial_status is not None and self.denial_route == "/notes":
            return self._denial_proc(include)
        if self.lose_without_create_once:
            self.lose_without_create_once = False
            raise HelperError("malformed_payload", "glab returned unparseable JSON")
        nid = 1000 + len(self.notes) + 1
        note = {"id": nid, "body": body["body"], "project_id": 99, "noteable_id": 42, "author": self.author}
        self.notes.append(note)
        if self.create_extra_match_once:
            self.create_extra_match_once = False
            dup_id = 1000 + len(self.notes) + 1
            self.notes.append({"id": dup_id, "body": body["body"], "project_id": 99, "noteable_id": 42, "author": self.author})
            raise HelperError("malformed_payload", "glab returned unparseable JSON")
        if self.drop_response_once:
            self.drop_response_once = False
            raise HelperError("malformed_payload", "glab returned unparseable JSON")
        if include:
            return self._include_json(note, 201, {"Content-Type": "application/json"})
        return self._json(note)

    def _post_discussion(self, body, include=False):
        if self.denial_status is not None and self.denial_route == "/discussions":
            return self._denial_proc(include)
        if self.lose_without_create_once:
            self.lose_without_create_once = False
            raise HelperError("malformed_payload", "glab returned unparseable JSON")
        did = "disc-" + str(len(self.discussions) + 1)
        nid = 2000 + len(self.discussions) + 1
        note = {
            "id": nid,
            "body": body["body"],
            "position": body.get("position", {}),
            "project_id": 99,
            "noteable_id": 42,
            "author": self.author,
        }
        discussion = {"id": did, "individual_note": False, "notes": [note]}
        self.discussions.append(discussion)
        if self.create_extra_match_once:
            self.create_extra_match_once = False
            dup_did = "disc-" + str(len(self.discussions) + 1)
            dup_nid = 2000 + len(self.discussions) + 1
            dup_note = {"id": dup_nid, "body": body["body"], "position": body.get("position", {}), "project_id": 99, "noteable_id": 42, "author": self.author}
            self.discussions.append({"id": dup_did, "individual_note": False, "notes": [dup_note]})
            raise HelperError("malformed_payload", "glab returned unparseable JSON")
        if self.drop_response_once:
            self.drop_response_once = False
            raise HelperError("malformed_payload", "glab returned unparseable JSON")
        if include:
            return self._include_json(discussion, 201, {"Content-Type": "application/json"})
        return self._json(discussion)

    def posts(self, suffix):
        return [r for r in self.requests if r[0] == "POST" and r[1].endswith(suffix)]


def _run_cli(state, argv, body_text="review body\n"):
    global _invoke
    orig = _invoke
    _invoke = state.handle
    body_file = None
    full = []
    for a in argv:
        if a == "<BODY>":
            fd, name = tempfile.mkstemp(suffix=".txt")
            with os.fdopen(fd, "w") as fh:
                fh.write(body_text)
            body_file = name
            full.append(name)
        else:
            full.append(a)
    out_buf, err_buf = io.StringIO(), io.StringIO()
    code = 0
    try:
        with contextlib.redirect_stdout(out_buf), contextlib.redirect_stderr(err_buf):
            try:
                code = main(full)
            except SystemExit as exc:
                code = exc.code if isinstance(exc.code, int) else 2
    finally:
        _invoke = orig
        if body_file:
            os.unlink(body_file)
    return code, out_buf.getvalue(), err_buf.getvalue()


def _self_check_cli(checks):
    base_argv = ["--host", "gitlab.test", "--project", "group/proj", "--mr", "7"]

    s = _FakeTransport()
    code, out, err = _run_cli(
        s,
        base_argv
        + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD],
    )
    assert code == 0, f"summary-ok failed: {err}"
    payload = json.loads(out)
    created = s.notes[-1]
    assert payload["note_id"] == created["id"] and payload["note"] == created and payload["accepted"] and payload["readback"]
    assert len(s.posts("/notes")) == 1
    checks += 1

    s = _FakeTransport()
    code, out, err = _run_cli(
        s,
        base_argv
        + [
            "comment-diff",
            "--body-file",
            "<BODY>",
            "--expected-head",
            s.HEAD,
            "--new-path",
            "renamed.js",
            "--new-line",
            "2",
        ],
    )
    assert code == 0, f"diff-rename-ok failed: {err}"
    payload = json.loads(out)
    created = s.discussions[-1]
    assert payload["discussion_id"] == created["id"] and payload["note_id"] == created["notes"][0]["id"] and payload["discussion"] == created
    pos = payload["position"]
    assert pos["old_path"] == "old.js" and pos["new_path"] == "renamed.js"
    assert pos["new_line"] == 2 and "old_line" not in pos
    assert (
        pos["base_sha"] == s.BASE
        and pos["start_sha"] == s.START
        and pos["head_sha"] == s.HEAD
    )
    assert any(
        method == "GET" and ep.endswith("/versions/1") for method, ep, _ in s.requests
    )
    assert not any("/diffs" in ep for _, ep, _ in s.requests)
    checks += 1

    s = _FakeTransport()
    code, out, err = _run_cli(
        s,
        base_argv
        + [
            "comment-diff",
            "--body-file",
            "<BODY>",
            "--expected-head",
            s.HEAD,
            "--new-path",
            "renamed.js",
            "--new-line",
            "5",
        ],
    )
    assert code == 1 and "invalid_position" in err
    assert not s.posts("/discussions")
    checks += 1

    s = _FakeTransport()
    s.mr_head = "d" * 40
    code, out, err = _run_cli(
        s,
        base_argv
        + [
            "comment-diff",
            "--body-file",
            "<BODY>",
            "--expected-head",
            _FakeTransport.HEAD,
            "--new-path",
            "renamed.js",
            "--new-line",
            "2",
        ],
    )
    assert code == 1 and "head_mismatch" in err
    assert not s.posts("/discussions")
    checks += 1

    s = _FakeTransport()
    s.versions = [
        {
            "id": 1,
            "state": "collected",
            "head_commit_sha": s.HEAD,
            "base_commit_sha": None,
            "start_commit_sha": s.START,
        }
    ]
    code, out, err = _run_cli(
        s,
        base_argv
        + [
            "comment-diff",
            "--body-file",
            "<BODY>",
            "--expected-head",
            s.HEAD,
            "--new-path",
            "renamed.js",
            "--new-line",
            "2",
        ],
    )
    assert code == 1 and "malformed_payload" in err
    assert not s.posts("/discussions")
    checks += 1

    s = _FakeTransport()
    s.drop_response_once = True
    code, out, err = _run_cli(
        s,
        base_argv
        + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD],
    )
    assert code == 0, err
    payload = json.loads(out)
    created = s.notes[-1]
    assert payload["note_id"] == created["id"] and payload["note"] == created and payload["accepted"] and payload["readback"]
    assert payload["reconciled"] is True
    assert len(s.notes) == 1
    assert len(s.posts("/notes")) == 1, "must not re-POST after lost response"
    checks += 1

    s = _FakeTransport()
    s.readback_override = {"id": "other-disc", "notes": []}
    code, out, err = _run_cli(
        s,
        base_argv
        + [
            "comment-diff",
            "--body-file",
            "<BODY>",
            "--expected-head",
            s.HEAD,
            "--new-path",
            "renamed.js",
            "--new-line",
            "2",
        ],
    )
    assert code == 1 and "wrong_identity" in err
    assert len(s.posts("/discussions")) == 1
    checks += 1

    s = _FakeTransport()
    orig_post = s._post_discussion

    def moving_post(body, include=False):
        result = orig_post(body, include)
        s.mr_head = "e" * 40
        return result

    s._post_discussion = moving_post
    code, out, err = _run_cli(
        s,
        base_argv
        + [
            "comment-diff",
            "--body-file",
            "<BODY>",
            "--expected-head",
            s.HEAD,
            "--new-path",
            "renamed.js",
            "--new-line",
            "2",
        ],
    )
    assert code == 1 and "head_changed" in err
    checks += 1

    def diff_argv(state, new_line="2"):
        return base_argv + [
            "comment-diff",
            "--body-file",
            "<BODY>",
            "--expected-head",
            state.HEAD,
            "--new-path",
            "renamed.js",
            "--new-line",
            new_line,
        ]

    def readback_discussion(discussion_id, note_id, note_body, position):
        return {
            "id": discussion_id,
            "notes": [
                {
                    "id": note_id,
                    "body": note_body,
                    "position": position,
                    "project_id": 99,
                    "noteable_id": 42,
                    "author": {"id": 77, "username": "reviewer-bot"},
                }
            ],
        }

    def expected_position(state, new_line=2):
        return {
            "position_type": "text",
            "base_sha": state.BASE,
            "start_sha": state.START,
            "head_sha": state.HEAD,
            "old_path": "old.js",
            "new_path": "renamed.js",
            "new_line": new_line,
        }

    s = _FakeTransport()
    s.on_version_diff_get = lambda state, vid: setattr(state, "mr_head", "f" * 40)
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "head_changed", err
    assert not s.posts("/discussions")
    assert not out.strip()
    checks += 1

    s = _FakeTransport()
    s.versions = [
        {
            "id": 1,
            "state": "collected",
            "head_commit_sha": s.HEAD,
            "base_commit_sha": "9" * 40,
            "start_commit_sha": s.START,
        }
    ]
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "head_changed", err
    assert not s.posts("/discussions")
    checks += 1

    s = _FakeTransport()
    s.on_version_diff_get = lambda state, vid: setattr(state, "mr_base", "9" * 40)
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "head_changed", err
    assert not s.posts("/discussions")
    checks += 1

    s = _FakeTransport()
    s.on_version_diff_get = lambda state, vid: state.versions.__setitem__(
        0, {**state.versions[0], "id": 2}
    )
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "head_changed", err
    assert not s.posts("/discussions")
    checks += 1

    s = _FakeTransport()
    s.version_payload_patch = {"base_commit_sha": "8" * 40}
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "head_changed", err
    assert not s.posts("/discussions")
    checks += 1

    s = _FakeTransport()
    s.version_payload_patch = {"start_commit_sha": "bad"}
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "malformed_payload", err
    assert not s.posts("/discussions")
    checks += 1

    s = _FakeTransport()
    s.version_payload_patch = {"state": "timeout"}
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "malformed_payload", err
    assert not s.posts("/discussions")
    checks += 1

    s = _FakeTransport()
    s.version_payload_patch = {"id": 2}
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "wrong_identity", err
    assert not s.posts("/discussions")
    checks += 1

    s = _FakeTransport()
    s.diffs = ["not-an-object"]
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "malformed_payload", err
    assert not s.posts("/discussions")
    checks += 1

    for bad_diff in (
        "@@ -1,2 +1,4 @@\n context\n+added one\n",
        "@@ -1,2 +1,4 @@\n context\n?bogus\n+added one\n+added two\n tail",
        "",
    ):
        s = _FakeTransport()
        s.diffs = [
            {
                "old_path": "old.js",
                "new_path": "renamed.js",
                "new_file": False,
                "deleted_file": False,
                "diff": bad_diff,
            }
        ]
        code, out, err = _run_cli(s, diff_argv(s))
        payload = json.loads(err)
        assert code == 1 and payload["error"] == "malformed_payload", (bad_diff, err)
        assert not s.posts("/discussions")
    checks += 1

    s = _FakeTransport()
    s.diffs = [
        {
            "old_path": "old.js",
            "new_path": "renamed.js",
            "new_file": False,
            "deleted_file": False,
            "diff": "@@ -1,3 +1,4 @@\n context\n+added one\n context2\n context3",
        }
    ]
    code, out, err = _run_cli(s, diff_argv(s, new_line="1"))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "invalid_position", err
    assert not s.posts("/discussions")
    checks += 1

    s = _FakeTransport()
    s.readback_override = lambda state: readback_discussion(state.discussions[-1]["id"], state.discussions[-1]["notes"][0]["id"], "review body\n", expected_position(state, new_line=3))
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "readback_mismatch", err
    assert (
        payload["mutation_attempted"] is True
        and payload["outcome_unknown"] is True
        and payload["retryable"] is False
    )
    assert len(s.posts("/discussions")) == 1
    assert not out.strip()
    checks += 1

    s = _FakeTransport()
    s.readback_override = lambda state: readback_discussion(state.discussions[-1]["id"], state.discussions[-1]["notes"][0]["id"], "tampered body\n", expected_position(state, new_line=2))
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "readback_mismatch", err
    assert (
        payload["mutation_attempted"] is True
        and payload["outcome_unknown"] is True
        and payload["retryable"] is False
    )
    assert len(s.posts("/discussions")) == 1
    assert not out.strip()
    checks += 1

    s = _FakeTransport()
    s.note_readback_override = lambda state: {"id": state.notes[-1]["id"], "body": "tampered body\n", "project_id": 99, "noteable_id": 42, "author": state.author}
    code, out, err = _run_cli(
        s,
        base_argv
        + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD],
    )
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "readback_mismatch", err
    assert (
        payload["mutation_attempted"] is True
        and payload["outcome_unknown"] is True
        and payload["retryable"] is False
    )
    assert len(s.posts("/notes")) == 1
    assert not out.strip()
    checks += 1

    s = _FakeTransport()
    s.note_readback_error = HelperError("subprocess_failed", "glab call failed", {})
    code, out, err = _run_cli(
        s,
        base_argv
        + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD],
    )
    payload = json.loads(err)
    assert (
        code == 1
        and payload["outcome_unknown"] is True
        and payload["retryable"] is False
    )
    assert len(s.posts("/notes")) == 1
    assert not out.strip()
    checks += 1

    s = _FakeTransport()
    s.readback_error = HelperError("subprocess_failed", "glab call failed", {})
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert (
        code == 1
        and payload["outcome_unknown"] is True
        and payload["retryable"] is False
    )
    assert len(s.posts("/discussions")) == 1
    assert not out.strip()
    checks += 1

    s = _FakeTransport()
    s.drop_response_once = True
    code, out, err = _run_cli(s, diff_argv(s))
    assert code == 0, err
    payload = json.loads(out)
    created = s.discussions[-1]
    assert payload["discussion_id"] == created["id"] and payload["note_id"] == created["notes"][0]["id"] and payload["discussion"] == created
    assert payload["accepted"] is True and payload["readback"] is True
    assert payload["reconciled"] is True
    assert len(s.posts("/discussions")) == 1
    assert len(s.discussions) == 1
    checks += 1

    s = _FakeTransport()
    s.drop_response_once = True
    s.notes.append(
        {
            "id": 9001,
            "body": "review body\n",
            "project_id": 99,
            "noteable_id": 42,
            "author": {"id": 77, "username": "reviewer-bot"},
        }
    )
    code, out, err = _run_cli(
        s,
        base_argv
        + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD],
    )
    payload = json.loads(out)
    created = s.notes[-1]
    assert code == 0, err
    assert payload["note_id"] == created["id"] and created["id"] != 9001 and payload["reconciled"] is True
    assert len(s.posts("/notes")) == 1
    assert len(s.notes) == 2
    checks += 1

    s = _FakeTransport()
    s.drop_response_once = True
    s.discussions.append(
        {
            "id": "disc-old",
            "individual_note": False,
            "notes": [
                {
                    "id": 9002,
                    "body": "review body\n",
                    "position": expected_position(s, new_line=2),
                    "project_id": 99,
                    "noteable_id": 42,
                    "author": {"id": 77, "username": "reviewer-bot"},
                }
            ],
        }
    )
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(out)
    created = s.discussions[-1]
    assert code == 0, err
    assert payload["discussion_id"] == created["id"] and payload["discussion_id"] != "disc-old" and payload["note_id"] == created["notes"][0]["id"] and created["notes"][0]["id"] != 9002 and payload["reconciled"] is True
    assert len(s.posts("/discussions")) == 1
    assert len(s.discussions) == 2
    checks += 1

    s = _FakeTransport()
    s.notes.append({"id": 9001, "body": "review body\n", "project_id": 99, "noteable_id": 42, "author": s.author})
    s.lose_without_create_once = True
    code, out, err = _run_cli(
        s,
        base_argv
        + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD],
    )
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "readback_mismatch", err
    assert payload["outcome_unknown"] is True and payload["retryable"] is False
    assert payload["matched_note_ids"] == []
    assert len(s.notes) == 1 and len(s.posts("/notes")) == 1 and not out.strip()
    checks += 1

    s = _FakeTransport()
    s.discussions.append(
        {
            "id": "disc-old",
            "individual_note": False,
            "notes": [
                {
                    "id": 9002,
                    "body": "review body\n",
                    "position": expected_position(s, new_line=2),
                    "project_id": 99,
                    "noteable_id": 42,
                    "author": s.author,
                }
            ],
        }
    )
    s.lose_without_create_once = True
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "readback_mismatch", err
    assert payload["outcome_unknown"] is True and payload["retryable"] is False
    assert payload["matched"] == []
    assert len(s.discussions) == 1 and len(s.posts("/discussions")) == 1 and not out.strip()
    checks += 1

    s = _FakeTransport()
    s.create_extra_match_once = True
    code, out, err = _run_cli(
        s,
        base_argv
        + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD],
    )
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "readback_mismatch", err
    assert payload["outcome_unknown"] is True and len(payload["matched_note_ids"]) == 2
    assert len(s.notes) == 2 and len(s.posts("/notes")) == 1 and not out.strip()
    checks += 1

    s = _FakeTransport()
    s.create_extra_match_once = True
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "readback_mismatch", err
    assert payload["outcome_unknown"] is True and len(payload["matched"]) == 2
    assert len(s.discussions) == 2 and len(s.posts("/discussions")) == 1 and not out.strip()
    checks += 1

    s = _FakeTransport()
    s.diffs = [{"old_path": "old.js", "new_path": "renamed.js", "new_file": False, "deleted_file": False, "diff": "@@ -0,0 +1,1 @@\n+added one"}]
    s.readback_override = lambda state: readback_discussion(state.discussions[-1]["id"], state.discussions[-1]["notes"][0]["id"], "review body\n", {**expected_position(state, new_line=1), "new_line": True})
    code, out, err = _run_cli(s, diff_argv(s, new_line="1"))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "readback_mismatch", err
    assert payload["outcome_unknown"] is True and len(s.posts("/discussions")) == 1 and not out.strip()
    checks += 1

    for route, use_diff in (("/notes", False), ("/discussions", True)):
        s = _FakeTransport()
        s.denial_status = 429
        s.denial_route = route
        s.denial_headers = {"Retry-After": "42", "RateLimit-Limit": "100", "RateLimit-Remaining": "0", "RateLimit-Reset": "1893456000", "Authorization": "Bearer secret-token-value"}
        argv = diff_argv(s) if use_diff else base_argv + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD]
        code, out, err = _run_cli(s, argv)
        payload = json.loads(err)
        assert code == 1 and payload["error"] == "http_denied", err
        assert payload["http_status"] == 429 and payload["retry_after"] == "42"
        assert payload["headers"]["retry-after"] == "42"
        assert payload["headers"]["ratelimit-reset"] == "1893456000"
        assert "authorization" not in payload["headers"] and "secret-token-value" not in err
        assert "stderr" not in payload
        assert payload["outcome_unknown"] is False and payload["confirmed_rejection"] is True
        assert payload["mutation_attempted"] is True and payload["retryable"] is False
        assert s.requests[-1][0] == "POST", s.requests
        assert len(s.posts(route)) == 1 and not s.notes and not s.discussions and not out.strip()
    checks += 1

    for route, use_diff in (("/notes", False), ("/discussions", True)):
        s = _FakeTransport()

        def clipped_denial_post(body, include=False):
            return type(
                "P",
                (),
                {
                    "returncode": 1,
                    "stdout": "HTTP/2.0 429 Too Many Requests\nRetry-After: 15\nX-Poll-Interval: 60\nRateLimit-ResetTime: 1893456000\n",
                    "stderr": "",
                },
            )()

        if use_diff:
            s._post_discussion = clipped_denial_post
            argv = diff_argv(s)
        else:
            s._post_note = clipped_denial_post
            argv = base_argv + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD]
        code, out, err = _run_cli(s, argv)
        payload = json.loads(err)
        assert code == 1 and payload["error"] == "http_denied", err
        assert payload["http_status"] == 429 and payload["retry_after"] == "15"
        assert payload["headers"]["retry-after"] == "15"
        assert payload["headers"]["x-poll-interval"] == "60"
        assert payload["headers"]["ratelimit-resettime"] == "1893456000"
        assert payload["outcome_unknown"] is False and payload["confirmed_rejection"] is True
        assert payload["mutation_attempted"] is True and payload["retryable"] is False
        assert len(s.posts(route)) == 1
        assert s.requests[-1][0] == "POST", s.requests
        assert not s.notes and not s.discussions and not out.strip()
    checks += 1

    for route, use_diff in (("/notes", False), ("/discussions", True)):
        s = _FakeTransport()

        def informational_denial_post(body, include=False):
            return type(
                "P",
                (),
                {
                    "returncode": 1,
                    "stdout": "HTTP/1.1 100 Continue\r\nRetry-After: 999\r\n\r\nHTTP/1.1 429 Too Many Requests\r\nRetry-After: 33\r\nRateLimit-Reset: 1893456000\r\nX-Poll-Interval: 60\r\n\r\n{\"message\": \"denied\"}",
                    "stderr": "",
                },
            )()

        if use_diff:
            s._post_discussion = informational_denial_post
            argv = diff_argv(s)
        else:
            s._post_note = informational_denial_post
            argv = base_argv + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD]
        code, out, err = _run_cli(s, argv)
        payload = json.loads(err)
        assert code == 1 and payload["error"] == "http_denied", err
        assert payload["http_status"] == 429 and payload["retry_after"] == "33"
        assert payload["headers"]["retry-after"] == "33"
        assert payload["headers"]["ratelimit-reset"] == "1893456000"
        assert payload["headers"]["x-poll-interval"] == "60"
        assert payload["outcome_unknown"] is False and payload["confirmed_rejection"] is True
        assert payload["mutation_attempted"] is True and payload["retryable"] is False
        assert len(s.posts(route)) == 1
        assert s.requests[-1][0] == "POST", s.requests
        assert not s.notes and not s.discussions and not out.strip()
    checks += 1


    s = _FakeTransport()
    seed = {"id": 9001, "body": "review body\n", "project_id": 99, "noteable_id": 42, "author": s.author}
    s.notes.append(seed)
    state = s

    def existing_note_post(body, include=False):
        return state._json(seed)

    s._post_note = existing_note_post
    code, out, err = _run_cli(
        s,
        base_argv
        + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD],
    )
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "wrong_identity", err
    assert payload["note_id"] == 9001 and len(s.notes) == 1 and len(s.posts("/notes")) == 1
    assert s.requests[-1][0] == "POST" and not out.strip()
    checks += 1

    s = _FakeTransport()
    seed_discussion = {"id": "disc-old", "individual_note": False, "notes": [{"id": 9002, "body": "review body\n", "position": expected_position(s, new_line=2), "project_id": 99, "noteable_id": 42, "author": s.author}]}
    s.discussions.append(seed_discussion)
    state = s

    def existing_discussion_post(body, include=False):
        return state._json(seed_discussion)

    s._post_discussion = existing_discussion_post
    code, out, err = _run_cli(s, diff_argv(s))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "wrong_identity", err
    assert payload["note_id"] == 9002 and len(s.discussions) == 1 and len(s.posts("/discussions")) == 1
    assert s.requests[-1][0] == "POST" and not out.strip()
    checks += 1

    s = _FakeTransport()
    state = s

    def discussion_only_post(body, include=False):
        state.discussions.append({"id": "disc-other", "individual_note": False, "notes": [{"id": 9003, "body": body["body"], "project_id": 99, "noteable_id": 42, "author": state.author}]})
        raise HelperError("malformed_payload", "glab returned unparseable JSON")

    s._post_note = discussion_only_post
    code, out, err = _run_cli(
        s,
        base_argv
        + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD],
    )
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "readback_mismatch" and payload["matched_note_ids"] == [], err
    assert not s.notes and len(s.discussions) == 1 and len(s.posts("/notes")) == 1 and not out.strip()
    checks += 1

    s = _FakeTransport()
    state = s

    def other_author_post(body, include=False):
        state.notes.append({"id": 9004, "body": body["body"], "project_id": 99, "noteable_id": 42, "author": {"id": 78, "username": "other-bot"}})
        raise HelperError("malformed_payload", "glab returned unparseable JSON")

    s._post_note = other_author_post
    code, out, err = _run_cli(
        s,
        base_argv
        + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD],
    )
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "readback_mismatch" and payload["matched_note_ids"] == [], err
    assert len(s.notes) == 1 and len(s.posts("/notes")) == 1 and not out.strip()
    checks += 1

    assert _actor_matches({"author": {"id": 77, "username": "reviewer-bot"}}, None) is False
    assert _actor_matches({"author": {"id": 77, "username": "reviewer-bot"}}, {"username": "reviewer-bot"}) is False
    checks += 1

    for route, use_diff in (("/notes", False), ("/discussions", True)):
        for actor_case in ("lookup_failed", "missing_id"):
            s = _FakeTransport()
            if actor_case == "lookup_failed":
                s.actor_lookup_failed = True
                expected_error = "subprocess_failed"
            else:
                s.actor_payload = {"username": "reviewer-bot"}
                expected_error = "malformed_payload"
            argv = diff_argv(s) if use_diff else base_argv + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD]
            code, out, err = _run_cli(s, argv)
            payload = json.loads(err)
            assert code == 1 and payload["error"] == expected_error, (route, actor_case, err)
            assert "mutation_attempted" not in payload
            assert any(m == "GET" and ep == "user" for m, ep, _ in s.requests)
            assert not s.posts(route) and not s.notes and not s.discussions and not out.strip()
    checks += 1

    for route, use_diff in (("/notes", False), ("/discussions", True)):
        s = _FakeTransport()
        state = s
        if use_diff:
            orig_post = state._post_discussion

            def warning_discussion_post(body, include=False, state=state, orig_post=orig_post):
                orig_post(body, include=False)
                return state._json(state.discussions[-1], returncode=0, stderr="warning: HTTP 429 Too Many Requests (retry 9); HTTP 500 later\n")

            s._post_discussion = warning_discussion_post
            argv = diff_argv(state)
        else:
            orig_post = state._post_note

            def warning_note_post(body, include=False, state=state, orig_post=orig_post):
                orig_post(body, include=False)
                return state._json(state.notes[-1], returncode=0, stderr="warning: HTTP 429 Too Many Requests (retry 9); HTTP 500 later\n")

            s._post_note = warning_note_post
            argv = base_argv + ["comment-summary", "--body-file", "<BODY>", "--expected-head", state.HEAD]
        code, out, err = _run_cli(s, argv)
        assert code == 0, (route, err)
        assert "retry 9" not in out and not err.strip()
        assert len(state.posts(route)) == 1
    checks += 1

    s = _FakeTransport()
    state = s

    def failed_note_post(body, include=False):
        return state._json({"message": "denied"}, returncode=1, stderr="glab: HTTP 422 Unprocessable Entity; token=secret-post-value")

    s._post_note = failed_note_post
    code, out, err = _run_cli(s, base_argv + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD])
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "http_denied" and payload["http_status"] == 422, err
    assert "stderr" not in payload and "secret-post-value" not in err
    assert payload["outcome_unknown"] is False and payload["confirmed_rejection"] is True
    assert len(s.posts("/notes")) == 1 and not s.notes and not out.strip()
    checks += 1

    s = _FakeTransport()
    state = s
    orig_post = state._post_note

    def empty_summary_post(body, include=False):
        orig_post(body, include=False)
        return state._include_json({}, 201, {"Content-Type": "application/json"})

    s._post_note = empty_summary_post
    code, out, err = _run_cli(s, base_argv + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD])
    assert code == 0, err
    payload = json.loads(out)
    created = state.notes[-1]
    assert payload["note_id"] == created["id"] and payload["note"] == created and payload["reconciled"] is True
    assert len(state.posts("/notes")) == 1 and len(state.notes) == 1
    checks += 1

    for receipt_mode in ("empty_object", "empty_notes"):
        s = _FakeTransport()
        state = s
        orig_post = state._post_discussion

        def lost_discussion_post(body, include=False, mode=receipt_mode, state=state, orig_post=orig_post):
            orig_post(body, include=False)
            created = state.discussions[-1]
            receipt = {} if mode == "empty_object" else {"id": created["id"], "individual_note": False, "notes": []}
            return state._include_json(receipt, 201, {"Content-Type": "application/json"})

        s._post_discussion = lost_discussion_post
        code, out, err = _run_cli(state, diff_argv(state))
        assert code == 0, (receipt_mode, err)
        payload = json.loads(out)
        created = state.discussions[-1]
        assert payload["discussion_id"] == created["id"] and payload["note_id"] == created["notes"][0]["id"] and payload["reconciled"] is True
        assert len(state.posts("/discussions")) == 1 and len(state.discussions) == 1
    checks += 1

    s = _FakeTransport()
    state = s
    prior_note = {"id": 9002, "body": "review body\n", "position": expected_position(state, new_line=2), "project_id": 99, "noteable_id": 42, "author": state.author}
    state.discussions.append({"id": "disc-old", "individual_note": False, "notes": [prior_note]})
    orig_post = state._post_discussion

    def prefixed_discussion_post(body, include=False):
        orig_post(body, include=False)
        created = state.discussions[-1]
        correct = created["notes"][0]
        wrong_notes = [
            {**correct, "id": 9101, "project_id": 98},
            {**correct, "id": 9102, "author": {"id": 78, "username": "other-bot"}},
            {**correct, "id": 9103, "body": "tampered body\n"},
            {**correct, "id": 9104, "position": {**correct["position"], "new_line": 9}},
            dict(prior_note),
        ]
        receipt = {**created, "notes": [*wrong_notes, correct]}
        return state._include_json(receipt, 201, {"Content-Type": "application/json"})

    s._post_discussion = prefixed_discussion_post
    code, out, err = _run_cli(state, diff_argv(state))
    assert code == 0, err
    payload = json.loads(out)
    created = state.discussions[-1]
    assert payload["discussion_id"] == created["id"] and payload["note_id"] == created["notes"][0]["id"] and payload["discussion"] == created
    assert payload["reconciled"] is False
    assert len(state.posts("/discussions")) == 1 and len(state.discussions) == 2
    checks += 1

    s = _FakeTransport()
    state = s
    orig_post = state._post_note

    def contradictory_summary_post(body, include=False):
        orig_post(body, include=False)
        created = state.notes[-1]
        return state._include_json({**created, "project_id": 98}, 201, {"Content-Type": "application/json"})

    s._post_note = contradictory_summary_post
    code, out, err = _run_cli(s, base_argv + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD])
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "wrong_identity" and payload["note_id"] == state.notes[-1]["id"], err
    assert len(state.posts("/notes")) == 1 and len(state.notes) == 1 and not out.strip()
    checks += 1

    s = _FakeTransport()
    state = s
    orig_post = state._post_discussion

    def contradictory_discussion_post(body, include=False):
        orig_post(body, include=False)
        created = state.discussions[-1]
        correct = created["notes"][0]
        receipt = {**created, "notes": [{**correct, "body": "tampered body\n"}]}
        return state._include_json(receipt, 201, {"Content-Type": "application/json"})

    s._post_discussion = contradictory_discussion_post
    code, out, err = _run_cli(state, diff_argv(state))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "wrong_identity" and payload["note_id"] == state.discussions[-1]["notes"][0]["id"], err
    assert len(state.posts("/discussions")) == 1 and len(state.discussions) == 1 and not out.strip()
    checks += 1

    s = _FakeTransport()
    state = s
    state.discussions.append({"id": "disc-old", "individual_note": False, "notes": [{"id": 9002, "body": "review body\n", "project_id": 99, "noteable_id": 42, "author": s.author}]})

    def stale_summary_post(body, include=False):
        return state._json({"id": 9002, "body": body["body"], "project_id": 99, "noteable_id": 42, "author": state.author})

    s._post_note = stale_summary_post
    code, out, err = _run_cli(s, base_argv + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD])
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "wrong_identity" and payload["note_id"] == 9002, err
    assert len(s.posts("/notes")) == 1 and s.requests[-1][0] == "POST" and not out.strip()
    checks += 1

    s = _FakeTransport()
    state = s
    orig_post = state._post_discussion

    def partial_discussion_post(body, include=False):
        orig_post(body, include=False)
        return state._include_json({"notes": [{"id": 9100}]}, 201, {"Content-Type": "application/json"})

    s._post_discussion = partial_discussion_post
    code, out, err = _run_cli(state, diff_argv(state))
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "wrong_identity" and payload["given_note_ids"] == [9100] and payload["eligible_note_ids"] == [], err
    assert payload["outcome_unknown"] is True
    assert len(state.posts("/discussions")) == 1 and len(state.discussions) == 1 and not out.strip()
    checks += 1

    s = _FakeTransport()
    state = s
    orig_post = state._post_discussion

    def tampered_partial_discussion_post(body, include=False):
        orig_post(body, include=False)
        created_note = state.discussions[-1]["notes"][0]
        return state._include_json({"notes": [{**created_note, "body": "tampered body\n"}]}, 201, {"Content-Type": "application/json"})

    s._post_discussion = tampered_partial_discussion_post
    code, out, err = _run_cli(state, diff_argv(state))
    payload = json.loads(err)
    created_note_id = state.discussions[-1]["notes"][0]["id"]
    assert code == 1 and payload["error"] == "wrong_identity" and payload["note_id"] == created_note_id and payload["given_note_ids"] == [created_note_id] and payload["eligible_note_ids"] == [], err
    assert payload["outcome_unknown"] is True
    assert len(state.posts("/discussions")) == 1 and len(state.discussions) == 1 and not out.strip()
    checks += 1

    s = _FakeTransport()
    state = s

    def ambiguous_note_post(body, include=False):
        return state._json({"message": "denied"}, returncode=1, stderr="glab: HTTP 500 Internal Server Error; HTTP 429 Too Many Requests")

    s._post_note = ambiguous_note_post
    code, out, err = _run_cli(s, base_argv + ["comment-summary", "--body-file", "<BODY>", "--expected-head", s.HEAD])
    payload = json.loads(err)
    assert code == 1 and payload["error"] == "subprocess_failed", err
    assert payload["outcome_unknown"] is True and payload["confirmed_rejection"] is False
    assert payload["throttled"] is True and payload["http_status"] == 429
    assert payload["diagnostic_http_statuses"] == [500, 429]
    assert payload["no_reconcile"] is True
    assert len(s.posts("/notes")) == 1 and s.requests[-1][0] == "POST" and not s.notes and not out.strip()
    checks += 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="GitLab merge-request review helper (read census, thread lookup, reply, resolve)"
    )
    parser.add_argument(
        "--host", required=True, help="GitLab hostname, e.g. gitlab.com"
    )
    parser.add_argument(
        "--project",
        required=True,
        help="GitLab project path, e.g. group/subgroup/project",
    )
    parser.add_argument("--mr", required=True, help="Merge request IID (integer)")
    parser.add_argument(
        "--timeout",
        default=DEFAULT_TIMEOUT_S,
        help=f"Per-subprocess timeout in seconds (default {DEFAULT_TIMEOUT_S})",
    )
    subparsers = parser.add_subparsers(dest="subcommand", required=True)

    subparsers.add_parser("list", help="Fetch census of discussions and notes")

    thread_p = subparsers.add_parser(
        "thread", help="Look up a thread discussion by note id"
    )
    thread_p.add_argument("--note", required=True, help="Note ID (integer)")

    reply_p = subparsers.add_parser("reply", help="Reply to a discussion")
    reply_p.add_argument("--discussion", required=True, help="Discussion ID")
    reply_p.add_argument(
        "--body-file", required=True, help="Path to a file containing the reply text"
    )
    reply_p.add_argument(
        "--expected-head",
        required=True,
        help="Expected MR head commit SHA; refusing to post if head has moved",
    )

    resolve_p = subparsers.add_parser("resolve", help="Resolve a discussion")
    resolve_p.add_argument("--discussion", required=True, help="Discussion ID")
    resolve_p.add_argument(
        "--expected-head",
        required=True,
        help="Expected MR head commit SHA; refusing to resolve if head has moved",
    )

    comment_summary_p = subparsers.add_parser(
        "comment-summary", help="Post a summary comment"
    )
    comment_summary_p.add_argument(
        "--body-file", required=True, help="Path to a file containing the reply text"
    )
    comment_summary_p.add_argument(
        "--expected-head",
        required=True,
        help="Expected MR head commit SHA; refusing to post if head has moved",
    )

    comment_diff_p = subparsers.add_parser(
        "comment-diff", help="Post an inline comment on an added line"
    )
    comment_diff_p.add_argument(
        "--body-file", required=True, help="Path to a file containing the reply text"
    )
    comment_diff_p.add_argument(
        "--expected-head",
        required=True,
        help="Expected MR head commit SHA; refusing to post if head has moved",
    )
    comment_diff_p.add_argument(
        "--new-path", required=True, help="Repository-relative path of the changed file"
    )
    comment_diff_p.add_argument(
        "--new-line", required=True, help="Added line number in the new file"
    )
    return parser


def _dispatch_subcommand(args, host, project, iid, timeout_s):
    sub = args.subcommand
    if sub == "list":
        cmd_list(host, project, iid, timeout_s)
        return True
    if sub == "thread":
        cmd_thread(host, project, iid, timeout_s, check_note_id(args.note))
        return True
    if sub == "reply":
        cmd_reply(
            host,
            project,
            iid,
            timeout_s,
            check_discussion(args.discussion),
            args.body_file,
            check_expected_head(args.expected_head),
        )
        return True
    if sub == "resolve":
        cmd_resolve(
            host,
            project,
            iid,
            timeout_s,
            check_discussion(args.discussion),
            check_expected_head(args.expected_head),
        )
        return True
    if sub == "comment-summary":
        cmd_comment_summary(
            host,
            project,
            iid,
            timeout_s,
            args.body_file,
            check_expected_head(args.expected_head),
        )
        return True
    if sub == "comment-diff":
        cmd_comment_diff(
            host,
            project,
            iid,
            timeout_s,
            args.body_file,
            check_expected_head(args.expected_head),
            check_new_path(args.new_path),
            check_new_line(args.new_line),
        )
        return True
    return False


def main(argv: list[str] | None = None) -> int:
    if "--self-check" in (argv if argv is not None else sys.argv[1:]):
        return _self_check()
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        host = check_host(args.host)
        project = check_project(args.project)
        iid = check_iid(args.mr)
        timeout_s = check_timeout(args.timeout)
        if not _dispatch_subcommand(args, host, project, iid, timeout_s):
            parser.print_help(file=sys.stderr)
            return 2
    except HelperError as err:
        host = args.host
        project = args.project
        raw_iid = args.mr
        try:
            iid = int(raw_iid)
        except ValueError:
            iid = raw_iid
        emit_error(err, host, project, iid)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
