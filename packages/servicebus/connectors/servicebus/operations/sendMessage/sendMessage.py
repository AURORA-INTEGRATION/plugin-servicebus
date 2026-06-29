"""servicebus connector — sendMessage."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.servicebus import client


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("servicebus", input["servicebus_alias"])
    return client.send_message(config, input["queue"], input["body"])
