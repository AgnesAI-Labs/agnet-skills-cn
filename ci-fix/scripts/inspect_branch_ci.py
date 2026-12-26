#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import math
import os
import re
import subprocess
import sys
from urllib.parse import quote, urlencode

DEFAULT_TIMEOUT_S = 60.0
DEFAULT_MAX_LINES = 160
PER_PAGE = 100
FAILED_CONCLUSIONS = frozenset({"failure", "timed_out", "action_required", "startup_failure", "cancelled"})
GITHUB_NON_BLOCKING_CONCLUSIONS = frozenset({"success", "neutral", "skipped"})
RUNNING_STATUSES = frozenset({"queued", "in_progress", "waiting", "pending", "requested"})
GITLAB_RUNNING_STATUSES = frozenset({"created", "waiting_for_resource", "preparing", "pending", "running", "scheduled"})
GITLAB_SKIPPED_STATUSES = frozenset({"canceled", "skipped", "manual"})
GITLAB_TERMINAL_STATUSES = frozenset({"success", "failed"}) | GITLAB_SKIPPED_STATUSES

GITHUB_OPEN_PRS_QUERY = """
query OpenPullRequests($owner: String!, $repo: String!, $endCursor: String) {
  repository(owner: $owner, name: $repo) {
    pullRequests(
      states: [OPEN],
      first: 100,
      orderBy: {field: UPDATED_AT, direction: DESC},
      after: $endCursor
    ) {
      nodes {
        number
        title
        url
        isDraft
        headRefName
        headRefOid
        baseRefName
        isCrossRepository
        maintainerCanModify
        author { login }
        baseRepository { nameWithOwner }
        headRepository { nameWithOwner }
      }
      pageInfo {
        hasNextPage
        endCursor
      }
    }
  }
}
"""


class HelperError(Exception):
    def __init__(self, code: str, message: str, details: dict | None = None) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.details = details if isinstance(details, dict) else {}


def emit_error(err: HelperError, context: dict | None = None) -> None:
    payload: dict = {"error": err.code, "message": err.message}
    if context:
        payload.update(context)
    payload.update(err.details)
    print(json.dumps(payload, indent=2, sort_keys=True), file=sys.stderr)


def check_repo(raw: str | None) -> str:
    repo = (raw or "").strip()
    if not repo or "://" in repo or any(ch.isspace() for ch in repo):
        raise HelperError("usage", f"repository must look like OWNER/REPO: {raw!r}")
    parts = repo.split("/")
    if len(parts) != 2 or not all(parts):
        raise HelperError("usage", f"repository must look like OWNER/REPO: {raw!r}")
    for segment in parts:
        if not all(ch.isalnum() or ch in "._-" for ch in segment):
            raise HelperError("usage", f"repository segment has an illegal character: {segment!r}")
    return repo


def check_host(raw: str | None) -> str:
    host = (raw or "").strip()
    if not host:
        raise HelperError("usage", "host must not be empty")
    if "://" in host or "/" in host or "@" in host or any(ch.isspace() for ch in host):
        raise HelperError("usage", f"host must be a bare hostname, not a URL or path: {raw!r}")
    return host


def check_project(raw: str | None) -> str:
    project = (raw or "").strip()
    if not project or "/" not in project or project.startswith("/") or project.endswith("/"):
        raise HelperError("usage", f"project must look like GROUP/PROJECT: {raw!r}")
    for segment in project.split("/"):
        if not segment or not all(ch.isalnum() or ch in "._-" for ch in segment):
            raise HelperError("usage", f"project segment is invalid in {raw!r}: {segment!r}")
    return project


def check_branch(raw: str | None) -> str:
    branch = (raw or "").strip()
    if not branch or any(ord(ch) < 32 or ch.isspace() for ch in branch):
        raise HelperError("usage", f"branch must be a non-empty ref name without whitespace: {raw!r}")
    return branch


def check_head_sha(raw: object) -> str:
    if type(raw) is bool or not isinstance(raw, str):
        raise HelperError("usage", f"head SHA must be a full 40- or 64-character hex string: {raw!r}")
    sha = raw.strip()
    if len(sha) not in (40, 64) or not all(ch in "0123456789abcdefABCDEF" for ch in sha):
        raise HelperError("usage", f"head SHA must be a full 40- or 64-character hex string: {raw!r}")
    return sha.lower()


def _optional_head_sha(raw: object) -> str | None:
    if type(raw) is bool or not isinstance(raw, str):
        return None
    sha = raw.strip()
    if len(sha) not in (40, 64) or not all(ch in "0123456789abcdefABCDEF" for ch in sha):
        return None
    return sha.lower()


def parse_trusted_heads(raw_values: list[str] | None) -> dict[int, str]:
    trusted: dict[int, str] = {}
    for raw in raw_values or []:
        entry = (raw or "").strip()
        if ":" not in entry:
            raise HelperError("usage", f"--trust-head must use ID:FULL_HEX_SHA format: {raw!r}")
        id_part, sha_part = entry.split(":", 1)
        id_clean = id_part.strip()
        if not id_clean.isdigit():
            raise HelperError("usage", f"--trust-head ID must be a positive integer: {raw!r}")
        item_id = int(id_clean)
        if item_id <= 0:
            raise HelperError("usage", f"--trust-head ID must be a positive integer: {raw!r}")
        sha = check_head_sha(sha_part)
        if item_id in trusted and trusted[item_id] != sha:
            raise HelperError("usage", f"conflicting --trust-head SHAs provided for ID {item_id}")
        trusted[item_id] = sha
    return trusted


def check_max_lines(raw: object) -> int:
    if type(raw) is bool:
        raise HelperError("usage", f"max-lines must be a positive integer: {raw!r}")
    try:
        val = int(raw)
    except (TypeError, ValueError) as err:
        raise HelperError("usage", f"max-lines must be a positive integer: {raw!r}") from err
    if val <= 0:
        raise HelperError("usage", f"max-lines must be > 0: {raw!r}")
    return val


def check_timeout(raw: object) -> float:
    if type(raw) is bool:
        raise HelperError("usage", f"timeout must be a positive number of seconds: {raw!r}")
    try:
        timeout_s = float(raw)
    except (TypeError, ValueError) as err:
        raise HelperError("usage", f"timeout must be a positive number of seconds: {raw!r}") from err
    if not math.isfinite(timeout_s) or timeout_s <= 0:
        raise HelperError("usage", f"timeout must be a positive finite number of seconds: {raw!r}")
    return timeout_s


def _run(
    argv: list[str],
    timeout_s: float,
    label: str,
    is_gh: bool = False,
    input_text: str | None = None,
) -> subprocess.CompletedProcess:
    env = None
    if is_gh:
        env = dict(os.environ)
        env["GH_PAGER"] = "cat"
    try:
        return subprocess.run(
            argv,
            input=input_text,
            stdin=subprocess.DEVNULL if input_text is None else None,
            env=env,
            capture_output=True,
            text=True,
            timeout=timeout_s,
            check=False,
        )
    except subprocess.TimeoutExpired as err:
        raise HelperError("timeout", f"command timed out after {timeout_s:g}s: {label}", {"endpoint": label}) from err
    except UnicodeDecodeError as err:
        raise HelperError("subprocess_failed", f"output not UTF-8 for {label}", {"endpoint": label}) from err
    except OSError as err:
        raise HelperError("subprocess_failed", f"failed to run {argv[0]} for {label}: {err}", {"endpoint": label}) from err


