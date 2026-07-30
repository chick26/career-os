#!/usr/bin/env python3
from __future__ import annotations

import json
import sys


for raw_line in sys.stdin:
    try:
        event = json.loads(raw_line)
    except json.JSONDecodeError:
        continue
    if event.get("type") != "item.completed":
        continue
    item = event.get("item") or {}
    if item.get("type") != "agent_message":
        continue
    message = " ".join(str(item.get("text", "")).split())
    if not message or message.startswith("[Application]"):
        continue
    print(f"• {message[:320]}", flush=True)
