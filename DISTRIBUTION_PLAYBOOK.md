# External Buyer Distribution Playbook (Zero-Fluff, High-Intent Channels)

Apify Store internal search indexing takes days to weeks for brand-new Actors. Do not wait passively or grind lottery leaderboards — push directly into the workflow directories where B2B RevOps engineers, outbound agencies, and AI agent builders actively search for data tools.

---

## Channel 1: MCP Directories (AI Agent & Claude/Cursor Users)

Every Apify Actor is automatically exposed as an HTTP MCP tool via `https://mcp.apify.com/?actors=...`.

### 1. `punkpeye/awesome-mcp-servers` (GitHub PR — 80k+ stars)
First register `https://github.com/he-tai/b2b-outbound-mcp-workflows` on `https://glama.ai/mcp/servers` (required by `awesome-mcp-servers` backlink rule — `glama.json`, `Dockerfile`, and the Glama README badge are already baked into this repo).

Add a 1-line entry under **`### 🎯 Customer Data Platforms`** in strict alphabetical order:

```markdown
- [he-tai/b2b-outbound-mcp-workflows](https://github.com/he-tai/b2b-outbound-mcp-workflows) 🐍 ☁️ - Daily B2B buying-signal monitors and outbound compliance tools: Shopify competitor 1–2★ churn leads with storefront email resolution, daily SEC Form D newly funded US startups, US/CA NANP carrier + State Mini-TCPA quiet-hours validator, active podcast host emails, and Chrome Web Store developer leads.
```

**PR Title:**
`Add b2b-outbound-mcp-workflows (Shopify churn, SEC Form D startups & TCPA validator)`

### 2. Instant MCP Registry Submissions (2 minutes each)
Submit `https://github.com/he-tai/b2b-outbound-mcp-workflows` to:
- **Glama MCP Directory**: `https://glama.ai/mcp/servers` -> *Submit Server*
- **MCP.so**: `https://mcp.so/submit`
- **PulseMCP**: `https://www.pulsemcp.com/submit`

---

## Channel 2: n8n & Clay Workflow Ecosystems (Highest Recurring B2B Spend)

Single scrapes earn pennies; **scheduled weekday workflows** (`CRON 0 8 * * 1-5`) run 22 times/month per customer and compound monthly recurring revenue.

1. **n8n Creator / Community Workflows (`https://n8n.io/creators`)**
   - Upload the two verified JSON templates in [`n8n-workflows/`](n8n-workflows/):
     - `shopify-competitor-churn-to-slack-and-crm.json`
     - `sec-form-d-newly-funded-startups-tcpa-outbound.json`
   - Highlight in the description: **"Uses built-in `deduplicateAcrossRuns: true` so quiet days cost $0 in duplicate event fees."**

2. **Clay Community / Outbound Agencies**
   - Share [`clay-recipes/CLAY_HTTP_API_SETUP.md`](clay-recipes/CLAY_HTTP_API_SETUP.md) in Clay Slack (`#workflows` / `#api-integrations`) and outbound RevOps communities:
     - **Pitch angle 1**: *"Validate 10,000 US phone numbers in Clay for Mobile vs. Cloud-VoIP + State Mini-TCPA (FL/OK/WA/MD/CT 8am–8pm) quiet hours at $1.50/1k instead of $15/1k Twilio Lookup."*
     - **Pitch angle 2**: *"Catch US startups filing SEC Form D venture rounds 2–4 weeks before Crunchbase announces them, pre-filtered to exclude hedge funds and real estate syndicates."*

---

## Channel 3: Show-Don't-Shill Technical Posts (Reddit / IndieHackers / X)

Post real data findings (never generic "check out my scraper" spam):
- **r/coldemail / r/salesdevelopment / r/shopifyappstore**:
  - Publish a short breakdown: *"We analyzed 300 recent 1-star & 2-star reviews across top Shopify Email & Helpdesk apps — here are the top 4 reasons 2+ year merchants churned this month (plus an open-source n8n workflow to monitor competitor churn daily)."*
- **r/VoiceAI / Vapi & Retell Discord `#showcase`**:
  - *"Why checking `8am–9pm` Federal TCPA isn't enough for AI voice agents: Florida, Oklahoma, Washington, Maryland & Connecticut enforce `8am–8pm` Mini-TCPA + holiday bans. Here's an HTTP/MCP endpoint you can call in Vapi/n8n pre-dial for $0.0015."*

---

## Weekly Metrics Review Loop (Every Monday, 5 Minutes)

Check **`https://console.apify.com/actors/insights/monetization`**:
1. **Store Impressions → Trial Runs**: If impressions are high (>200/wk) but runs are low (<5%), tighten the Actor title, first 2 lines of `README.md`, or lower entry friction in `exampleRunInput`.
2. **Trial Runs → Scheduled / Multi-Run Users**: Look at which of the 5 Actors gets repeat runs from the same user IDs. Double down **only** on the Actor with repeat usage (add deeper enrichment fields or more n8n/Clay templates for that specific vertical).
3. **Cut Dead Weight**: Do not build Actor #6 until at least one of Actors #1–#5 has external recurring users. Distribution > more code.
