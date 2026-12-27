"""Single source of truth for the Studio 001 actor catalog used by every build script.

Each actor has the job it does (we group by job, not by website), the Apify Store search
query a buyer would type for that job, and the words a competitor listing must mention to
count as a real alternative for that query (filters out unrelated search hits).
"""

NAMESPACE = "studio001"
FPR = "fp2m8h"
STORE_BASE = "https://apify.com/studio001"
STORE_PROFILE_URL = f"{STORE_BASE}?fpr={FPR}"
REPO_URL = "https://github.com/studio001inc/studio001-agent-tools"
PAGES_URL = "https://studio001.dev/"
CONTACT = "studio001.kr@gmail.com"

GROUPS = [
    ("ecommerce", "Find winning e-commerce products and audit sellers"),
    ("competitive", "Watch competitors: ads, traffic, AI-search presence, demand"),
    ("leads", "Build and verify B2B lead lists"),
    ("content", "Turn video, newsletters and social posts into text for AI and RAG"),
    ("travel", "Monitor hotel prices across booking sites"),
]

# status: "live" (public in the Apify Store) or "launching" (scheduled, not public yet).
ACTORS = [
    {"slug": "tiktok-shop-products-sellers-api", "group": "ecommerce", "status": "live",
     "job": "Pull TikTok Shop US products by category, keyword or store with price range, units sold, rating and seller quality, plus datasetId chaining and previousDatasetId price/sales/rank change tracking; product pages (SKU stock) are not available right now ($2.40/1K Gold).",
     "query": "tiktok shop", "must": ["tiktok shop", "product"]},
    {"slug": "tiktok-shop-best-sellers-scraper", "group": "ecommerce", "status": "live",
     "job": "Track TikTok Shop US best sellers across 28 categories with estimated GMV, brand_name, FBT badges, datasetId chaining and previousDatasetId rank/sales velocity diffs ($1.80/1K Gold).",
     "query": "tiktok shop best sellers", "must": ["tiktok shop"]},
    {"slug": "tiktok-shop-seller-store-scraper", "group": "ecommerce", "status": "live",
     "job": "Audit TikTok Shop US seller stores: shop sales, followers, rating, official badge, feedback and reply rates, and the top 50 best sellers with store rank, plus seller-ID chaining and previousDatasetId change tracking ($1.80/1K Gold).",
     "query": "tiktok shop seller", "must": ["tiktok shop", "product"]},
    {"slug": "oliveyoung-global-kr-beauty-api", "group": "ecommerce", "status": "live",
     "job": "Track Olive Young (Global and Korea) beauty products, prices and best-seller rankings.",
     "query": "olive young", "must": ["olive"]},
    {"slug": "coupang-search-detail-pro-api", "group": "ecommerce", "status": "live",
     "job": "Search Coupang with organic rank, Rocket, price and stock, add each result's product page (brand, category, options), and monitor price, stock and new or removed products between runs.",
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
     "job": "Collect organizational role emails, official company phones and social links from domains or chained datasets. Personal emails, free webmail, personal mobiles and name guesses are excluded; empty, personal-only and failed domains cost $0.",
     "query": "website contact finder", "must": ["contact"]},
    {"slug": "ats-jobs-direct-api", "group": "leads", "status": "live",
     "job": "Pull open jobs straight from Greenhouse, Lever and Ashby job boards as hiring signals.",
     "query": "greenhouse jobs", "must": ["greenhouse"]},
    {"slug": "youtube-transcript-chapters-pro-api", "group": "content", "status": "live",
     "job": "Turn YouTube videos into transcripts with chapters (plain text, SRT, VTT, chapter markdown) for RAG.",
     "query": "youtube transcript", "must": ["transcript"]},
    {"slug": "instagram-reels-ai-transcript-hook-extractor", "group": "content", "status": "live",
     "job": "Transcribe Reels from URLs, creator handles or datasets, with hook analytics, optional SRT, timestamped text and RAG chunks.",
     "query": "instagram reels transcript", "must": ["instagram", "transcri"]},
    {"slug": "youtube-channel-search-pro-api", "group": "content", "status": "live",
     "job": "Find YouTube channels by keyword and resolve @handles to channel IDs and RSS feeds.",
     "query": "youtube channel scraper", "must": ["youtube", "channel"]},
    {"slug": "naver-blog-cafe-pro-scraper", "group": "content", "status": "live",
     "job": "Collect Korean Naver Blog and Naver Cafe posts by keyword, with comments.",
     "query": "naver blog", "must": ["naver"]},
    {"slug": "google-hotels-multi-ota-monitor", "group": "travel", "status": "live",
     "job": "Audit Google Hotels OTA rate parity, direct-vs-OTA gaps, multi-date curves, watched-hotel datasetId re-checks and price-drop diffs.",
     "query": "google hotels", "must": ["hotel"]},
    {"slug": "shopify-app-store-intel-api", "group": "ecommerce", "status": "live",
     "job": "Search Shopify App Store apps, pricing plans, Built for Shopify badges, developer metadata and merchant reviews.",
     "query": "shopify app store", "must": ["shopify", "app"]},
    {"slug": "website-tech-stack-whois-profiler", "group": "leads", "status": "live",
     "job": "Detect 50+ website technologies, email provider (MX/SPF/DMARC), IANA RDAP domain age, TLS cert and llms.txt AI readiness.",
     "query": "tech stack", "must": ["tech"]},
    {"slug": "substack-newsletters-rag-api", "group": "content", "status": "live",
     "job": "Extract Substack newsletter posts (custom domains or *.substack.com) into clean denoised RAG Markdown with engagement stats.",
     "query": "substack", "must": ["substack"]},
    {"slug": "chrome-web-store-extensions-intel-api", "group": "ecommerce", "status": "live",
     "job": "Extract Chrome Web Store extensions with exact user counts, ratings, versions, Manifest V3 info and public developer emails.",
     "query": "chrome web store", "must": ["chrome"]},
    {"slug": "enterprise-ats-workday-smartrecruiters-api", "group": "leads", "status": "live",
     "job": "Extract open jobs from SmartRecruiters and Workable career boards. Workday boards are accepted but often refused.",
     "query": "smartrecruiters jobs", "must": ["smartrecruiters"]},
    {"slug": "remote-jobs-multi-board-api", "group": "leads", "status": "live",
     "job": "Aggregate deduplicated remote jobs across RemoteOK, We Work Remotely, Himalayas and Jobicy with normalized USD salaries.",
     "query": "remote jobs", "must": ["remote"]},
    {"slug": "apple-app-store-apps-reviews-api", "group": "ecommerce", "status": "live",
     "job": "Extract Apple App Store iOS/macOS app search rankings, bundle ID metadata, ratings, versions and live customer reviews.",
     "query": "apple app store", "must": ["app store"]},
    {"slug": "google-patents-claims-intel-api", "group": "content", "status": "live",
     "job": "Search Google Patents and extract full abstracts, claim excerpts, assignees, inventors, CPC codes, citations and PDF URLs.",
     "query": "google patents", "must": ["patent"]},
    {"slug": "keyword-autocomplete-multiengine-api", "group": "competitive", "status": "live",
     "job": "Expand seed keywords across Google, YouTube, Amazon and DuckDuckGo autocomplete with A-Z/questions expansion and search intent.",
     "query": "keyword autocomplete", "must": ["keyword"]},
    {"slug": "google-play-apps-reviews-intel-api", "group": "ecommerce", "status": "live",
     "job": "Extract Android app metadata, exact install counts, rating histograms, developer emails and paginated reviews via batchexecute.",
     "query": "google play reviews", "must": ["play"]},
    {"slug": "saramin-wanted-korea-jobs-api", "group": "leads", "status": "live",
     "job": "Search job postings on Wanted (원티드), Korea's tech and startup job board, in Korean or English.",
     "query": "wanted korea jobs", "must": ["wanted", "korea"]},
    {"slug": "musinsa-kr-fashion-ranking-api", "group": "ecommerce", "status": "live",
     "job": "Get Musinsa Korea best-seller rankings by category, gender and period with KRW prices, discounts, review counts and live viewers.",
     "query": "musinsa", "must": ["musinsa"]},
    {"slug": "website-llms-txt-sitemap-ai-audit-api", "group": "competitive", "status": "live",
     "job": "Audit /llms.txt, /llms-full.txt, /robots.txt AI bot rules (GPTBot, ClaudeBot, PerplexityBot) and XML sitemaps cleanly.",
     "query": "llms.txt", "must": ["ai"]},
    {"slug": "coupang-search-scraper", "group": "ecommerce", "status": "live",
     "job": "Track Coupang search with batch keywords, named price/stock/rank monitors, previousDatasetId diffs and onlyChanges alerts ($0.99/1K Free, $0.79/1K Gold).",
     "query": "coupang search", "must": ["coupang"]},
    {"slug": "coupang-product-detail-scraper", "group": "ecommerce", "status": "live",
     "job": "Extract SKU-exact Coupang Korea details (쿠팡 상세) with Coupang Search Scraper datasetId chaining, price/seller/stock diffs, Rocket Wow, options & specs ($5.80/1K Gold).",
     "query": "coupang detail", "must": ["coupang"]},
    {"slug": "oliveyoung-reviews-scraper", "group": "ecommerce", "status": "live",
     "job": "Korean shoppers' Olive Young reviews (올리브영 리뷰) of Global products in Olive Young's English or Japanese translation with the Korean original, plus star filters, date windows and dataset chaining from Olive Young Scraper.",
     "query": "oliveyoung review", "must": ["oliveyoung"]},
    {"slug": "shopify-store-products-scraper", "group": "ecommerce", "status": "live",
     "job": "Extract full Shopify store product catalogs, variants, SKUs, prices, compare-at discounts & stock flags via direct JSON ($0 proxy).",
     "query": "shopify products", "must": ["shopify"]},
    {"slug": "trustpilot-reviews-scraper", "group": "leads", "status": "live",
     "job": "Get the newest Trustpilot reviews of any company with rating, text, date, verified status, company reply and TrustScore, up to 200 reviews per company.",
     "query": "trustpilot reviews", "must": ["trustpilot"]},
    {"slug": "google-flights-scraper", "group": "travel", "status": "live",
     "job": "Extract real-time Google Flights fares, airlines, flight numbers, stops, layovers, durations, CO2 emissions & booking tokens at $0 proxy cost.",
     "query": "google flights", "must": ["flights"]},
    {"slug": "zillow-search-scraper", "group": "leads", "status": "live",
     "job": "Scrape Zillow US real estate listings (for sale, for rent, recently sold) with price, Zestimate, beds, baths, sqft & lat/lng.",
     "query": "zillow search", "must": ["zillow"]},
    {"slug": "booking-reviews-scraper", "group": "travel", "status": "live",
     "job": "Extract verified Booking.com hotel reviews with pros/cons text, 1-10 guest scores, room type, stay dates & hotel replies (zero add-ons).",
     "query": "booking reviews", "must": ["booking"]},
    {"slug": "naver-place-reviews-scraper", "group": "leads", "status": "live",
     "job": "Extract cursor-paginated Naver Place & Naver Map visitor reviews (네이버 플레이스 리뷰) with ratings, voted keywords, visit counts, photos & owner replies.",
     "query": "naver place", "must": ["naver"]},
    {"slug": "musinsa-reviews-scraper", "group": "ecommerce", "status": "live",
     "job": "Extract Musinsa Korea product reviews (무신사 리뷰) with structured sizeFit/color/thickness surveys, height/weight, Musinsa Korea Fashion Ranking datasetId chaining & previousDatasetId/sinceDate incremental sync ($0.99/1K Free, $0.70/1K Gold).",
     "query": "musinsa reviews", "must": ["musinsa"]},
    {"slug": "naver-place-search-scraper", "group": "leads", "status": "live",
     "job": "Extract Naver Map & Naver Place business listings (네이버 지도·플레이스) with addresses, phones, GPS, ratings, visitor & blog reviews & booking links.",
     "query": "naver place", "must": ["naver"]},
]


def actor_ids():
    return [f"{NAMESPACE}/{a['slug']}" for a in ACTORS]


def store_url(slug):
    return f"{STORE_BASE}/{slug}?fpr={FPR}"


FULL_TOOLS = ["actors", "docs", "tasks"]
LEAN_TOOLS = ["fetch-actor-details"]
# Tools of FULL_TOOLS that mcp.apify.com serves without an Apify account (Apify MCP server README).
NO_ACCOUNT_TOOLS = ["search-actors", "fetch-actor-details", "search-apify-docs", "fetch-apify-docs"]
# endpoint/ (Cloudflare Worker): answers initialize and tools/list without a token, relays tool
# calls to mcp_url() with the caller's own Apify token. Published to the Official MCP Registry.
OPEN_MCP_URL = "https://agent-tools.studio001.dev/mcp"


def mcp_url(lean=False):
    tools = (LEAN_TOOLS if lean else FULL_TOOLS) + actor_ids()
    return "https://mcp.apify.com/?tools=" + ",".join(tools)
