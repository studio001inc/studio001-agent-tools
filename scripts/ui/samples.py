"""Shared UI constants, short category labels, and verified smokeInput payloads for every catalog Actor.

Every Actor slug in scripts/catalog.py must exist in SAMPLE_INPUTS so the interactive
MCP & API Builder never falls back to a generic placeholder payload.
"""
import html

from catalog import ACTORS, CONTACT, GROUPS, NAMESPACE, PAGES_URL, REPO_URL, STORE_BASE, store_url

CLIENTS_REPO = "https://github.com/studio001inc/studio001-apify-clients"
N8N_TEMPLATES_URL = f"{CLIENTS_REPO}/tree/main/n8n"
N8N_EMAIL_TEMPLATE_URL = f"{CLIENTS_REPO}/blob/main/n8n/b2b_email_verify_crm_hygiene.json"
N8N_TECHSTACK_TEMPLATE_URL = f"{CLIENTS_REPO}/blob/main/n8n/yc_startup_techstack_ai_lead_scorer.json"
GLAMA_CONNECTOR_URL = "https://glama.ai/mcp/connectors/io.github.studio001inc/studio001-agent-tools"
GLAMA_SERVER_URL = "https://glama.ai/mcp/servers/studio001inc/studio001-agent-tools"
GLAMA_BADGE_URL = f"{GLAMA_CONNECTOR_URL}/badges/score.svg"
SERVERDEX_URL = "https://serverdex.io/server/io-github-studio001inc-studio001-agent-tools"
SERVERDEX_BADGE_URL = f"{SERVERDEX_URL}/report-badge.svg"
STUDIO_KR_URL = "https://studio001.co.kr"
ELSINORE_URL = "https://elsinore.app"
OG_IMAGE_URL = PAGES_URL.rstrip("/") + "/assets/studio001-og-1280x640.png?v=20261218"

GROUP_SHORT_LABELS = {
    "ecommerce": "E-Commerce",
    "competitive": "Competitive",
    "leads": "Leads",
    "finance": "Finance",
    "content": "Content",
    "travel": "Travel",
}

