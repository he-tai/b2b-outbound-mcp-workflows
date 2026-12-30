#!/usr/bin/env bash
# One-command publisher: creates he-tai/b2b-outbound-mcp-workflows on GitHub,
# pushes main, and opens a compliant alphabetical PR to punkpeye/awesome-mcp-servers.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_DIR"

# Clear any expired shell GITHUB_TOKEN so gh uses your active keyring login.
unset GITHUB_TOKEN GH_TOKEN

if ! gh auth status >/dev/null 2>&1; then
  echo "GitHub CLI needs authentication first. Running: gh auth login"
  gh auth login -h github.com -p https -w
fi

GH_USER="$(gh api user --jq .login)"
REPO_SLUG="${GH_USER}/b2b-outbound-mcp-workflows"

echo "1/3 Publishing public repository ${REPO_SLUG}..."
if gh repo view "$REPO_SLUG" >/dev/null 2>&1; then
  git remote get-url origin >/dev/null 2>&1 || git remote add origin "https://github.com/${REPO_SLUG}.git"
  git push -u origin main
else
  gh repo create "$REPO_SLUG" \
    --public \
    --description "Python MCP server, n8n workflows & Clay recipes for daily B2B buying-signal monitors (Shopify churn leads, SEC Form D startups, US NANP TCPA validator)" \
    --source=. \
    --remote=origin \
    --push
fi

echo "Published: https://github.com/${REPO_SLUG}"

echo "2/3 Forking punkpeye/awesome-mcp-servers and inserting alphabetical entry..."
gh repo fork punkpeye/awesome-mcp-servers --clone=false

WORK_DIR="$(mktemp -d)"
trap 'rm -rf "$WORK_DIR"' EXIT
gh repo clone "${GH_USER}/awesome-mcp-servers" "$WORK_DIR/awesome-mcp-servers" -- --depth=1
cd "$WORK_DIR/awesome-mcp-servers"

git remote add upstream https://github.com/punkpeye/awesome-mcp-servers.git || true
git fetch upstream main --depth=1
git checkout -B add-b2b-outbound-mcp-workflows upstream/main

python3 - "$GH_USER" <<'PY'
from pathlib import Path
import re
import sys

user = sys.argv[1]
readme = Path("README.md")
text = readme.read_text(encoding="utf-8")
entry_slug = f"{user}/b2b-outbound-mcp-workflows"
entry_line = (
    f"- [{entry_slug}](https://github.com/{entry_slug}) 🐍 ☁️ - "
    "Daily B2B buying-signal monitors and outbound compliance tools: Shopify competitor 1-2 star churn leads "
    "with storefront email resolution, daily SEC Form D newly funded US startups, US/CA NANP carrier and "
    "State Mini-TCPA quiet-hours validator, active podcast host emails, and Chrome Web Store developer leads."
)

if entry_slug.lower() in text.lower():
    print("Entry already present in README.md")
    sys.exit(0)

lines = text.splitlines()
header_idx = next(
    (i for i, line in enumerate(lines) if "Customer Data Platforms" in line and line.lstrip().startswith("###")),
    None,
)
if header_idx is None:
    raise SystemExit("Could not locate '### Customer Data Platforms' section in README.md")

# Find list items in this section until next '##'/'###' heading.
sec_end = len(lines)
for j in range(header_idx + 1, len(lines)):
    if lines[j].startswith("##"):
        sec_end = j
        break

item_re = re.compile(r"^-\s+\[([^\]]+)\]")
insert_at = None
last_item_idx = None
for j in range(header_idx + 1, sec_end):
    m = item_re.match(lines[j])
    if m:
        last_item_idx = j
        if entry_slug.lower() < m.group(1).lower() and insert_at is None:
            insert_at = j

if insert_at is None:
    insert_at = (last_item_idx + 1) if last_item_idx is not None else (header_idx + 2)

lines.insert(insert_at, entry_line)
readme.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Inserted {entry_slug} at line {insert_at + 1}")
PY

git add README.md
if git diff --cached --quiet; then
  echo "No diff to commit."
else
  git commit -m "Add ${REPO_SLUG} to Customer Data Platforms"
  git push -u origin add-b2b-outbound-mcp-workflows --force
fi

echo "3/3 Opening Pull Request to punkpeye/awesome-mcp-servers..."
PR_BODY="$(cat <<EOF
## Summary
Adds **[${REPO_SLUG}](https://github.com/${REPO_SLUG})** (\`🐍 ☁️\`) under **Customer Data Platforms** in alphabetical order.

### What it provides
- Zero-dependency Python \`stdio\` MCP server (\`pyproject.toml\` + \`Dockerfile\` + \`glama.json\` + Glama README badge) and remote HTTP MCP config exposing 5 B2B buying-signal & compliance tools:
  1. \`monitor_shopify_competitor_churn\` — Daily 1–2★ Shopify competitor churn reviews with cross-run deduplication and storefront domain/email resolution
  2. \`monitor_sec_form_d_funded_startups\` — Daily SEC EDGAR Form D newly funded operating US startups (excluding hedge funds/REITs) with executive contacts and website enrichment
  3. \`validate_us_phone_tcpa_carrier\` — US/Canada NANP thousand-block carrier/VoIP classification & Federal + State Mini-TCPA (\`FL/OK/WA/MD/CT\`) quiet-hours check
  4. \`find_active_podcast_host_emails\` — Active podcast host emails & show-notes sponsor discovery
  5. \`scrape_chrome_extension_developer_leads\` — Chrome Web Store active users, EU/DSA trader emails & MV3 signals

### Checklist
- [x] Listed in strict alphabetical order under \`Customer Data Platforms\`
- [x] Includes language (\`🐍\`) and scope (\`☁️\`) legend emojis
- [x] Includes \`glama.json\`, \`Dockerfile\`, and Glama MCP backlink badge in \`README.md\`
EOF
)"

gh pr create \
  -R punkpeye/awesome-mcp-servers \
  --base main \
  --head "${GH_USER}:add-b2b-outbound-mcp-workflows" \
  --title "Add ${REPO_SLUG} under Customer Data Platforms" \
  --body "$PR_BODY"
