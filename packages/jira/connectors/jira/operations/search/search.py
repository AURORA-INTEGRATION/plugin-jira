"""jira connector — search."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.jira.client import request


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("jira", input["jira_alias"])
    return request(config, "GET", "search", params={"jql": input["jql"], "maxResults": input.get("max_results", 50)})