def _run_json(
    argv: list[str],
    timeout_s: float,
    label: str,
    is_gh: bool = False,
    input_text: str | None = None,
) -> object:
    proc = _run(argv, timeout_s, label, is_gh=is_gh, input_text=input_text)
    if proc.returncode != 0:
        raise HelperError(
            "subprocess_failed",
            f"command failed (exit {proc.returncode}): {label}",
            {"endpoint": label, "exit": proc.returncode, "stderr": (proc.stderr or "")[:2000]},
        )
    if not (proc.stdout or "").strip():
        raise HelperError("malformed_payload", f"empty output from {label}", {"endpoint": label})
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError as err:
        raise HelperError("malformed_payload", f"invalid JSON from {label}: {err}", {"endpoint": label}) from err


def resolve_default_branch(timeout_s: float) -> str:
    proc = _run(["git", "ls-remote", "--symref", "origin", "HEAD"], timeout_s, "git ls-remote --symref origin HEAD")
    if proc.returncode != 0:
        raise HelperError(
            "default_branch_unresolved",
            "could not resolve origin HEAD default branch; pass --branch",
            {"stderr": (proc.stderr or "")[:1000]},
        )
    for line in (proc.stdout or "").splitlines():
        if line.startswith("ref: refs/heads/") and "\tHEAD" in line:
            branch = line[len("ref: refs/heads/") :].split("\t", 1)[0].strip()
            if branch:
                return check_branch(branch)
    raise HelperError("default_branch_unresolved", "origin HEAD symref did not advertise refs/heads/<branch>; pass --branch")


def resolve_github_repo(explicit_repo: str | None, timeout_s: float) -> str:
    if explicit_repo is not None:
        return check_repo(explicit_repo)
    proc = _run(["gh", "repo", "view", "--json", "nameWithOwner", "-q", ".nameWithOwner"], timeout_s, "gh repo view", is_gh=True)
    if proc.returncode != 0 or not (proc.stdout or "").strip():
        raise HelperError(
            "repo_unresolved",
            "could not resolve GitHub OWNER/REPO from current directory; pass --repo OWNER/REPO",
            {"stderr": (proc.stderr or "")[:1000]},
        )
    return check_repo(proc.stdout.strip())


def resolve_github_head_sha(repo_slug: str, explicit_repo: str | None, branch: str, timeout_s: float) -> str:
    if explicit_repo is None:
        proc = _run(["git", "ls-remote", "--heads", "origin", f"refs/heads/{branch}"], timeout_s, f"git ls-remote {branch}")
        if proc.returncode == 0 and (proc.stdout or "").strip():
            first_line = proc.stdout.strip().splitlines()[0]
            sha_part = first_line.split()[0] if first_line.split() else ""
            if sha_part:
                return check_head_sha(sha_part)
    endpoint = f"repos/{repo_slug}/git/ref/heads/{quote(branch, safe='')}"
    payload = _run_json(["gh", "api", endpoint], timeout_s, endpoint, is_gh=True)
    if not isinstance(payload, dict) or not isinstance(payload.get("object"), dict):
        raise HelperError("malformed_payload", f"missing git ref object for {branch} on {repo_slug}")
    return check_head_sha(payload["object"].get("sha"))


def resolve_gitlab_head_sha(host: str, project: str, branch: str, timeout_s: float) -> str:
    endpoint = f"projects/{quote(project, safe='')}/repository/branches/{quote(branch, safe='')}"
    payload = _run_json(["glab", "api", "--hostname", host, endpoint, "-X", "GET", "--output", "json"], timeout_s, endpoint)
    if not isinstance(payload, dict) or not isinstance(payload.get("commit"), dict):
        raise HelperError("malformed_payload", f"missing commit.id for branch {branch} on {project}")
    return check_head_sha(payload["commit"].get("id"))


def classify_existing_ci_fix(
    branch: str,
    open_items: list[dict],
    provider: str,
    *,
    target_repo: str | None = None,
    sandboxed: bool = False,
    trusted_heads: dict[int, str] | None = None,
    include_drafts: bool = False,
) -> tuple[list[dict], list[dict]]:
    pattern = re.compile(rf"^ci-fix/{re.escape(branch)}(?:-|$)")
    branch_key = "headRefName" if provider == "github" else "source_branch"
    trusted_map = trusted_heads or {}
    eligible: list[dict] = []
    ineligible: list[dict] = []
    for item in open_items:
        if not isinstance(item, dict):
            continue
        ref = item.get(branch_key) or ""
        if not pattern.search(ref):
            continue
        if provider == "github":
            item_id = item.get("number")
            base_ref = item.get("baseRefName") or ""
            base_repo_obj = item.get("baseRepository")
            head_repo_obj = item.get("headRepository")
            author_obj = item.get("author")
            base_repo = base_repo_obj.get("nameWithOwner") if isinstance(base_repo_obj, dict) else None
            head_repo = head_repo_obj.get("nameWithOwner") if isinstance(head_repo_obj, dict) else None
            head_oid = _optional_head_sha(item.get("headRefOid"))
            is_draft = bool(item.get("isDraft"))
            author = author_obj.get("login") if isinstance(author_obj, dict) else None
            maintainer_can_modify = item.get("maintainerCanModify")
            has_base_repo = isinstance(base_repo, str) and bool(base_repo.strip())
            has_head_repo = isinstance(head_repo, str) and bool(head_repo.strip())
            missing_repo_id = not (has_base_repo and has_head_repo)
            repo_mismatch = bool(target_repo and has_base_repo and base_repo.lower() != target_repo.lower())
            is_cross = (item.get("isCrossRepository") is True) or (
                not missing_repo_id and head_repo.lower() != base_repo.lower()
            )
            entry: dict = {
                "number": item_id,
                "title": item.get("title") or "",
                "url": item.get("url") or "",
                "head_ref": ref,
                "base_ref": base_ref,
                "head_oid": head_oid,
                "base_repo": base_repo,
                "head_repo": head_repo,
                "is_cross_repository": is_cross,
                "is_draft": is_draft,
                "maintainer_can_modify": maintainer_can_modify,
                "author": author,
            }
        else:
            item_id = item.get("iid")
            base_ref = item.get("target_branch") or ""
            target_pid = item.get("target_project_id")
            source_pid = item.get("source_project_id")
            diff_refs = item.get("diff_refs")
            raw_sha = item.get("sha") or (diff_refs.get("head_sha") if isinstance(diff_refs, dict) else None)
            head_oid = _optional_head_sha(raw_sha)
            is_draft = bool(item.get("draft") or item.get("work_in_progress"))
            author_obj = item.get("author")
            author = author_obj.get("username") if isinstance(author_obj, dict) else None
            missing_repo_id = (type(target_pid) is not int) or (type(source_pid) is not int)
            repo_mismatch = False
            is_cross = (not missing_repo_id) and (source_pid != target_pid)
            entry = {
                "iid": item_id,
                "title": item.get("title") or "",
                "url": item.get("web_url") or "",
                "head_ref": ref,
                "base_ref": base_ref,
                "head_oid": head_oid,
                "target_project_id": target_pid,
                "source_project_id": source_pid,
                "is_cross_repository": is_cross,
                "is_draft": is_draft,
                "author": author,
            }

        reasons: list[str] = []
        if base_ref != branch:
            reasons.append("base_ref_mismatch")
        if is_cross:
            reasons.append("cross_repository_fork")
        elif missing_repo_id:
            reasons.append("missing_repository_identity")
        if repo_mismatch:
            reasons.append("target_repo_mismatch")
        if is_draft and not include_drafts:
            reasons.append("draft")
        is_explicitly_trusted = (
            head_oid is not None
            and type(item_id) is int
            and trusted_map.get(item_id) == head_oid
        )
        if head_oid is None:
            reasons.append("missing_head_oid")
        elif not is_explicitly_trusted and not sandboxed:
            reasons.append("untrusted_head")

        if reasons:
            entry["eligible"] = False
            entry["ineligible_reasons"] = reasons
            entry["head_trust"] = "untrusted"
            ineligible.append(entry)
        else:
            entry["eligible"] = True
            entry["head_trust"] = "explicit_head_trusted" if is_explicitly_trusted else "sandbox_required"
            entry["sandbox_required"] = not is_explicitly_trusted
            eligible.append(entry)
    return eligible, ineligible


