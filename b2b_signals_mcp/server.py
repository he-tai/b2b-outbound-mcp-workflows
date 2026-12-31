#!/usr/bin/env python3
"""Minimal zero-dependency MCP stdio server for B2B Outbound Signal Monitors."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

PROTOCOL_VERSION = "2024-11-05"

TOOLS: list[dict[str, Any]] = [
    {
        "name": "monitor_shopify_competitor_churn",
        "description": (
            "Monitor 1-star and 2-star churn reviews on Shopify App Store competitors, "
            "deduplicate across daily runs, and resolve reviewer names into verified live "
            "Shopify storefront domains and public merchant contact emails."
        ),
        "actor": "tai-01~shopify-app-churn-leads-scraper",
        "inputSchema": {
            "type": "object",
            "properties": {
                "apps": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Shopify App Store slugs or URLs (e.g. ['klaviyo-email-marketing', 'gorgias']).",
                },
                "ratings": {
                    "type": "array",
                    "items": {"type": "integer"},
                    "default": [1, 2],
                    "description": "Star ratings to capture (1 and 2 for high-intent churn).",
                },
                "maxReviewsPerApp": {
                    "type": "integer",
                    "default": 20,
                    "description": "Maximum new churn reviews per app.",
                },
                "enrichMerchantLeads": {
                    "type": "boolean",
                    "default": True,
                    "description": "Resolve reviewer store names to live Shopify domains and contact emails.",
                },
                "deduplicateAcrossRuns": {
                    "type": "boolean",
                    "default": True,
                    "description": "Skip reviews already returned in previous runs ($0 duplicate event fee).",
                },
                "webhookUrl": {
                    "type": "string",
                    "description": "Optional Slack, Discord, Feishu/Lark, or n8n/Clay webhook URL.",
                },
            },
            "required": ["apps"],
        },
    },
    {
        "name": "monitor_sec_form_d_funded_startups",
        "description": (
            "Fetch newly funded US operating startups from daily SEC EDGAR Form D venture filings "
            "(weeks before Crunchbase), excluding hedge funds/REITs, with CEOs/founders, phone, "
            "amount raised, and live company website enrichment."
        ),
        "actor": "tai-01~sec-form-d-funded-startups-scraper",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "default": "AI OR Software OR Health",
                    "description": "SEC EDGAR full-text keyword query.",
                },
                "daysBack": {
                    "type": "integer",
                    "default": 7,
                    "description": "Lookback window in days (1 for daily monitors).",
                },
                "maxItems": {
                    "type": "integer",
                    "default": 25,
                    "description": "Maximum funded startups to return.",
                },
                "minAmountSoldUsd": {
                    "type": "integer",
                    "default": 250000,
                    "description": "Minimum capital already sold in USD.",
                },
                "excludeFundsAndRealEstate": {
                    "type": "boolean",
                    "default": True,
                    "description": "Filter out pooled investment funds, LP feeder vehicles, and real estate syndicates.",
                },
                "excludeAmendments": {
                    "type": "boolean",
                    "default": False,
                    "description": "Skip Form D/A amendment filings and emit only brand-new first-time venture rounds.",
                },
                "enrichCompanyWebsite": {
                    "type": "boolean",
                    "default": True,
                    "description": "Probe and verify live startup website (.com, .ai, .io, .co).",
                },
                "deduplicateAcrossRuns": {
                    "type": "boolean",
                    "default": True,
                    "description": "Skip SEC accession numbers already emitted in previous runs.",
                },
            },
        },
    },
    {
        "name": "validate_us_phone_tcpa_carrier",
        "description": (
            "Validate US/Canada NANP phone numbers using thousand-block carrier/OCN data, "
            "classify Mobile vs. Landline vs. Cloud-VoIP (Twilio/Bandwidth/Sinch), and check "
            "real-time Federal (8am-9pm) + strict State Mini-TCPA (FL/OK/WA/MD/CT 8am-8pm) quiet hours."
        ),
        "actor": "tai-01~us-phone-carrier-voip-tcpa-validator",
        "inputSchema": {
            "type": "object",
            "properties": {
                "phoneNumbers": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of US/CA phone numbers to validate (e.g. ['+14158904000', '+13053714000']).",
                },
                "defaultCountry": {
                    "type": "string",
                    "default": "US",
                    "description": "Fallback ISO-2 country code for numbers without international prefix.",
                },
                "onlyMobile": {
                    "type": "boolean",
                    "default": False,
                    "description": "Filter output to include only clean mobile/cellular numbers suitable for SMS.",
                },
            },
            "required": ["phoneNumbers"],
        },
    },
    {
        "name": "find_active_podcast_host_emails",
        "description": (
            "Find active podcasts by niche keyword on Apple Podcasts & RSS, filter out inactive "
            "'podfaded' shows, and extract verified host/producer emails plus current show-notes sponsors."
        ),
        "actor": "tai-01~podcast-host-email-sponsor-scraper",
        "inputSchema": {
            "type": "object",
            "properties": {
                "keywords": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Niche topic keywords to search (e.g. ['B2B SaaS', 'AI founders', 'ecommerce growth']).",
                },
                "country": {
                    "type": "string",
                    "default": "US",
                    "description": "Two-letter Apple Podcasts country store code (e.g. 'US', 'GB', 'CA').",
                },
                "activeWithinDays": {
                    "type": "integer",
                    "default": 60,
                    "description": "Only return active podcasts that published an episode within the last N days.",
                },
                "minEpisodes": {
                    "type": "integer",
                    "default": 5,
                    "description": "Minimum total episode count to filter out abandoned test shows.",
                },
                "maxPodcasts": {
                    "type": "integer",
                    "default": 25,
                    "description": "Maximum number of matching podcasts to extract.",
                },
                "onlyWithEmail": {
                    "type": "boolean",
                    "default": True,
                    "description": "Return only shows where a verified direct host/producer email was extracted.",
                },
                "directUrls": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional direct Apple Podcasts show URLs or RSS feed XML URLs to enrich.",
                },
                "deduplicateAcrossRuns": {
                    "type": "boolean",
                    "default": False,
                    "description": "Skip podcasts already emitted in previous scheduled runs ($0 duplicate event fee).",
                },
            },
            "required": ["keywords"],
        },
    },
    {
        "name": "scrape_chrome_extension_developer_leads",
        "description": (
            "Extract Chrome Web Store extension active user counts, EU/DSA trader & developer "
            "support emails, legal entities, Manifest V3 permissions, abandon signals, and churn reviews."
        ),
        "actor": "tai-01~chrome-web-store-developer-leads-reviews",
        "inputSchema": {
            "type": "object",
            "properties": {
                "searchQueries": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Chrome Web Store search keywords (e.g. ['linkedin crm', 'shopify', 'screen recorder']).",
                },
                "extensions": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional specific Chrome Web Store URLs or 32-character extension IDs.",
                },
                "minActiveUsers": {
                    "type": "integer",
                    "default": 1000,
                    "description": "Minimum active Chrome user count filter for traction or M&A scouting.",
                },
                "maxExtensions": {
                    "type": "integer",
                    "default": 20,
                    "description": "Maximum number of Chrome extensions to scrape.",
                },
                "includeReviews": {
                    "type": "boolean",
                    "default": True,
                    "description": "Extract structured recent user reviews and churn signals alongside each extension.",
                },
                "onlyAbandonedOrLowRated": {
                    "type": "boolean",
                    "default": False,
                    "description": "Keep only stale (365+ days unupdated) or low-rated (<= 4.0 star) extensions for M&A/gap scouting.",
                },
                "deduplicateAcrossRuns": {
                    "type": "boolean",
                    "default": False,
                    "description": "Skip Chrome extensions already returned in previous scheduled runs.",
                },
            },
            "required": ["searchQueries"],
        },
    },
]

TOOL_BY_NAME = {t["name"]: t for t in TOOLS}


def call_apify_actor(actor_slug: str, payload: dict[str, Any], token: str) -> str:
    url = (
        f"https://api.apify.com/v2/acts/{urllib.parse.quote(actor_slug, safe='~')}"
        f"/run-sync-get-dataset-items?token={urllib.parse.quote(token)}&format=json"
    )
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json", "User-Agent": "b2b-outbound-mcp/1.0"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=290) as resp:
        raw = resp.read().decode("utf-8", errors="replace")
    return raw


def handle_request(msg: dict[str, Any]) -> dict[str, Any] | None:
    method = msg.get("method", "")
    req_id = msg.get("id")
    if req_id is None:
        return None  # JSON-RPC notification

    if method == "initialize":
        client_ver = (msg.get("params") or {}).get("protocolVersion") or PROTOCOL_VERSION
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": client_ver,
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "b2b-outbound-mcp-workflows", "version": "1.0.0"},
            },
        }

    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}

    if method == "tools/list":
        public_tools = [
            {"name": t["name"], "description": t["description"], "inputSchema": t["inputSchema"]}
            for t in TOOLS
        ]
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": public_tools}}

    if method == "tools/call":
        params = msg.get("params") or {}
        name = params.get("name", "")
        arguments = params.get("arguments") or {}
        tool = TOOL_BY_NAME.get(name)
        if not tool:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32602, "message": f"Unknown tool: {name}"},
            }
        token = os.environ.get("APIFY_TOKEN") or os.environ.get("APIFY_API_TOKEN") or ""
        if not token:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "isError": True,
                    "content": [
                        {
                            "type": "text",
                            "text": (
                                "Missing APIFY_TOKEN environment variable. Get a free API token at "
                                "https://console.apify.com/settings/integrations and set APIFY_TOKEN."
                            ),
                        }
                    ],
                },
            }
        try:
            output = call_apify_actor(tool["actor"], arguments, token)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": output}]},
            }
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")[:500]
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "isError": True,
                    "content": [{"type": "text", "text": f"Apify HTTP {exc.code}: {detail}"}],
                },
            }
        except Exception as exc:  # noqa: BLE001
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "isError": True,
                    "content": [{"type": "text", "text": f"Tool execution failed: {exc}"}],
                },
            }

    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def main() -> None:
    stdin = sys.stdin.buffer
    stdout = sys.stdout.buffer
    while True:
        line = stdin.readline()
        if not line:
            break
        stripped = line.strip()
        if not stripped:
            continue
        use_framing = False
        if stripped.lower().startswith(b"content-length:"):
            use_framing = True
            length = int(stripped.split(b":", 1)[1].strip())
            while True:
                hdr = stdin.readline()
                if not hdr or hdr in (b"\r\n", b"\n"):
                    break
            raw = stdin.read(length)
        else:
            raw = stripped
        try:
            msg = json.loads(raw.decode("utf-8"))
        except json.JSONDecodeError:
            continue
        resp = handle_request(msg)
        if resp is not None:
            encoded = json.dumps(resp, separators=(",", ":")).encode("utf-8")
            if use_framing:
                stdout.write(f"Content-Length: {len(encoded)}\r\n\r\n".encode("ascii") + encoded)
            else:
                stdout.write(encoded + b"\n")
            stdout.flush()


if __name__ == "__main__":
    main()
