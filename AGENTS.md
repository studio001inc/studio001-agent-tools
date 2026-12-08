# Studio 001 Agent Tools (`studio001inc/studio001-agent-tools`) — Repo & Release Rules

This repository is the **public storefront, umbrella MCP config hub, free browser DNS diagnostic, and Official MCP Registry source** for **Studio 001** (`https://apify.com/studio001`).

## 1. Canonical Identity & URLs (NEVER regress to `yeongjunyoo`)
- **GitHub Org & Repo:** `https://github.com/studio001inc/studio001-agent-tools`
- **GitHub Pages Storefront:** `https://studio001inc.github.io/studio001-agent-tools/` (and `/diagnostic.html`)
- **Official MCP Registry:** `io.github.studio001inc/studio001-agent-tools` (`server.json`, `description <= 100 chars`, 4 `icons[]`)
- **Glama Canonical URLs:** `https://glama.ai/mcp/connectors/io.github.studio001inc/studio001-agent-tools` & `https://glama.ai/mcp/servers/studio001inc/studio001-agent-tools`
- **Clients Repo:** `https://github.com/studio001inc/studio001-apify-clients`
- **Apify Affiliate Tag (organic links only, never paid ads):** Append `?fpr=fp2m8h` to human-clickable `https://apify.com/studio001...` Store links (`scripts/catalog.py` `FPR = "fp2m8h"`). Never append `?fpr=` to `mcp.apify.com` API endpoints or `server.json`.

## 2. Studio 001 v2.0 Design System & Modular UI (`scripts/ui/`)
- **Palette:** Dark default (`#0B0E0D` Carbon Mineral, `#4AC2A6` Architectural Verdigris) + Light toggle (`#F6F6F3`, `#1D6B5B`), WCAG 2.1 AA/AAA contrast, flat non-nested hairlines, zero external CDNs, zero cookies.
- **Typography:** `IBM Plex Sans` + `IBM Plex Mono` (`tabular-nums slashed-zero`) + `Pretendard` (KR). Never switch primary UI font to `Inter` or `Geist`.
- **Single Source of Truth:** Edit `scripts/catalog.py` (Actors), `scripts/ui/samples.py` (must contain 100% of `catalog.py` slugs), and `scripts/ui/*.py` modules — never hand-edit `docs/index.html`, `docs/diagnostic.html`, `configs/*.json`, or `server.json`.

## 3. Mandatory Build, UI Quality & 2-Step Release Gate
Before pushing any change to `main` or tagging a release:
1. `py -X utf8 scripts/build_configs.py`
2. `py -X utf8 scripts/build_compare.py` (or `--from-cache` for UI-only changes)
3. **UI Quality Gate (mandatory on every HTML/CSS edit):** `npx --no-install impeccable detect --json docs/index.html docs/diagnostic.html` **must return `[]` (0 findings)**, and verify `scrollWidth <= innerWidth` at `1280x800` and `390x844` if layout changed.
4. `py -X utf8 scripts/check.py` **must exit `0`** (`0 FAIL`).
5. **2-Step Deploy Order (when assets/version change):**
   - Push `main` FIRST -> wait for GitHub Actions `pages-build-deployment` to succeed and verify `docs/assets/*` return `HTTP 200`.
   - ONLY AFTER Pages is live, bump SemVer tag (`vX.Y.Z`) and push tag -> verify `Publish to MCP Registry` OIDC workflow succeeds.