def select_latest_github_workflows(runs: list[dict], head_sha: str) -> list[dict]:
    latest: dict[str, dict] = {}
    for run in runs:
        if not isinstance(run, dict):
            continue
        if (run.get("head_sha") or "").lower() != head_sha.lower():
            continue
        wf_id = run.get("workflow_id")
        if type(wf_id) is int:
            key = f"id:{wf_id}"
        elif isinstance(run.get("name"), str) and run["name"].strip():
            key = f"name:{run['name'].strip()}"
        else:
            key = f"run:{run.get('id')}"
        attempt = run.get("run_attempt") if type(run.get("run_attempt")) is int else 1
        updated = run.get("updated_at") if isinstance(run.get("updated_at"), str) else ""
        run_id = run.get("id") if type(run.get("id")) is int else 0
        rank = (run_id, attempt, updated)
        prev = latest.get(key)
        if prev is None or rank > prev["_rank"]:
            entry = dict(run)
            entry["_rank"] = rank
            latest[key] = entry
    out: list[dict] = []
    for entry in latest.values():
        entry.pop("_rank", None)
        out.append(entry)
    out.sort(key=lambda r: (str(r.get("name") or ""), int(r.get("id") or 0)))
    return out


def classify_github_workflows(latest_runs: list[dict]) -> str:
    if not latest_runs:
        return "missing"
    if any(r.get("conclusion") in FAILED_CONCLUSIONS for r in latest_runs):
        return "failed"
    if any(
        r.get("status") in RUNNING_STATUSES or (r.get("status") != "completed" and not r.get("conclusion"))
        for r in latest_runs
    ):
        return "running"
    if any(
        r.get("status") != "completed" or r.get("conclusion") not in GITHUB_NON_BLOCKING_CONCLUSIONS
        for r in latest_runs
    ):
        return "skipped"
    if any(
        r.get("status") == "completed" and r.get("conclusion") == "success"
        for r in latest_runs
    ):
        return "green"
    return "missing"


def verdict_exit_code(verdict: str) -> int:
    if verdict == "green":
        return 0
    if verdict == "failed":
        return 1
    return 2


def _tail_lines(text: str, max_lines: int) -> str:
    lines = text.splitlines()
    if len(lines) <= max_lines:
        return "\n".join(lines)
    return "\n".join(lines[-max_lines:])


def _fetch_github_runs(repo_slug: str, branch: str, head_sha: str, timeout_s: float) -> list[dict]:
    runs: list[dict] = []
    page = 1
    while True:
        params = urlencode({
            "branch": branch,
            "head_sha": head_sha,
            "per_page": PER_PAGE,
            "page": page,
        })
        endpoint = f"repos/{repo_slug}/actions/runs?{params}"
        payload = _run_json(["gh", "api", endpoint], timeout_s, endpoint, is_gh=True)
        if not isinstance(payload, dict) or not isinstance(payload.get("workflow_runs"), list):
            raise HelperError("malformed_payload", f"missing workflow_runs array from {endpoint}")
        batch = payload["workflow_runs"]
        runs.extend(batch)
        if len(batch) < PER_PAGE:
            break
        page += 1
    return runs


def _fetch_github_failing_details(repo_slug: str, run: dict, max_lines: int, timeout_s: float) -> dict:
    run_id = run.get("id")
    failed_jobs: list[dict] = []
    if type(run_id) is int:
        page = 1
        while True:
            jobs_endpoint = f"repos/{repo_slug}/actions/runs/{run_id}/jobs?per_page={PER_PAGE}&page={page}"
            jobs_proc = _run(["gh", "api", jobs_endpoint], timeout_s, jobs_endpoint, is_gh=True)
            if jobs_proc.returncode != 0 or not (jobs_proc.stdout or "").strip():
                break
            try:
                jobs_payload = json.loads(jobs_proc.stdout)
            except json.JSONDecodeError:
                break
            batch = jobs_payload.get("jobs") if isinstance(jobs_payload, dict) else None
            if not isinstance(batch, list):
                break
            for job in batch:
                if isinstance(job, dict) and job.get("conclusion") in FAILED_CONCLUSIONS:
                    failed_jobs.append({
                        "id": job.get("id"),
                        "name": job.get("name"),
                        "conclusion": job.get("conclusion"),
                        "html_url": job.get("html_url"),
                    })
            if len(batch) < PER_PAGE:
                break
            page += 1
        log_proc = _run(
            ["gh", "run", "view", str(run_id), "--repo", repo_slug, "--log-failed"],
            timeout_s,
            f"gh run view {run_id} --log-failed",
            is_gh=True,
        )
        if log_proc.returncode == 0 and (log_proc.stdout or "").strip():
            log_excerpt = _tail_lines(log_proc.stdout, max_lines)
        else:
            log_excerpt = "log_unavailable"
    else:
        log_excerpt = "log_unavailable"
    return {
        "run_id": run_id,
        "name": run.get("name"),
        "conclusion": run.get("conclusion"),
        "html_url": run.get("html_url"),
        "head_sha": run.get("head_sha"),
        "failed_jobs": failed_jobs,
        "log_excerpt": log_excerpt,
    }


