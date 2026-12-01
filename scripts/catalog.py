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
    {"slug": "google-trends-keyword-intel-api", "group": "competitive", "status": "launching",
     "job": "Google Trends interest over time, rising and breakout queries, and regional breakdown for keywords.",
     "query": "google trends", "must": ["trends"],
     "fallback_title": "Google Trends Keyword & Breakout Search API",
     "fallback_price": "$2.50 / 1K at Gold (announced, not live yet)"},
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
    {"slug": "hacker-news-show-hiring-intel-api", "group": "leads", "status": "launching",
     "job": "Search Hacker News stories, Show HN launches and parsed monthly Who's Hiring jobs (company, remote, salary, apply URLs).",
     "query": "hacker news", "must": ["hacker"],
     "fallback_title": "Hacker News Show HN & Who's Hiring Jobs API",
     "fallback_price": "$1.00 / 1K at Gold (verified on Cloud, launching next)"},
    {"slug": "npm-pypi-package-health-intel-api", "group": "competitive", "status": "launching",
     "job": "Inspect npm and PyPI packages for monthly downloads, SPDX licenses, release cadence, dependencies and PyPI vulnerabilities.",
     "query": "npm package", "must": ["npm"],
     "fallback_title": "npm & PyPI Package Health, Downloads & Vulnerability API",
     "fallback_price": "$1.50 / 1K at Gold (verified on Cloud, launching next)"},
    {"slug": "pubmed-arxiv-research-rag-api", "group": "content", "status": "launching",
     "job": "Search NCBI PubMed and arXiv papers with structured abstracts, DOIs, MeSH terms, PDF links and clean RAG Markdown.",
     "query": "pubmed", "must": ["pubmed"],
     "fallback_title": "PubMed & arXiv Research Papers to RAG Markdown API",
     "fallback_price": "$1.50 / 1K at Gold (verified on Cloud, launching next)"},
    {"slug": "polymarket-markets-orderbook-intel-api", "group": "finance", "status": "launching",
     "job": "Track active Polymarket prediction markets with live implied probabilities, 24h volume, liquidity and bid-ask spreads.",
     "query": "polymarket", "must": ["polymarket"],
     "fallback_title": "Polymarket Prediction Markets, Odds & Liquidity API",
     "fallback_price": "$1.50 / 1K at Gold (verified on Cloud, launching next)"},
    {"slug": "chrome-web-store-extensions-intel-api", "group": "ecommerce", "status": "launching",
     "job": "Extract Chrome Web Store extensions with exact user counts, ratings, versions, Manifest V3 info and public developer emails.",
     "query": "chrome web store", "must": ["chrome"],
     "fallback_title": "Chrome Web Store Extensions & Publisher Intel API",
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