# Verified minimal valid input payloads sourced from each Actor's inputSchema / actors_manifest.json smokeInput.
SAMPLE_INPUTS = {
    "b2b-email-finder-smtp-mx-verifier": {
        "emailsToVerify": ["founder@stripe.com"],
        "smtpMode": "auto",
    },
    "website-tech-stack-whois-profiler": {
        "domains": ["apify.com", "stripe.com"],
        "includeDns": True,
        "includeRdap": True,
        "includeTls": True,
        "checkAiReadiness": True,
    },
    "tiktok-shop-products-sellers-api": {
        "mode": "category",
        "categoryUrls": ["https://shop.tiktok.com/us/c/beauty-personal-care/601450"],
        "maxProductsPerTarget": 5,
    },
    "tiktok-shop-best-sellers-scraper": {
        "categories": ["601450"],
        "maxProductsPerCategory": 25,
        "sortBy": "top_selling",
    },
    "tiktok-shop-seller-store-scraper": {
        "storeUrls": ["https://shop.tiktok.com/us/store/medicube-us/7495514739648989419"],
        "maxProductsPerStore": 20,
    },
    "oliveyoung-global-kr-beauty-api": {
        "mode": "search",
        "storefront": "global",
        "queries": ["serum"],
        "maxProductsPerQuery": 20,
    },
    "coupang-search-detail-pro-api": {
        "mode": "search",
        "queries": ["선크림"],
        "maxProductsPerQuery": 20,
        "excludeAds": True,
    },
    "google-ads-transparency-direct-rpc": {
        "domains": ["shopify.com"],
        "region": "US",
        "maxAdsPerTarget": 20,
    },
    "similarweb-traffic-channel-intel-api": {
        "domains": ["apify.com"],
        "includeKeywords": True,
        "includeCompetitors": True,
    },
    "ai-search-aeo-brand-monitor": {
        "queries": ["best crm software for small business"],
        "brandNames": ["HubSpot", "Salesforce"],
        "engines": ["google_aio"],
    },
    "google-trends-keyword-intel-api": {
        "keywords": ["ai agents"],
        "mode": "keyword_intel",
        "geo": "US",
        "timeframe": "today 12-m",
    },
    "ats-jobs-direct-api": {
        "boards": ["greenhouse:stripe", "ashby:openai"],
        "maxJobsPerBoard": 10,
        "includeDescription": True,
    },
    "youtube-transcript-chapters-pro-api": {
        "urls": ["https://www.youtube.com/watch?v=aircAruvnKk"],
        "includeChapters": True,
        "outputFormats": ["plainText", "chapterMarkdown"],
    },
    "instagram-reels-ai-transcript-hook-extractor": {
        "handles": ["nike", "ted"],
        "maxReelsPerHandle": 10,
        "language": "auto",
        "includeSrt": True,
        "chunkWords": 120,
    },
    "youtube-channel-search-pro-api": {
        "queries": ["AI automation"],
        "maxChannelsPerQuery": 10,
    },
    "naver-blog-cafe-pro-scraper": {
        "queries": ["올리브영 세럼"],
        "sources": ["blog", "cafe"],
        "maxPostsPerQuery": 15,
    },
    "google-hotels-multi-ota-monitor": {
        "queries": ["hotels in Tokyo"],
        "adults": 2,
        "currency": "USD",
        "maxResultsPerQuery": 10,
    },
    "shopify-app-store-intel-api": {
        "targets": ["email marketing", "klaviyo-email-marketing"],
        "maxAppsPerTarget": 10,
        "includeAppDetails": True,
    },
    "ycombinator-companies-founders-api": {
        "queries": ["AI agent", "stripe"],
        "maxCompaniesPerQuery": 10,
        "includeFoundersAndJobs": True,
    },
    "substack-newsletters-rag-api": {
        "publications": ["https://www.lennysnewsletter.com"],
        "sortBy": "new",
        "maxPostsPerPublication": 5,
    },
    "sec-edgar-filings-insider-api": {
        "tickersOrCiks": ["AAPL", "NVDA"],
        "forms": ["10-K", "10-Q", "8-K", "4"],
        "maxFilingsPerCompany": 5,
    },
    "hacker-news-show-hiring-intel-api": {
        "queries": ["Show HN AI agent", "who_is_hiring"],
        "itemTypes": ["story", "show_hn", "ask_hn"],
        "maxItemsPerQuery": 15,
    },
    "npm-pypi-package-health-intel-api": {
        "packages": ["npm:@modelcontextprotocol/sdk", "pypi:httpx"],
        "includeDownloads": True,
    },
    "pubmed-arxiv-research-rag-api": {
        "queries": ["large language model agents", "arxiv:2303.08774"],
        "sources": ["pubmed", "arxiv"],
        "maxPapersPerQuery": 10,
    },
    "polymarket-markets-orderbook-intel-api": {
        "queries": ["*", "bitcoin"],
        "sortBy": "volume24hr",
        "maxMarketsPerQuery": 15,
    },
    "chrome-web-store-extensions-intel-api": {
        "targets": ["kbfnbcaeplbcioakkpcpgfkobkghlhen", "ai writing"],
        "maxExtensionsPerTarget": 10,
        "includeDetails": True,
    },
    "enterprise-ats-workday-smartrecruiters-api": {
        "boards": ["smartrecruiters:BoschGroup", "workable:blueground"],
        "maxJobsPerBoard": 10,
    },
    "remote-jobs-multi-board-api": {
        "queries": ["python", "AI"],
        "sources": ["remoteok", "weworkremotely", "himalayas", "jobicy"],
        "maxJobsPerQuery": 15,
    },
    "github-trending-repos-intel-api": {
        "languages": ["all", "python"],
        "since": "daily",
        "maxReposPerLanguage": 15,
    },
    "huggingface-models-datasets-intel-api": {
        "queries": ["*", "qwen"],
        "entityTypes": ["models", "datasets", "spaces"],
        "maxItemsPerQuery": 10,
    },
    "apple-app-store-apps-reviews-api": {
        "targets": ["1232780281", "ai notes"],
        "country": "us",
        "maxAppsPerTarget": 2,
        "includeReviews": True,
        "maxReviewsPerApp": 3,
    },
    "google-patents-claims-intel-api": {
        "queries": ["large language model agent", "US11657025B2"],
        "maxPatentsPerQuery": 3,
        "includeFullDetails": False,
    },
    "podcast-rss-episodes-intel-api": {
        "targets": ["ai agents", "1434243584"],
        "country": "us",
        "maxPodcastsPerTarget": 2,
        "includeEpisodes": True,
        "maxEpisodesPerPodcast": 2,
    },
    "keyword-autocomplete-multiengine-api": {
        "seedKeywords": ["ai agent", "skincare serum"],
        "engines": ["google", "youtube", "amazon", "duckduckgo"],
        "expansionMode": "none",
        "country": "us",
        "language": "en",
        "maxSuggestionsPerSeed": 10,
    },
    "us-federal-contracts-grants-api": {
        "queries": ["artificial intelligence", "cybersecurity"],
        "sources": ["usaspending", "grants_gov"],
        "maxItemsPerQuery": 4,
    },
    "vscode-marketplace-extensions-api": {
        "targets": ["ms-python.python", "ai coding"],
        "sortBy": "installs",
        "maxExtensionsPerTarget": 4,
    },
    "google-play-apps-reviews-intel-api": {
        "targets": ["com.Slack", "ai notes"],
        "country": "us",
        "lang": "en",
        "maxAppsPerTarget": 2,
        "includeReviews": True,
        "maxReviewsPerApp": 3,
    },
    "wordpress-plugins-themes-intel-api": {
        "targets": ["wordpress-seo", "ai"],
        "assetType": "plugins",
        "maxItemsPerTarget": 3,
    },
    "wikipedia-wikimedia-pageviews-intel-api": {
        "targets": ["Artificial intelligence", "OpenAI"],
        "project": "en.wikipedia",
        "days": 14,
        "maxArticlesPerTarget": 2,
        "includeDailySeries": True,
    },
    "clinicaltrials-gov-studies-api": {
        "targets": ["obesity", "GLP-1"],
        "maxStudiesPerTarget": 3,
    },
    # Actors #41-#55 synced directly from studio001-apify-actors/actors_manifest.json smokeInput
    "openfda-recalls-drugs-safety-api": {
        "queries": ["insulin", "salmonella"],
        "datasets": ["drug_enforcement", "food_enforcement"],
        "maxRecordsPerQuery": 3,
    },
    "saramin-wanted-korea-jobs-api": {
        "queries": ["AI", "Python"],
        "sources": ["wanted"],
        "maxJobsPerQuery": 5,
    },
    "musinsa-kr-fashion-ranking-api": {
        "categories": ["000", "001"],
        "storeCode": "musinsa",
        "gender": "A",
        "period": "REALTIME",
        "maxProductsPerCategory": 10,
    },
    "dart-korea-filings-intel-api": {
        "companies": ["삼성전자", "SK하이닉스"],
        "maxFilingsPerCompany": 5,
    },
    "dexscreener-pairs-tokens-intel-api": {
        "targets": ["SOL", "boosts:top"],
        "maxPairsPerTarget": 5,
    },
    "website-llms-txt-sitemap-ai-audit-api": {
        "domains": ["docs.apify.com", "stripe.com"],
        "includeLlmsPreview": True,
        "includeSitemapSample": True,
        "maxSitemapUrls": 15,
    },
    "defillama-tvl-yields-intel-api": {
        "targets": ["protocols:top", "yields:top"],
        "minTvlUsd": 1000000,
        "maxRecordsPerTarget": 5,
    },
    "crates-io-rust-packages-intel-api": {
        "targets": ["tokio", "crate:serde"],
        "sort": "downloads",
        "includeReverseDeps": True,
        "maxCratesPerTarget": 5,
    },
    "docker-hub-images-tags-intel-api": {
        "targets": ["nginx", "tags:library/python"],
        "includeTags": True,
        "maxItemsPerTarget": 5,
    },
    "crossref-scholarly-citations-api": {
        "targets": ["retrieval augmented generation", "10.1038/s41586-020-2649-2"],
        "sort": "relevance",
        "maxResultsPerTarget": 5,
    },
    "osv-security-vulnerabilities-intel-api": {
        "targets": ["PyPI:urllib3", "id:GHSA-2xpw-w6gg-jr37"],
        "includeDetails": False,
        "maxVulnsPerTarget": 5,
    },
    "federal-register-us-regulations-api": {
        "targets": ["artificial intelligence", "doc:2026-10779"],
        "documentType": "ALL",
        "order": "newest",
        "maxDocumentsPerTarget": 5,
    },
    "geckoterminal-dex-pools-tokens-api": {
        "targets": ["trending:solana", "search:WETH"],
        "minReserveUsd": 0,
        "maxPoolsPerTarget": 5,
    },
    "worldbank-macro-indicators-data-api": {
        "targets": ["USA;KOR;DEU:NY.GDP.MKTP.CD", "country:KOR"],
        "mostRecentValues": 3,
        "excludeNullValues": True,
        "maxRecordsPerTarget": 10,
    },
    "nuget-dotnet-packages-intel-api": {
        "targets": ["Newtonsoft.Json", "pkg:Serilog"],
        "includePrerelease": False,
        "includeRegistrationMeta": True,
        "maxPackagesPerTarget": 5,
    },
    "coupang-search-scraper": {
        "queries": ["선크림"],
        "sort": "scoreDesc",
        "maxProductsPerQuery": 20,
        "excludeAds": True,
    },
    "coupang-product-detail-scraper": {
        "productUrls": ["https://www.coupang.com/vp/products/8515211110"],
        "maxProducts": 5,
    },
    "oliveyoung-reviews-scraper": {
        "targets": ["GA240824996", "sunscreen"],
        "language": "en",
        "maxReviewsPerProduct": 20,
    },
    "shopify-store-products-scraper": {
        "storeUrls": ["https://www.allbirds.com", "https://medicube.us"],
        "maxProductsPerStore": 25,
    },
    "trustpilot-reviews-scraper": {
        "domains": ["apify.com"],
        "maxReviewsPerDomain": 20,
        "sort": "recency",
        "languages": "all",
    },
    "google-flights-scraper": {
        "origin": "ICN",
        "destination": "NRT",
        "maxFlightsPerRoute": 20,
        "currency": "USD",
    },
    "zillow-search-scraper": {
        "locations": ["Austin, TX"],
        "listingType": "for_sale",
        "maxListingsPerLocation": 20,
        "maxPagesPerLocation": 1,
    },
    "booking-reviews-scraper": {
        "hotelUrls": ["https://www.booking.com/hotel/us/the-plaza.html"],
        "maxReviewsPerHotel": 25,
        "sort": "most_relevant",
    },
    "naver-place-reviews-scraper": {
        "targets": ["11620554", "성수동 카페"],
        "businessType": "restaurant",
        "maxReviewsPerPlace": 10,
    },
    "musinsa-reviews-scraper": {
        "targets": ["3849428"],
        "sort": "up_cnt_desc",
        "maxReviewsPerProduct": 10,
    },
    "amazon-bestsellers-scraper": {
        "categories": ["beauty"],
        "listType": "bestsellers",
        "marketplace": "US",
        "maxItemsPerCategory": 20,
    },
    "aliexpress-search-scraper": {
        "queries": ["wireless earbuds"],
        "sort": "default",
        "maxProductsPerQuery": 20,
        "currency": "USD",
        "shipToCountry": "US",
    },
    "airbnb-listings-scraper": {
        "locations": ["Austin, TX"],
        "adults": 2,
        "currency": "USD",
        "maxListingsPerLocation": 15,
    },
    "naver-place-search-scraper": {
        "queries": ["강남 맛집"],
        "maxPlacesPerQuery": 20,
    },
    "amazon-search-scraper": {
        "queries": ["wireless headphones"],
        "marketplace": "US",
        "sort": "featured",
        "excludeSponsored": True,
        "maxProductsPerQuery": 20,
    },
}