def _github_graphql(query: str, variables: dict, timeout_s: float, label: str) -> dict:
    body = json.dumps({"query": query, "variables": variables})
    payload = _run_json(["gh", "api", "graphql", "--input", "-"], timeout_s, label, is_gh=True, input_text=body)
    if not isinstance(payload, dict):
        raise HelperError("malformed_payload", f"expected JSON object from {label}", {"endpoint": label})
    errors = payload.get("errors")
    if isinstance(errors, list) and errors:
        raise HelperError("graphql_error", f"GraphQL errors from {label}", {"endpoint": label, "errors": errors[:5]})
    data = payload.get("data")
    if not isinstance(data, dict):
        raise HelperError("malformed_payload", f"missing data object from {label}", {"endpoint": label})
    return data


def _paginate_github_open_prs(fetch_page) -> list[dict]:
    items: list[dict] = []
    cursor: str | None = None
    seen_cursors: set[str] = set()
    while True:
        data = fetch_page(cursor)
        if not isinstance(data, dict):
            raise HelperError("malformed_payload", "expected data object from OpenPullRequests response")
        repo_obj = data.get("repository")
        if not isinstance(repo_obj, dict) or not isinstance(repo_obj.get("pullRequests"), dict):
            raise HelperError("malformed_payload", "missing repository.pullRequests in OpenPullRequests response")
        prs = repo_obj["pullRequests"]
        nodes = prs.get("nodes")
        if not isinstance(nodes, list):
            raise HelperError("malformed_payload", "missing pullRequests.nodes list in OpenPullRequests response")
        for node in nodes:
            if isinstance(node, dict):
                items.append(node)
        page_info = prs.get("pageInfo")
        if not isinstance(page_info, dict):
            raise HelperError("incomplete_fetch", "OpenPullRequests pagination missing pageInfo")
        has_next = page_info.get("hasNextPage")
        if has_next is False:
            break
        end_cursor = page_info.get("endCursor")
        if has_next is not True or not isinstance(end_cursor, str) or not end_cursor:
            raise HelperError("incomplete_fetch", "OpenPullRequests pagination missing valid pageInfo")
        if end_cursor in seen_cursors:
            raise HelperError("incomplete_fetch", "OpenPullRequests pagination repeated cursor")
        seen_cursors.add(end_cursor)
        cursor = end_cursor
    return items


def _fetch_github_open_prs(repo_slug: str, timeout_s: float) -> list[dict]:
    owner, repo_name = repo_slug.split("/", 1)
    return _paginate_github_open_prs(
        lambda cursor: _github_graphql(
            GITHUB_OPEN_PRS_QUERY,
            {"owner": owner, "repo": repo_name, "endCursor": cursor},
            timeout_s,
            f"gh graphql OpenPullRequests {repo_slug}",
        )
    )


def inspect_github_branch(
    repo_slug: str,
    branch: str,
    head_sha: str,
    max_lines: int,
    timeout_s: float,
    sandboxed: bool = False,
    trusted_heads: dict[int, str] | None = None,
    include_drafts: bool = False,
) -> dict:
    raw_runs = _fetch_github_runs(repo_slug, branch, head_sha, timeout_s)
    latest_runs = select_latest_github_workflows(raw_runs, head_sha)
    verdict = classify_github_workflows(latest_runs)
    failing_runs: list[dict] = []
    if verdict == "failed":
        for run in latest_runs:
            if run.get("conclusion") in FAILED_CONCLUSIONS:
                failing_runs.append(_fetch_github_failing_details(repo_slug, run, max_lines, timeout_s))
    open_prs = _fetch_github_open_prs(repo_slug, timeout_s)
    existing_fix_prs, ineligible_fix_prs = classify_existing_ci_fix(
        branch,
        open_prs,
        "github",
        target_repo=repo_slug,
        sandboxed=sandboxed,
        trusted_heads=trusted_heads,
        include_drafts=include_drafts,
    )
    workflows_summary = [
        {
            "id": r.get("id"),
            "workflow_id": r.get("workflow_id"),
            "name": r.get("name"),
            "status": r.get("status"),
            "conclusion": r.get("conclusion"),
            "run_attempt": r.get("run_attempt"),
            "html_url": r.get("html_url"),
            "head_sha": r.get("head_sha"),
        }
        for r in latest_runs
    ]
    return {
        "provider": "github",
        "target_repo": repo_slug,
        "branch": branch,
        "head_sha": head_sha,
        "verdict": verdict,
        "workflows": workflows_summary,
        "failing_runs": failing_runs,
        "existing_ci_fix_prs": existing_fix_prs,
        "ineligible_ci_fix_prs": ineligible_fix_prs,
        "eligibility": {
            "sandboxed": sandboxed,
            "include_drafts": include_drafts,
            "trusted_heads": sorted(f"{k}:{v}" for k, v in (trusted_heads or {}).items()),
        },
    }


def select_gitlab_head_pipeline(pipelines: list[dict], head_sha: str) -> tuple[str, dict | None]:
    if not pipelines:
        return "missing", None
    matched = [p for p in pipelines if isinstance(p, dict) and (p.get("sha") or "").lower() == head_sha.lower()]
    if not matched:
        return "unrelated", None
    matched.sort(key=lambda p: int(p.get("id") or 0), reverse=True)
    return "matched", matched[0]


def classify_gitlab_pipeline(pipeline: dict | None, jobs: list[dict], head_sha: str) -> str:
    if pipeline is None:
        return "missing"
    if (pipeline.get("sha") or "").lower() != head_sha.lower():
        return "unrelated"
    p_status = pipeline.get("status")
    required_jobs = [j for j in jobs if isinstance(j, dict) and j.get("allow_failure") is not True]
    if any(j.get("status") == "failed" for j in required_jobs) or p_status == "failed":
        return "failed"
    if (
        p_status in GITLAB_RUNNING_STATUSES
        or any(
            j.get("status") in GITLAB_RUNNING_STATUSES or j.get("status") not in GITLAB_TERMINAL_STATUSES
            for j in required_jobs
        )
    ):
        return "running"
    if p_status in GITLAB_SKIPPED_STATUSES or any(j.get("status") in GITLAB_SKIPPED_STATUSES for j in required_jobs):
        return "skipped"
    if not jobs or not any(j.get("status") == "success" for j in required_jobs):
        return "missing"
    if p_status == "success":
        return "green"
    return "missing"


def _fetch_gitlab_complete_list(host: str, endpoint: str, timeout_s: float) -> list:
    payload = _run_json(
        ["glab", "api", "--hostname", host, endpoint, "-X", "GET", "--paginate", "--output", "json"],
        timeout_s,
        endpoint,
    )
    if not isinstance(payload, list):
        raise HelperError("malformed_payload", f"expected JSON array from {endpoint}")
    return payload


def _fetch_gitlab_open_mrs(host: str, project: str, timeout_s: float) -> list[dict]:
    items: list[dict] = []
    page = 1
    base = f"projects/{quote(project, safe='')}/merge_requests"
    while True:
        endpoint = f"{base}?state=opened&per_page={PER_PAGE}&page={page}"
        batch = _run_json(["glab", "api", "--hostname", host, endpoint, "-X", "GET", "--output", "json"], timeout_s, endpoint)
        if not isinstance(batch, list):
            raise HelperError("malformed_payload", f"expected JSON array from {endpoint}")
        items.extend(batch)
        if len(batch) < PER_PAGE:
            break
        page += 1
    return items


