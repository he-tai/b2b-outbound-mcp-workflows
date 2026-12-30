#!/usr/bin/env python3
"""Runnable self-check for the stdlib MCP stdio server (no external network required)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    env = {k: v for k, v in os.environ.items() if k not in ("APIFY_TOKEN", "APIFY_API_TOKEN")}
    env["PYTHONPATH"] = str(ROOT)
    proc = subprocess.Popen(
        [sys.executable, "-m", "b2b_signals_mcp.server"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=env,
        text=True,
    )
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05"}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "validate_us_phone_tcpa_carrier", "arguments": {"phoneNumbers": ["+14155550199"]}},
        },
    ]
    payload = "\n".join(json.dumps(r) for r in requests) + "\n"
    out, err = proc.communicate(payload, timeout=10)
    assert proc.returncode == 0, f"Non-zero exit: {err}"
    lines = [json.loads(line) for line in out.strip().splitlines()]
    assert len(lines) == 3, f"Expected 3 responses (notification skipped), got {len(lines)}"
    assert lines[0]["result"]["serverInfo"]["name"] == "b2b-outbound-mcp-workflows"
    tools = lines[1]["result"]["tools"]
    assert len(tools) == 5, f"Expected 5 MCP tools, got {len(tools)}"
    assert lines[2]["result"]["isError"] is True
    assert "APIFY_TOKEN" in lines[2]["result"]["content"][0]["text"]
    print("MCP stdio server self-check passed (5 tools discovered, missing-token guard ok).")


if __name__ == "__main__":
    main()
