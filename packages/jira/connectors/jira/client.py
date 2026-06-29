"""Shared client for the `jira` connector (Jira Cloud REST v3, Basic auth)."""
from __future__ import annotations

from typing import Any

import httpx


def request(config: dict[str, Any], method: str, path: str,
            json_body: dict | None = None, params: dict | None = None) -> dict[str, Any]:
    base = (config.get("base_url") or "").rstrip("/")
    url = f"{base}/rest/api/3/{path.lstrip('/')}"
    auth = (config.get("email", ""), config.get("api_token", ""))
    with httpx.Client(timeout=30) as client:
        resp = client.request(method.upper(), url, auth=auth,
                              headers={"Accept": "application/json"}, json=json_body, params=params)
    try:
        body = resp.json() if resp.content else None
    except ValueError:
        body = resp.text
    return {"status_code": resp.status_code, "body": body}


def test_connection(config: dict[str, Any]) -> dict[str, Any]:
    r = request(config, "GET", "myself")
    return {"ok": r["status_code"] < 400, "status_code": r["status_code"]}