def inspect_gitlab_branch(
    host: str,
    project: str,
    branch: str,
    head_sha: str,
    max_lines: int,
    timeout_s: float,
    sandboxed: bool = False,
    trusted_heads: dict[int, str] | None = None,
    include_drafts: bool = False,
) -> dict:
    qproj = quote(project, safe="")
    params = urlencode({"ref": branch, "sha": head_sha, "per_page": PER_PAGE})
    pipelines = _fetch_gitlab_complete_list(host, f"projects/{qproj}/pipelines?{params}", timeout_s)
    state, pipeline = select_gitlab_head_pipeline(pipelines, head_sha)
    jobs: list[dict] = []
    failing_runs: list[dict] = []

    if state != "matched":
        verdict = state
    else:
        pid = pipeline.get("id")
        if type(pid) is not int or pid <= 0:
            verdict = "missing"
        else:
            jobs = _fetch_gitlab_complete_list(host, f"projects/{qproj}/pipelines/{pid}/jobs?per_page={PER_PAGE}", timeout_s)
            verdict = classify_gitlab_pipeline(pipeline, jobs, head_sha)
            if verdict == "failed":
                failed_jobs = [j for j in jobs if isinstance(j, dict) and j.get("status") == "failed" and j.get("allow_failure") is not True]
                job_details: list[dict] = []
                excerpts: list[str] = []
                for job in failed_jobs:
                    jid = job.get("id")
                    excerpt = "log_unavailable"
                    if type(jid) is int:
                        trace_proc = _run(
                            ["glab", "api", "--hostname", host, f"projects/{qproj}/jobs/{jid}/trace", "-X", "GET"],
                            timeout_s,
                            f"job trace {jid}",
                        )
                        if trace_proc.returncode == 0 and (trace_proc.stdout or "").strip():
                            excerpt = _tail_lines(trace_proc.stdout, max_lines)
                    job_details.append({
                        "id": jid,
                        "name": job.get("name"),
                        "stage": job.get("stage"),
                        "status": job.get("status"),
                        "web_url": job.get("web_url"),
                        "log_excerpt": excerpt,
                    })
                    excerpts.append(excerpt)
                failing_runs.append({
                    "pipeline_id": pid,
                    "status": pipeline.get("status"),
                    "web_url": pipeline.get("web_url"),
                    "head_sha": pipeline.get("sha"),
                    "failed_jobs": job_details,
                    "log_excerpt": excerpts[0] if excerpts else "log_unavailable",
                })

    open_mrs = _fetch_gitlab_open_mrs(host, project, timeout_s)
    existing_fix_mrs, ineligible_fix_mrs = classify_existing_ci_fix(
        branch,
        open_mrs,
        "gitlab",
        sandboxed=sandboxed,
        trusted_heads=trusted_heads,
        include_drafts=include_drafts,
    )
    return {
        "provider": "gitlab",
        "host": host,
        "project": project,
        "branch": branch,
        "head_sha": head_sha,
        "verdict": verdict,
        "pipeline": {
            "id": pipeline.get("id") if pipeline else None,
            "status": pipeline.get("status") if pipeline else None,
            "sha": pipeline.get("sha") if pipeline else None,
            "web_url": pipeline.get("web_url") if pipeline else None,
        },
        "jobs": [
            {
                "id": j.get("id"),
                "name": j.get("name"),
                "stage": j.get("stage"),
                "status": j.get("status"),
                "allow_failure": j.get("allow_failure"),
                "web_url": j.get("web_url"),
            }
            for j in jobs
            if isinstance(j, dict)
        ],
        "failing_runs": failing_runs,
        "existing_ci_fix_mrs": existing_fix_mrs,
        "ineligible_ci_fix_mrs": ineligible_fix_mrs,
        "eligibility": {
            "sandboxed": sandboxed,
            "include_drafts": include_drafts,
            "trusted_heads": sorted(f"{k}:{v}" for k, v in (trusted_heads or {}).items()),
        },
    }


def _expect_helper_error(fn, expected_code: str, label: str) -> None:
    try:
        fn()
    except HelperError as err:
        if err.code != expected_code:
            raise AssertionError(f"{label}: expected error {expected_code!r}, got {err.code!r}") from err
        return
    raise AssertionError(f"{label}: expected HelperError({expected_code!r}), succeeded instead")


