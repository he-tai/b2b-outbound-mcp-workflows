# B2B Outbound Signal Monitors — MCP Server, n8n Workflows & Clay Recipes

<!-- mcp-name: io.github.he-tai/b2b-outbound-mcp-workflows -->

[![PyPI](https://img.shields.io/pypi/v/b2b-outbound-mcp-workflows.svg)](https://pypi.org/project/b2b-outbound-mcp-workflows/)
[![Glama MCP Score](https://glama.ai/mcp/servers/he-tai/b2b-outbound-mcp-workflows/badges/score.svg)](https://glama.ai/mcp/servers/he-tai/b2b-outbound-mcp-workflows)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Production-grade, zero-dependency **Python MCP Server (`stdio` + remote HTTP)**, **n8n Workflows**, and **Clay HTTP API Recipes** for daily B2B buying-signal monitoring and outbound TCPA compliance.

Instead of scraping static directory dumps, these tools track **daily high-intent trigger events** (competitors getting 1-star reviews today, US startups filing SEC Form D venture rounds today, TCPA quiet-hours compliance before AI voice dialing) with **built-in cross-run deduplication (`$0` event charges on quiet days)**.

---

## Verified Real Output Samples (`samples/`)

Inspect real, sanitized production outputs before running a single query:
- **[`samples/sec_form_d_newly_funded_ai_startups_dec2026.json`](samples/sec_form_d_newly_funded_ai_startups_dec2026.json)** — 7 real US AI & Software venture rounds (`$600K` to `$200M`, filed Dec 16–23, 2026) with hedge funds excluded and live `.ai`/`.com` domains enriched.
- **[`samples/shopify_competitor_1star_churn_leads_dec2026.json`](samples/shopify_competitor_1star_churn_leads_dec2026.json)** — Real 1-star Shopify App Store churn reviews (including 2-to-7-year power merchants churning over 3x price hikes) with storefront contact email resolution.
- **[`samples/us_phone_tcpa_carrier_validation_sample.json`](samples/us_phone_tcpa_carrier_validation_sample.json)** — Thousand-block NANP carrier/OCN lookup illustrating a Miami `(305)` mobile blocked at `20:30 EST` under Florida's `8am–8pm` Mini-TCPA vs. a San Francisco `(415)` Bandwidth Cloud-VoIP DID.

---

## Live Tools Included

| Signal / Workflow | Apify Store Actor | Key Differentiator |
| :--- | :--- | :--- |
| **1. Competitor Churn Leads (Shopify)** | [`tai-01/shopify-app-churn-leads-scraper`](https://apify.com/tai-01/shopify-app-churn-leads-scraper) | Monitors 1–2★ Shopify App Store reviews, deduplicates across daily runs, and auto-resolves reviewer names to **verified live Shopify domains + contact emails** + Slack/n8n webhook alerts. |
| **2. Newly Funded US Startups (SEC Form D)** | [`tai-01/sec-form-d-funded-startups-scraper`](https://apify.com/tai-01/sec-form-d-funded-startups-scraper) | Extracts daily SEC EDGAR Form D venture rounds **weeks before Crunchbase**, filters out hedge funds/REITs, extracts founders/CEOs + direct phone + raise amount, and enriches live `.com`/`.ai` domains. |
| **3. US/CA Phone Carrier, VoIP & State Mini-TCPA Validator** | [`tai-01/us-phone-carrier-voip-tcpa-validator`](https://apify.com/tai-01/us-phone-carrier-voip-tcpa-validator) | Thousand-block NANP carrier/OCN, Mobile vs. Cloud-VoIP burner check, and real-time Federal (`8am–9pm`) + Strict State Mini-TCPA (`FL/OK/WA/MD/CT 8am–8pm`) quiet-hours check for Vapi/Retell/Twilio agents. |
| **4. Active Podcast Host Emails & Sponsors** | [`tai-01/podcast-host-email-sponsor-scraper`](https://apify.com/tai-01/podcast-host-email-sponsor-scraper) | Filters out inactive "podfaded" shows and extracts verified `<itunes:email>` + website host contacts and current show-notes sponsors. |
| **5. Chrome Web Store Developer & M&A Leads** | [`tai-01/chrome-web-store-developer-leads-reviews`](https://apify.com/tai-01/chrome-web-store-developer-leads-reviews) | Extracts exact active Chrome user counts, EU/DSA trader & developer support emails, legal entities, Manifest V3 permissions, abandon signals, and churn reviews. |

---

## 1-Minute Setup for AI Agents (Claude Desktop, Cursor, Windsurf, Cline)

### Option A: Local `stdio` Python MCP Server (Zero Third-Party Dependencies)

```json
{
  "mcpServers": {
    "b2b-signal-monitors": {
      "command": "uvx",
      "args": ["--from", "b2b-outbound-mcp-workflows", "b2b-outbound-mcp"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

### Option B: Zero-Install Remote HTTP MCP

Add [`mcp-configs/claude_desktop_config.json`](mcp-configs/claude_desktop_config.json) to your MCP client configuration (replace `YOUR_APIFY_API_TOKEN` with a free token from [Apify Console → Integrations](https://console.apify.com/settings/integrations)):

```json
{
  "mcpServers": {
    "b2b-signal-monitors": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=tai-01/shopify-app-churn-leads-scraper,tai-01/sec-form-d-funded-startups-scraper,tai-01/us-phone-carrier-voip-tcpa-validator,tai-01/podcast-host-email-sponsor-scraper,tai-01/chrome-web-store-developer-leads-reviews",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

**Example prompts you can run immediately in Claude or Cursor:**
- *"Check newest 1-star and 2-star reviews on `klaviyo-email-marketing` and `gorgias`, enrich their live Shopify store domains and emails, and draft personalized migration outreach for any store using the app 1+ year."*
- *"Find AI or Software startups that filed an SEC Form D round over $1M in the last 7 days, validate their HQ phone numbers for TCPA calling hours right now, and list their CEOs and websites."*

---

## Ready-to-Import n8n Workflows (`n8n-workflows/`)

1. **[`shopify-competitor-churn-to-slack-and-crm.json`](n8n-workflows/shopify-competitor-churn-to-slack-and-crm.json)**
   - Runs every morning at 08:00 -> triggers `tai-01/shopify-app-churn-leads-scraper` with `deduplicateAcrossRuns: true` -> filters verified Shopify storefronts with public emails -> pushes actionable churn alerts to Slack / CRM.
2. **[`sec-form-d-newly-funded-startups-tcpa-outbound.json`](n8n-workflows/sec-form-d-newly-funded-startups-tcpa-outbound.json)**
   - Runs every weekday at 09:00 -> pulls newly funded operating startups from SEC Form D (`deduplicateAcrossRuns: true`) -> pipes executive phone numbers through `tai-01/us-phone-carrier-voip-tcpa-validator` -> routes compliant mobile/landline leads in legal local calling windows to Voice/SDR outreach and email-only leads to cold email sequences.

---

## Clay HTTP API Enrichment Recipes (`clay-recipes/`)

See **[`clay-recipes/CLAY_HTTP_API_SETUP.md`](clay-recipes/CLAY_HTTP_API_SETUP.md)** for copy-paste synchronous `run-sync-get-dataset-items` endpoints and JSON bodies for Clay tables (85% cheaper than per-dip phone carrier & storefront enrichment providers).

---

## License

MIT
