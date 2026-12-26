#!/usr/bin/env python3
from __future__ import annotations
import argparse
import json
import re
import subprocess
import sys
from datetime import timezone
from email.utils import parsedate_to_datetime
from typing import Literal, NamedTuple, TypedDict
from urllib.parse import urlsplit

SOURCE_DATE = "2026-12-18"
SOURCES = (
    "https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api",
    "https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api",
    "https://docs.github.com/en/graphql/overview/rate-limits-and-query-limits-for-the-graphql-api",
    "https://docs.gitlab.com/user/gitlab_com/rate_limits/",
    "https://docs.gitlab.com/api/rest/",
    "https://docs.gitlab.com/administration/settings/user_and_ip_rate_limits/#response-headers",
)

Decision = Literal["allow", "wait", "reconcile", "block"]


class Result(TypedDict):
    decision: Decision
    reason: str
    stream_key: tuple[str, str, str] | None
    resume_at: int | None


class InputError(Exception):
    pass


def text(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise InputError(f"{field} must be a nonempty string")
    return value.strip()


def flag(fields: dict[str, object], field: str) -> bool:
    value = fields.get(field, False)
    if not isinstance(value, bool):
        raise InputError(f"{field} must be a boolean")
    return value


def headers_from(value: object) -> dict[str, str]:
    if not isinstance(value, dict):
        raise InputError("headers must be an object")
    headers: dict[str, str] = {}
    for name, content in value.items():
        if not isinstance(name, str) or not isinstance(content, str):
            raise InputError("headers must have string names and values")
        key = name.lower()
        if key in headers:
            raise InputError(f"duplicate header: {key}")
        headers[key] = content.strip()
    return headers


def nonnegative(raw: str) -> int | None:
    if not re.fullmatch(r"[0-9]{1,20}", raw):
        return None
    return int(raw)


def http_date(raw: str) -> int | None:
    try:
        parsed = parsedate_to_datetime(raw)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return int(parsed.timestamp())
    except (TypeError, ValueError, OverflowError, OSError):
        return None


def later(now: int, seconds: int | None) -> int | None:
    return None if seconds is None else now + seconds


class Quota(NamedTuple):
    exhausted: bool
    deadline: int | None
    poll_at: int | None
    retry_at: int | None


def quota(headers: dict[str, str], now: int) -> Quota:
    github_remaining = nonnegative(headers.get("x-ratelimit-remaining", ""))
    gitlab_remaining = nonnegative(headers.get("ratelimit-remaining", ""))
    exhausted = github_remaining == 0 or gitlab_remaining == 0
    nonexhausted = not exhausted and (
        (github_remaining or 0) > 0 or (gitlab_remaining or 0) > 0
    )
    retry = headers.get("retry-after", "")
    seconds = nonnegative(retry)
    poll_at = later(now, nonnegative(headers.get("x-poll-interval", "")))
    retry_at = later(now, seconds) if seconds is not None else http_date(retry)
    resets = () if nonexhausted else (
        nonnegative(headers.get("x-ratelimit-reset", "")),
        nonnegative(headers.get("ratelimit-reset", "")),
        http_date(headers.get("ratelimit-resettime", "")),
    )
    deadlines = (poll_at, retry_at, *resets)
    return Quota(
        exhausted,
        max(
            (
                deadline
                for deadline in deadlines
                if deadline is not None and deadline > now
            ),
            default=None,
        ),
        poll_at,
        retry_at,
    )


def read_deadline(limits: Quota, now: int) -> int | None:
    return max(
        (
            deadline
            for deadline in (limits.poll_at, limits.retry_at)
            if deadline is not None and deadline > now
        ),
        default=None,
    )


def canonical_hostname(value: str) -> str:
    if not isinstance(value, str) or not value:
        raise InputError("hostname must be a nonempty string")
    hostname = value.lower()
    hostname = hostname.removesuffix(".")
    if not hostname or len(hostname) > 253:
        raise InputError("hostname is invalid")
    for label in hostname.split("."):
        if (
            not label
            or len(label) > 63
            or not re.fullmatch(r"[a-z0-9-]+", label)
            or label.startswith("-")
            or label.endswith("-")
        ):
            raise InputError("hostname is invalid")
    return hostname


def canonical_host(value: str) -> str:
    if not isinstance(value, str) or not value:
        raise InputError("host must be a nonempty string")
    if value.count(":") > 1:
        raise InputError("host is invalid")
    hostname_part, colon, port_part = value.partition(":")
    hostname = canonical_hostname(hostname_part)
    if not colon:
        return hostname
    if not re.fullmatch(r"[0-9]+", port_part):
        raise InputError("host port must be digits")
    normalized_port = port_part.lstrip("0") or "0"
    if len(normalized_port) > 5:
        raise InputError("host port is out of range")
    port = int(normalized_port)
    if not 1 <= port <= 65535:
        raise InputError("host port is out of range")
    if port == 443:
        return hostname
    return f"{hostname}:{port}"


def canonical_https_origin(link: str, host: str) -> str | None:
    try:
        url = urlsplit(link)
        if url.scheme != "https":
            return None
        if url.username is not None or url.password is not None:
            return None
        try:
            port = url.port
        except ValueError:
            return None
        if port == 0 or not url.hostname:
            return None
        try:
            hostname = canonical_hostname(url.hostname)
            canonical = canonical_host(host)
        except InputError:
            return None
        candidate = hostname if port in (None, 443) else f"{hostname}:{port}"
        return candidate if candidate == canonical else None
    except ValueError:
        return None


def same_https_origin(link: str, host: str) -> bool:
    return canonical_https_origin(link, host) is not None


def normalized_page_url(value: str, host: str) -> str | None:
    origin = canonical_https_origin(value, host)
    if origin is None:
        return None
    url = urlsplit(value)
    return f"https://{origin}{url.path}" + (f"?{url.query}" if url.query else "")


def pagination_problem(page: dict[str, object], host: str) -> str | None:
    failed = flag(page, "failed")
    truncated = flag(page, "truncated")
    next_field = "hasNextPage" if "hasNextPage" in page else "has_next_page"
    more = flag(page, next_field) if next_field in page else None
    raw_seen = page.get("seen", [])
    if not isinstance(raw_seen, list) or not all(
        isinstance(item, str) for item in raw_seen
    ):
        raise InputError("pagination.seen must be an array of strings")
    seen: list[str] = raw_seen
    if failed or truncated:
        return "pagination-incomplete"
    if more is False:
        return None
    link = page.get("next_page")
    cursor = page.get("cursor", page.get("endCursor"))
    if link == "" and more is None:
        return None
    continuation = link if link is not None else cursor
    if not isinstance(continuation, str) or not continuation.strip():
        return "pagination-missing-continuation"
    if continuation in seen:
        return "pagination-repeated"
    if link is not None:
        normalized = normalized_page_url(continuation, host)
        if normalized is not None and any(
            normalized_page_url(item, host) == normalized for item in seen
        ):
            return "pagination-repeated"
    if link is not None and not (
        same_https_origin(continuation, host)
        or re.fullmatch(r"[1-9][0-9]*", continuation)
    ):
        return "pagination-invalid-link"
    return None


def push_problem(push: object) -> str | None:
    if not isinstance(push, dict):
        raise InputError("push must be an object")
    destination = text(push.get("destination_ref"), "push.destination_ref")
    default = push.get("default_ref")
    protected = push.get("protected")
    force, lease = flag(push, "force"), flag(push, "force_with_lease")
    if protected is not None and not isinstance(protected, bool):
        raise InputError("push.protected must be true, false or null")
    if force or lease:
        return "force-push-forbidden"
    if default is None or protected is None:
        return "unknown-destination-policy"
    default = text(default, "push.default_ref")
    if destination.removeprefix("refs/heads/") == default.removeprefix("refs/heads/"):
        return "default-ref"
    if protected:
        return "protected-ref"
    if destination.startswith("refs/") and not destination.startswith("refs/heads/"):
        return "not-a-branch-ref"
    return None


def classify_response(
    record: dict[str, object], headers: dict[str, str], now: int, provider: str
) -> tuple[Decision, str, int | None]:
    status = record.get("status")
    if type(status) is not int or not 100 <= status <= 599:
        raise InputError("status must be an integer HTTP status")
    errors = record.get("graphql_errors", [])
    if not isinstance(errors, list) or not all(
        isinstance(error, (dict, str)) for error in errors
    ):
        raise InputError("graphql_errors must be an array of errors")
    confirmed = flag(record, "rate_limited")
    denial = record.get("denial")
    if denial not in (None, "abuse", "policy", "authentication"):
        raise InputError("denial must be abuse, policy or authentication")
    limits = quota(headers, now)
    read_at = read_deadline(limits, now)
    if status == 401 or denial is not None:
        return "block", "authentication" if status == 401 else str(denial), read_at
    graph_throttle = any(
        isinstance(error, dict) and error.get("type") == "RATE_LIMITED"
        for error in errors
    )
    retry_after = headers.get("retry-after", "")
    retry_signalled = (
        nonnegative(retry_after) is not None or http_date(retry_after) is not None
    )
    if (
        status == 429
        or confirmed
        or graph_throttle
        or (errors and limits.exhausted)
        or (status == 403 and (limits.exhausted or retry_signalled))
    ):
        if limits.deadline is not None:
            return "wait", "provider-throttled", limits.deadline
        if limits.exhausted:
            return "block", "awaiting-rate-limit-signal", None
        if provider == "github":
            return "wait", "provider-throttled", now + 60
        return "block", "awaiting-rate-limit-signal", None
    if status == 403:
        return "block", "http-403", read_at
    if errors or not (200 <= status < 300 or status == 304):
        return "block", "graphql-errors" if errors else f"http-{status}", read_at
    if limits.exhausted:
        return (
            ("wait", "provider-throttled", limits.deadline)
            if limits.deadline is not None
            else ("block", "awaiting-rate-limit-signal", None)
        )
    if read_at is not None:
        return "wait", "poll-interval", read_at
    return "allow", "within-provider-limits", None


def decide(record: object) -> Result:
    if not isinstance(record, dict):
        raise InputError("record must be a JSON object")
    host = canonical_host(text(record.get("host"), "host"))
    hostname = host.split(":", 1)[0]
    actor = text(record.get("actor"), "actor").lower()
    bucket = text(record.get("bucket"), "bucket").lower()
    now = record.get("now")
    if type(now) is not int or now < 0:
        raise InputError("now must be integer UTC epoch seconds")
    headers = headers_from(record.get("headers"))
    pagination_input = record.get("pagination", {})
    if not isinstance(pagination_input, dict):
        raise InputError("pagination must be an object")
    provider = record.get("provider", pagination_input.get("provider"))
    if provider not in (None, "github", "gitlab"):
        raise InputError("provider must be github or gitlab")
    if provider is None:
        provider = (
            "github"
            if hostname in ("github.com", "api.github.com")
            else "gitlab"
            if hostname == "gitlab.com"
            else "unknown"
        )
    write_state = record.get("write_state", "none")
    if write_state not in ("none", "pending-readback", "reconciled"):
        raise InputError("invalid write_state")
    if provider == "github":
        resource = headers.get("x-ratelimit-resource")
    elif provider == "gitlab":
        resource = headers.get("ratelimit-name")
    else:
        resource = headers.get("x-ratelimit-resource") or headers.get("ratelimit-name")
    stream = (
        host,
        actor,
        (
            resource
            or ("graphql" if provider == "github" and bucket == "graphql" else "shared")
        ).lower(),
    )
    ref_denial = push_problem(record["push"]) if "push" in record else None
    pagination = (
        pagination_problem(pagination_input, host) if "pagination" in record else None
    )
    action, reason, resume_at = classify_response(record, headers, now, provider)
    if reason in (
        "abuse",
        "authentication",
        "policy",
        "http-403",
    ):
        return Result(
            decision=action, reason=reason, stream_key=stream, resume_at=resume_at
        )
    if ref_denial is not None:
        return Result(
            decision="block", reason=ref_denial, stream_key=stream, resume_at=resume_at
        )
    if reason == "awaiting-rate-limit-signal":
        return Result(
            decision=action, reason=reason, stream_key=stream, resume_at=resume_at
        )
    if write_state == "pending-readback":
        if action == "wait":
            return Result(
                decision=action, reason=reason, stream_key=stream, resume_at=resume_at
            )
        return Result(
            decision="reconcile",
            reason="write-outcome-uncertain",
            stream_key=stream,
            resume_at=resume_at,
        )
    if pagination is not None and (action == "allow" or reason == "poll-interval"):
        return Result(
            decision="block", reason=pagination, stream_key=stream, resume_at=resume_at
        )
    return Result(
        decision=action, reason=reason, stream_key=stream, resume_at=resume_at
    )


def self_check() -> int:
    base = {
        "host": "api.github.com",
        "actor": "Dev",
        "bucket": "core",
        "now": 1000,
        "status": 200,
        "headers": {},
        "write_state": "none",
    }
    cases = (
        (
            "missing quota headers share a host and actor bucket",
            {"bucket": "other"},
            (0, "allow", "within-provider-limits", None),
            ["api.github.com", "dev", "shared"],
        ),
        (
            "empty quota waits until the latest deadline",
            {
                "status": 403,
                "headers": {
                    "X-RateLimit-Remaining": "0",
                    "X-RateLimit-Reset": "1060",
                    "Retry-After": "10",
                    "X-Poll-Interval": "20",
                    "X-RateLimit-Resource": "core",
                },
            },
            (0, "wait", "provider-throttled", 1060),
            ["api.github.com", "dev", "core"],
        ),
        (
            "another GitHub resource is independent",
            {"bucket": "graphql", "headers": {"x-ratelimit-resource": "graphql"}},
            (0, "allow", "within-provider-limits", None),
            ["api.github.com", "dev", "graphql"],
        ),
        (
            "another provider is independent",
            {"host": "gitlab.com"},
            (0, "allow", "within-provider-limits", None),
            ["gitlab.com", "dev", "shared"],
        ),
        (
            "GitLab epoch reset is not a duration",
            {
                "host": "gitlab.com",
                "status": 429,
                "headers": {
                    "RateLimit-Remaining": "0",
                    "RateLimit-Reset": "1060",
                    "Retry-After": "1",
                },
            },
            (0, "wait", "provider-throttled", 1060),
            None,
        ),
        (
            "unexplained denial ignores positive quota",
            {
                "status": 403,
                "headers": {"X-RateLimit-Remaining": "90", "X-RateLimit-Limit": "100"},
            },
            (1, "block", "http-403", None),
            None,
        ),
        (
            "authentication supersedes pending receipt and throttling",
            {
                "status": 401,
                "write_state": "pending-readback",
                "headers": {"Retry-After": "1"},
            },
            (1, "block", "authentication", 1001),
            None,
        ),
        (
            "uncertain write requires destination read-back",
            {"status": 502, "write_state": "pending-readback"},
            (1, "reconcile", "write-outcome-uncertain", None),
            None,
        ),
        (
            "GraphQL errors prevent HTTP 200 success",
            {"bucket": "graphql", "graphql_errors": [{"message": "partial result"}]},
            (1, "block", "graphql-errors", None),
            None,
        ),
        (
            "force push is forbidden",
            {
                "push": {
                    "destination_ref": "refs/heads/feature",
                    "default_ref": "main",
                    "protected": False,
                    "force": True,
                }
            },
            (1, "block", "force-push-forbidden", None),
            None,
        ),
        (
            "unknown destination policy is forbidden",
            {"push": {"destination_ref": "refs/heads/feature"}},
            (1, "block", "unknown-destination-policy", None),
            None,
        ),
        (
            "non-branch ref is forbidden",
            {
                "push": {
                    "destination_ref": "refs/tags/v3.0.0",
                    "default_ref": "main",
                    "protected": False,
                }
            },
            (1, "block", "not-a-branch-ref", None),
            None,
        ),
        (
            "protected full ref is denied",
            {
                "push": {
                    "destination_ref": "refs/heads/feature",
                    "default_ref": "main",
                    "protected": True,
                }
            },
            (1, "block", "protected-ref", None),
            None,
        ),
        (
            "unqualified default matches full ref",
            {
                "push": {
                    "destination_ref": "main",
                    "default_ref": "refs/heads/main",
                    "protected": False,
                }
            },
            (1, "block", "default-ref", None),
            None,
        ),
        (
            "missing continuation blocks pagination",
            {"pagination": {"provider": "github", "hasNextPage": True}},
            (1, "block", "pagination-missing-continuation", None),
            None,
        ),
        (
            "wrong origin cannot borrow host text",
            {
                "pagination": {
                    "next_page": "https://api.github.com.evil.invalid/?host=api.github.com"
                }
            },
            (1, "block", "pagination-invalid-link", None),
            None,
        ),
        (
            "explicit terminal page needs no count",
            {"host": "gitlab.com", "pagination": {"next_page": ""}},
            (0, "allow", "within-provider-limits", None),
            None,
        ),
        (
            "renamed actor changes only its stream",
            {"actor": "Renamed"},
            (0, "allow", "within-provider-limits", None),
            ["api.github.com", "renamed", "shared"],
        ),
        (
            "403 with an invalid retry header is forbidden",
            {"status": 403, "headers": {"Retry-After": "invalid"}},
            (1, "block", "http-403", None),
            None,
        ),
        (
            "HTTP 200 GraphQL exhausted quota waits",
            {
                "bucket": "graphql",
                "graphql_errors": [{"message": "exhausted quota"}],
                "headers": {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "1060"},
            },
            (0, "wait", "provider-throttled", 1060),
            None,
        ),
        (
            "pending receipt survives host throttling",
            {
                "status": 429,
                "write_state": "pending-readback",
                "headers": {"Retry-After": "20"},
            },
            (0, "wait", "provider-throttled", 1020),
            None,
        ),
        (
            "repeated GraphQL cursor blocks",
            {
                "pagination": {
                    "provider": "github",
                    "hasNextPage": True,
                    "endCursor": "cursor-1",
                    "seen": ["cursor-1"],
                }
            },
            (1, "block", "pagination-repeated", None),
            None,
        ),
        (
            "visited URL repeated with case, trailing dot and default port blocks",
            {
                "pagination": {
                    "next_page": "https://API.GITHUB.COM.:443/page2?cursor=AbC",
                    "seen": ["https://api.github.com/page2?cursor=AbC"],
                }
            },
            (1, "block", "pagination-repeated", None),
            None,
        ),
        (
            "malformed HTTP status rejects booleans",
            {"status": True},
            (2, "block", "malformed-input", None),
            None,
        ),
        (
            "valid GitLab continuation works without count headers",
            {
                "host": "gitlab.com",
                "pagination": {
                    "next_page": "https://gitlab.com/api/v4/projects?page=2"
                },
            },
            (0, "allow", "within-provider-limits", None),
            None,
        ),
        (
            "custom port host accepts trailing-dot link on same custom port",
            {
                "host": "git.example.com:8443",
                "pagination": {
                    "next_page": (
                        "https://git.example.com.:8443"
                        "/api/v4/projects?page=2"
                    )
                },
            },
            (0, "allow", "within-provider-limits", None),
            ["git.example.com:8443", "dev", "shared"],
        ),
        (
            "default 443 port, trailing dot and uppercase canonicalize host and link",
            {
                "host": "API.GitHub.COM.:443",
                "pagination": {
                    "next_page": "https://API.GITHUB.COM.:443/page2"
                },
            },
            (0, "allow", "within-provider-limits", None),
            ["api.github.com", "dev", "shared"],
        ),
        (
            "custom-port host rejects no-port link",
            {
                "host": "git.example.com:8443",
                "pagination": {
                    "next_page": "https://git.example.com/api/v4/projects?page=2"
                },
            },
            (1, "block", "pagination-invalid-link", None),
            ["git.example.com:8443", "dev", "shared"],
        ),
        (
            "default host rejects 8443 link",
            {
                "pagination": {
                    "next_page": "https://api.github.com:8443/page2"
                }
            },
            (1, "block", "pagination-invalid-link", None),
            None,
        ),
        (
            "userinfo link is rejected",
            {
                "pagination": {
                    "next_page": "https://user@api.github.com/page2"
                }
            },
            (1, "block", "pagination-invalid-link", None),
            None,
        ),
        (
            "plain http link is rejected",
            {
                "pagination": {
                    "next_page": "http://api.github.com/page2"
                }
            },
            (1, "block", "pagination-invalid-link", None),
            None,
        ),
        (
            "99999 link port is rejected",
            {
                "pagination": {
                    "next_page": "https://api.github.com:99999/page2"
                }
            },
            (1, "block", "pagination-invalid-link", None),
            None,
        ),
        (
            "empty-label link is rejected",
            {
                "pagination": {
                    "next_page": "https://api..github.com/page2"
                }
            },
            (1, "block", "pagination-invalid-link", None),
            None,
        ),
        (
            "scheme host is malformed",
            {"host": "https://api.github.com"},
            (2, "block", "malformed-input", None),
            None,
        ),
        (
            "empty-label host is malformed",
            {"host": "api..github.com"},
            (2, "block", "malformed-input", None),
            None,
        ),
        (
            "65536 host port is malformed",
            {"host": "api.github.com:65536"},
            (2, "block", "malformed-input", None),
            None,
        ),
        (
            "userinfo host is malformed",
            {"host": "user@api.github.com"},
            (2, "block", "malformed-input", None),
            None,
        ),
        (
            "GitHub 429 with reset and no remaining waits to reset",
            {
                "status": 429,
                "headers": {
                    "X-RateLimit-Reset": "1120",
                    "X-RateLimit-Resource": "core",
                },
            },
            (0, "wait", "provider-throttled", 1120),
            ["api.github.com", "dev", "core"],
        ),
        (
            "GitLab 429 with reset and no remaining waits to reset",
            {
                "host": "gitlab.com",
                "status": 429,
                "headers": {"RateLimit-Reset": "1120"},
            },
            (0, "wait", "provider-throttled", 1120),
            None,
        ),
        (
            "GitHub 429 with remaining zero and no deadline blocks awaiting signal",
            {
                "status": 429,
                "headers": {"X-RateLimit-Remaining": "0"},
            },
            (1, "block", "awaiting-rate-limit-signal", None),
            None,
        ),
        (
            "GitHub 429 with no headers waits sixty seconds",
            {"status": 429, "headers": {}},
            (0, "wait", "provider-throttled", 1060),
            None,
        ),
        (
            "successful 200 with remaining zero and no deadline blocks awaiting signal",
            {
                "status": 200,
                "headers": {"X-RateLimit-Remaining": "0"},
            },
            (1, "block", "awaiting-rate-limit-signal", None),
            None,
        ),
        (
            "successful response Retry-After 10 plus poll interval 30 waits to 1030",
            {
                "status": 200,
                "headers": {"Retry-After": "10", "X-Poll-Interval": "30"},
            },
            (0, "wait", "poll-interval", 1030),
            None,
        ),
        (
            "successful response Retry-After 45 plus poll interval 10 waits to 1045",
            {
                "status": 200,
                "headers": {"Retry-After": "45", "X-Poll-Interval": "10"},
            },
            (0, "wait", "poll-interval", 1045),
            None,
        ),
        (
            "pending-readback waits poll-interval before reconciliation",
            {
                "write_state": "pending-readback",
                "headers": {"Retry-After": "10", "X-Poll-Interval": "25"},
            },
            (0, "wait", "poll-interval", 1025),
            None,
        ),
        (
            "pending-readback 429 waits provider-throttled to greatest deadline",
            {
                "status": 429,
                "write_state": "pending-readback",
                "headers": {
                    "X-RateLimit-Remaining": "0",
                    "X-RateLimit-Reset": "1120",
                    "Retry-After": "10",
                    "X-Poll-Interval": "30",
                },
            },
            (0, "wait", "provider-throttled", 1120),
            None,
        ),
        (
            "force push under poll interval and Retry-After remains blocked",
            {
                "headers": {"X-Poll-Interval": "20", "Retry-After": "5"},
                "push": {
                    "destination_ref": "refs/heads/feature",
                    "default_ref": "main",
                    "protected": False,
                    "force": True,
                },
            },
            (1, "block", "force-push-forbidden", 1020),
            None,
        ),
        (
            "force push under 429 throttling remains blocked at greatest deadline",
            {
                "status": 429,
                "headers": {
                    "X-RateLimit-Reset": "1120",
                    "Retry-After": "20",
                },
                "push": {
                    "destination_ref": "refs/heads/feature",
                    "default_ref": "main",
                    "protected": False,
                    "force": True,
                },
            },
            (1, "block", "force-push-forbidden", 1120),
            None,
        ),
        (
            "401 pending-readback remains blocked authentication at read deadline",
            {
                "status": 401,
                "write_state": "pending-readback",
                "headers": {"Retry-After": "10", "X-Poll-Interval": "30"},
            },
            (1, "block", "authentication", 1030),
            None,
        ),
        (
            "GraphQL errors under poll interval remain blocked at read deadline",
            {
                "bucket": "graphql",
                "graphql_errors": [{"message": "partial result"}],
                "headers": {"X-Poll-Interval": "20"},
            },
            (1, "block", "graphql-errors", 1020),
            None,
        ),
        (
            "unexplained 403 under poll interval remains blocked at read deadline",
            {
                "status": 403,
                "headers": {"X-Poll-Interval": "20"},
            },
            (1, "block", "http-403", 1020),
            None,
        ),
        (
            "GitHub 429 with remaining 90 ignores reset for secondary minute",
            {
                "status": 429,
                "headers": {
                    "X-RateLimit-Remaining": "90",
                    "X-RateLimit-Reset": "1005",
                    "X-RateLimit-Resource": "core",
                },
            },
            (0, "wait", "provider-throttled", 1060),
            ["api.github.com", "dev", "core"],
        ),
        (
            "invalid pagination blocks successful poll-delayed page at read deadline",
            {
                "headers": {"Retry-After": "10", "X-Poll-Interval": "30"},
                "pagination": {"provider": "github", "hasNextPage": True},
            },
            (1, "block", "pagination-missing-continuation", 1030),
            None,
        ),
    )
    for name, supplied, expected, key in cases:
        proc = subprocess.run(
            [sys.executable, __file__],
            input=json.dumps(base | supplied),
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
        observed = json.loads(proc.stdout)
        actual = (
            proc.returncode,
            observed["decision"],
            observed["reason"],
            observed["resume_at"],
        )
        if actual != expected or (key is not None and observed["stream_key"] != key):
            print(
                f"FAIL: {name}: exit {proc.returncode}, {proc.stdout.strip()}",
                file=sys.stderr,
            )
            return 1
        print(f"PASS: {name}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Decide whether to proceed, wait, read back, or block. No network I/O."
    )
    parser.add_argument(
        "--self-check", action="store_true", help="run offline decision controls"
    )
    if parser.parse_args().self_check:
        return self_check()
    try:
        result = decide(json.load(sys.stdin))
    except (InputError, ValueError, RecursionError) as error:
        print(f"provider_pacing: {error}", file=sys.stderr)
        print(
            json.dumps(
                Result(
                    decision="block",
                    reason="malformed-input",
                    stream_key=None,
                    resume_at=None,
                )
            )
        )
        return 2
    print(json.dumps(result))
    return int(result["decision"] in ("block", "reconcile"))


if __name__ == "__main__":
    sys.exit(main())
