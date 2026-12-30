# Data-Backed Community Showcase Posts ("Show, Don't Shill")

Ready-to-publish technical breakdowns backed by **real Dec 2026 live runs** stored in [`samples/`](.). Zero generic sales fluff — lead with real numbers, share the open-source GitHub workflow, and let RevOps/outbound buyers self-discover the underlying tools.

---

## Post 1 — `r/shopifyappstore` / `r/coldemail` / IndieHackers
**Title:** *I pulled the newest 1-star Klaviyo reviews on Shopify — 4 out of 8 were 2-to-7-year power merchants churning over 3x price hikes (plus an open-source n8n workflow to track competitor churn daily)*

**Body:**
> Most outbound lists target cold "stores using Klaviyo" scraped from BuiltWith — 99% of whom have zero intention of migrating this quarter.
>
> Out of curiosity, I built a lightweight parser to pull the **newest 1-star reviews** on Klaviyo's Shopify App Store page this week and cross-referenced merchant tenure:
>
> - **50% of the newest 1-star reviews came from long-tenured merchants (2 to 7 years on the app)** — not free-trial tourists:
>   - A 3-year European brand reported their monthly bill jumped **3.25x** from **$150/mo to $487.50/mo** with no way to downgrade cleanly.
>   - A 7-year merchant on the **210k-profile tier** posted that they've been locked into overpaying for 12 months.
>   - A 2-year US store explicitly wrote: *"Been using it for years... little to no support. I canceled today."*
> - The other 50% were billing-after-uninstall and onboarding friction complaints (where public store domains & `info@` / `customersupport@` emails resolved automatically from the merchant brand name).
>
> Raw sample JSON + open-source daily n8n / MCP monitor (with cross-run deduplication so quiet days don't re-emit old reviews):
> `https://github.com/he-tai/b2b-outbound-mcp-workflows`

---

## Post 2 — `r/salesdevelopment` / Clay Slack `#workflows`
**Title:** *How to catch newly funded US AI startups 2–4 weeks before Crunchbase using daily SEC Form D XML filings (7 real Dec 16–23 AI rounds from $600K to $200M)*

**Body:**
> Waiting for a TechCrunch or Crunchbase funding alert means 200 other SDRs are emailing the same founder the same morning.
>
> Under US securities law (Reg D), startups raising venture capital must file **Form D with the SEC within 15 days of the first sale** — often weeks or months before they announce the round publicly. The raw EDGAR feed is noisy (~70% hedge funds, PE feeder pools, and real estate syndicates), so we wrote an XML filter that strips pooled funds/REITs and probes live `.ai` / `.com` domains.
>
> From a single 14-day scan of `"AI OR SaaS OR Software"` ($500K+ minimum closed):
> - **Overland AI** (WA, filed Dec 16) — **$199,999,985 sold** (`overland.ai`)
> - **BluePond AI** (NJ, filed Dec 23) — **$8,150,000 sold** (`bluepond.ai`)
> - **Acclaim Software** (TX, filed Dec 16) — **$7,384,985 sold**
> - **SOVRA AI** (TX, filed Dec 16) — **$6,114,433 sold** (`sovraai.com`)
> - **Filmless AI** (CA, filed Dec 17) — **$2,000,000 sold**
> - **Silverside AI** (CA, filed Dec 17) — **$1,555,000 sold** (`silverside.ai`)
> - **Cuanto AI** (DE, filed Dec 23) — **$600,000 sold**
>
> Full sanitized JSON sample + open-source n8n / Clay / Claude MCP setup:
> `https://github.com/he-tai/b2b-outbound-mcp-workflows/tree/main/samples`

---

## Post 3 — `r/VoiceAI` / Vapi & Retell Discord `#showcase`
**Title:** *PSA for AI Voice Agent builders: checking 8am–9pm Federal TCPA will still get you fined in FL, OK, WA, MD & CT (8am–8pm State Mini-TCPA)*

**Body:**
> Seeing a lot of Vapi / Retell outbound workflows that only check `8am–9pm` recipient time before triggering an outbound call.
>
> Five states (**Florida FTSA, Oklahoma OTSA, Washington, Maryland, and Connecticut**) enforce strict **State Mini-TCPA quiet hours starting at 8:00 PM local time** (not 9:00 PM), with $500–$1,500 statutory damages per call. For example, dialing a Miami `(305)` mobile number at `8:30 PM EST` passes Federal TCPA (`canCallNowFederalTcpa: true`) but violates Florida's 8pm cap (`canCallNowStrictStateTcpa: false`).
>
> We open-sourced an MCP server + n8n pre-dial router that checks thousand-block NANP carrier/OCN (Mobile vs. Twilio/Bandwidth Cloud-VoIP vs. Landline) AND both Federal + State Mini-TCPA calling windows in real time:
> `https://github.com/he-tai/b2b-outbound-mcp-workflows`
