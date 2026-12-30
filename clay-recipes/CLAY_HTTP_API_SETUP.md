# Clay "HTTP API" Enrichment Recipes

Use Apify's synchronous `run-sync-get-dataset-items` endpoint directly inside a **Clay HTTP API** column to enrich phone lists or pull daily buying signals at **85% lower cost** than traditional per-dip data credits.

---

## Recipe 1: Bulk / Per-Row US & Canada Carrier, VoIP Burner & State Mini-TCPA Check (`$0.0015 / number`)

- **Method**: `POST`
- **Endpoint**: `https://api.apify.com/v2/acts/tai-01~us-phone-carrier-voip-tcpa-validator/run-sync-get-dataset-items`
- **Headers**:
  - `Authorization`: `Bearer YOUR_APIFY_API_TOKEN`
  - `Content-Type`: `application/json`
- **Body**:
```json
{
  "phoneNumbers": ["/Phone Column"],
  "defaultCountry": "US"
}
```
- **Key Output Paths in Clay**:
  - `[0].lineType` (`mobile` | `voip` | `fixed_voip` | `landline` | `toll_free`)
  - `[0].carrierName` (e.g., `NEW CINGULAR WIRELESS PCS, LLC`, `BANDWIDTH.COM CLEC, LLC`)
  - `[0].isCloudVoipOrBurner` (`true` / `false`)
  - `[0].smsCapable` (`true` / `false`)
  - `[0].canCallNowStrictStateTcpa` (`true` / `false` — enforces `08:00-20:00` in FL, OK, WA, MD, CT)
  - `[0].recommendation` (`SAFE_MOBILE_SMS_AND_VOICE` | `VOICE_ONLY_SKIP_SMS` | `CAUTION_VOIP_VERIFY_CONSENT`)

---

## Recipe 2: Pipe Daily Shopify Churn Leads or SEC Form D Startups Straight Into a Clay Webhook Table

1. In Clay, create a new Table -> **Import Data from Webhook** -> copy your Clay Webhook URL (`https://api.clay.com/v3/sources/webhook/...`).
2. Open [`tai-01/shopify-app-churn-leads-scraper`](https://apify.com/tai-01/shopify-app-churn-leads-scraper) or [`tai-01/sec-form-d-funded-startups-scraper`](https://apify.com/tai-01/sec-form-d-funded-startups-scraper) on Apify.
3. Enable **`Deduplicate Across Scheduled Runs`** (`true`), paste your **Clay Webhook URL** into **`Webhook Alert URL`**, and click **Schedule -> Daily**.
4. Every morning, only **brand-new** 1–2★ churning Shopify stores (with verified domains & contact emails) or **newly funded** SEC Form D startups stream automatically into your Clay table with zero duplicate charges.
