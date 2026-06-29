"""Shared client for the `servicebus` connector (azure-servicebus)."""
from __future__ import annotations

import json
from typing import Any

from azure.servicebus import ServiceBusClient, ServiceBusMessage


def send_message(config, queue, body):
    payload = body if isinstance(body, str) else json.dumps(body)
    with ServiceBusClient.from_connection_string(config["connection_string"]) as sb:
        with sb.get_queue_sender(queue_name=queue) as sender:
            sender.send_messages(ServiceBusMessage(payload))
    return {"queue": queue, "ok": True}


def receive_messages(config, queue, max_messages=10, max_wait_time=5):
    out = []
    with ServiceBusClient.from_connection_string(config["connection_string"]) as sb:
        with sb.get_queue_receiver(queue_name=queue, max_wait_time=int(max_wait_time)) as receiver:
            for msg in receiver.receive_messages(max_message_count=int(max_messages),
                                                 max_wait_time=int(max_wait_time)):
                raw = str(msg)
                try:
                    value = json.loads(raw)
                except Exception:  # noqa: BLE001
                    value = raw
                out.append({"body": value, "message_id": msg.message_id})
                receiver.complete_message(msg)
    return {"messages": out, "count": len(out)}


def test_connection(config: dict[str, Any]) -> dict[str, Any]:
    try:
        ServiceBusClient.from_connection_string(config["connection_string"]).close()
        return {"ok": True}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc)}
