"""servicebus connector — receiveMessages."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.servicebus import client


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("servicebus", input["servicebus_alias"])
    return client.receive_messages(config, input["queue"], max_messages=input.get("max_messages", 10), max_wait_time=input.get("max_wait_time", 5))