_missing_samples = [a["slug"] for a in ACTORS if a["slug"] not in SAMPLE_INPUTS]
if _missing_samples:
    raise RuntimeError(f"SAMPLE_INPUTS missing catalog Actors: {_missing_samples}")


def esc(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def format_actor_price(row):
    mine = row.get("ours") or {}
    p = mine.get("price")
    if not p:
        return mine.get("price_label") or "launching"
    if p.get("free_per_1k") is not None and p.get("gold_per_1k") is not None:
        if p["free_per_1k"] != p["gold_per_1k"]:
            return f"${p['gold_per_1k']:.2f}/1K Gold · ${p['free_per_1k']:.2f}/1K Free"
        return f"${p['gold_per_1k']:.2f}/1K"
    return "pay-per-event"


def live_price_snippet(data, slug, fallback_gold, fallback_free):
    for r in data.get("rows", []):
        if r.get("slug") == slug:
            p = (r.get("ours") or {}).get("price") or {}
            g = p.get("gold_per_1k")
            f = p.get("free_per_1k")
            if g is not None and f is not None:
                return f"${g:.2f} / 1K Gold (${f:.2f} Free)"
    return f"{fallback_gold} / 1K Gold ({fallback_free} Free)"


def catalog_payload_for_js(data):
    group_labels = dict(GROUPS)
    actors = []
    for r in data.get("rows", []):
        slug = r["slug"]
        actors.append({
            "slug": slug,
            "id": f"{NAMESPACE}/{slug}",
            "title": (r.get("ours") or {}).get("title") or slug,
            "group": r.get("group") or "other",
            "groupShort": GROUP_SHORT_LABELS.get(r.get("group"), r.get("group") or "Other"),
            "groupTitle": group_labels.get(r.get("group"), r.get("group") or "Other"),
            "status": r.get("status") or "live",
            "job": r.get("job") or "",
            "url": store_url(slug),
            "price": format_actor_price(r),
            "sample": SAMPLE_INPUTS[slug],
        })
    return {"namespace": NAMESPACE, "actors": actors}
