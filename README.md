# Studio 001 agent tools

[![Studio 001 Apify Agent Tools on Glama](https://glama.ai/mcp/connectors/io.github.studio001inc/studio001-agent-tools/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.studio001inc/studio001-agent-tools)
[![Studio 001 Apify Agent Tools — Serverdex Report Card A](https://serverdex.io/server/io-github-studio001inc-studio001-agent-tools/report-badge.svg)](https://serverdex.io/server/io-github-studio001inc-studio001-agent-tools?utm_source=report-badge)

One MCP server URL that pins all 41 commercial Studio 001 pure-RUN Actors on Apify into a single tool list, so an AI agent
can call them directly without browsing a store. Covers Korea commerce & local search (Coupang Search & Detail, Olive Young Products & Reviews, Musinsa Rankings & Fit Reviews, Naver Place Search/Reviews & Blog/Cafe, Saramin/Wanted Jobs, DART Disclosures) and global high-demand commercial workflows (Instagram Reels Transcripts & 3s Hooks, Bulk B2B Email Finder/Verifier, TikTok Shop US Products/Best Sellers/Storefronts, Google Hotels/Flights/Ads/Trends/Patents, Shopify Stores & App Store, Trustpilot, Zillow, Booking.com, YouTube Transcripts & Channels, Similarweb, AI Search AEO, ATS Jobs, App Store & Google Play Reviews, Substack RAG, and Website Tech Stack/llms.txt Audits).

Every Actor is pay-per-event on Apify: you pay per delivered item at the price shown on its Store page,
and you can cap any run with `maxTotalChargeUsd`. Listings, input fields and current prices live at
[apify.com/studio001](https://apify.com/studio001?fpr=fp2m8h).

- **Free instant DNS / B2B email diagnostic (zero login):** [run live in your browser](https://studio001.dev/diagnostic.html)
  (100% client-side MX, SPF, DMARC, DNS-inferred SaaS tech stack and IANA RDAP age check — no signup, no cookies).
- **Interactive MCP & API config builder:** [build Claude/Cursor MCP, Standby cURL, Python & n8n configs](https://studio001.dev/#mcp-builder)
- **Honest comparison page:** [how each Actor compares with the top 3 Apify Store alternatives](https://studio001.dev/#compare)
  (live prices, 30-day users, ratings, including where competitors are cheaper or more established).
- **MCP Directory listings:** [Glama Connector](https://glama.ai/mcp/connectors/io.github.studio001inc/studio001-agent-tools) · [Glama Server](https://glama.ai/mcp/servers/studio001inc/studio001-agent-tools) · [Serverdex (Grade A)](https://serverdex.io/server/io-github-studio001inc-studio001-agent-tools)
- **Machine-readable summary:** [`llms.txt`](./llms.txt)
- **Code samples, n8n workflows, Clay recipes:** [studio001-apify-clients](https://github.com/studio001inc/studio001-apify-clients)

## The pinned URL

```
https://mcp.apify.com/?tools=actors,docs,tasks,studio001/tiktok-shop-products-sellers-api,studio001/tiktok-shop-best-sellers-scraper,studio001/tiktok-shop-seller-store-scraper,studio001/oliveyoung-global-kr-beauty-api,studio001/coupang-search-detail-pro-api,studio001/google-ads-transparency-direct-rpc,studio001/similarweb-traffic-channel-intel-api,studio001/ai-search-aeo-brand-monitor,studio001/google-trends-keyword-intel-api,studio001/b2b-email-finder-smtp-mx-verifier,studio001/ats-jobs-direct-api,studio001/youtube-transcript-chapters-pro-api,studio001/instagram-reels-ai-transcript-hook-extractor,studio001/youtube-channel-search-pro-api,studio001/naver-blog-cafe-pro-scraper,studio001/google-hotels-multi-ota-monitor,studio001/shopify-app-store-intel-api,studio001/website-tech-stack-whois-profiler,studio001/substack-newsletters-rag-api,studio001/chrome-web-store-extensions-intel-api,studio001/enterprise-ats-workday-smartrecruiters-api,studio001/remote-jobs-multi-board-api,studio001/apple-app-store-apps-reviews-api,studio001/google-patents-claims-intel-api,studio001/keyword-autocomplete-multiengine-api,studio001/google-play-apps-reviews-intel-api,studio001/saramin-wanted-korea-jobs-api,studio001/musinsa-kr-fashion-ranking-api,studio001/dart-korea-filings-intel-api,studio001/website-llms-txt-sitemap-ai-audit-api,studio001/coupang-search-scraper,studio001/coupang-product-detail-scraper,studio001/oliveyoung-reviews-scraper,studio001/shopify-store-products-scraper,studio001/trustpilot-reviews-scraper,studio001/google-flights-scraper,studio001/zillow-search-scraper,studio001/booking-reviews-scraper,studio001/naver-place-reviews-scraper,studio001/musinsa-reviews-scraper,studio001/naver-place-search-scraper
```

Streamable HTTP. Authenticate with `Authorization: Bearer <your Apify API token>`, or let your client
run Apify's OAuth sign-in. Each pinned Actor becomes its own tool, named `studio001--<actor-name>`.
`actors,docs,tasks` adds Apify's helper tools: `fetch-actor-details` (read an Actor's input schema
before calling it), `call-actor`, docs search, and saved/published tasks. This follows the
[Apify MCP server docs](https://docs.apify.com/platform/integrations/mcp): Actors and tool
categories go in the same comma-separated `tools` parameter.

**Smaller tool list:** keep only `fetch-actor-details` plus the Actors you want, e.g.
`https://mcp.apify.com/?tools=fetch-actor-details,studio001/tiktok-shop-best-sellers-scraper,studio001/tiktok-shop-seller-store-scraper`.
The full lean URL is in [`configs/lean_url.json`](./configs/lean_url.json).

## Open endpoint (tool list without a token)

```
https://agent-tools.studio001.dev/mcp
```

- `initialize` and `tools/list` answer without credentials, so MCP directories and health checks can read every tool schema of the pinned URL. This is the URL published to the Official MCP Registry as `dev.studio001/agent-tools` and `io.github.studio001inc/studio001-agent-tools`.
- `search-actors`, `fetch-actor-details`, `search-apify-docs` and `fetch-apify-docs` also run without a token. Every other tool runs on **your** Apify account: send your own token as `Authorization: Bearer <APIFY_TOKEN>`, and the endpoint relays it to `mcp.apify.com` for that call and stores nothing.
- Want Apify OAuth sign-in instead of a token? Use the pinned URL above.
- The endpoint is the small Cloudflare Worker in [`endpoint/`](./endpoint). `npm test` runs its checks, and `npm run sync-tools` refreshes the tool snapshot from `mcp.apify.com` with your `APIFY_TOKEN`.
- [`endpoint/bin/stdio.mjs`](./endpoint/bin/stdio.mjs) serves the same handler over stdio for clients that launch a local process (`node endpoint/bin/stdio.mjs`, Node 20+, no dependencies). Glama's build checks use it. Listing tools and the four tools above need no token; set `APIFY_TOKEN` in its environment for the rest.

## Install

Get a token first: Apify Console, **Settings > API & Integrations**, then `export APIFY_TOKEN="apify_api_..."`.
The configs in this repo only reference `APIFY_TOKEN`; they never contain a token value.

| Client | One-line install / config |
|---|---|
| **Claude Code** | `claude mcp add --transport http studio001-apify "<pinned URL>" --header "Authorization: Bearer $APIFY_TOKEN"` or as a plugin: `claude plugin marketplace add studio001inc/studio001-agent-tools && claude plugin install studio001-agent-tools@studio001` |
| **Claude Desktop** | Settings > Connectors > Add custom connector > paste the pinned URL (Apify OAuth sign-in), or copy [`configs/claude_desktop_config.json`](./configs/claude_desktop_config.json) into `claude_desktop_config.json` (uses `mcp-remote`) |
| **Cursor** | Copy [`configs/cursor_mcp.json`](./configs/cursor_mcp.json) to `~/.cursor/mcp.json` or `.cursor/mcp.json` (reads `${env:APIFY_TOKEN}`) |
| **VS Code** | Copy [`configs/vscode_mcp.json`](./configs/vscode_mcp.json) to `.vscode/mcp.json` (prompts for the token once, stores it securely) |
| **Windsurf** | Merge [`configs/windsurf_mcp_config.json`](./configs/windsurf_mcp_config.json) into `~/.codeium/windsurf/mcp_config.json` (uses `serverUrl`) |
| **Gemini CLI** | `gemini extensions install https://github.com/studio001inc/studio001-agent-tools` (asks for the token), or merge [`configs/gemini_settings.json`](./configs/gemini_settings.json) |
| **Any MCP client** | Add a streamable-HTTP server with the pinned URL and the `Authorization: Bearer <token>` header |

Check it works: ask your agent to call `fetch-actor-details` for `studio001/tiktok-shop-best-sellers-scraper`.
It returns the input schema and the charged events. Reading Actor details costs nothing.

## The Actors, grouped by job

<!-- ACTOR-TABLE:START -->
### Find winning e-commerce products and audit sellers

| Actor | What it does | Main price (Free / Gold tier) | Status |
|---|---|---|---|
| [`studio001/tiktok-shop-products-sellers-api`](https://apify.com/studio001/tiktok-shop-products-sellers-api?fpr=fp2m8h) | Pull TikTok Shop US products by category, keyword, store or product URL with SKU stock, star split, delivery days and seller quality, plus datasetId chaining and previousDatasetId price/stock/rank change tracking ($2.40/1K Gold). | $3.00 Free / $2.40 Gold per 1K (event: TikTok Shop listing product scraped); also TikTok Shop full PDP & seller/SKU detail scraped $6.00 Free / $4.50 Gold per 1K | Live |
| [`studio001/tiktok-shop-best-sellers-scraper`](https://apify.com/studio001/tiktok-shop-best-sellers-scraper?fpr=fp2m8h) | Track TikTok Shop US best sellers across 28 categories with estimated GMV, brand_name, FBT badges, datasetId chaining and previousDatasetId rank/sales velocity diffs ($1.80/1K Gold). | $2.50 Free / $1.80 Gold per 1K (event: TikTok Shop best seller product ranked) | Live |
| [`studio001/tiktok-shop-seller-store-scraper`](https://apify.com/studio001/tiktok-shop-seller-store-scraper?fpr=fp2m8h) | Audit TikTok Shop US seller stores: shop sales, followers, rating, official badge, feedback and reply rates, and the top 50 best sellers with store rank, plus seller-ID chaining and previousDatasetId change tracking ($1.80/1K Gold). | $2.50 Free / $1.80 Gold per 1K (event: TikTok Shop store product scraped); also TikTok Shop store product enriched with PDP SKU & stock $5.00 Free / $3.80 Gold per 1K | Live |
| [`studio001/oliveyoung-global-kr-beauty-api`](https://apify.com/studio001/oliveyoung-global-kr-beauty-api?fpr=fp2m8h) | Track Olive Young (Global and Korea) beauty products, prices and best-seller rankings. | $0.99 Free / $0.79 Gold per 1K (event: Olive Young product or keyword extracted) | Live |
| [`studio001/coupang-search-detail-pro-api`](https://apify.com/studio001/coupang-search-detail-pro-api?fpr=fp2m8h) | Chain Coupang search datasets into SKU details with seller, options, specifications, organic rank, Rocket, price and stock. | $2.00 Free / $1.40 Gold per 1K (event: Coupang search product scraped); also Coupang product detail extracted $7.00 Free / $5.50 Gold per 1K | Live |
| [`studio001/shopify-app-store-intel-api`](https://apify.com/studio001/shopify-app-store-intel-api?fpr=fp2m8h) | Search Shopify App Store apps, pricing plans, Built for Shopify badges, developer metadata and merchant reviews. | $0.99 Free / $0.75 Gold per 1K (event: Shopify app record extracted); also Shopify merchant review extracted $0.60 Free / $0.40 Gold per 1K | Live |
| [`studio001/chrome-web-store-extensions-intel-api`](https://apify.com/studio001/chrome-web-store-extensions-intel-api?fpr=fp2m8h) | Extract Chrome Web Store extensions with exact user counts, ratings, versions, Manifest V3 info and public developer emails. | $2.20 Free / $1.50 Gold per 1K (event: Chrome extension record extracted) | Live |
| [`studio001/apple-app-store-apps-reviews-api`](https://apify.com/studio001/apple-app-store-apps-reviews-api?fpr=fp2m8h) | Extract Apple App Store iOS/macOS app search rankings, bundle ID metadata, ratings, versions and live customer reviews. | $2.20 Free / $1.50 Gold per 1K (event: Apple App Store app extracted); also Apple App Store customer review extracted $0.60 Free / $0.40 Gold per 1K | Live |
| [`studio001/google-play-apps-reviews-intel-api`](https://apify.com/studio001/google-play-apps-reviews-intel-api?fpr=fp2m8h) | Extract Android app metadata, exact install counts, rating histograms, developer emails and paginated reviews via batchexecute. | $2.00 Free / $1.50 Gold per 1K (event: Google Play app extracted); also Google Play customer review extracted $0.50 Free / $0.40 Gold per 1K | Live |
| [`studio001/musinsa-kr-fashion-ranking-api`](https://apify.com/studio001/musinsa-kr-fashion-ranking-api?fpr=fp2m8h) | Pull live Musinsa Korea fashion apparel, sneakers and K-Beauty rankings with KRW prices, discounts and live shopper viewer counts. | $2.00 Free / $1.20 Gold per 1K (event: Musinsa ranked product extracted) | Live |
| [`studio001/coupang-search-scraper`](https://apify.com/studio001/coupang-search-scraper?fpr=fp2m8h) | Track Coupang search, price, organic rank, reviews, Rocket and stock changes with previousDatasetId and onlyChanges ($0.99/1K Free, $0.79/1K Gold). | $0.99 Free / $0.79 Gold per 1K (event: Coupang search product scraped) | Live |
| [`studio001/coupang-product-detail-scraper`](https://apify.com/studio001/coupang-product-detail-scraper?fpr=fp2m8h) | Extract SKU-exact Coupang Korea details (쿠팡 상세) with #56 search datasetId chaining, price/seller/stock diffs, Rocket Wow, options & specs ($5.80/1K Gold). | $6.20 Free / $5.80 Gold per 1K (event: Coupang product detail extracted) | Live |
| [`studio001/oliveyoung-reviews-scraper`](https://apify.com/studio001/oliveyoung-reviews-scraper?fpr=fp2m8h) | Scrape unlimited cursor-paginated Olive Young Korea & Global reviews (올리브영 리뷰) with EN/JA translation, photos & 1-5 star histograms. | $0.99 Free / $0.79 Gold per 1K (event: Olive Young review extracted) | Live |
| [`studio001/shopify-store-products-scraper`](https://apify.com/studio001/shopify-store-products-scraper?fpr=fp2m8h) | Extract full Shopify store product catalogs, variants, SKUs, prices, compare-at discounts & stock flags via direct JSON ($0 proxy). | $0.50 Free / $0.40 Gold per 1K (event: Shopify store product extracted) | Live |
| [`studio001/musinsa-reviews-scraper`](https://apify.com/studio001/musinsa-reviews-scraper?fpr=fp2m8h) | Extract Musinsa Korea product reviews (무신사 리뷰) with structured sizeFit/color/thickness surveys, height/weight, #43 datasetId chaining & previousDatasetId/sinceDate incremental sync ($0.99/1K Free, $0.70/1K Gold). | $0.99 Free / $0.70 Gold per 1K (event: Musinsa review extracted) | Live |

### Watch competitors: ads, traffic, AI-search presence, demand

| Actor | What it does | Main price (Free / Gold tier) | Status |
|---|---|---|---|
| [`studio001/google-ads-transparency-direct-rpc`](https://apify.com/studio001/google-ads-transparency-direct-rpc?fpr=fp2m8h) | List an advertiser's search, image and video ads from the Google Ads Transparency Center. | $1.00 Free / $0.70 Gold per 1K (event: Ad creative scraped); also Creative assets extracted $2.00 Free / $1.40 Gold per 1K | Live |
| [`studio001/similarweb-traffic-channel-intel-api`](https://apify.com/studio001/similarweb-traffic-channel-intel-api?fpr=fp2m8h) | Get a domain's traffic estimate, channel mix, top keywords and competitors from public Similarweb pages. | $12.00 Free / $9.00 Gold per 1K (event: Similarweb domain analyzed) | Live |
| [`studio001/ai-search-aeo-brand-monitor`](https://apify.com/studio001/ai-search-aeo-brand-monitor?fpr=fp2m8h) | Check whether a brand shows up in Google AI Overviews, Perplexity and ChatGPT answers for your queries. | $25.00 Free / $18.00 Gold per 1K (event: Google AI Overview query checked); also Managed Perplexity Sonar query checked $48.00 Free / $40.00 Gold per 1K; BYOK AI search engine query checked $20.00 Free / $15.00 Gold per 1K | Live |
| [`studio001/google-trends-keyword-intel-api`](https://apify.com/studio001/google-trends-keyword-intel-api?fpr=fp2m8h) | Google Trends interest over time, rising and breakout queries, and regional breakdown for keywords. | $3.50 Free / $2.50 Gold per 1K (event: Google Trends keyword intelligence analyzed); also Related, breakout, trending, or autocomplete keyword row $0.80 Free / $0.50 Gold per 1K | Live |
| [`studio001/keyword-autocomplete-multiengine-api`](https://apify.com/studio001/keyword-autocomplete-multiengine-api?fpr=fp2m8h) | Expand seed keywords across Google, YouTube, Amazon and DuckDuckGo autocomplete with A-Z/questions expansion and search intent. | $1.50 Free / $1.00 Gold per 1K (event: Deduplicated keyword suggestion extracted) | Live |
| [`studio001/website-llms-txt-sitemap-ai-audit-api`](https://apify.com/studio001/website-llms-txt-sitemap-ai-audit-api?fpr=fp2m8h) | Audit /llms.txt, /llms-full.txt, /robots.txt AI bot rules (GPTBot, ClaudeBot, PerplexityBot) and XML sitemaps cleanly. | $2.20 Free / $1.50 Gold per 1K (event: Website AI readiness audited) | Live |

### Build and verify B2B lead lists

| Actor | What it does | Main price (Free / Gold tier) | Status |
|---|---|---|---|
| [`studio001/b2b-email-finder-smtp-mx-verifier`](https://apify.com/studio001/b2b-email-finder-smtp-mx-verifier?fpr=fp2m8h) | Check emails by syntax, disposable domain and MX/SPF/DMARC, chaining any Apify dataset. No SMTP mailbox check; unchecked results are not charged. | $0.75 Free / $0.49 Gold per 1K (event: Verified deliverable email) | Live |
| [`studio001/ats-jobs-direct-api`](https://apify.com/studio001/ats-jobs-direct-api?fpr=fp2m8h) | Pull open jobs straight from Greenhouse, Lever and Ashby job boards as hiring signals. | $2.00 Free / $1.20 Gold per 1K (event: ATS job posting extracted) | Live |
| [`studio001/website-tech-stack-whois-profiler`](https://apify.com/studio001/website-tech-stack-whois-profiler?fpr=fp2m8h) | Detect 50+ website technologies, email provider (MX/SPF/DMARC), IANA RDAP domain age, TLS cert and llms.txt AI readiness. | $3.00 Free / $2.00 Gold per 1K (event: Website domain profiled) | Live |
| [`studio001/enterprise-ats-workday-smartrecruiters-api`](https://apify.com/studio001/enterprise-ats-workday-smartrecruiters-api?fpr=fp2m8h) | Extract Fortune 500 open jobs directly from Workday CXS, SmartRecruiters and Workable JSON career portals. | $2.00 Free / $1.20 Gold per 1K (event: Enterprise ATS job posting extracted) | Live |
| [`studio001/remote-jobs-multi-board-api`](https://apify.com/studio001/remote-jobs-multi-board-api?fpr=fp2m8h) | Aggregate deduplicated remote jobs across RemoteOK, We Work Remotely, Himalayas and Jobicy with normalized USD salaries. | $1.80 Free / $1.20 Gold per 1K (event: Remote job posting extracted) | Live |
| [`studio001/saramin-wanted-korea-jobs-api`](https://apify.com/studio001/saramin-wanted-korea-jobs-api?fpr=fp2m8h) | Extract South Korea tech, startup, and enterprise job postings from Wanted Korea REST v4 JSON and Saramin SSR search. | $2.00 Free / $1.20 Gold per 1K (event: Korean job posting extracted) | Live |
| [`studio001/trustpilot-reviews-scraper`](https://apify.com/studio001/trustpilot-reviews-scraper?fpr=fp2m8h) | Extract Trustpilot company reviews, verified badges, owner replies, dates & TrustScore in clean JSON with zero add-on fees. | $0.99 Free / $0.79 Gold per 1K (event: Trustpilot review extracted) | Live |
| [`studio001/zillow-search-scraper`](https://apify.com/studio001/zillow-search-scraper?fpr=fp2m8h) | Scrape Zillow US real estate listings (for sale, for rent, recently sold) with price, Zestimate, beds, baths, sqft & lat/lng at 256MB RAM. | $1.40 Free / $0.95 Gold per 1K (event: Zillow listing scraped) | Live |
| [`studio001/naver-place-reviews-scraper`](https://apify.com/studio001/naver-place-reviews-scraper?fpr=fp2m8h) | Extract cursor-paginated Naver Place & Naver Map visitor reviews (네이버 플레이스 리뷰) with ratings, voted keywords, visit counts, photos & owner replies. | $0.99 Free / $0.70 Gold per 1K (event: Naver Place review extracted) | Live |
| [`studio001/naver-place-search-scraper`](https://apify.com/studio001/naver-place-search-scraper?fpr=fp2m8h) | Extract Naver Map & Naver Place business listings (네이버 지도·플레이스) with addresses, phones, GPS, ratings, visitor & blog reviews & booking links. | $0.79 Free / $0.59 Gold per 1K (event: Naver Place listing scraped) | Live |

### Track SEC filings, insider trades and financial disclosures

| Actor | What it does | Main price (Free / Gold tier) | Status |
|---|---|---|---|
| [`studio001/dart-korea-filings-intel-api`](https://apify.com/studio001/dart-korea-filings-intel-api?fpr=fp2m8h) | Search official Korean FSS DART corporate disclosures across KOSPI, KOSDAQ and KONEX with rcpNo, XBRL flags and zero API keys. | $2.20 Free / $1.50 Gold per 1K (event: DART corporate filing extracted) | Live |

### Turn video, newsletters and social posts into text for AI and RAG

| Actor | What it does | Main price (Free / Gold tier) | Status |
|---|---|---|---|
| [`studio001/youtube-transcript-chapters-pro-api`](https://apify.com/studio001/youtube-transcript-chapters-pro-api?fpr=fp2m8h) | Turn YouTube videos into transcripts with chapters (plain text, SRT, VTT, chapter markdown) for RAG. | $2.00 Free / $1.20 Gold per 1K (event: Transcript extracted); also Whisper fallback minute $8.00 Free / $6.00 Gold per 1K | Live |
| [`studio001/instagram-reels-ai-transcript-hook-extractor`](https://apify.com/studio001/instagram-reels-ai-transcript-hook-extractor?fpr=fp2m8h) | Transcribe Reels from URLs, creator handles or datasets, with hook analytics, optional SRT, timestamped text and RAG chunks. | $5.00 Free / $3.80 Gold per 1K (event: Reel transcribed); also Extra audio minute $3.00 per 1K (all tiers) | Live |
| [`studio001/youtube-channel-search-pro-api`](https://apify.com/studio001/youtube-channel-search-pro-api?fpr=fp2m8h) | Find YouTube channels by keyword and resolve @handles to channel IDs and RSS feeds. | $2.50 Free / $1.50 Gold per 1K (event: YouTube channel discovered or resolved) | Live |
| [`studio001/naver-blog-cafe-pro-scraper`](https://apify.com/studio001/naver-blog-cafe-pro-scraper?fpr=fp2m8h) | Collect Korean Naver Blog and Naver Cafe posts by keyword, with comments. | $2.00 Free / $1.40 Gold per 1K (event: Naver Blog/Cafe post extracted) | Live |
| [`studio001/substack-newsletters-rag-api`](https://apify.com/studio001/substack-newsletters-rag-api?fpr=fp2m8h) | Extract Substack newsletter posts (custom domains or *.substack.com) into clean denoised RAG Markdown with engagement stats. | $0.50 Free / $0.40 Gold per 1K (event: Substack post extracted) | Live |
| [`studio001/google-patents-claims-intel-api`](https://apify.com/studio001/google-patents-claims-intel-api?fpr=fp2m8h) | Search Google Patents and extract full abstracts, claim excerpts, assignees, inventors, CPC codes, citations and PDF URLs. | $2.20 Free / $1.50 Gold per 1K (event: Google Patent record extracted) | Live |

### Monitor hotel prices across booking sites

| Actor | What it does | Main price (Free / Gold tier) | Status |
|---|---|---|---|
| [`studio001/google-hotels-multi-ota-monitor`](https://apify.com/studio001/google-hotels-multi-ota-monitor?fpr=fp2m8h) | Audit Google Hotels OTA rate parity, direct-vs-OTA gaps, multi-date curves, watched-hotel datasetId re-checks and price-drop diffs. | $3.00 Free / $2.00 Gold per 1K (event: Hotel item scraped); also Multi-OTA price matrix lookup $1.50 Free / $1.00 Gold per 1K | Live |
| [`studio001/google-flights-scraper`](https://apify.com/studio001/google-flights-scraper?fpr=fp2m8h) | Extract real-time Google Flights fares, airlines, flight numbers, stops, layovers, durations, CO2 emissions & booking tokens at $0 proxy cost. | $0.99 Free / $0.70 Gold per 1K (event: Google Flights itinerary scraped) | Live |
| [`studio001/booking-reviews-scraper`](https://apify.com/studio001/booking-reviews-scraper?fpr=fp2m8h) | Extract verified Booking.com hotel reviews with pros/cons text, 1-10 guest scores, room type, stay dates & hotel replies (zero add-ons). | $1.40 Free / $0.95 Gold per 1K (event: Booking.com review extracted) | Live |

_Prices read live from the Apify Store API at 2026-12-17T15:38:17Z (UTC). The Store page is the source of truth._
<!-- ACTOR-TABLE:END -->

## Glama MCP Directory

Studio 001 Agent Tools is published on the Official MCP Registry as [`dev.studio001/agent-tools`](https://registry.modelcontextprotocol.io/v0/servers?search=dev.studio001) (also `io.github.studio001inc/studio001-agent-tools`) and indexed on Glama:

- **Glama Connector:** [glama.ai/mcp/connectors/io.github.studio001inc/studio001-agent-tools](https://glama.ai/mcp/connectors/io.github.studio001inc/studio001-agent-tools)
- **Glama Server:** [glama.ai/mcp/servers/studio001inc/studio001-agent-tools](https://glama.ai/mcp/servers/studio001inc/studio001-agent-tools)

[![Studio 001 Apify Agent Tools on Glama](https://glama.ai/mcp/connectors/io.github.studio001inc/studio001-agent-tools/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.studio001inc/studio001-agent-tools)
[![Studio 001 Apify Agent Tools — Serverdex Report Card A](https://serverdex.io/server/io-github-studio001inc-studio001-agent-tools/report-badge.svg)](https://serverdex.io/server/io-github-studio001inc-studio001-agent-tools?utm_source=report-badge)

## Agent skill

[`skills/apify-tiktok-shop-winning-products/`](./skills/apify-tiktok-shop-winning-products/SKILL.md) tells an agent
how to find winning TikTok Shop US products and audit the sellers behind them with the three TikTok Shop Actors:
which Actor to call for which question, real input and output field names, costs and failure modes.
Install it with `npx skills add studio001inc/studio001-agent-tools` or copy the folder into your agent's skills directory.

## Rebuild

Everything generated here comes from two scripts and the catalog in [`scripts/catalog.py`](./scripts/catalog.py):

```bash
python scripts/build_configs.py   # MCP client configs, plugin manifests (offline)
python scripts/build_compare.py   # live Store data -> docs/index.html, docs/diagnostic.html, docs/compare.json, README table, llms.txt
python scripts/check.py           # every JSON file parses, server.json <= 100 chars, every link answers HTTP 200
```

## Contact

Need a custom data pipeline or a field the Actors don't return yet? [studio001.kr@gmail.com](mailto:studio001.kr@gmail.com)
or open an issue. Studio 001 builds and maintains every Actor listed here; this repo routes to our own paid Actors.

## License

MIT. See [LICENSE](./LICENSE).
