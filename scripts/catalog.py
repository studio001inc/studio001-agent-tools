"""Single source of truth for the Studio 001 actor catalog used by every build script.

Each actor has the job it does (we group by job, not by website), the Apify Store search
query a buyer would type for that job, and the words a competitor listing must mention to
count as a real alternative for that query (filters out unrelated search hits).
"""

NAMESPACE = "studio001"
STORE_BASE = "https://apify.com/studio001"
REPO_URL = "https://github.com/yeongjunyoo/studio001-agent-tools"
PAGES_URL = "https://yeongjunyoo.github.io/studio001-agent-tools/"
CONTACT = "studio001.kr@gmail.com"

GROUPS = [
    ("ecommerce", "Find winning e-commerce products and audit sellers"),
    ("competitive", "Watch competitors: ads, traffic, AI-search presence, demand"),
    ("leads", "Build and verify B2B lead lists"),
    ("finance", "Track SEC filings, insider trades and financial disclosures"),
    ("content", "Turn video, newsletters and social posts into text for AI and RAG"),
    ("travel", "Monitor hotel prices across booking sites"),
]

# status: "live" (public in the Apify Store) or "launching" (scheduled, not public yet).
ACTORS = [
    {"slug": "tiktok-shop-products-sellers-api", "group": "ecommerce", "status": "live",
     "job": "Pull TikTok Shop US products by category, keyword, store or product URL, with SKUs, sold counts, ratings, reviews and seller metrics.",
     "query": "tiktok shop", "must": ["tiktok shop", "product"]},
    {"slug": "tiktok-shop-best-sellers-scraper", "group": "ecommerce", "status": "live",
     "job": "Rank TikTok Shop US best sellers per category or keyword, with estimated GMV, discount and a sales-velocity tier.",
     "query": "tiktok shop best sellers", "must": ["tiktok shop"]},
    {"slug": "tiktok-shop-seller-store-scraper", "group": "ecommerce", "status": "live",
     "job": "Audit a TikTok Shop seller storefront: shop sold count, followers, rating and the full product catalog.",
     "query": "tiktok shop seller", "must": ["tiktok shop", "product"]},
    {"slug": "oliveyoung-global-kr-beauty-api", "group": "ecommerce", "status": "live",
     "job": "Track Olive Young (Global and Korea) beauty products, prices and best-seller rankings.",
     "query": "olive young", "must": ["olive"]},
    {"slug": "coupang-search-detail-pro-api", "group": "ecommerce", "status": "live",
     "job": "Search Coupang (Korea) and pull product details: price, rating, organic rank, Rocket delivery flag.",
     "query": "coupang", "must": ["coupang"]},
    {"slug": "google-ads-transparency-direct-rpc", "group": "competitive", "status": "live",
     "job": "List an advertiser's search, image and video ads from the Google Ads Transparency Center.",
     "query": "google ads transparency", "must": ["google", "ads"]},
    {"slug": "similarweb-traffic-channel-intel-api", "group": "competitive", "status": "live",
     "job": "Get a domain's traffic estimate, channel mix, top keywords and competitors from public Similarweb pages.",
     "query": "similarweb", "must": ["similarweb"]},
    {"slug": "ai-search-aeo-brand-monitor", "group": "competitive", "status": "live",
     "job": "Check whether a brand shows up in Google AI Overviews, Perplexity and ChatGPT answers for your queries.",
     "query": "ai search visibility", "must": ["ai"]},
    {"slug": "google-trends-keyword-intel-api", "group": "competitive", "status": "live",
     "job": "Google Trends interest over time, rising and breakout queries, and regional breakdown for keywords.",
     "query": "google trends", "must": ["trends"]},
    {"slug": "b2b-email-finder-smtp-mx-verifier", "group": "leads", "status": "live",
     "job": "Verify B2B email deliverability with MX, SMTP and DNS (SPF/DMARC) checks.",
     "query": "email verifier", "must": ["email"]},
    {"slug": "ats-jobs-direct-api", "group": "leads", "status": "live",
     "job": "Pull open jobs straight from Greenhouse, Lever and Ashby job boards as hiring signals.",
     "query": "greenhouse jobs", "must": ["greenhouse"]},
    {"slug": "youtube-transcript-chapters-pro-api", "group": "content", "status": "live",
     "job": "Turn YouTube videos into transcripts with chapters (plain text, SRT, VTT, chapter markdown) for RAG.",
     "query": "youtube transcript", "must": ["transcript"]},
    {"slug": "instagram-reels-ai-transcript-hook-extractor", "group": "content", "status": "live",
     "job": "Transcribe public Instagram Reels and extract the opening 3-second hook.",
     "query": "instagram reels transcript", "must": ["instagram", "transcri"]},
    {"slug": "youtube-channel-search-pro-api", "group": "content", "status": "live",
     "job": "Find YouTube channels by keyword and resolve @handles to channel IDs and RSS feeds.",
     "query": "youtube channel scraper", "must": ["youtube", "channel"]},
    {"slug": "naver-blog-cafe-pro-scraper", "group": "content", "status": "live",
     "job": "Collect Korean Naver Blog and Naver Cafe posts by keyword, with comments.",
     "query": "naver blog", "must": ["naver"]},
    {"slug": "google-hotels-multi-ota-monitor", "group": "travel", "status": "live",
     "job": "Compare hotel prices across Booking.com, Expedia, Agoda and official sites from Google Hotels.",
     "query": "google hotels", "must": ["hotel"]},
    {"slug": "shopify-app-store-intel-api", "group": "ecommerce", "status": "live",
     "job": "Search Shopify App Store apps, pricing plans, Built for Shopify badges, developer metadata and merchant reviews.",
     "query": "shopify app store", "must": ["shopify", "app"]},
    {"slug": "website-tech-stack-whois-profiler", "group": "leads", "status": "live",
     "job": "Detect 50+ website technologies, email provider (MX/SPF/DMARC), IANA RDAP domain age, TLS cert and llms.txt AI readiness.",
     "query": "tech stack", "must": ["tech"]},
    {"slug": "ycombinator-companies-founders-api", "group": "leads", "status": "live",
     "job": "Search 6,400+ Y Combinator startups by batch/industry/hiring flag with live founder LinkedIn/X profiles and open roles.",
     "query": "ycombinator companies", "must": ["combinator"]},
    {"slug": "substack-newsletters-rag-api", "group": "content", "status": "live",
     "job": "Extract Substack newsletter posts (custom domains or *.substack.com) into clean denoised RAG Markdown with engagement stats.",
     "query": "substack", "must": ["substack"]},
    {"slug": "sec-edgar-filings-insider-api", "group": "finance", "status": "live",
     "job": "Pull official SEC EDGAR 10-K/10-Q/8-K filings, parsed Form 4 insider trading XML and US-GAAP XBRL key financials by ticker or CIK.",
     "query": "sec edgar", "must": ["sec"]},
    {"slug": "hacker-news-show-hiring-intel-api", "group": "leads", "status": "live",
     "job": "Search Hacker News stories, Show HN launches and parsed monthly Who's Hiring jobs (company, remote, salary, apply URLs).",
     "query": "hacker news", "must": ["hacker"]},
    {"slug": "npm-pypi-package-health-intel-api", "group": "competitive", "status": "live",
     "job": "Inspect npm and PyPI packages for monthly downloads, SPDX licenses, release cadence, dependencies and PyPI vulnerabilities.",
     "query": "npm package", "must": ["npm"]},
    {"slug": "pubmed-arxiv-research-rag-api", "group": "content", "status": "live",
     "job": "Search NCBI PubMed and arXiv papers with structured abstracts, DOIs, MeSH terms, PDF links and clean RAG Markdown.",
     "query": "pubmed", "must": ["pubmed"]},
    {"slug": "polymarket-markets-orderbook-intel-api", "group": "finance", "status": "live",
     "job": "Track active Polymarket prediction markets with live implied probabilities, 24h volume, liquidity and bid-ask spreads.",
     "query": "polymarket", "must": ["polymarket"]},
    {"slug": "chrome-web-store-extensions-intel-api", "group": "ecommerce", "status": "live",
     "job": "Extract Chrome Web Store extensions with exact user counts, ratings, versions, Manifest V3 info and public developer emails.",
     "query": "chrome web store", "must": ["chrome"]},
    {"slug": "enterprise-ats-workday-smartrecruiters-api", "group": "leads", "status": "live",
     "job": "Extract Fortune 500 open jobs directly from Workday CXS, SmartRecruiters and Workable JSON career portals.",
     "query": "workday jobs", "must": ["workday"]},
    {"slug": "remote-jobs-multi-board-api", "group": "leads", "status": "live",
     "job": "Aggregate deduplicated remote jobs across RemoteOK, We Work Remotely, Himalayas and Jobicy with normalized USD salaries.",
     "query": "remote jobs", "must": ["remote"]},
    {"slug": "github-trending-repos-intel-api", "group": "competitive", "status": "live",
     "job": "Track daily/weekly/monthly GitHub Trending repositories, star velocity, trending developers and direct repo stats.",
     "query": "github trending", "must": ["github"]},
    {"slug": "huggingface-models-datasets-intel-api", "group": "competitive", "status": "live",
     "job": "Query Hugging Face Hub models, datasets and Spaces for downloads, likes, trendingScore, licenses, pipeline tags and SDK.",
     "query": "huggingface", "must": ["hugging"]},
    {"slug": "apple-app-store-apps-reviews-api", "group": "ecommerce", "status": "live",
     "job": "Extract Apple App Store iOS/macOS app search rankings, bundle ID metadata, ratings, versions and live customer reviews.",
     "query": "apple app store", "must": ["app store"]},
    {"slug": "google-patents-claims-intel-api", "group": "content", "status": "live",
     "job": "Search Google Patents and extract full abstracts, claim excerpts, assignees, inventors, CPC codes, citations and PDF URLs.",
     "query": "google patents", "must": ["patent"]},
    {"slug": "podcast-rss-episodes-intel-api", "group": "content", "status": "live",
     "job": "Search Apple Podcasts and parse live RSS XML feeds for show metadata, MP3 audio URLs, show notes and transcript links.",
     "query": "podcast", "must": ["podcast"]},
    {"slug": "keyword-autocomplete-multiengine-api", "group": "competitive", "status": "live",
     "job": "Expand seed keywords across Google, YouTube, Amazon and DuckDuckGo autocomplete with A-Z/questions expansion and search intent.",
     "query": "keyword autocomplete", "must": ["keyword"]},
    {"slug": "us-federal-contracts-grants-api", "group": "leads", "status": "live",
     "job": "Search USAspending.gov federal contracts/awards and Grants.gov open funding opportunities via official US Gov JSON APIs.",
     "query": "government contracts", "must": ["government"]},
    {"slug": "vscode-marketplace-extensions-api", "group": "competitive", "status": "launching",
     "job": "Query Visual Studio Code Marketplace for extension install counts, ratings, versions, verified publisher domains and GitHub repos.",
     "query": "vscode extensions", "must": ["vscode"],
     "fallback_title": "VS Code Marketplace Extensions Intel API ($1.50/1K)",
     "fallback_price": "$1.50 / 1K at Gold (verified on Cloud, launching next)"},
    {"slug": "google-play-apps-reviews-intel-api", "group": "ecommerce", "status": "launching",
     "job": "Extract Android app metadata, exact install counts, rating histograms, developer emails and paginated reviews via batchexecute.",
     "query": "google play reviews", "must": ["play"],
     "fallback_title": "Google Play Apps & Reviews Intel API ($1.50/1K)",
     "fallback_price": "$1.50 / 1K at Gold (verified on Cloud, launching next)"},
    {"slug": "wordpress-plugins-themes-intel-api", "group": "competitive", "status": "launching",
     "job": "Query official WordPress.org 1.2 REST APIs for plugin and theme active installs, normalized 5-star ratings, downloads and PHP compatibility.",
     "query": "wordpress plugins", "must": ["wordpress"],
     "fallback_title": "WordPress Plugins & Themes Intel API ($1.20/1K)",
     "fallback_price": "$1.20 / 1K at Gold (verified on Cloud, launching next)"},
    {"slug": "wikipedia-wikimedia-pageviews-intel-api", "group": "content", "status": "launching",
     "job": "Pull official Wikimedia human pageviews timeseries, 7-day attention momentum and clean Wikipedia REST extracts for RAG and trend intel.",
     "query": "wikipedia pageviews", "must": ["wikipedia"],
     "fallback_title": "Wikipedia & Wikimedia Pageviews Intel API ($1.00/1K)",
     "fallback_price": "$1.00 / 1K at Gold (verified on Cloud, launching next)"},
    {"slug": "clinicaltrials-gov-studies-api", "group": "leads", "status": "launching",
     "job": "Search ClinicalTrials.gov REST API v2 for Phase 1-4 clinical studies, sponsors, interventions, enrollments and recruiting site locations.",
     "query": "clinicaltrials", "must": ["clinical"],
     "fallback_title": "ClinicalTrials.gov Studies & Pharma Pipeline API",
     "fallback_price": "$1.50 / 1K at Gold (verified on Cloud, launching next)"},
    {"slug": "openfda-recalls-drugs-safety-api", "group": "competitive", "status": "launching",
     "job": "Unify official openFDA drug, food and device enforcement recalls, FAERS safety events and Drugs@FDA approvals in one schema.",
     "query": "openfda", "must": ["fda"],
     "fallback_title": "openFDA Recalls, Drugs & Safety Events API",
     "fallback_price": "$1.50 / 1K at Gold (verified on Cloud, launching next)"},
]


def actor_ids():
    return [f"{NAMESPACE}/{a['slug']}" for a in ACTORS]


def store_url(slug):
    return f"{STORE_BASE}/{slug}"


FULL_TOOLS = ["actors", "docs", "tasks"]
LEAN_TOOLS = ["fetch-actor-details"]


def mcp_url(lean=False):
    tools = (LEAN_TOOLS if lean else FULL_TOOLS) + actor_ids()
    return "https://mcp.apify.com/?tools=" + ",".join(tools)