def run_self_check() -> int:
    checks_run = 0
    sha = "a" * 40
    old_sha = "b" * 40

    mismatched_only = [
        {"id": 10, "workflow_id": 1, "name": "ci", "head_sha": old_sha, "status": "completed", "conclusion": "success", "run_attempt": 1},
    ]
    latest = select_latest_github_workflows(mismatched_only, sha)
    assert latest == [] and classify_github_workflows(latest) == "missing" and verdict_exit_code("missing") == 2
    checks_run += 1

    superseded_runs = [
        {"id": 1, "workflow_id": 100, "name": "test", "head_sha": sha, "status": "completed", "conclusion": "failure", "run_attempt": 1, "updated_at": "2026-12-09T01:00:00Z"},
        {"id": 2, "workflow_id": 100, "name": "test", "head_sha": sha, "status": "completed", "conclusion": "success", "run_attempt": 2, "updated_at": "2026-12-09T01:05:00Z"},
        {"id": 3, "workflow_id": 200, "name": "lint", "head_sha": sha, "status": "completed", "conclusion": "success", "run_attempt": 1, "updated_at": "2026-12-09T01:02:00Z"},
    ]
    latest_ok = select_latest_github_workflows(superseded_runs, sha)
    assert len(latest_ok) == 2 and classify_github_workflows(latest_ok) == "green" and verdict_exit_code("green") == 0
    superseded_with_other_fail = superseded_runs + [
        {"id": 4, "workflow_id": 300, "name": "build", "head_sha": sha, "status": "completed", "conclusion": "failure", "run_attempt": 1, "updated_at": "2026-12-09T01:03:00Z"},
    ]
    assert classify_github_workflows(select_latest_github_workflows(superseded_with_other_fail, sha)) == "failed"
    older_rerun_vs_newer_fail = [
        {"id": 100, "workflow_id": 1, "name": "ci", "head_sha": sha, "status": "completed", "conclusion": "success", "run_attempt": 2, "updated_at": "2026-12-09T01:00:00Z"},
        {"id": 200, "workflow_id": 1, "name": "ci", "head_sha": sha, "status": "completed", "conclusion": "failure", "run_attempt": 1, "updated_at": "2026-12-09T02:00:00Z"},
    ]
    assert classify_github_workflows(select_latest_github_workflows(older_rerun_vs_newer_fail, sha)) == "failed"
    older_fail_rerun_vs_newer_pass = [
        {"id": 100, "workflow_id": 1, "name": "ci", "head_sha": sha, "status": "completed", "conclusion": "failure", "run_attempt": 2, "updated_at": "2026-12-09T01:00:00Z"},
        {"id": 200, "workflow_id": 1, "name": "ci", "head_sha": sha, "status": "completed", "conclusion": "success", "run_attempt": 1, "updated_at": "2026-12-09T02:00:00Z"},
    ]
    assert classify_github_workflows(select_latest_github_workflows(older_fail_rerun_vs_newer_pass, sha)) == "green"
    same_run_retry = [
        {"id": 100, "workflow_id": 1, "name": "ci", "head_sha": sha, "status": "completed", "conclusion": "failure", "run_attempt": 1, "updated_at": "2026-12-09T01:00:00Z"},
        {"id": 100, "workflow_id": 1, "name": "ci", "head_sha": sha, "status": "completed", "conclusion": "success", "run_attempt": 2, "updated_at": "2026-12-09T01:05:00Z"},
    ]
    assert classify_github_workflows(select_latest_github_workflows(same_run_retry, sha)) == "green"
    checks_run += 1

    running_and_pass = [
        {"id": 5, "workflow_id": 100, "name": "test", "head_sha": sha, "status": "completed", "conclusion": "success", "run_attempt": 1},
        {"id": 6, "workflow_id": 200, "name": "lint", "head_sha": sha, "status": "in_progress", "conclusion": None, "run_attempt": 1},
    ]
    assert classify_github_workflows(select_latest_github_workflows(running_and_pass, sha)) == "running"
    running_and_fail = running_and_pass + [
        {"id": 7, "workflow_id": 300, "name": "build", "head_sha": sha, "status": "completed", "conclusion": "failure", "run_attempt": 1},
    ]
    assert classify_github_workflows(select_latest_github_workflows(running_and_fail, sha)) == "failed" and verdict_exit_code("failed") == 1
    success_and_cancelled = [
        {"id": 11, "workflow_id": 100, "name": "unit", "head_sha": sha, "status": "completed", "conclusion": "success", "run_attempt": 1},
        {"id": 12, "workflow_id": 200, "name": "integration", "head_sha": sha, "status": "completed", "conclusion": "cancelled", "run_attempt": 1},
    ]
    sc_verdict = classify_github_workflows(select_latest_github_workflows(success_and_cancelled, sha))
    assert sc_verdict == "failed" and verdict_exit_code(sc_verdict) == 1, f"sibling cancelled became {sc_verdict}"
    single_cancelled = [
        {"id": 13, "workflow_id": 200, "name": "integration", "head_sha": sha, "status": "completed", "conclusion": "cancelled", "run_attempt": 1},
    ]
    assert classify_github_workflows(select_latest_github_workflows(single_cancelled, sha)) == "failed"
    running_and_cancelled = [
        {"id": 14, "workflow_id": 100, "name": "unit", "head_sha": sha, "status": "in_progress", "conclusion": None, "run_attempt": 1},
        {"id": 15, "workflow_id": 200, "name": "integration", "head_sha": sha, "status": "completed", "conclusion": "cancelled", "run_attempt": 1},
    ]
    assert classify_github_workflows(select_latest_github_workflows(running_and_cancelled, sha)) == "failed"
    cancelled_then_passed = [
        {"id": 16, "workflow_id": 100, "name": "unit", "head_sha": sha, "status": "completed", "conclusion": "cancelled", "run_attempt": 1, "updated_at": "2026-12-09T01:00:00Z"},
        {"id": 17, "workflow_id": 100, "name": "unit", "head_sha": sha, "status": "completed", "conclusion": "success", "run_attempt": 2, "updated_at": "2026-12-09T01:05:00Z"},
    ]
    assert classify_github_workflows(select_latest_github_workflows(cancelled_then_passed, sha)) == "green"
    success_and_stale = [
        {"id": 18, "workflow_id": 100, "name": "unit", "head_sha": sha, "status": "completed", "conclusion": "success", "run_attempt": 1},
        {"id": 19, "workflow_id": 200, "name": "docs", "head_sha": sha, "status": "completed", "conclusion": "stale", "run_attempt": 1},
    ]
    stale_verdict = classify_github_workflows(select_latest_github_workflows(success_and_stale, sha))
    assert stale_verdict == "skipped" and verdict_exit_code(stale_verdict) == 2
    success_and_skipped = [
        {"id": 20, "workflow_id": 100, "name": "unit", "head_sha": sha, "status": "completed", "conclusion": "success", "run_attempt": 1},
        {"id": 21, "workflow_id": 200, "name": "optional", "head_sha": sha, "status": "completed", "conclusion": "skipped", "run_attempt": 1},
    ]
    assert classify_github_workflows(select_latest_github_workflows(success_and_skipped, sha)) == "green"
    only_skipped = [
        {"id": 22, "workflow_id": 200, "name": "optional", "head_sha": sha, "status": "completed", "conclusion": "skipped", "run_attempt": 1},
    ]
    assert classify_github_workflows(select_latest_github_workflows(only_skipped, sha)) == "missing"
    checks_run += 1

    assert classify_github_workflows([]) == "missing"
    gl_state, gl_pipe = select_gitlab_head_pipeline([{"id": 9, "sha": old_sha, "status": "success"}], sha)
    assert gl_state == "unrelated" and gl_pipe is None and verdict_exit_code("unrelated") == 2
    assert classify_gitlab_pipeline({"id": 10, "sha": sha, "status": "success"}, [{"id": 1, "status": "success", "allow_failure": False}], sha) == "green"
    assert classify_gitlab_pipeline({"id": 10, "sha": sha, "status": "failed"}, [{"id": 1, "status": "failed", "allow_failure": False}], sha) == "failed"
    assert classify_gitlab_pipeline({"id": 10, "sha": sha, "status": "success"}, [], sha) == "missing"
    for skipped_state in ("skipped", "canceled", "manual"):
        verdict = classify_gitlab_pipeline(
            {"id": 10, "sha": sha, "status": "success"},
            [{"id": 1, "status": "success", "allow_failure": False}, {"id": 2, "status": skipped_state, "allow_failure": False}],
            sha,
        )
        assert verdict == "skipped" and verdict_exit_code(verdict) == 2, f"required {skipped_state} must block green: {verdict}"
    optional_skip = classify_gitlab_pipeline(
        {"id": 10, "sha": sha, "status": "success"},
        [{"id": 1, "status": "success", "allow_failure": False}, {"id": 2, "status": "skipped", "allow_failure": True}],
        sha,
    )
    assert optional_skip == "green" and verdict_exit_code(optional_skip) == 0
    checks_run += 1

    sha2 = "c" * 40
    gh_prs = [
        {
            "number": 41,
            "title": "fix main",
            "url": "u1",
            "isDraft": False,
            "headRefName": "ci-fix/main",
            "headRefOid": sha,
            "baseRefName": "main",
            "isCrossRepository": False,
            "maintainerCanModify": True,
            "author": {"login": "alice"},
            "baseRepository": {"nameWithOwner": "acme/app"},
            "headRepository": {"nameWithOwner": "acme/app"},
        },
        {
            "number": 42,
            "title": "fix main draft",
            "url": "u2",
            "isDraft": True,
            "headRefName": "ci-fix/main-abc1234",
            "headRefOid": sha2,
            "baseRefName": "main",
            "isCrossRepository": False,
            "maintainerCanModify": True,
            "author": {"login": "bob"},
            "baseRepository": {"nameWithOwner": "acme/app"},
            "headRepository": {"nameWithOwner": "acme/app"},
        },
        {
            "number": 43,
            "title": "maintenance",
            "url": "u3",
            "isDraft": False,
            "headRefName": "ci-fix/maintenance",
            "headRefOid": sha,
            "baseRefName": "main",
            "isCrossRepository": False,
            "baseRepository": {"nameWithOwner": "acme/app"},
            "headRepository": {"nameWithOwner": "acme/app"},
        },
        {
            "number": 44,
            "title": "fork main fix",
            "url": "u4",
            "isDraft": False,
            "headRefName": "ci-fix/main-fork",
            "headRefOid": sha,
            "baseRefName": "main",
            "isCrossRepository": True,
            "maintainerCanModify": True,
            "baseRepository": {"nameWithOwner": "acme/app"},
            "headRepository": {"nameWithOwner": "fork/app"},
        },
        {
            "number": 45,
            "title": "wrong base",
            "url": "u5",
            "isDraft": False,
            "headRefName": "ci-fix/main-rel",
            "headRefOid": sha,
            "baseRefName": "release",
            "isCrossRepository": False,
            "baseRepository": {"nameWithOwner": "acme/app"},
            "headRepository": {"nameWithOwner": "acme/app"},
        },
        {
            "number": 46,
            "title": "deleted fork head repo",
            "url": "u6",
            "isDraft": False,
            "headRefName": "ci-fix/main-ghost",
            "headRefOid": sha,
            "baseRefName": "main",
            "isCrossRepository": False,
            "baseRepository": {"nameWithOwner": "acme/app"},
            "headRepository": None,
        },
    ]
    el_default, inel_default = classify_existing_ci_fix("main", gh_prs, "github", target_repo="acme/app")
    assert el_default == [] and [x["number"] for x in inel_default] == [41, 42, 44, 45, 46]
    inel_by_id = {x["number"]: x for x in inel_default}
    assert inel_by_id[41]["ineligible_reasons"] == ["untrusted_head"]
    assert "draft" in inel_by_id[42]["ineligible_reasons"] and "untrusted_head" in inel_by_id[42]["ineligible_reasons"]
    assert "cross_repository_fork" in inel_by_id[44]["ineligible_reasons"]
    assert "base_ref_mismatch" in inel_by_id[45]["ineligible_reasons"]
    assert "missing_repository_identity" in inel_by_id[46]["ineligible_reasons"]

    el_trusted, inel_trusted = classify_existing_ci_fix(
        "main",
        gh_prs,
        "github",
        target_repo="acme/app",
        trusted_heads={41: sha, 44: sha},
    )
    assert [x["number"] for x in el_trusted] == [41]
    assert el_trusted[0]["head_trust"] == "explicit_head_trusted" and el_trusted[0]["sandbox_required"] is False
    assert [x["number"] for x in inel_trusted] == [42, 44, 45, 46]

    el_trusted_stale, _ = classify_existing_ci_fix(
        "main",
        gh_prs,
        "github",
        target_repo="acme/app",
        trusted_heads={41: old_sha},
    )
    assert el_trusted_stale == []

    el_sandboxed, inel_sandboxed = classify_existing_ci_fix(
        "main",
        gh_prs,
        "github",
        target_repo="acme/app",
        sandboxed=True,
        include_drafts=True,
    )
    assert [x["number"] for x in el_sandboxed] == [41, 42]
    assert all(x["sandbox_required"] is True and x["head_trust"] == "sandbox_required" for x in el_sandboxed)
    assert [x["number"] for x in inel_sandboxed] == [44, 45, 46]

    gl_mrs = [
        {"iid": 71, "title": "fix main", "web_url": "m1", "source_branch": "ci-fix/main-gl", "target_branch": "main", "sha": sha, "target_project_id": 10, "source_project_id": 10, "draft": False, "author": {"username": "alice"}},
        {"iid": 72, "title": "fork mr", "web_url": "m2", "source_branch": "ci-fix/main-fork", "target_branch": "main", "sha": sha, "target_project_id": 10, "source_project_id": 99, "draft": False},
        {"iid": 73, "title": "wrong target", "web_url": "m3", "source_branch": "ci-fix/main-rel", "target_branch": "release", "sha": sha, "target_project_id": 10, "source_project_id": 10, "draft": False},
        {"iid": 74, "title": "missing proj", "web_url": "m4", "source_branch": "ci-fix/main-mp", "target_branch": "main", "sha": sha, "target_project_id": 10, "source_project_id": None, "draft": False},
    ]
    gl_el, gl_inel = classify_existing_ci_fix("main", gl_mrs, "gitlab", sandboxed=False, trusted_heads={71: sha, 72: sha})
    assert [x["iid"] for x in gl_el] == [71] and gl_el[0]["head_trust"] == "explicit_head_trusted"
    assert [x["iid"] for x in gl_inel] == [72, 73, 74]
    gl_inel_map = {x["iid"]: x["ineligible_reasons"] for x in gl_inel}
    assert "cross_repository_fork" in gl_inel_map[72]
    assert "base_ref_mismatch" in gl_inel_map[73]
    assert "missing_repository_identity" in gl_inel_map[74]
    gl_el_sb, _ = classify_existing_ci_fix("main", gl_mrs, "gitlab", sandboxed=True)
    assert [x["iid"] for x in gl_el_sb] == [71] and gl_el_sb[0]["sandbox_required"] is True
    checks_run += 1

    pages = {
        None: {
            "repository": {
                "pullRequests": {
                    "nodes": [
                        {"number": i, "title": f"pr {i}", "url": f"u{i}", "headRefName": f"feat/{i}", "baseRefName": "main", "headRefOid": sha, "baseRepository": {"nameWithOwner": "acme/app"}, "headRepository": {"nameWithOwner": "acme/app"}}
                        for i in range(1, 101)
                    ],
                    "pageInfo": {"hasNextPage": True, "endCursor": "c1"},
                }
            }
        },
        "c1": {
            "repository": {
                "pullRequests": {
                    "nodes": [
                        {"number": i, "title": f"pr {i}", "url": f"u{i}", "headRefName": f"feat/{i}", "baseRefName": "main", "headRefOid": sha, "baseRepository": {"nameWithOwner": "acme/app"}, "headRepository": {"nameWithOwner": "acme/app"}}
                        for i in range(101, 201)
                    ],
                    "pageInfo": {"hasNextPage": True, "endCursor": "c2"},
                }
            }
        },
        "c2": {
            "repository": {
                "pullRequests": {
                    "nodes": [
                        {"number": 205, "title": "other", "url": "u205", "headRefName": "ci-fix/maintenance", "baseRefName": "main", "headRefOid": sha, "baseRepository": {"nameWithOwner": "acme/app"}, "headRepository": {"nameWithOwner": "acme/app"}},
                        {"number": 206, "title": "fix main late", "url": "u206", "headRefName": "ci-fix/main-deadbeef", "baseRefName": "main", "headRefOid": sha, "baseRepository": {"nameWithOwner": "acme/app"}, "headRepository": {"nameWithOwner": "acme/app"}},
                    ],
                    "pageInfo": {"hasNextPage": False, "endCursor": "c2"},
                }
            }
        },
    }
    seen_requests: list[str | None] = []

    def fake_fetch(cursor: str | None) -> dict:
        seen_requests.append(cursor)
        return pages[cursor]

    paginated_prs = _paginate_github_open_prs(fake_fetch)
    late_hits, late_ineligible = classify_existing_ci_fix(
        "main",
        paginated_prs,
        "github",
        target_repo="acme/app",
        sandboxed=True,
    )
    assert seen_requests == [None, "c1", "c2"] and len(paginated_prs) == 202 and [h["number"] for h in late_hits] == [206] and late_ineligible == [], (
        f"unexpected paginated ci-fix hits: {seen_requests}, {len(paginated_prs)}, {late_hits}, {late_ineligible}"
    )
    _expect_helper_error(
        lambda: _paginate_github_open_prs(
            lambda _c: {"repository": {"pullRequests": {"nodes": [], "pageInfo": {"hasNextPage": True, "endCursor": None}}}}
        ),
        "incomplete_fetch",
        "missing endCursor when hasNextPage=True",
    )
    _expect_helper_error(
        lambda: _paginate_github_open_prs(
            lambda c: {"repository": {"pullRequests": {"nodes": [], "pageInfo": {"hasNextPage": True, "endCursor": "c1"}}}}
        ),
        "incomplete_fetch",
        "repeated cursor cycle",
    )
    _expect_helper_error(
        lambda: _paginate_github_open_prs(lambda _c: {"repository": {}}),
        "malformed_payload",
        "missing pullRequests object",
    )
    checks_run += 1

    _expect_helper_error(lambda: check_host("https://gitlab.com"), "usage", "host URL rejection")
    _expect_helper_error(lambda: check_project("noslash"), "usage", "project without slash rejection")
    _expect_helper_error(lambda: check_repo("bad"), "usage", "repo without slash rejection")
    _expect_helper_error(lambda: check_head_sha("abc1234"), "usage", "short SHA rejection")
    _expect_helper_error(lambda: check_head_sha("z" * 40), "usage", "non-hex SHA rejection")
    _expect_helper_error(lambda: check_branch(" "), "usage", "empty branch rejection")
    _expect_helper_error(lambda: parse_trusted_heads(["missing_colon"]), "usage", "--trust-head missing colon rejection")
    _expect_helper_error(lambda: parse_trusted_heads(["0:" + sha]), "usage", "--trust-head non-positive id rejection")
    _expect_helper_error(lambda: parse_trusted_heads(["12:abc1234"]), "usage", "--trust-head short SHA rejection")
    _expect_helper_error(lambda: parse_trusted_heads(["12:" + ("z" * 40)]), "usage", "--trust-head non-hex SHA rejection")
    _expect_helper_error(lambda: parse_trusted_heads([f"12:{sha}", f"12:{old_sha}"]), "usage", "--trust-head conflicting SHA rejection")
    assert parse_trusted_heads([f"12:{sha.upper()}"]) == {12: sha}
    checks_run += 1

    print(f"PASS: inspect_branch_ci self-check passed ({checks_run} adversarial test groups)")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Inspect default/target branch CI status bound strictly to the current head SHA")
    parser.add_argument("--provider", choices=("github", "gitlab"), help="Forge provider")
    parser.add_argument("--branch", help="Target branch name (defaults to origin HEAD symref)")
    parser.add_argument("--repo", help="GitHub OWNER/REPO (defaults to current repository checkout)")
    parser.add_argument("--host", help="GitLab bare hostname (required for --provider gitlab)")
    parser.add_argument("--project", help="GitLab GROUP/PROJECT path (required for --provider gitlab)")
    parser.add_argument("--head-sha", help="Expected full 40- or 64-character hex SHA for the branch head")
    parser.add_argument("--max-lines", default=DEFAULT_MAX_LINES, help=f"Max log lines per failing run (default {DEFAULT_MAX_LINES})")
    parser.add_argument("--timeout", default=DEFAULT_TIMEOUT_S, help=f"Subprocess timeout seconds (default {DEFAULT_TIMEOUT_S:g})")
    parser.add_argument("--sandboxed", action="store_true", help="Mark execution environment as a credential-free, network-denied process sandbox for ci-fix reuse eligibility")
    parser.add_argument("--trust-head", action="append", metavar="ID:FULL_HEX_SHA", help="Explicitly trust one open same-repository ci-fix PR/MR at its exact 40- or 64-hex head SHA (repeatable)")
    parser.add_argument("--include-drafts", action="store_true", help="Treat draft ci-fix PRs/MRs as eligible for reuse")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON output")
    parser.add_argument("--self-check", action="store_true", help="Run offline adversarial invariants and exit")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.self_check:
        try:
            return run_self_check()
        except (AssertionError, HelperError) as err:
            print(f"FAIL: {err}", file=sys.stderr)
            return 1

    if not args.provider:
        emit_error(HelperError("usage", "--provider is required unless --self-check is passed"))
        return 2

    try:
        max_lines = check_max_lines(args.max_lines)
        timeout_s = check_timeout(args.timeout)
        trusted_heads = parse_trusted_heads(args.trust_head)
        branch = check_branch(args.branch) if args.branch is not None else resolve_default_branch(timeout_s)

        if args.provider == "github":
            repo_slug = resolve_github_repo(args.repo, timeout_s)
            head_sha = (
                check_head_sha(args.head_sha)
                if args.head_sha is not None
                else resolve_github_head_sha(repo_slug, args.repo, branch, timeout_s)
            )
            result = inspect_github_branch(
                repo_slug,
                branch,
                head_sha,
                max_lines,
                timeout_s,
                sandboxed=args.sandboxed,
                trusted_heads=trusted_heads,
                include_drafts=args.include_drafts,
            )
        else:
            host = check_host(args.host)
            project = check_project(args.project)
            head_sha = (
                check_head_sha(args.head_sha)
                if args.head_sha is not None
                else resolve_gitlab_head_sha(host, project, branch, timeout_s)
            )
            result = inspect_gitlab_branch(
                host,
                project,
                branch,
                head_sha,
                max_lines,
                timeout_s,
                sandboxed=args.sandboxed,
                trusted_heads=trusted_heads,
                include_drafts=args.include_drafts,
            )

        if args.json:
            print(json.dumps(result, indent=2, sort_keys=True))
        else:
            print(f"{result['provider']} {result['branch']}@{result['head_sha']}: {result['verdict']}")
        return verdict_exit_code(result["verdict"])
    except HelperError as err:
        emit_error(err, {"provider": args.provider, "branch": args.branch})
        return 1


if __name__ == "__main__":
    sys.exit(main())
