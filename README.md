# Studio 001 agent tools

[![Studio 001 Apify Agent Tools on Glama](https://glama.ai/mcp/connectors/io.github.studio001inc/studio001-agent-tools/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.studio001inc/studio001-agent-tools)
[![Studio 001 Apify Agent Tools — Serverdex Report Card A](https://serverdex.io/server/io-github-studio001inc-studio001-agent-tools/report-badge.svg)](https://serverdex.io/server/io-github-studio001inc-studio001-agent-tools?utm_source=report-badge)

One MCP server URL that pins all 70 Studio 001 Actors on Apify into a single tool list, so an AI agent
can call them directly without browsing a store. Amazon Best Sellers & Product Search, AliExpress Search, Airbnb Listings, Naver Place Search & Reviews (네이버 지도·플레이스), TikTok Shop products, best sellers and seller stores;
Coupang Search & Product Detail (쿠팡), Olive Young Reviews (올리브영 리뷰), Shopify Store Products, Trustpilot Reviews, Google Flights, Zillow Real Estate, Booking.com Reviews & Musinsa Reviews (무신사 리뷰);
Shopify App Store; Chrome Web Store; Apple App Store & Google Play reviews; WordPress Plugins & Themes; VS Code Marketplace; Y Combinator startups & founders;
Enterprise ATS (Workday/SmartRecruiters/Workable), Remote Jobs & Saramin/Wanted Korea Jobs; Hacker News Who's Hiring; US Federal Contracts, Grants & Federal Register Regulations;
GitHub Trending & Hugging Face Hub; Google Patents, Crossref DOIs & Podcast RSS; ClinicalTrials.gov & openFDA recalls; Wikipedia/Wikimedia Pageviews; 4-Engine Keyword Autocomplete;
SEC EDGAR filings, KRX/DART Korea Disclosures & World Bank Macro Indicators; Polymarket odds, DefiLlama TVL/yields, DexScreener & GeckoTerminal DEX pools; npm/PyPI health, crates.io Rust, NuGet .NET, OSV CVEs & Docker Hub images/tags; PubMed/arXiv & Substack RAG;
website tech stack, WHOIS & llms.txt/AI-bot crawler audits; Musinsa Korea Fashion Rankings; Google Ads Transparency;
Similarweb; AI-search visibility; B2B email verification; Greenhouse/Lever/Ashby ATS; YouTube and Instagram transcripts;
Korean e-commerce; Google Hotels.

Every Actor is pay-per-event on Apify: you pay per delivered item at the price shown on its Store page,
and you can cap any run with `maxTotalChargeUsd`. Listings, input fields and current prices live at
[apify.com/studio001](https://apify.com/studio001?fpr=fp2m8h).

- **Free instant DNS / B2B email diagnostic (zero login):** [run live in your browser](https://studio001inc.github.io/studio001-agent-tools/diagnostic.html)
  (100% client-side MX, SPF, DMARC, DNS-inferred SaaS tech stack and IANA RDAP age check — no signup, no cookies).
- **Interactive MCP & API config builder:** [build Claude/Cursor MCP, Standby cURL, Python & n8n configs](https://studio001inc.github.io/studio001-agent-tools/#mcp-builder)
- **Honest comparison page:** [how each Actor compares with the top 3 Apify Store alternatives](https://studio001inc.github.io/studio001-agent-tools/#compare)
  (live prices, 30-day users, ratings, including where competitors are cheaper or more established).
- **MCP Directory listings:** [Glama Connector](https://glama.ai/mcp/connectors/io.github.studio001inc/studio001-agent-tools) · [Glama Server](https://glama.ai/mcp/servers/studio001inc/studio001-agent-tools) · [Serverdex (Grade A)](https://serverdex.io/server/io-github-studio001inc-studio001-agent-tools)
- **Machine-readable summary:** [`llms.txt`](./llms.txt)
- **Code samples, n8n workflows, Clay recipes:** [studio001-apify-clients](https://github.com/studio001inc/studio001-apify-clients)

## The pinned URL

```
https://mcp.apify.com/?tools=actors,docs,tasks,studio001/tiktok-shop-products-sellers-api,studio001/tiktok-shop-best-sellers-scraper,studio001/tiktok-shop-seller-store-scraper,studio001/oliveyoung-global-kr-beauty-api,studio001/coupang-search-detail-pro-api,studio001/google-ads-transparency-direct-rpc,studio001/similarweb-traffic-channel-intel-api,studio001/ai-search-aeo-brand-monitor,studio001/google-trends-keyword-intel-api,studio001/b2b-email-finder-smtp-mx-verifier,studio001/ats-jobs-direct-api,studio001/youtube-transcript-chapters-pro-api,studio001/instagram-reels-ai-transcript-hook-extractor,studio001/youtube-channel-search-pro-api,studio001/naver-blog-cafe-pro-scraper,studio001/google-hotels-multi-ota-monitor,studio001/shopify-app-store-intel-api,studio001/website-tech-stack-whois-profiler,studio001/ycombinator-companies-founders-api,studio001/substack-newsletters-rag-api,studio001/sec-edgar-filings-insider-api,studio001/hacker-news-show-hiring-intel-api,studio001/npm-pypi-package-health-intel-api,studio001/pubmed-arxiv-research-rag-api,studio001/polymarket-markets-orderbook-intel-api,studio001/chrome-web-store-extensions-intel-api,studio001/enterprise-ats-workday-smartrecruiters-api,studio001/remote-jobs-multi-board-api,studio001/github-trending-repos-intel-api,studio001/huggingface-models-datasets-intel-api,studio001/apple-app-store-apps-reviews-api,studio001/google-patents-claims-intel-api,studio001/podcast-rss-episodes-intel-api,studio001/keyword-autocomplete-multiengine-api,studio001/us-federal-contracts-grants-api,studio001/vscode-marketplace-extensions-api,studio001/google-play-apps-reviews-intel-api,studio001/wordpress-plugins-themes-intel-api,studio001/wikipedia-wikimedia-pageviews-intel-api,studio001/clinicaltrials-gov-studies-api,studio001/openfda-recalls-drugs-safety-api,studio001/saramin-wanted-korea-jobs-api,studio001/musinsa-kr-fashion-ranking-api,studio001/dart-korea-filings-intel-api,studio001/dexscreener-pairs-tokens-intel-api,studio001/website-llms-txt-sitemap-ai-audit-api,studio001/defillama-tvl-yields-intel-api,studio001/crates-io-rust-packages-intel-api,studio001/docker-hub-images-tags-intel-api,studio001/crossref-scholarly-citations-api,studio001/osv-security-vulnerabilities-intel-api,studio001/federal-register-us-regulations-api,studio001/geckoterminal-dex-pools-tokens-api,studio001/worldbank-macro-indicators-data-api,studio001/nuget-dotnet-packages-intel-api,studio001/coupang-search-scraper,studio001/coupang-product-detail-scraper,studio001/oliveyoung-reviews-scraper,studio001/shopify-store-products-scraper,studio001/trustpilot-reviews-scraper,studio001/google-flights-scraper,studio001/zillow-search-scraper,studio001/booking-reviews-scraper,studio001/naver-place-reviews-scraper,studio001/musinsa-reviews-scraper,studio001/amazon-bestsellers-scraper,studio001/aliexpress-search-scraper,studio001/airbnb-listings-scraper,studio001/naver-place-search-scraper,studio001/amazon-search-scraper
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
| [`studio001/tiktok-shop-products-sellers-api`](https://apify.com/studio001/tiktok-shop-products-sellers-api?fpr=fp2m8h) | Pull TikTok Shop US products by category, keyword, store or product URL, with SKUs, sold counts, ratings, reviews and seller metrics. | $3.00 Free / $2.40 Gold per 1K (event: TikTok Shop listing product scraped) | Live |
| [`studio001/tiktok-shop-best-sellers-scraper`](https://apify.com/studio001/tiktok-shop-best-sellers-scraper?fpr=fp2m8h) | Rank TikTok Shop US best sellers per category or keyword, with estimated GMV, discount and a sales-velocity tier. | $2.50 Free / $1.80 Gold per 1K (event: TikTok Shop best seller product ranked) | Live |
| [`studio001/tiktok-shop-seller-store-scraper`](https://apify.com/studio001/tiktok-shop-seller-store-scraper?fpr=fp2m8h) | Audit a TikTok Shop seller storefront: shop sold count, followers, rating and the full product catalog. | $2.50 Free / $1.80 Gold per 1K (event: TikTok Shop store product scraped) | Live |
| [`studio001/oliveyoung-global-kr-beauty-api`](https://apify.com/studio001/oliveyoung-global-kr-beauty-api?fpr=fp2m8h) | Track Olive Young (Global and Korea) beauty products, prices and best-seller rankings. | $0.99 Free / $0.79 Gold per 1K (event: Olive Young product or keyword extracted) | Live |
| [`studio001/coupang-search-detail-pro-api`](https://apify.com/studio001/coupang-search-detail-pro-api?fpr=fp2m8h) | Search Coupang (Korea) and pull product details: price, rating, organic rank, Rocket delivery flag. | $2.00 Free / $1.40 Gold per 1K (event: Coupang search product scraped) | Live |
| [`studio001/shopify-app-store-intel-api`](https://apify.com/studio001/shopify-app-store-intel-api?fpr=fp2m8h) | Search Shopify App Store apps, pricing plans, Built for Shopify badges, developer metadata and merchant reviews. | $0.99 Free / $0.75 Gold per 1K (event: Shopify app record extracted) | Live |
| [`studio001/chrome-web-store-extensions-intel-api`](https://apify.com/studio001/chrome-web-store-extensions-intel-api?fpr=fp2m8h) | Extract Chrome Web Store extensions with exact user counts, ratings, versions, Manifest V3 info and public developer emails. | $2.20 Free / $1.50 Gold per 1K (event: Chrome extension record extracted) | Live |
| [`studio001/apple-app-store-apps-reviews-api`](https://apify.com/studio001/apple-app-store-apps-reviews-api?fpr=fp2m8h) | Extract Apple App Store iOS/macOS app search rankings, bundle ID metadata, ratings, versions and live customer reviews. | $2.20 Free / $1.50 Gold per 1K (event: Apple App Store app extracted) | Live |
| [`studio001/google-play-apps-reviews-intel-api`](https://apify.com/studio001/google-play-apps-reviews-intel-api?fpr=fp2m8h) | Extract Android app metadata, exact install counts, rating histograms, developer emails and paginated reviews via batchexecute. | $2.00 Free / $1.50 Gold per 1K (event: Google Play app extracted) | Live |
| [`studio001/musinsa-kr-fashion-ranking-api`](https://apify.com/studio001/musinsa-kr-fashion-ranking-api?fpr=fp2m8h) | Pull live Musinsa Korea fashion apparel, sneakers and K-Beauty rankings with KRW prices, discounts and live shopper viewer counts. | $2.00 Free / $1.20 Gold per 1K (event: Musinsa ranked product extracted) | Live |
| [`studio001/coupang-search-scraper`](https://apify.com/studio001/coupang-search-scraper?fpr=fp2m8h) | Search Coupang Korea (쿠팡 검색) with organic rankings, Rocket Delivery badges, KRW prices, discounts & ad filtering via Standby /mcp. | $0.99 Free / $0.79 Gold per 1K (event: Coupang search product scraped) | Live |
| [`studio001/coupang-product-detail-scraper`](https://apify.com/studio001/coupang-product-detail-scraper?fpr=fp2m8h) | Extract Coupang Korea product details (쿠팡 상세): Rocket Wow, seller, stock, unit price, breadcrumbs, options & specs via Standby /mcp. | $6.20 Free / $5.80 Gold per 1K (event: Coupang product detail extracted) | Live |
| [`studio001/oliveyoung-reviews-scraper`](https://apify.com/studio001/oliveyoung-reviews-scraper?fpr=fp2m8h) | Scrape unlimited cursor-paginated Olive Young Korea & Global reviews (올리브영 리뷰) with EN/JA translation, photos & 1-5 star histograms. | $0.99 Free / $0.79 Gold per 1K (event: Olive Young review extracted) | Live |
| [`studio001/shopify-store-products-scraper`](https://apify.com/studio001/shopify-store-products-scraper?fpr=fp2m8h) | Extract full Shopify store product catalogs, variants, SKUs, prices, compare-at discounts & stock flags via direct JSON ($0 proxy). | $0.50 Free / $0.40 Gold per 1K (event: Shopify store product extracted) | Live |
| [`studio001/musinsa-reviews-scraper`](https://apify.com/studio001/musinsa-reviews-scraper?fpr=fp2m8h) | Extract Musinsa Korea product reviews (무신사 리뷰) with star ratings, height/weight/gender, fit surveys, purchased size options & photos ($0 proxy). | $0.99 Free / $0.70 Gold per 1K (event: Musinsa review extracted) | Live |
| [`studio001/amazon-bestsellers-scraper`](https://apify.com/studio001/amazon-bestsellers-scraper?fpr=fp2m8h) | Extract ranked Amazon Best Sellers, Hot New Releases & Movers & Shakers (#1-#100) across US, UK, DE, JP & CA with ASINs, prices & ratings ($0 proxy). | $0.59 / 1K Gold ($0.79 Free, verified on Cloud, launching next) | Launching |
| [`studio001/aliexpress-search-scraper`](https://apify.com/studio001/aliexpress-search-scraper?fpr=fp2m8h) | Extract structured AliExpress search products with USD/EUR/KRW prices, discounts, sold counts, ratings, store info & Choice flags ($0 proxy). | $0.59 / 1K Gold ($0.79 Free, verified on Cloud, launching next) | Launching |
| [`studio001/amazon-search-scraper`](https://apify.com/studio001/amazon-search-scraper?fpr=fp2m8h) | Extract Amazon search results across US, UK, DE, JP & CA with ASIN, organic/SERP rank, price, discount %, ratings, exact reviews & boughtPastMonth ($0 proxy). | $0.59 / 1K Gold ($0.79 Free, verified on Cloud, launching next) | Launching |

### Watch competitors: ads, traffic, AI-search presence, demand

| Actor | What it does | Main price (Free / Gold tier) | Status |
|---|---|---|---|
| [`studio001/google-ads-transparency-direct-rpc`](https://apify.com/studio001/google-ads-transparency-direct-rpc?fpr=fp2m8h) | List an advertiser's search, image and video ads from the Google Ads Transparency Center. | $1.00 Free / $0.70 Gold per 1K (event: Ad creative scraped) | Live |
| [`studio001/similarweb-traffic-channel-intel-api`](https://apify.com/studio001/similarweb-traffic-channel-intel-api?fpr=fp2m8h) | Get a domain's traffic estimate, channel mix, top keywords and competitors from public Similarweb pages. | $12.00 Free / $9.00 Gold per 1K (event: Similarweb domain analyzed) | Live |
| [`studio001/ai-search-aeo-brand-monitor`](https://apify.com/studio001/ai-search-aeo-brand-monitor?fpr=fp2m8h) | Check whether a brand shows up in Google AI Overviews, Perplexity and ChatGPT answers for your queries. | $25.00 Free / $18.00 Gold per 1K (event: Google AI Overview query checked) | Live |
| [`studio001/google-trends-keyword-intel-api`](https://apify.com/studio001/google-trends-keyword-intel-api?fpr=fp2m8h) | Google Trends interest over time, rising and breakout queries, and regional breakdown for keywords. | $3.50 Free / $2.50 Gold per 1K (event: Google Trends keyword intelligence analyzed) | Live |
| [`studio001/npm-pypi-package-health-intel-api`](https://apify.com/studio001/npm-pypi-package-health-intel-api?fpr=fp2m8h) | Inspect npm and PyPI packages for monthly downloads, SPDX licenses, release cadence, dependencies and PyPI vulnerabilities. | $2.00 Free / $1.50 Gold per 1K (event: npm or PyPI package extracted) | Live |
| [`studio001/github-trending-repos-intel-api`](https://apify.com/studio001/github-trending-repos-intel-api?fpr=fp2m8h) | Track daily/weekly/monthly GitHub Trending repositories, star velocity, trending developers and direct repo stats. | $1.80 Free / $1.20 Gold per 1K (event: GitHub trending repo, developer, or direct repo extracted) | Live |
| [`studio001/huggingface-models-datasets-intel-api`](https://apify.com/studio001/huggingface-models-datasets-intel-api?fpr=fp2m8h) | Query Hugging Face Hub models, datasets and Spaces for downloads, likes, trendingScore, licenses, pipeline tags and SDK. | $2.00 Free / $1.50 Gold per 1K (event: Hugging Face model, dataset, or Space extracted) | Live |
| [`studio001/keyword-autocomplete-multiengine-api`](https://apify.com/studio001/keyword-autocomplete-multiengine-api?fpr=fp2m8h) | Expand seed keywords across Google, YouTube, Amazon and DuckDuckGo autocomplete with A-Z/questions expansion and search intent. | $1.50 Free / $1.00 Gold per 1K (event: Deduplicated keyword suggestion extracted) | Live |
| [`studio001/vscode-marketplace-extensions-api`](https://apify.com/studio001/vscode-marketplace-extensions-api?fpr=fp2m8h) | Query Visual Studio Code Marketplace for extension install counts, ratings, versions, verified publisher domains and GitHub repos. | $2.00 Free / $1.50 Gold per 1K (event: VS Code extension record extracted) | Live |
| [`studio001/wordpress-plugins-themes-intel-api`](https://apify.com/studio001/wordpress-plugins-themes-intel-api?fpr=fp2m8h) | Query official WordPress.org 1.2 REST APIs for plugin and theme active installs, normalized 5-star ratings, downloads and PHP compatibility. | $1.80 Free / $1.20 Gold per 1K (event: WordPress plugin or theme record extracted) | Live |
| [`studio001/openfda-recalls-drugs-safety-api`](https://apify.com/studio001/openfda-recalls-drugs-safety-api?fpr=fp2m8h) | Unify official openFDA drug, food and device enforcement recalls, FAERS safety events and Drugs@FDA approvals in one schema. | $2.20 Free / $1.50 Gold per 1K (event: openFDA record extracted) | Live |
| [`studio001/website-llms-txt-sitemap-ai-audit-api`](https://apify.com/studio001/website-llms-txt-sitemap-ai-audit-api?fpr=fp2m8h) | Audit /llms.txt, /llms-full.txt, /robots.txt AI bot rules (GPTBot, ClaudeBot, PerplexityBot) and XML sitemaps cleanly. | $2.20 Free / $1.50 Gold per 1K (event: Website AI readiness audited) | Live |
| [`studio001/crates-io-rust-packages-intel-api`](https://apify.com/studio001/crates-io-rust-packages-intel-api?fpr=fp2m8h) | Search crates.io Rust packages for downloads, MSRV rust_version, Rust edition, SPDX licenses, sizes and reverse dependency counts. | $2.00 Free / $1.20 Gold per 1K (event: crates.io Rust crate extracted) | Live |
| [`studio001/docker-hub-images-tags-intel-api`](https://apify.com/studio001/docker-hub-images-tags-intel-api?fpr=fp2m8h) | Search Docker Hub repositories and tags with pull counts, stars, multi-arch platforms (amd64/arm64), SHA-256 digests and sizes. | $2.00 Free / $1.20 Gold per 1K (event: Docker Hub image or tag extracted) | Live |
| [`studio001/osv-security-vulnerabilities-intel-api`](https://apify.com/studio001/osv-security-vulnerabilities-intel-api?fpr=fp2m8h) | Query Google OSV.dev across PyPI, npm, Go, crates.io, Maven, NuGet & Linux for CVEs, GHSAs, CVSS vectors and fixed versions. | $2.00 Free / $1.20 Gold per 1K (event: OSV vulnerability advisory extracted) | Live |
| [`studio001/nuget-dotnet-packages-intel-api`](https://apify.com/studio001/nuget-dotnet-packages-intel-api?fpr=fp2m8h) | Query official NuGet v3 AzureSearch & gzipped registrations for .NET downloads, SPDX licenses, target frameworks & advisories. | $2.00 Free / $1.20 Gold per 1K (event: NuGet .NET package extracted) | Live |

### Build and verify B2B lead lists

| Actor | What it does | Main price (Free / Gold tier) | Status |
|---|---|---|---|
| [`studio001/b2b-email-finder-smtp-mx-verifier`](https://apify.com/studio001/b2b-email-finder-smtp-mx-verifier?fpr=fp2m8h) | Verify B2B email deliverability with MX, SMTP and DNS (SPF/DMARC) checks. | $0.75 Free / $0.49 Gold per 1K (event: Verified deliverable email) | Live |
| [`studio001/ats-jobs-direct-api`](https://apify.com/studio001/ats-jobs-direct-api?fpr=fp2m8h) | Pull open jobs straight from Greenhouse, Lever and Ashby job boards as hiring signals. | $2.00 Free / $1.20 Gold per 1K (event: ATS job posting extracted) | Live |
| [`studio001/website-tech-stack-whois-profiler`](https://apify.com/studio001/website-tech-stack-whois-profiler?fpr=fp2m8h) | Detect 50+ website technologies, email provider (MX/SPF/DMARC), IANA RDAP domain age, TLS cert and llms.txt AI readiness. | $3.00 Free / $2.00 Gold per 1K (event: Website domain profiled) | Live |
| [`studio001/ycombinator-companies-founders-api`](https://apify.com/studio001/ycombinator-companies-founders-api?fpr=fp2m8h) | Search 6,400+ Y Combinator startups by batch/industry/hiring flag with live founder LinkedIn/X profiles and open roles. | $2.00 Free / $1.50 Gold per 1K (event: YC company extracted (catalog)) | Live |
| [`studio001/hacker-news-show-hiring-intel-api`](https://apify.com/studio001/hacker-news-show-hiring-intel-api?fpr=fp2m8h) | Search Hacker News stories, Show HN launches and parsed monthly Who's Hiring jobs (company, remote, salary, apply URLs). | $1.50 Free / $1.00 Gold per 1K (event: Hacker News item extracted) | Live |
| [`studio001/enterprise-ats-workday-smartrecruiters-api`](https://apify.com/studio001/enterprise-ats-workday-smartrecruiters-api?fpr=fp2m8h) | Extract Fortune 500 open jobs directly from Workday CXS, SmartRecruiters and Workable JSON career portals. | $2.00 Free / $1.20 Gold per 1K (event: Enterprise ATS job posting extracted) | Live |
| [`studio001/remote-jobs-multi-board-api`](https://apify.com/studio001/remote-jobs-multi-board-api?fpr=fp2m8h) | Aggregate deduplicated remote jobs across RemoteOK, We Work Remotely, Himalayas and Jobicy with normalized USD salaries. | $1.80 Free / $1.20 Gold per 1K (event: Remote job posting extracted) | Live |
| [`studio001/us-federal-contracts-grants-api`](https://apify.com/studio001/us-federal-contracts-grants-api?fpr=fp2m8h) | Search USAspending.gov federal contracts/awards and Grants.gov open funding opportunities via official US Gov JSON APIs. | $2.50 Free / $1.80 Gold per 1K (event: Federal contract or grant record extracted) | Live |
| [`studio001/clinicaltrials-gov-studies-api`](https://apify.com/studio001/clinicaltrials-gov-studies-api?fpr=fp2m8h) | Search ClinicalTrials.gov REST API v2 for Phase 1-4 clinical studies, sponsors, interventions, enrollments and recruiting site locations. | $2.40 Free / $1.50 Gold per 1K (event: Clinical trial study extracted) | Live |
| [`studio001/saramin-wanted-korea-jobs-api`](https://apify.com/studio001/saramin-wanted-korea-jobs-api?fpr=fp2m8h) | Extract South Korea tech, startup, and enterprise job postings from Wanted Korea REST v4 JSON and Saramin SSR search. | $2.00 Free / $1.20 Gold per 1K (event: Korean job posting extracted) | Live |
| [`studio001/trustpilot-reviews-scraper`](https://apify.com/studio001/trustpilot-reviews-scraper?fpr=fp2m8h) | Extract Trustpilot company reviews, verified badges, owner replies, dates & TrustScore in clean JSON with zero add-on fees. | $0.99 Free / $0.79 Gold per 1K (event: Trustpilot review extracted) | Live |
| [`studio001/zillow-search-scraper`](https://apify.com/studio001/zillow-search-scraper?fpr=fp2m8h) | Scrape Zillow US real estate listings (for sale, for rent, recently sold) with price, Zestimate, beds, baths, sqft & lat/lng at 256MB RAM. | $1.40 Free / $0.95 Gold per 1K (event: Zillow listing scraped) | Live |
| [`studio001/naver-place-reviews-scraper`](https://apify.com/studio001/naver-place-reviews-scraper?fpr=fp2m8h) | Extract cursor-paginated Naver Place & Naver Map visitor reviews (네이버 플레이스 리뷰) with ratings, voted keywords, visit counts, photos & owner replies. | $0.99 Free / $0.70 Gold per 1K (event: Naver Place review extracted) | Live |
| [`studio001/naver-place-search-scraper`](https://apify.com/studio001/naver-place-search-scraper?fpr=fp2m8h) | Extract Naver Map & Naver Place business listings (네이버 지도·플레이스) with addresses, phones, GPS, ratings, visitor & blog reviews & booking links. | $0.59 / 1K Gold ($0.79 Free, verified on Cloud, launching next) | Launching |

### Track SEC filings, insider trades and financial disclosures

| Actor | What it does | Main price (Free / Gold tier) | Status |
|---|---|---|---|
| [`studio001/sec-edgar-filings-insider-api`](https://apify.com/studio001/sec-edgar-filings-insider-api?fpr=fp2m8h) | Pull official SEC EDGAR 10-K/10-Q/8-K filings, parsed Form 4 insider trading XML and US-GAAP XBRL key financials by ticker or CIK. | $2.50 Free / $1.80 Gold per 1K (event: SEC EDGAR filing extracted) | Live |
| [`studio001/polymarket-markets-orderbook-intel-api`](https://apify.com/studio001/polymarket-markets-orderbook-intel-api?fpr=fp2m8h) | Track active Polymarket prediction markets with live implied probabilities, 24h volume, liquidity and bid-ask spreads. | $2.00 Free / $1.50 Gold per 1K (event: Polymarket market extracted) | Live |
| [`studio001/dart-korea-filings-intel-api`](https://apify.com/studio001/dart-korea-filings-intel-api?fpr=fp2m8h) | Search official Korean FSS DART corporate disclosures across KOSPI, KOSDAQ and KONEX with rcpNo, XBRL flags and zero API keys. | $2.20 Free / $1.50 Gold per 1K (event: DART corporate filing extracted) | Live |
| [`studio001/dexscreener-pairs-tokens-intel-api`](https://apify.com/studio001/dexscreener-pairs-tokens-intel-api?fpr=fp2m8h) | Track live DexScreener multi-chain DEX liquidity pools, USD prices, 24h txns, token boosts and profiles with zero API keys. | $2.00 Free / $1.20 Gold per 1K (event: DexScreener pair or token extracted) | Live |
| [`studio001/defillama-tvl-yields-intel-api`](https://apify.com/studio001/defillama-tvl-yields-intel-api?fpr=fp2m8h) | Query DefiLlama 9,100+ DeFi protocols TVL, chain TVLs, raises and 15,400+ yield pools APY with zero proxy cost. | $2.00 Free / $1.20 Gold per 1K (event: DefiLlama protocol or yield pool extracted) | Live |
| [`studio001/federal-register-us-regulations-api`](https://apify.com/studio001/federal-register-us-regulations-api?fpr=fp2m8h) | Search official US Federal Register rules, proposed rules, notices & executive orders with CFR citations, dockets & comment deadlines. | $2.50 Free / $1.50 Gold per 1K (event: Federal Register document extracted) | Live |
| [`studio001/geckoterminal-dex-pools-tokens-api`](https://apify.com/studio001/geckoterminal-dex-pools-tokens-api?fpr=fp2m8h) | Track live GeckoTerminal multi-chain DEX pools (trending, new, top & search) with reserves, 24h volume, FDV & buy/sell txns. | $2.00 Free / $1.20 Gold per 1K (event: GeckoTerminal DEX pool extracted) | Live |
| [`studio001/worldbank-macro-indicators-data-api`](https://apify.com/studio001/worldbank-macro-indicators-data-api?fpr=fp2m8h) | Pull official World Bank v2 macroeconomic indicators (GDP, CPI inflation, population), indicator definitions and country profiles. | $2.00 Free / $1.20 Gold per 1K (event: World Bank indicator observation or metadata record extracted) | Live |

### Turn video, newsletters and social posts into text for AI and RAG

| Actor | What it does | Main price (Free / Gold tier) | Status |
|---|---|---|---|
| [`studio001/youtube-transcript-chapters-pro-api`](https://apify.com/studio001/youtube-transcript-chapters-pro-api?fpr=fp2m8h) | Turn YouTube videos into transcripts with chapters (plain text, SRT, VTT, chapter markdown) for RAG. | $2.00 Free / $1.20 Gold per 1K (event: Transcript extracted) | Live |
| [`studio001/instagram-reels-ai-transcript-hook-extractor`](https://apify.com/studio001/instagram-reels-ai-transcript-hook-extractor?fpr=fp2m8h) | Transcribe public Instagram Reels and extract the opening 3-second hook. | $5.00 Free / $3.80 Gold per 1K (event: Reel transcribed) | Live |
| [`studio001/youtube-channel-search-pro-api`](https://apify.com/studio001/youtube-channel-search-pro-api?fpr=fp2m8h) | Find YouTube channels by keyword and resolve @handles to channel IDs and RSS feeds. | $2.50 Free / $1.50 Gold per 1K (event: YouTube channel discovered or resolved) | Live |
| [`studio001/naver-blog-cafe-pro-scraper`](https://apify.com/studio001/naver-blog-cafe-pro-scraper?fpr=fp2m8h) | Collect Korean Naver Blog and Naver Cafe posts by keyword, with comments. | $2.00 Free / $1.40 Gold per 1K (event: Naver Blog/Cafe post extracted) | Live |
| [`studio001/substack-newsletters-rag-api`](https://apify.com/studio001/substack-newsletters-rag-api?fpr=fp2m8h) | Extract Substack newsletter posts (custom domains or *.substack.com) into clean denoised RAG Markdown with engagement stats. | $0.50 Free / $0.40 Gold per 1K (event: Substack post extracted) | Live |
| [`studio001/pubmed-arxiv-research-rag-api`](https://apify.com/studio001/pubmed-arxiv-research-rag-api?fpr=fp2m8h) | Search NCBI PubMed and arXiv papers with structured abstracts, DOIs, MeSH terms, PDF links and clean RAG Markdown. | $2.20 Free / $1.50 Gold per 1K (event: Scientific paper extracted) | Live |
| [`studio001/google-patents-claims-intel-api`](https://apify.com/studio001/google-patents-claims-intel-api?fpr=fp2m8h) | Search Google Patents and extract full abstracts, claim excerpts, assignees, inventors, CPC codes, citations and PDF URLs. | $2.20 Free / $1.50 Gold per 1K (event: Google Patent record extracted) | Live |
| [`studio001/podcast-rss-episodes-intel-api`](https://apify.com/studio001/podcast-rss-episodes-intel-api?fpr=fp2m8h) | Search Apple Podcasts and parse live RSS XML feeds for show metadata, MP3 audio URLs, show notes and transcript links. | $1.80 Free / $1.20 Gold per 1K (event: Podcast show extracted) | Live |
| [`studio001/wikipedia-wikimedia-pageviews-intel-api`](https://apify.com/studio001/wikipedia-wikimedia-pageviews-intel-api?fpr=fp2m8h) | Pull official Wikimedia human pageviews timeseries, 7-day attention momentum and clean Wikipedia REST extracts for RAG and trend intel. | $1.60 Free / $1.00 Gold per 1K (event: Wikipedia article & pageviews record extracted) | Live |
| [`studio001/crossref-scholarly-citations-api`](https://apify.com/studio001/crossref-scholarly-citations-api?fpr=fp2m8h) | Search Crossref scholarly works, DOIs, citation counts, JATS-cleaned abstracts, funders and academic journals via Polite Pool. | $2.50 Free / $1.50 Gold per 1K (event: Crossref work, funder, or journal extracted) | Live |

### Monitor hotel prices across booking sites

| Actor | What it does | Main price (Free / Gold tier) | Status |
|---|---|---|---|
| [`studio001/google-hotels-multi-ota-monitor`](https://apify.com/studio001/google-hotels-multi-ota-monitor?fpr=fp2m8h) | Compare hotel prices across Booking.com, Expedia, Agoda and official sites from Google Hotels. | $3.00 Free / $2.00 Gold per 1K (event: Hotel item scraped) | Live |
| [`studio001/google-flights-scraper`](https://apify.com/studio001/google-flights-scraper?fpr=fp2m8h) | Extract real-time Google Flights fares, airlines, flight numbers, stops, layovers, durations, CO2 emissions & booking tokens at $0 proxy cost. | $0.99 Free / $0.70 Gold per 1K (event: Google Flights itinerary scraped) | Live |
| [`studio001/booking-reviews-scraper`](https://apify.com/studio001/booking-reviews-scraper?fpr=fp2m8h) | Extract verified Booking.com hotel reviews with pros/cons text, 1-10 guest scores, room type, stay dates & hotel replies (zero add-ons). | $1.40 Free / $0.95 Gold per 1K (event: Booking.com review extracted) | Live |
| [`studio001/airbnb-listings-scraper`](https://apify.com/studio001/airbnb-listings-scraper?fpr=fp2m8h) | Extract Airbnb stay listings with nightly & total prices, ratings, reviews, GPS coordinates, Guest Favorite badges & photos ($0 proxy). | $0.59 / 1K Gold ($0.79 Free, verified on Cloud, launching next) | Launching |

_Prices read live from the Apify Store API at 2026-12-10T14:41:27Z (UTC). The Store page is the source of truth._
<!-- ACTOR-TABLE:END -->

## Glama MCP Directory

Studio 001 Agent Tools is published on the Official MCP Registry (`io.github.studio001inc/studio001-agent-tools`) and indexed on Glama:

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
