"""Interactive browser tools (Instant DNS/Email/RDAP Diagnostic + MCP/API Quick-Config Builder)
embedded into docs/index.html and docs/diagnostic.html by scripts/build_compare.py.

Zero external CDNs, zero cookies, zero analytics. Everything runs locally in the user's browser
using CORS-open public APIs (Cloudflare DoH with Google DoH failover, and IANA RDAP via rdap.org).
"""
import html
import json

from catalog import CONTACT, GROUPS, NAMESPACE, PAGES_URL, REPO_URL, STORE_BASE

CLIENTS_REPO = "https://github.com/yeongjunyoo/studio001-apify-clients"
N8N_TEMPLATES_URL = f"{CLIENTS_REPO}/tree/main/n8n"
N8N_EMAIL_TEMPLATE_URL = f"{CLIENTS_REPO}/blob/main/n8n/b2b_email_verify_crm_hygiene.json"
N8N_TECHSTACK_TEMPLATE_URL = f"{CLIENTS_REPO}/blob/main/n8n/yc_startup_techstack_ai_lead_scorer.json"
GLAMA_CONNECTOR_URL = "https://glama.ai/mcp/connectors/io.github.yeongjunyoo/studio001-agent-tools"
GLAMA_SERVER_URL = "https://glama.ai/mcp/servers/yeongjunyoo/studio001-agent-tools"
GLAMA_BADGE_URL = f"{GLAMA_CONNECTOR_URL}/badges/score.svg"

# Curated minimal valid input payloads sourced directly from each live Actor's inputSchema.
SAMPLE_INPUTS = {
    "b2b-email-finder-smtp-mx-verifier": {
        "emailsToVerify": ["founder@stripe.com"],
        "smtpMode": "auto",
    },
    "website-tech-stack-whois-profiler": {
        "domains": ["apify.com", "stripe.com"],
        "includeDns": True,
        "includeRdap": True,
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
        "reelUrls": ["https://www.instagram.com/reel/DgNoup-u6oz/"],
        "language": "auto",
        "hookWindowSeconds": 3.5,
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
}


def _esc(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def _format_actor_price(row):
    mine = row.get("ours") or {}
    p = mine.get("price")
    if not p:
        return mine.get("price_label") or "n/a"
    if p.get("free_per_1k") is not None and p.get("gold_per_1k") is not None:
        if p["free_per_1k"] != p["gold_per_1k"]:
            return f"${p['gold_per_1k']:.2f}/1K Gold · ${p['free_per_1k']:.2f}/1K Free"
        return f"${p['gold_per_1k']:.2f}/1K"
    return "pay-per-event"


def _live_price_snippet(data, slug, fallback_gold, fallback_free):
    for r in data.get("rows", []):
        if r.get("slug") == slug:
            p = (r.get("ours") or {}).get("price") or {}
            g = p.get("gold_per_1k")
            f = p.get("free_per_1k")
            if g is not None and f is not None:
                return f"${g:.2f} / 1K Gold (${f:.2f} Free)"
    return f"{fallback_gold} / 1K Gold ({fallback_free} Free)"


TOOLS_CSS = """
:root{
  --bg:#ffffff;
  --surface:#f8fafc;
  --surface-2:#f1f5f9;
  --fg:#0f172a;
  --muted:#475569;
  --line:#e2e8f0;
  --line-strong:#cbd5e1;
  --accent:#2563eb;
  --accent-soft:#eff6ff;
  --accent-border:#bfdbfe;
  --ours-bg:#f0f9ff;
  --good:#047857;
  --good-bg:#ecfdf5;
  --good-border:#a7f3d0;
  --warn:#b45309;
  --warn-bg:#fffbeb;
  --warn-border:#fde68a;
  --bad:#b91c1c;
  --bad-bg:#fef2f2;
  --bad-border:#fecaca;
  --code-bg:#0f172a;
  --code-fg:#e2e8f0;
  --shadow:0 1px 2px rgba(15,23,42,.05),0 6px 20px rgba(15,23,42,.04);
  --mono:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,"Liberation Mono",monospace;
  --sans:system-ui,-apple-system,"Segoe UI",Roboto,Inter,Helvetica,Arial,sans-serif;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --bg:#0b1120;
    --surface:#111827;
    --surface-2:#1e293b;
    --fg:#f1f5f9;
    --muted:#94a3b8;
    --line:#1f2937;
    --line-strong:#334155;
    --accent:#60a5fa;
    --accent-soft:rgba(59,130,246,.14);
    --accent-border:rgba(96,165,250,.35);
    --ours-bg:rgba(56,189,248,.10);
    --good:#34d399;
    --good-bg:rgba(16,185,129,.12);
    --good-border:rgba(52,211,153,.32);
    --warn:#fbbf24;
    --warn-bg:rgba(245,158,11,.13);
    --warn-border:rgba(251,191,36,.34);
    --bad:#f87171;
    --bad-bg:rgba(239,68,68,.13);
    --bad-border:rgba(248,113,113,.35);
    --code-bg:#020617;
    --code-fg:#e2e8f0;
    --shadow:0 1px 2px rgba(0,0,0,.35),0 10px 28px rgba(0,0,0,.28);
  }
}
:root[data-theme="dark"]{
  --bg:#0b1120;
  --surface:#111827;
  --surface-2:#1e293b;
  --fg:#f1f5f9;
  --muted:#94a3b8;
  --line:#1f2937;
  --line-strong:#334155;
  --accent:#60a5fa;
  --accent-soft:rgba(59,130,246,.14);
  --accent-border:rgba(96,165,250,.35);
  --ours-bg:rgba(56,189,248,.10);
  --good:#34d399;
  --good-bg:rgba(16,185,129,.12);
  --good-border:rgba(52,211,153,.32);
  --warn:#fbbf24;
  --warn-bg:rgba(245,158,11,.13);
  --warn-border:rgba(251,191,36,.34);
  --bad:#f87171;
  --bad-bg:rgba(239,68,68,.13);
  --bad-border:rgba(248,113,113,.35);
  --code-bg:#020617;
  --code-fg:#e2e8f0;
  --shadow:0 1px 2px rgba(0,0,0,.35),0 10px 28px rgba(0,0,0,.28);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font:15px/1.6 var(--sans);color:var(--fg);background:var(--bg);-webkit-font-smoothing:antialiased}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
code,pre{font-family:var(--mono)}
code{background:var(--surface-2);color:var(--fg);padding:2px 6px;border-radius:5px;font-size:12.5px;border:1px solid var(--line)}
main{max-width:1180px;margin:0 auto;padding:24px 20px 72px}

/* Top nav */
.topbar{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--bg) 90%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.topbar-in{max-width:1180px;margin:0 auto;padding:12px 20px;display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:9px;font-weight:700;color:var(--fg);font-size:15px;letter-spacing:-.01em}
.brand:hover{text-decoration:none}
.brand-dot{width:10px;height:10px;border-radius:999px;background:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.nav-links{display:flex;align-items:center;gap:14px;flex-wrap:wrap;font-size:13.5px}
.nav-links a{color:var(--muted);font-weight:500}
.nav-links a:hover,.nav-links a.active{color:var(--fg);text-decoration:none}
.theme-btn{border:1px solid var(--line-strong);background:var(--surface);color:var(--fg);border-radius:8px;padding:5px 10px;font:500 12.5px/1 var(--sans);cursor:pointer}
.theme-btn:hover{border-color:var(--accent)}

/* Hero */
.hero{padding:26px 0 22px;border-bottom:1px solid var(--line);margin-bottom:24px}
.hero-kicker{display:inline-flex;align-items:center;gap:8px;font-size:12px;font-weight:600;color:var(--accent);background:var(--accent-soft);border:1px solid var(--accent-border);padding:4px 10px;border-radius:999px;margin-bottom:12px}
.hero h1{font-size:clamp(24px,3.2vw,34px);line-height:1.18;letter-spacing:-.025em;margin:0 0 10px}
.hero-sub{color:var(--muted);max-width:78ch;font-size:15.5px;margin:0}
.hero-stats{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.stat-pill{display:inline-flex;align-items:center;gap:6px;padding:5px 11px;border-radius:999px;font-size:12.5px;background:var(--surface);border:1px solid var(--line);color:var(--muted)}
.stat-pill b{color:var(--fg)}

/* Tool panels */
.tool-card{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:22px;margin:20px 0 28px;box-shadow:var(--shadow)}
.tool-head{display:flex;align-items:flex-start;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-bottom:14px}
.tool-head h2{margin:0;padding:0;border:none;font-size:20px;letter-spacing:-.015em}
.tool-head p{margin:4px 0 0;color:var(--muted);font-size:14px}
.badge{display:inline-flex;align-items:center;gap:5px;font-size:11.5px;font-weight:600;padding:3px 9px;border-radius:999px;border:1px solid var(--line);background:var(--surface-2);color:var(--muted);white-space:nowrap}
.badge-good{background:var(--good-bg);border-color:var(--good-border);color:var(--good)}
.badge-warn{background:var(--warn-bg);border-color:var(--warn-border);color:var(--warn)}
.badge-bad{background:var(--bad-bg);border-color:var(--bad-border);color:var(--bad)}
.badge-accent{background:var(--accent-soft);border-color:var(--accent-border);color:var(--accent)}

/* Diagnostic form */
.diag-form{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0 10px}
.diag-input{flex:1 1 280px;padding:11px 14px;border-radius:10px;border:1px solid var(--line-strong);background:var(--bg);color:var(--fg);font:15px/1.3 var(--mono);outline:none}
.diag-input:focus{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;padding:10px 16px;border-radius:10px;border:1px solid var(--line-strong);background:var(--bg);color:var(--fg);font:600 13.5px/1 var(--sans);cursor:pointer;text-decoration:none}
.btn:hover{border-color:var(--accent);text-decoration:none}
.btn-primary{background:var(--accent);border-color:var(--accent);color:#fff}
.btn-primary:hover{filter:brightness(1.06);color:#fff}
.btn-sm{padding:6px 11px;font-size:12.5px;border-radius:8px}
.btn:disabled{opacity:.6;cursor:wait}
.pills{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:8px 0 4px;font-size:12.5px;color:var(--muted)}
.pill{border:1px solid var(--line-strong);background:var(--bg);color:var(--fg);border-radius:999px;padding:4px 11px;font:500 12.5px/1.2 var(--mono);cursor:pointer}
.pill:hover{border-color:var(--accent);color:var(--accent);background:var(--accent-soft)}

/* Diagnostic results */
.diag-status{font-size:13px;color:var(--muted);margin:10px 0 0;min-height:20px;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.diag-error{margin-top:12px;padding:11px 14px;border-radius:10px;background:var(--bad-bg);border:1px solid var(--bad-border);color:var(--bad);font-size:13.5px}
.diag-out{margin-top:16px}
.diag-grid{display:grid;grid-template-columns:minmax(260px,340px) 1fr;gap:16px;align-items:start}
@media (max-width:860px){.diag-grid{grid-template-columns:1fr}}
.subcard{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:16px}
.subcard h3{margin:0 0 10px;font-size:14.5px;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);font-weight:700}

/* Score box */
.score-row{display:flex;align-items:center;gap:14px;margin-bottom:12px}
.score-ring{width:74px;height:74px;border-radius:999px;display:flex;flex-direction:column;align-items:center;justify-content:center;border:4px solid var(--line-strong);flex:0 0 auto}
.score-ring.good{border-color:var(--good);background:var(--good-bg);color:var(--good)}
.score-ring.warn{border-color:var(--warn);background:var(--warn-bg);color:var(--warn)}
.score-ring.bad{border-color:var(--bad);background:var(--bad-bg);color:var(--bad)}
.score-num{font:800 24px/1 var(--mono)}
.score-max{font:600 10.5px/1.2 var(--mono);opacity:.8}
.score-meta h4{margin:0;font-size:16px}
.score-meta p{margin:3px 0 0;font-size:12.5px;color:var(--muted)}
.check-list{list-style:none;margin:10px 0 0;padding:0;display:flex;flex-direction:column;gap:7px}
.check-item{display:flex;align-items:flex-start;justify-content:space-between;gap:10px;font-size:13px;padding:7px 9px;border-radius:8px;background:var(--surface);border:1px solid var(--line)}
.check-item .ci-left{display:flex;gap:7px;align-items:flex-start}
.ci-dot{font-weight:800;font-family:var(--mono);line-height:1.3}
.ci-dot.good{color:var(--good)}.ci-dot.warn{color:var(--warn)}.ci-dot.bad{color:var(--bad)}
.ci-pts{font:600 12px/1.3 var(--mono);color:var(--muted);white-space:nowrap}

/* Stack badges & KV grid */
.stack-wrap{display:flex;flex-wrap:wrap;gap:7px;margin-top:6px}
.stack-badge{display:inline-flex;align-items:center;gap:6px;padding:5px 10px;border-radius:8px;border:1px solid var(--line-strong);background:var(--surface);font-size:12.5px;font-weight:600}
.stack-cat{font-size:10.5px;font-weight:700;text-transform:uppercase;letter-spacing:.03em;padding:1px 6px;border-radius:5px;background:var(--accent-soft);color:var(--accent)}
.stack-cat.mail{background:var(--good-bg);color:var(--good)}
.stack-cat.dns{background:var(--accent-soft);color:var(--accent)}
.stack-cat.send{background:var(--warn-bg);color:var(--warn)}
.kv-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;margin-top:8px}
.kv{padding:9px 11px;border-radius:9px;background:var(--surface);border:1px solid var(--line)}
.kv-k{font-size:11.5px;color:var(--muted);text-transform:uppercase;letter-spacing:.04em;font-weight:600}
.kv-v{font:600 13.5px/1.35 var(--mono);margin-top:3px;word-break:break-word}
.dns-block{margin-top:12px;display:grid;gap:10px}
.rec-box{padding:10px 12px;border-radius:9px;background:var(--surface);border:1px solid var(--line);font-size:12.5px}
.rec-box summary{cursor:pointer;font-weight:600;color:var(--fg)}
.rec-list{margin:8px 0 0;padding-left:18px;font-family:var(--mono);font-size:12px;word-break:break-all;color:var(--muted)}
.rec-list li{margin:3px 0}
.raw-bar{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-top:14px}
.code-pre{margin:10px 0 0;padding:14px;border-radius:10px;background:var(--code-bg);color:var(--code-fg);overflow:auto;font:12.5px/1.55 var(--mono);max-height:380px;border:1px solid var(--line-strong)}

/* Honest CTA box */
.cta-box{margin-top:16px;padding:16px 18px;border-radius:12px;background:var(--accent-soft);border:1px solid var(--accent-border)}
.cta-box h4{margin:0 0 6px;font-size:15px}
.cta-box p{margin:0 0 12px;font-size:13.5px;color:var(--muted)}
.cta-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}
.cta-card{background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:13px 14px;display:flex;flex-direction:column;justify-content:space-between;gap:10px}
.cta-card-title{font:700 13.5px/1.3 var(--mono);color:var(--fg)}
.cta-card-price{font-size:12.5px;font-weight:600;color:var(--good);margin-top:2px}
.cta-card-desc{font-size:12.5px;color:var(--muted);margin-top:4px}
.cta-links{display:flex;flex-wrap:wrap;gap:8px;align-items:center}

/* Tool 2: MCP & API Quick-Config Builder */
.builder-grid{display:grid;grid-template-columns:minmax(270px,360px) 1fr;gap:18px;align-items:start}
@media (max-width:900px){.builder-grid{grid-template-columns:1fr}}
.actor-picker{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:14px}
.picker-search{width:100%;padding:8px 11px;border-radius:8px;border:1px solid var(--line-strong);background:var(--surface);color:var(--fg);font:13.5px/1.3 var(--sans);margin-bottom:10px}
.preset-row{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px}
.preset-btn{border:1px solid var(--line-strong);background:var(--surface);color:var(--fg);border-radius:7px;padding:4px 8px;font:600 11.5px/1.2 var(--sans);cursor:pointer}
.preset-btn:hover{border-color:var(--accent);color:var(--accent)}
.actor-list{max-height:370px;overflow:auto;border:1px solid var(--line);border-radius:9px;padding:6px;display:flex;flex-direction:column;gap:4px;background:var(--surface)}
.actor-group-lbl{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);padding:6px 6px 2px}
.actor-row{display:flex;align-items:flex-start;gap:8px;padding:6px 7px;border-radius:7px;cursor:pointer;font-size:12.5px;border:1px solid transparent}
.actor-row:hover{background:var(--bg);border-color:var(--line)}
.actor-row.primary{background:var(--accent-soft);border-color:var(--accent-border)}
.actor-row input{margin-top:2px;cursor:pointer}
.actor-row-slug{font:600 12px/1.3 var(--mono);color:var(--fg);word-break:break-word}
.actor-row-meta{font-size:11.5px;color:var(--muted)}
.builder-out{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:16px}
.builder-controls{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:12px}
.primary-select{padding:7px 10px;border-radius:8px;border:1px solid var(--line-strong);background:var(--surface);color:var(--fg);font:600 12.5px/1.2 var(--mono);max-width:100%}
.tab-bar{display:flex;gap:6px;flex-wrap:wrap;border-bottom:1px solid var(--line);padding-bottom:10px;margin-bottom:12px}
.tab-btn{border:1px solid var(--line-strong);background:var(--surface);color:var(--muted);border-radius:8px;padding:7px 12px;font:600 12.5px/1 var(--sans);cursor:pointer}
.tab-btn.active{background:var(--accent);border-color:var(--accent);color:#fff}
.snippet-head{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:6px;font-size:12.5px;color:var(--muted)}
.toggle-lbl{display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:var(--muted);cursor:pointer}

/* Honest comparison section (existing tables preserved cleanly) */
h2.section-h{font-size:22px;margin:48px 0 8px;padding-top:16px;border-top:2px solid var(--line-strong);letter-spacing:-.015em}
h3.actor-h{font-size:17px;margin:28px 0 4px}
p{margin:6px 0}
.muted{color:var(--muted)}
.box{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:16px 0}
.table-wrap{overflow-x:auto;margin:10px 0 6px;border:1px solid var(--line);border-radius:10px}
table{width:100%;border-collapse:collapse;font-size:13.5px;min-width:680px}
th,td{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
tr:last-child td{border-bottom:none}
th{background:var(--surface);font-weight:600;color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.03em}
tr.ours td{background:var(--ours-bg)}
.tag{display:inline-block;font-size:11.5px;padding:1px 7px;border-radius:999px;border:1px solid var(--line-strong);margin:2px 0;background:var(--surface)}
.worse{color:var(--bad)}.better{color:var(--good)}.same{color:var(--muted)}
ul{margin:6px 0 6px 20px;padding:0}
.footer{margin-top:48px;padding-top:18px;border-top:1px solid var(--line);font-size:13px;color:var(--muted)}
.hidden{display:none !important}
"""


def render_site_header(active_page="index"):
    is_diag = active_page == "diagnostic"
    nav_diag_href = "#diagnostic" if not is_diag else "#diagnostic"
    nav_mcp_href = "#mcp-builder"
    nav_cmp_href = "#compare" if not is_diag else "./#compare"
    nav_sub = (
        f'<a href="./diagnostic.html">Standalone Tool</a>'
        if not is_diag
        else f'<a href="./">Full Price Comparison</a>'
    )
    return f"""<header class="topbar">
  <div class="topbar-in">
    <a class="brand" href="./"><span class="brand-dot" aria-hidden="true"></span>Studio 001 Agent Tools</a>
    <nav class="nav-links" aria-label="Primary">
      <a href="{nav_diag_href}" class="{'active' if is_diag else ''}">Instant Diagnostic</a>
      <a href="{nav_mcp_href}">MCP &amp; API Builder</a>
      <a href="{nav_cmp_href}">Price Comparison</a>
      {nav_sub}
      <a href="{_esc(REPO_URL)}">GitHub</a>
      <a href="{_esc(STORE_BASE)}">Apify Store</a>
      <button type="button" id="theme-toggle" class="theme-btn" aria-label="Toggle color theme">Theme</button>
    </nav>
  </div>
</header>"""


def render_tools_section(data, standalone=False):
    live_rows = [r for r in data.get("rows", []) if r.get("status") == "live"]
    total_rows = len(data.get("rows", []))
    email_price = _live_price_snippet(data, "b2b-email-finder-smtp-mx-verifier", "$0.49", "$0.75")
    tech_price = _live_price_snippet(data, "website-tech-stack-whois-profiler", "$2.00", "$3.00")

    kicker = "Zero-login · 100% Client-Side · Live DNS-over-HTTPS + RDAP"
    h1_title = (
        "Free Instant Domain, B2B Email &amp; Tech-Stack Diagnostic"
        if standalone
        else "Free Instant DNS / B2B Email Diagnostic &amp; Studio 001 MCP Hub"
    )
    hero_sub = (
        "Inspect live MX, SPF, DMARC, DNS/SaaS tech stack, and RDAP domain age in under 2 seconds directly "
        "from your browser — no signup, no proxy, no cookies. Need port-25 SMTP verification, HTTP headers, "
        "llms.txt checks, or 10,000-row batch runs? Generate ready-to-run Apify MCP/REST configs below."
    )

    return f"""<section class="hero">
  <div class="hero-kicker">{kicker}</div>
  <h1>{h1_title}</h1>
  <p class="hero-sub">{hero_sub}</p>
  <div class="hero-stats">
    <span class="stat-pill"><b>{len(live_rows)}</b> live pay-per-event Apify Actors ({total_rows} in catalog)</span>
    <span class="stat-pill"><b>Official MCP Registry:</b> <code>io.github.yeongjunyoo/studio001-agent-tools</code></span>
    <span class="stat-pill"><b>Glama MCP:</b> <a href="{_esc(GLAMA_CONNECTOR_URL)}">Connector</a> · <a href="{_esc(GLAMA_SERVER_URL)}">Server</a></span>
    <span class="stat-pill"><b>Privacy:</b> 0 cookies · 0 trackers · direct browser DoH</span>
  </div>
</section>

<section id="diagnostic" class="tool-card" aria-labelledby="diag-heading">
  <div class="tool-head">
    <div>
      <h2 id="diag-heading">Tool 1 · Instant Domain &amp; B2B Email Diagnostic</h2>
      <p>Live MX, SPF, DMARC, DNS-inferred mail/cloud/SaaS stack, and IANA RDAP age check via Cloudflare DoH (with automatic Google DoH failover).</p>
    </div>
    <span class="badge badge-good">Live · No Login Required</span>
  </div>

  <form id="diag-form" class="diag-form" novalidate>
    <input id="diag-input" class="diag-input" type="text" autocomplete="off" spellcheck="false"
      placeholder="Enter a domain or email (e.g. stripe.com or founder@stripe.com)"
      aria-label="Domain or email address" value="apify.com">
    <button id="diag-submit" class="btn btn-primary" type="submit">Run Diagnostic</button>
    <button id="diag-share" class="btn" type="button" title="Copy direct shareable URL for this check">Copy Share Link</button>
  </form>

  <div class="pills" aria-label="One-click examples">
    <span>Try live:</span>
    <button type="button" class="pill" data-example="stripe.com">stripe.com</button>
    <button type="button" class="pill" data-example="apify.com">apify.com</button>
    <button type="button" class="pill" data-example="linear.app">linear.app</button>
    <button type="button" class="pill" data-example="hello@notion.so">hello@notion.so</button>
  </div>

  <div id="diag-status" class="diag-status" aria-live="polite"></div>
  <div id="diag-error" class="diag-error hidden" role="alert"></div>

  <div id="diag-results" class="diag-out hidden">
    <div class="diag-grid">
      <div class="subcard">
        <h3>Deliverability &amp; Security Score</h3>
        <div class="score-row">
          <div id="score-ring" class="score-ring">
            <span id="score-val" class="score-num">--</span>
            <span class="score-max">/ 100</span>
          </div>
          <div class="score-meta">
            <h4 id="score-grade">—</h4>
            <p id="score-target"></p>
          </div>
        </div>
        <div id="email-flags" class="stack-wrap" style="margin-bottom:8px"></div>
        <ul id="score-breakdown" class="check-list"></ul>
      </div>

      <div style="display:flex;flex-direction:column;gap:14px">
        <div class="subcard">
          <h3>Detected Mail, Cloud &amp; Marketing Stack</h3>
          <p class="muted" style="font-size:12.5px;margin:0 0 8px">Inferred purely from live MX, NS, and TXT DNS records (hover any badge to inspect the matched record).</p>
          <div id="stack-badges" class="stack-wrap"></div>
        </div>

        <div class="subcard">
          <h3>RDAP Domain Registration &amp; Age</h3>
          <div id="rdap-content" class="kv-grid"></div>
        </div>

        <div class="subcard">
          <h3>Live DNS Records (MX · SPF · DMARC · NS · A)</h3>
          <div id="dns-records" class="dns-block"></div>
          <div class="raw-bar">
            <button type="button" id="toggle-raw-json" class="btn btn-sm">Show Raw DNS/RDAP JSON</button>
            <button type="button" id="copy-raw-json" class="btn btn-sm">Copy JSON</button>
          </div>
          <pre id="raw-json-pre" class="code-pre hidden"></pre>
        </div>
      </div>
    </div>

    <div class="cta-box">
      <h4>Need what a browser cannot check?</h4>
      <p>Browser DNS-over-HTTPS checks cannot run port-25 SMTP <code>RCPT TO</code> handshakes (mailbox-exists &amp; catch-all detection), fetch <code>llms.txt</code> or HTTP security headers (blocked by CORS), inspect TLS certificates, or batch 10,000 domains. Run our pay-per-event Apify Actors with $0 charged on errors or invalid results:</p>
      <div class="cta-cards">
        <div class="cta-card">
          <div>
            <div class="cta-card-title">studio001/b2b-email-finder-smtp-mx-verifier</div>
            <div class="cta-card-price">{_esc(email_price)} · $0 on invalid</div>
            <div class="cta-card-desc">Port-25 SMTP RCPT TO verification, catch-all detection, corporate email pattern finding, MX/SPF/DMARC in bulk.</div>
          </div>
          <div class="cta-links">
            <a class="btn btn-primary btn-sm" href="{_esc(STORE_BASE)}/b2b-email-finder-smtp-mx-verifier">Open on Apify Store</a>
            <a class="btn btn-sm" href="{_esc(N8N_EMAIL_TEMPLATE_URL)}">n8n Workflow</a>
          </div>
        </div>
        <div class="cta-card">
          <div>
            <div class="cta-card-title">studio001/website-tech-stack-whois-profiler</div>
            <div class="cta-card-price">{_esc(tech_price)} · $0 on errors</div>
            <div class="cta-card-desc">50+ HTML/header tech signatures, full DNS/MX/SPF/DMARC, IANA RDAP/WHOIS age, TLS cert expiry, and <code>llms.txt</code> AI-readiness.</div>
          </div>
          <div class="cta-links">
            <a class="btn btn-primary btn-sm" href="{_esc(STORE_BASE)}/website-tech-stack-whois-profiler">Open on Apify Store</a>
            <a class="btn btn-sm" href="{_esc(N8N_TECHSTACK_TEMPLATE_URL)}">n8n Workflow</a>
          </div>
        </div>
      </div>
      <div style="margin-top:12px;display:flex;gap:10px;flex-wrap:wrap;align-items:center">
        <button type="button" id="send-to-builder" class="btn btn-sm">Use this target in MCP &amp; API Builder ↓</button>
        <a class="btn btn-sm" href="{_esc(N8N_TEMPLATES_URL)}">Browse all n8n templates</a>
      </div>
    </div>
  </div>
</section>

<section id="mcp-builder" class="tool-card" aria-labelledby="builder-heading">
  <div class="tool-head">
    <div>
      <h2 id="builder-heading">Tool 2 · Interactive Apify MCP &amp; API Quick-Config Builder</h2>
      <p>Pick any combination of our {len(live_rows)} live Actors to generate copy-ready Claude Desktop / Cursor MCP configs, Standby REST cURL (<code>/api/run</code>), Python, and n8n HTTP Request nodes.</p>
    </div>
    <span class="badge badge-accent">{len(live_rows)} Live Actors</span>
  </div>

  <div class="builder-grid">
    <div class="actor-picker">
      <input id="actor-filter" class="picker-search" type="search" placeholder="Filter {len(live_rows)} live Actors (e.g. email, tiktok, sec, yc)..." aria-label="Filter Actors">
      <div class="preset-row" aria-label="Quick presets">
        <button type="button" class="preset-btn" data-preset="b2b">B2B Leads</button>
        <button type="button" class="preset-btn" data-preset="ecom">TikTok &amp; E-com</button>
        <button type="button" class="preset-btn" data-preset="rag">AI / RAG</button>
        <button type="button" class="preset-btn" data-preset="all">All Live</button>
        <button type="button" class="preset-btn" data-preset="clear">Reset</button>
      </div>
      <div id="actor-list" class="actor-list" role="group" aria-label="Select Studio 001 Actors"></div>
      <p id="selected-count" class="muted" style="font-size:12px;margin:8px 0 0"></p>
    </div>

    <div class="builder-out">
      <div class="builder-controls">
        <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">
          <label for="primary-actor" style="font-size:12.5px;font-weight:600;color:var(--muted)">REST / Python / n8n Actor:</label>
          <select id="primary-actor" class="primary-select"></select>
        </div>
        <label class="toggle-lbl">
          <input type="checkbox" id="mcp-include-helpers" checked>
          Include Apify helpers (<code>actors,docs,tasks</code>)
        </label>
      </div>

      <div class="tab-bar" role="tablist" aria-label="Config output format">
        <button type="button" class="tab-btn active" role="tab" aria-selected="true" data-tab="mcp">Claude / Cursor MCP</button>
        <button type="button" class="tab-btn" role="tab" aria-selected="false" data-tab="curl">cURL (Standby /api/run)</button>
        <button type="button" class="tab-btn" role="tab" aria-selected="false" data-tab="python">Python</button>
        <button type="button" class="tab-btn" role="tab" aria-selected="false" data-tab="n8n">n8n HTTP Request</button>
      </div>

      <div class="snippet-head">
        <span id="snippet-caption"></span>
        <div style="display:flex;gap:8px;align-items:center">
          <a id="snippet-store-link" class="btn btn-sm" href="{_esc(STORE_BASE)}">Actor Store Page</a>
          <button type="button" id="copy-snippet" class="btn btn-primary btn-sm">Copy Config</button>
        </div>
      </div>
      <pre id="snippet-output" class="code-pre"></pre>
    </div>
  </div>
</section>"""


def _catalog_payload_for_js(data):
    group_labels = dict(GROUPS)
    actors = []
    for r in data.get("rows", []):
        if r.get("status") != "live":
            continue
        slug = r["slug"]
        actors.append({
            "slug": slug,
            "id": f"{NAMESPACE}/{slug}",
            "title": (r.get("ours") or {}).get("title") or slug,
            "group": r.get("group") or "other",
            "groupTitle": group_labels.get(r.get("group"), r.get("group") or "Other"),
            "job": r.get("job") or "",
            "url": (r.get("ours") or {}).get("url") or f"{STORE_BASE}/{slug}",
            "price": _format_actor_price(r),
            "sample": SAMPLE_INPUTS.get(slug, {"maxItems": 10}),
        })
    return {"namespace": NAMESPACE, "actors": actors}


TOOLS_JS = r"""
(function () {
  "use strict";

  // ---------- Theme toggle (no cookies) ----------
  const root = document.documentElement;
  const themeBtn = document.getElementById("theme-toggle");
  function currentTheme() {
    const explicit = root.getAttribute("data-theme");
    if (explicit) return explicit;
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }
  function syncThemeBtn() {
    if (!themeBtn) return;
    themeBtn.textContent = currentTheme() === "dark" ? "Light mode" : "Dark mode";
  }
  try {
    const saved = window.localStorage && localStorage.getItem("s001_theme");
    if (saved === "dark" || saved === "light") root.setAttribute("data-theme", saved);
  } catch (_) {}
  syncThemeBtn();
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      const next = currentTheme() === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { if (window.localStorage) localStorage.setItem("s001_theme", next); } catch (_) {}
      syncThemeBtn();
    });
  }

  // ---------- Helpers ----------
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function copyText(text, btn, defaultLabel) {
    const done = function () {
      if (!btn) return;
      const orig = defaultLabel || btn.textContent;
      btn.textContent = "Copied!";
      setTimeout(function () { btn.textContent = orig; }, 1600);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done).catch(function () { fallbackCopy(text); done(); });
    } else {
      fallbackCopy(text);
      done();
    }
  }
  function fallbackCopy(text) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (_) {}
    document.body.removeChild(ta);
  }

  // ---------- Tool 1: Live DNS-over-HTTPS + RDAP Diagnostic ----------
  const FREE_DOMAINS = new Set([
    "gmail.com","googlemail.com","yahoo.com","yahoo.co.jp","outlook.com","hotmail.com","live.com",
    "msn.com","icloud.com","me.com","mac.com","proton.me","protonmail.com","aol.com","zoho.com",
    "gmx.com","gmx.net","fastmail.com","yandex.com","yandex.ru","naver.com","daum.net","hanmail.net",
    "qq.com","163.com","126.com","mail.com"
  ]);
  const DISPOSABLE_DOMAINS = new Set([
    "mailinator.com","guerrillamail.com","guerrillamail.net","sharklasers.com","tempmail.com",
    "temp-mail.org","10minutemail.com","yopmail.com","trashmail.com","throwawaymail.com",
    "getnada.com","dispostable.com","maildrop.cc","fakeinbox.com","mohmal.com","emailondeck.com",
    "mintemail.com","burnermail.io","tempail.com","getairmail.com","mytemp.email","mailsac.com"
  ]);
  const ROLE_PREFIXES = new Set([
    "info","hello","hi","hey","sales","support","admin","administrator","contact","help","billing",
    "accounts","accounting","finance","hr","jobs","careers","recruiting","team","press","media",
    "marketing","security","abuse","postmaster","hostmaster","webmaster","noreply","no-reply",
    "donotreply","do-not-reply","privacy","legal","compliance","office","enquiries","inquiries",
    "partners","partnerships","feedback","newsletter","notifications","ops","devops","it"
  ]);
  const EXEC_ROLE_PREFIXES = new Set(["founder","founders","ceo","cto","cfo","coo","owner"]);

  function parseTarget(raw) {
    let v = String(raw || "").trim();
    if (!v) return { error: "Enter a domain (e.g. stripe.com) or email address (e.g. founder@stripe.com)." };
    v = v.replace(/^mailto:/i, "").trim();
    if (v.includes("@")) {
      const parts = v.split("@");
      if (parts.length !== 2 || !parts[0] || !parts[1]) {
        return { error: "Invalid email syntax. Example: founder@stripe.com" };
      }
      const local = parts[0].trim().toLowerCase();
      const domain = parts[1].trim().toLowerCase().replace(/\.+$/, "");
      if (!/^[a-z0-9.!#$%&'*+/=?^_`{|}~-]+$/i.test(local) || !isValidDomain(domain)) {
        return { error: "Invalid email or domain format. Example: founder@stripe.com" };
      }
      return { mode: "email", email: local + "@" + domain, local: local, domain: domain };
    }
    let d = v.replace(/^https?:\/\//i, "").split(/[/?#]/)[0].split(":")[0].toLowerCase().replace(/\.+$/, "");
    d = d.replace(/^www\./, "");
    if (!isValidDomain(d)) {
      return { error: "Enter a valid domain (e.g. apify.com) or email address (e.g. hello@notion.so)." };
    }
    return { mode: "domain", email: null, local: null, domain: d };
  }

  function isValidDomain(d) {
    return /^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)+$/.test(d);
  }

  function unquoteTxt(raw) {
    const s = String(raw || "").trim();
    if (!s.startsWith('"')) return s;
    const chunks = [];
    const re = /"((?:\\.|[^"\\])*)"/g;
    let m;
    while ((m = re.exec(s)) !== null) {
      chunks.push(m[1].replace(/\\"/g, '"').replace(/\\\\/g, "\\"));
    }
    return chunks.length ? chunks.join("") : s.replace(/^"|"$/g, "");
  }

  async function fetchJsonTimeout(url, opts, ms) {
    const ctrl = new AbortController();
    const timer = setTimeout(function () { ctrl.abort(); }, ms);
    try {
      const res = await fetch(url, Object.assign({}, opts || {}, { signal: ctrl.signal }));
      if (!res.ok) throw new Error("HTTP " + res.status);
      return await res.json();
    } finally {
      clearTimeout(timer);
    }
  }

  async function queryDoH(name, type) {
    const q = encodeURIComponent(name);
    const t = encodeURIComponent(type);
    try {
      const cf = await fetchJsonTimeout(
        "https://cloudflare-dns.com/dns-query?name=" + q + "&type=" + t,
        { headers: { Accept: "application/dns-json" } },
        5500
      );
      return { resolver: "cloudflare-dns.com", data: cf };
    } catch (_) {
      const gg = await fetchJsonTimeout(
        "https://dns.google/resolve?name=" + q + "&type=" + t,
        { headers: { Accept: "application/json" } },
        5500
      );
      return { resolver: "dns.google", data: gg };
    }
  }

  // Known ccTLDs without public IANA RDAP endpoints (avoid needless 404 network noise in DevTools;
  // all other TLDs query rdap.org live and still degrade gracefully on error/404).
  const NO_RDAP_TLDS = new Set(["so", "io", "de", "jp", "kr", "cn", "ru", "eu", "co", "me", "tv", "cc"]);

  async function queryRdap(domain) {
    const tld = domain.split(".").pop();
    if (NO_RDAP_TLDS.has(tld)) {
      return { available: false, reason: "IANA public RDAP is not published for ." + tld + " domains" };
    }
    try {
      const data = await fetchJsonTimeout("https://rdap.org/domain/" + encodeURIComponent(domain), {}, 6500);
      return { available: true, data: data };
    } catch (err) {
      return { available: false, reason: "RDAP unavailable for ." + tld + " (" + (err && err.message ? err.message : "unsupported") + ")" };
    }
  }

  function extractRdapSummary(rdapRes) {
    if (!rdapRes || !rdapRes.available || !rdapRes.data) {
      return { available: false, reason: (rdapRes && rdapRes.reason) || "RDAP unavailable" };
    }
    const d = rdapRes.data;
    let registrar = "Unknown";
    const entities = Array.isArray(d.entities) ? d.entities : [];
    for (const ent of entities) {
      const roles = Array.isArray(ent.roles) ? ent.roles : [];
      if (roles.includes("registrar")) {
        const vc = ent.vcardArray && Array.isArray(ent.vcardArray[1]) ? ent.vcardArray[1] : [];
        const fn = vc.find(function (row) { return Array.isArray(row) && row[0] === "fn" && row[3]; });
        if (fn) { registrar = String(fn[3]); break; }
        if (ent.handle) { registrar = "IANA #" + ent.handle; break; }
      }
    }
    const events = Array.isArray(d.events) ? d.events : [];
    function findEvent(act) {
      const ev = events.find(function (e) { return e && String(e.eventAction || "").toLowerCase() === act; });
      return ev && ev.eventDate ? String(ev.eventDate) : null;
    }
    const created = findEvent("registration");
    const expires = findEvent("expiration");
    const changed = findEvent("last changed");
    let ageYears = null;
    if (created) {
      const ts = Date.parse(created);
      if (!Number.isNaN(ts)) {
        ageYears = Math.max(0, (Date.now() - ts) / (365.25 * 24 * 3600 * 1000));
      }
    }
    return {
      available: true,
      registrar: registrar,
      created: created ? created.slice(0, 10) : "n/a",
      expires: expires ? expires.slice(0, 10) : "n/a",
      changed: changed ? changed.slice(0, 10) : "n/a",
      ageYears: ageYears,
      status: Array.isArray(d.status) ? d.status.slice(0, 4) : [],
    };
  }

  function parseMxRecords(ans) {
    return (ans || [])
      .filter(function (a) { return a && (a.type === 15 || a.type === "MX"); })
      .map(function (a) {
        const parts = String(a.data || "").trim().split(/\s+/);
        const prio = parseInt(parts[0], 10);
        const host = (parts[1] || parts[0] || "").toLowerCase().replace(/\.$/, "");
        return { priority: Number.isNaN(prio) ? 0 : prio, host: host, raw: a.data };
      })
      .sort(function (a, b) { return a.priority - b.priority; });
  }

  function parseSpf(txtList) {
    const spfs = txtList.filter(function (t) { return /^v=spf1(\s|$)/i.test(t.trim()); });
    if (!spfs.length) return { present: false, multiple: false, record: null, qualifier: "missing", lookupCount: 0, includes: [] };
    const rec = spfs[0].trim();
    let qualifier = "none";
    if (/(^|\s)-all(\s|$)/i.test(rec)) qualifier = "-all";
    else if (/(^|\s)~all(\s|$)/i.test(rec)) qualifier = "~all";
    else if (/(^|\s)\?all(\s|$)/i.test(rec)) qualifier = "?all";
    else if (/(^|\s)\+?all(\s|$)/i.test(rec)) qualifier = "+all";
    else if (/\bredirect=/i.test(rec)) qualifier = "redirect";
    const includes = [];
    const incRe = /\binclude:([^\s]+)/gi;
    let m;
    while ((m = incRe.exec(rec)) !== null) includes.push(m[1].toLowerCase());
    const lookupTokens = rec.match(/\b(include:|a(?::|\/|\s|$)|mx(?::|\/|\s|$)|ptr\b|exists:|redirect=)/gi) || [];
    return {
      present: true,
      multiple: spfs.length > 1,
      record: rec,
      qualifier: qualifier,
      lookupCount: lookupTokens.length,
      includes: includes,
    };
  }

  function parseDmarc(dmarcTxtList) {
    const recs = dmarcTxtList.filter(function (t) { return /^v=DMARC1\b/i.test(t.trim()); });
    if (!recs.length) return { present: false, record: null, policy: "missing", subdomainPolicy: null, pct: null, rua: null };
    const rec = recs[0].trim();
    const tags = {};
    rec.split(";").forEach(function (part) {
      const idx = part.indexOf("=");
      if (idx > 0) {
        tags[part.slice(0, idx).trim().toLowerCase()] = part.slice(idx + 1).trim();
      }
    });
    return {
      present: true,
      record: rec,
      policy: (tags.p || "none").toLowerCase(),
      subdomainPolicy: tags.sp ? tags.sp.toLowerCase() : null,
      pct: tags.pct || "100",
      rua: tags.rua || null,
    };
  }

  const STACK_RULES = [
    // Mail providers (MX)
    { name: "Google Workspace", cat: "Mail", src: "mx", re: /(aspmx\.l\.google\.com|googlemail\.com|smtp\.google\.com)/i },
    { name: "Microsoft 365", cat: "Mail", src: "mx", re: /(protection\.outlook\.com|mail\.eo\.outlook\.com)/i },
    { name: "Proton Mail", cat: "Mail", src: "mx", re: /protonmail\.ch/i },
    { name: "Zoho Mail", cat: "Mail", src: "mx", re: /mx\d*\.zoho\./i },
    { name: "Proofpoint", cat: "Mail", src: "mx", re: /pphosted\.com/i },
    { name: "Mimecast", cat: "Mail", src: "mx", re: /mimecast\.com/i },
    { name: "Barracuda", cat: "Mail", src: "mx", re: /barracudanetworks\.com/i },
    { name: "Fastmail", cat: "Mail", src: "mx", re: /messagingengine\.com/i },
    { name: "Cloudflare Email Routing", cat: "Mail", src: "mx", re: /mx\d*\.cloudflare\.net/i },
    { name: "AWS SES / WorkMail", cat: "Mail", src: "mx", re: /inbound-smtp\..*amazonaws\.com/i },
    { name: "Mailgun Inbound", cat: "Mail", src: "mx", re: /mailgun\.org/i },
    { name: "Naver Works", cat: "Mail", src: "mx", re: /worksmobile\.com/i },
    { name: "ImprovMX", cat: "Mail", src: "mx", re: /improvmx\.com/i },
    { name: "ForwardEmail", cat: "Mail", src: "mx", re: /forwardemail\.net/i },

    // DNS / Edge / Hosting (NS + TXT)
    { name: "Cloudflare DNS", cat: "DNS", src: "ns", re: /\.ns\.cloudflare\.com$/i },
    { name: "AWS Route 53", cat: "DNS", src: "ns", re: /awsdns-\d+\./i },
    { name: "Google Cloud DNS", cat: "DNS", src: "ns", re: /(ns-cloud-|googledomains\.com)/i },
    { name: "Vercel", cat: "DNS", src: "ns+txt", re: /(vercel-dns\.com|vc-domain-verify=)/i },
    { name: "Netlify", cat: "DNS", src: "ns+txt", re: /(netlify\.com|netlify-verification)/i },
    { name: "NS1 / IBM DNS", cat: "DNS", src: "ns", re: /nsone\.net/i },
    { name: "Akamai EdgeDNS", cat: "DNS", src: "ns", re: /akam\.net/i },
    { name: "Azure DNS", cat: "DNS", src: "ns", re: /azure-dns\./i },
    { name: "DigitalOcean DNS", cat: "DNS", src: "ns", re: /digitalocean\.com/i },
    { name: "GoDaddy DNS", cat: "DNS", src: "ns", re: /domaincontrol\.com/i },
    { name: "Namecheap DNS", cat: "DNS", src: "ns", re: /registrar-servers\.com/i },
    { name: "Shopify", cat: "Cloud", src: "txt+ns", re: /(shopify-verification|myshopify\.com)/i },

    // Transactional / Marketing Email Sending (TXT / SPF)
    { name: "Amazon SES", cat: "Send", src: "txt", re: /amazonses\.com/i },
    { name: "SendGrid", cat: "Send", src: "txt", re: /sendgrid\.net/i },
    { name: "Mailgun", cat: "Send", src: "txt", re: /mailgun\.org/i },
    { name: "Postmark", cat: "Send", src: "txt", re: /(mtasv\.net|postmarkapp\.com)/i },
    { name: "Brevo (Sendinblue)", cat: "Send", src: "txt", re: /(sendinblue\.com|brevo\.com|brevo-code)/i },
    { name: "Klaviyo", cat: "Send", src: "txt", re: /(klaviyo|klaviyomail\.com)/i },
    { name: "Mailchimp", cat: "Send", src: "txt", re: /(mcsv\.net|mandrillapp\.com)/i },
    { name: "Customer.io", cat: "Send", src: "txt", re: /(customeriomail\.com|customer\.io)/i },
    { name: "SparkPost", cat: "Send", src: "txt", re: /sparkpostmail\.com/i },
    { name: "Mailjet", cat: "Send", src: "txt", re: /spf\.mailjet\.com/i },
    { name: "Zendesk", cat: "Send", src: "txt", re: /mail\.zendesk\.com/i },
    { name: "Intercom", cat: "Send", src: "txt", re: /intercom/i },
    { name: "Greenhouse ATS", cat: "SaaS", src: "txt", re: /greenhouse-outbound-mail|greenhouse\.io/i },
    { name: "Qualtrics", cat: "SaaS", src: "txt", re: /qualtrics\.com/i },

    // CRM / SaaS / Dev / AI Domain Verifications (TXT)
    { name: "HubSpot", cat: "CRM", src: "txt", re: /(hubspot|hs-domain-verification)/i },
    { name: "Salesforce", cat: "CRM", src: "txt", re: /(_spf\.salesforce\.com|pardot|^00D[a-zA-Z0-9]{12,15}=)/i },
    { name: "Stripe", cat: "Payments", src: "txt", re: /(stripe-verification=|spf1\.stripe\.com)/i },
    { name: "Atlassian", cat: "SaaS", src: "txt", re: /atlassian-domain-verification=/i },
    { name: "Slack", cat: "SaaS", src: "txt", re: /slack-(domain-)?verification/i },
    { name: "Notion", cat: "SaaS", src: "txt", re: /notion-domain-verification=/i },
    { name: "Figma", cat: "SaaS", src: "txt", re: /figma-domain-verification=/i },
    { name: "OpenAI", cat: "AI", src: "txt", re: /openai-domain-verification=/i },
    { name: "Anthropic", cat: "AI", src: "txt", re: /anthropic-domain-verification/i },
    { name: "Cursor", cat: "AI", src: "txt", re: /cursor-domain-verification/i },
    { name: "GitHub", cat: "Dev", src: "txt", re: /(github-domain-verification|_github-challenge)/i },
    { name: "Zoom", cat: "SaaS", src: "txt", re: /(ZOOM_verify_|zoom-domain-verification)/i },
    { name: "Microsoft Entra / 365", cat: "Cloud", src: "txt", re: /^MS=ms\d+/i },
    { name: "Apple Business", cat: "Cloud", src: "txt", re: /apple-domain-verification=/i },
    { name: "Google Search Console", cat: "SEO", src: "txt", re: /google-site-verification=/i },
    { name: "Meta / Facebook", cat: "Ads", src: "txt", re: /facebook-domain-verification=/i },
    { name: "TikTok Ads", cat: "Ads", src: "txt", re: /tiktok-developers-site-verification=/i },
    { name: "Adobe", cat: "SaaS", src: "txt", re: /adobe-idp-site-verification=/i },
    { name: "DocuSign", cat: "SaaS", src: "txt", re: /^docusign=/i },
    { name: "Miro", cat: "SaaS", src: "txt", re: /miro-verification=/i },
    { name: "Dropbox", cat: "SaaS", src: "txt", re: /dropbox-domain-verification=/i },
    { name: "1Password", cat: "Security", src: "txt", re: /1password/i },
    { name: "Have I Been Pwned", cat: "Security", src: "txt", re: /have-i-been-pwned-verification=/i },
    { name: "Statuspage", cat: "Dev", src: "txt", re: /status-page-domain-verification=/i },
  ];

  function detectStack(mxList, nsList, txtList) {
    const mxStrs = mxList.map(function (m) { return m.host; });
    const found = [];
    const seen = new Set();
    for (const rule of STACK_RULES) {
      if (seen.has(rule.name)) continue;
      let pool = [];
      if (rule.src.includes("mx")) pool = pool.concat(mxStrs.map(function (v) { return "MX: " + v; }));
      if (rule.src.includes("ns")) pool = pool.concat(nsList.map(function (v) { return "NS: " + v; }));
      if (rule.src.includes("txt")) pool = pool.concat(txtList.map(function (v) { return "TXT: " + v; }));
      const match = pool.find(function (line) { return rule.re.test(line.replace(/^[A-Z]+:\s*/, "")); });
      if (match) {
        seen.add(rule.name);
        found.push({ name: rule.name, cat: rule.cat, evidence: match.slice(0, 120) });
      }
    }
    return found;
  }

  function scoreDiagnostic(target, dnsStatus, aList, mxList, spf, dmarc, rdap) {
    const checks = [];
    const flags = [];
    let score = 0;

    const nxdomain = dnsStatus === 3;
    if (nxdomain) {
      checks.push({ label: "Domain does not exist (NXDOMAIN)", status: "bad", pts: "0 / 10" });
      return { score: 0, grade: "Invalid Domain (NXDOMAIN)", tone: "bad", checks: checks, flags: flags };
    }

    // 1. Resolution (10 pts)
    if (aList.length || mxList.length) {
      score += 10;
      checks.push({ label: "DNS resolves (" + aList.length + " A, " + mxList.length + " MX)", status: "good", pts: "+10" });
    } else {
      checks.push({ label: "No A or MX records returned", status: "bad", pts: "0 / 10" });
    }

    // 2. MX valid (35 pts)
    const isNullMx = mxList.length === 1 && (mxList[0].host === "" || mxList[0].host === ".");
    if (mxList.length && !isNullMx) {
      score += 35;
      checks.push({ label: "Valid MX records (" + mxList.length + " mail server" + (mxList.length > 1 ? "s" : "") + ")", status: "good", pts: "+35" });
    } else if (isNullMx) {
      checks.push({ label: "Null MX (RFC 7505) — domain explicitly rejects email", status: "bad", pts: "0 / 35" });
    } else {
      checks.push({ label: "No MX records — domain cannot reliably receive B2B mail", status: "bad", pts: "0 / 35" });
    }

    // 3. SPF (25 pts)
    if (spf.present) {
      if (spf.qualifier === "-all") {
        score += 25;
        checks.push({ label: "SPF strict hard-fail (-all)" + (spf.lookupCount > 10 ? " · >10 DNS lookups!" : ""), status: spf.lookupCount > 10 ? "warn" : "good", pts: "+25" });
      } else if (spf.qualifier === "~all") {
        score += 20;
        checks.push({ label: "SPF soft-fail (~all)", status: "good", pts: "+20" });
      } else if (spf.qualifier === "?all" || spf.qualifier === "redirect") {
        score += 12;
        checks.push({ label: "SPF present (" + spf.qualifier + ")", status: "warn", pts: "+12" });
      } else {
        score += 5;
        checks.push({ label: "SPF permissive (" + spf.qualifier + ")", status: "warn", pts: "+5" });
      }
      if (spf.multiple) {
        score -= 5;
        checks.push({ label: "Multiple SPF records (RFC 7208 PermError risk)", status: "bad", pts: "-5" });
      }
    } else {
      checks.push({ label: "Missing SPF TXT record", status: "bad", pts: "0 / 25" });
    }

    // 4. DMARC (25 pts)
    if (dmarc.present) {
      if (dmarc.policy === "reject") {
        score += 25;
        checks.push({ label: "DMARC enforced (p=reject)", status: "good", pts: "+25" });
      } else if (dmarc.policy === "quarantine") {
        score += 18;
        checks.push({ label: "DMARC quarantine (p=quarantine)", status: "good", pts: "+18" });
      } else {
        score += 10;
        checks.push({ label: "DMARC monitoring only (p=" + dmarc.policy + ")", status: "warn", pts: "+10" });
      }
    } else {
      checks.push({ label: "Missing _dmarc TXT policy", status: "bad", pts: "0 / 25" });
    }

    // 5. RDAP domain age (5 pts)
    if (rdap.available && rdap.ageYears !== null) {
      if (rdap.ageYears >= 1) {
        score += 5;
        checks.push({ label: "Established domain age (" + rdap.ageYears.toFixed(1) + " yrs)", status: "good", pts: "+5" });
      } else {
        score += 2;
        checks.push({ label: "Young domain (<1 yr old)", status: "warn", pts: "+2" });
      }
    } else {
      score += 3;
      checks.push({ label: "RDAP age not published for TLD (neutral)", status: "warn", pts: "+3" });
    }

    // 6. Email-specific checks
    if (target.mode === "email") {
      if (DISPOSABLE_DOMAINS.has(target.domain)) {
        score -= 40;
        flags.push({ text: "Disposable email domain", tone: "bad" });
        checks.push({ label: "Disposable / throwaway provider detected", status: "bad", pts: "-40" });
      } else if (FREE_DOMAINS.has(target.domain)) {
        score -= 10;
        flags.push({ text: "Free webmail (non-B2B)", tone: "warn" });
        checks.push({ label: "Free consumer webmail provider", status: "warn", pts: "-10" });
      } else {
        flags.push({ text: "Corporate / custom domain", tone: "good" });
      }

      if (ROLE_PREFIXES.has(target.local)) {
        score -= 10;
        flags.push({ text: "Role-based address (" + target.local + "@)", tone: "warn" });
        checks.push({ label: "Shared role inbox (" + target.local + "@) — lower B2B reply rate", status: "warn", pts: "-10" });
      } else if (EXEC_ROLE_PREFIXES.has(target.local)) {
        score -= 5;
        flags.push({ text: "Role alias (" + target.local + "@)", tone: "warn" });
        checks.push({ label: "Generic executive alias (" + target.local + "@) — verify via SMTP", status: "warn", pts: "-5" });
      } else {
        flags.push({ text: "Personal mailbox syntax", tone: "good" });
      }
    }

    score = Math.max(0, Math.min(100, Math.round(score)));
    let grade = "High Risk / Poor Deliverability";
    let tone = "bad";
    if (score >= 80) { grade = "Strong Deliverability & Posture"; tone = "good"; }
    else if (score >= 55) { grade = "Moderate / Needs Review"; tone = "warn"; }
    return { score: score, grade: grade, tone: tone, checks: checks, flags: flags };
  }

  // Diagnostic DOM wiring
  const diagForm = document.getElementById("diag-form");
  const diagInput = document.getElementById("diag-input");
  const diagSubmit = document.getElementById("diag-submit");
  const diagShare = document.getElementById("diag-share");
  const diagStatus = document.getElementById("diag-status");
  const diagError = document.getElementById("diag-error");
  const diagResults = document.getElementById("diag-results");
  const rawPre = document.getElementById("raw-json-pre");
  const toggleRawBtn = document.getElementById("toggle-raw-json");
  const copyRawBtn = document.getElementById("copy-raw-json");
  const sendToBuilderBtn = document.getElementById("send-to-builder");

  let lastDiagPayload = null;
  let lastDiagTarget = null;

  async function runDiagnostic(rawInput) {
    if (!diagResults) return;
    const parsed = parseTarget(rawInput);
    if (parsed.error) {
      diagError.textContent = parsed.error;
      diagError.classList.remove("hidden");
      diagStatus.textContent = "";
      return;
    }
    diagError.classList.add("hidden");
    diagSubmit.disabled = true;
    diagStatus.innerHTML = 'Querying live DNS (MX, TXT, NS, A, _dmarc) and RDAP for <code>' + esc(parsed.domain) + "</code>...";
    const t0 = performance.now();

    try {
      const [mxRes, txtRes, nsRes, aRes, dmarcRes, rdapRes] = await Promise.all([
        queryDoH(parsed.domain, "MX"),
        queryDoH(parsed.domain, "TXT"),
        queryDoH(parsed.domain, "NS"),
        queryDoH(parsed.domain, "A"),
        queryDoH("_dmarc." + parsed.domain, "TXT"),
        queryRdap(parsed.domain),
      ]);
      const elapsed = Math.round(performance.now() - t0);

      const mxList = parseMxRecords(mxRes.data.Answer);
      const txtList = (txtRes.data.Answer || [])
        .filter(function (a) { return a && (a.type === 16 || a.type === "TXT"); })
        .map(function (a) { return unquoteTxt(a.data); });
      const dmarcTxtList = (dmarcRes.data.Answer || [])
        .filter(function (a) { return a && (a.type === 16 || a.type === "TXT"); })
        .map(function (a) { return unquoteTxt(a.data); });
      const nsList = (nsRes.data.Answer || [])
        .filter(function (a) { return a && (a.type === 2 || a.type === "NS"); })
        .map(function (a) { return String(a.data || "").toLowerCase().replace(/\.$/, ""); });
      const aList = (aRes.data.Answer || [])
        .filter(function (a) { return a && (a.type === 1 || a.type === "A"); })
        .map(function (a) { return String(a.data || ""); });

      const spf = parseSpf(txtList);
      const dmarc = parseDmarc(dmarcTxtList);
      const rdap = extractRdapSummary(rdapRes);
      const stack = detectStack(mxList, nsList, txtList);
      const scoring = scoreDiagnostic(parsed, aRes.data.Status, aList, mxList, spf, dmarc, rdap);

      lastDiagTarget = parsed;
      lastDiagPayload = {
        checked_at: new Date().toISOString(),
        elapsed_ms: elapsed,
        resolver: mxRes.resolver,
        target: parsed,
        score: scoring.score,
        grade: scoring.grade,
        email_flags: scoring.flags,
        detected_stack: stack,
        mx: mxList,
        spf: spf,
        dmarc: dmarc,
        ns: nsList,
        a: aList,
        rdap: rdap,
        raw_txt_count: txtList.length,
      };

      renderDiagnostic(parsed, scoring, stack, mxList, spf, dmarc, nsList, aList, rdap, txtList);
      diagStatus.innerHTML =
        '<span class="badge badge-good">Live</span> Completed in <b>' + elapsed + "ms</b> via <code>" +
        esc(mxRes.resolver) + "</code>" + (rdap.available ? " + <code>rdap.org</code>" : "");
      diagResults.classList.remove("hidden");
    } catch (err) {
      diagError.textContent = "Live DNS query failed: " + (err && err.message ? err.message : String(err));
      diagError.classList.remove("hidden");
      diagStatus.textContent = "";
    } finally {
      diagSubmit.disabled = false;
    }
  }

  function renderDiagnostic(parsed, scoring, stack, mxList, spf, dmarc, nsList, aList, rdap, txtList) {
    const ring = document.getElementById("score-ring");
    ring.className = "score-ring " + scoring.tone;
    document.getElementById("score-val").textContent = String(scoring.score);
    document.getElementById("score-grade").textContent = scoring.grade;
    document.getElementById("score-target").textContent = parsed.mode === "email"
      ? "Email: " + parsed.email + " (domain: " + parsed.domain + ")"
      : "Domain: " + parsed.domain;

    const flagsEl = document.getElementById("email-flags");
    flagsEl.innerHTML = scoring.flags.map(function (f) {
      return '<span class="badge badge-' + esc(f.tone) + '">' + esc(f.text) + "</span>";
    }).join("");

    document.getElementById("score-breakdown").innerHTML = scoring.checks.map(function (c) {
      const sym = c.status === "good" ? "✓" : (c.status === "warn" ? "!" : "✕");
      return '<li class="check-item"><span class="ci-left"><span class="ci-dot ' + esc(c.status) + '">' +
        sym + "</span><span>" + esc(c.label) + '</span></span><span class="ci-pts">' + esc(c.pts) + "</span></li>";
    }).join("");

    const stackEl = document.getElementById("stack-badges");
    if (stack.length) {
      stackEl.innerHTML = stack.map(function (s) {
        const cls = s.cat === "Mail" ? "mail" : (s.cat === "DNS" ? "dns" : (s.cat === "Send" ? "send" : ""));
        return '<span class="stack-badge" title="' + esc(s.evidence) + '"><span class="stack-cat ' + cls + '">' +
          esc(s.cat) + "</span>" + esc(s.name) + "</span>";
      }).join("");
    } else {
      stackEl.innerHTML = '<span class="muted" style="font-size:13px">No well-known SaaS/cloud fingerprints exposed in public DNS records.</span>';
    }

    const rdapEl = document.getElementById("rdap-content");
    if (rdap.available) {
      const ageStr = rdap.ageYears !== null ? rdap.ageYears.toFixed(1) + " years" : "n/a";
      rdapEl.innerHTML =
        '<div class="kv"><div class="kv-k">Registrar</div><div class="kv-v">' + esc(rdap.registrar) + "</div></div>" +
        '<div class="kv"><div class="kv-k">Domain Age</div><div class="kv-v">' + esc(ageStr) + "</div></div>" +
        '<div class="kv"><div class="kv-k">Registered</div><div class="kv-v">' + esc(rdap.created) + "</div></div>" +
        '<div class="kv"><div class="kv-k">Expires</div><div class="kv-v">' + esc(rdap.expires) + "</div></div>";
    } else {
      rdapEl.innerHTML = '<div class="kv" style="grid-column:1/-1"><div class="kv-k">RDAP Status</div><div class="kv-v" style="font-weight:500;color:var(--muted)">' +
        esc(rdap.reason) + "</div></div>";
    }

    const dnsEl = document.getElementById("dns-records");
    const mxHtml = mxList.length
      ? '<ul class="rec-list">' + mxList.map(function (m) { return "<li>[" + esc(m.priority) + "] " + esc(m.host || ".") + "</li>"; }).join("") + "</ul>"
      : '<p class="muted" style="margin:6px 0 0">None</p>';
    const spfHtml = spf.present
      ? '<p style="margin:6px 0 0;font-family:var(--mono);font-size:12px;word-break:break-all">' + esc(spf.record) + "</p>" +
        '<p class="muted" style="margin:4px 0 0;font-size:12px">Qualifier: <code>' + esc(spf.qualifier) + "</code> · Estimated DNS lookups: <code>" + esc(spf.lookupCount) + " / 10</code></p>"
      : '<p class="muted" style="margin:6px 0 0">No SPF record found</p>';
    const dmarcHtml = dmarc.present
      ? '<p style="margin:6px 0 0;font-family:var(--mono);font-size:12px;word-break:break-all">' + esc(dmarc.record) + "</p>" +
        '<p class="muted" style="margin:4px 0 0;font-size:12px">Policy: <code>p=' + esc(dmarc.policy) + "</code>" +
        (dmarc.subdomainPolicy ? " · Subdomains: <code>sp=" + esc(dmarc.subdomainPolicy) + "</code>" : "") +
        " · Enforcement: <code>pct=" + esc(dmarc.pct) + "%</code></p>"
      : '<p class="muted" style="margin:6px 0 0">No _dmarc record found</p>';
    const nsHtml = nsList.length
      ? '<ul class="rec-list">' + nsList.map(function (n) { return "<li>" + esc(n) + "</li>"; }).join("") + "</ul>"
      : '<p class="muted" style="margin:6px 0 0">None</p>';
    const aHtml = aList.length
      ? '<ul class="rec-list">' + aList.map(function (ip) { return "<li>" + esc(ip) + "</li>"; }).join("") + "</ul>"
      : '<p class="muted" style="margin:6px 0 0">None</p>';
    const txtHtml = txtList.length
      ? '<ul class="rec-list">' + txtList.map(function (t) { return "<li>" + esc(t) + "</li>"; }).join("") + "</ul>"
      : '<p class="muted" style="margin:6px 0 0">None</p>';

    dnsEl.innerHTML =
      '<details class="rec-box" open><summary>MX Records (' + mxList.length + ")</summary>" + mxHtml + "</details>" +
      '<details class="rec-box" open><summary>SPF Policy (' + esc(spf.qualifier) + ")</summary>" + spfHtml + "</details>" +
      '<details class="rec-box" open><summary>DMARC Policy (' + esc(dmarc.policy) + ")</summary>" + dmarcHtml + "</details>" +
      '<details class="rec-box"><summary>NS (' + nsList.length + ") &amp; A (" + aList.length + ") Records</summary>" + nsHtml + aHtml + "</details>" +
      '<details class="rec-box"><summary>All TXT Records (' + txtList.length + ")</summary>" + txtHtml + "</details>";

    rawPre.textContent = JSON.stringify(lastDiagPayload, null, 2);
  }

  if (diagForm) {
    diagForm.addEventListener("submit", function (e) {
      e.preventDefault();
      runDiagnostic(diagInput.value);
    });
    document.querySelectorAll(".pill[data-example]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        diagInput.value = btn.getAttribute("data-example");
        runDiagnostic(diagInput.value);
      });
    });
  }
  if (toggleRawBtn && rawPre) {
    toggleRawBtn.addEventListener("click", function () {
      const hidden = rawPre.classList.toggle("hidden");
      toggleRawBtn.textContent = hidden ? "Show Raw DNS/RDAP JSON" : "Hide Raw DNS/RDAP JSON";
    });
  }
  if (copyRawBtn) {
    copyRawBtn.addEventListener("click", function () {
      if (!lastDiagPayload) return;
      copyText(JSON.stringify(lastDiagPayload, null, 2), copyRawBtn, "Copy JSON");
    });
  }
  if (diagShare) {
    diagShare.addEventListener("click", function () {
      const q = (diagInput && diagInput.value ? diagInput.value.trim() : "apify.com");
      const u = new URL(window.location.href);
      u.searchParams.set("q", q);
      u.hash = "diagnostic";
      copyText(u.toString(), diagShare, "Copy Share Link");
    });
  }

  // ---------- Tool 2: Interactive Apify MCP & API Quick-Config Builder ----------
  const catNode = document.getElementById("s001-catalog");
  const catalog = catNode ? JSON.parse(catNode.textContent) : { namespace: "studio001", actors: [] };
  const actors = catalog.actors || [];
  const bySlug = {};
  actors.forEach(function (a) { bySlug[a.slug] = a; });

  const actorListEl = document.getElementById("actor-list");
  const filterEl = document.getElementById("actor-filter");
  const primarySel = document.getElementById("primary-actor");
  const helpersChk = document.getElementById("mcp-include-helpers");
  const selectedCountEl = document.getElementById("selected-count");
  const snippetOut = document.getElementById("snippet-output");
  const snippetCaption = document.getElementById("snippet-caption");
  const snippetStoreLink = document.getElementById("snippet-store-link");
  const copySnippetBtn = document.getElementById("copy-snippet");

  const PRESETS = {
    b2b: ["b2b-email-finder-smtp-mx-verifier", "website-tech-stack-whois-profiler", "ycombinator-companies-founders-api", "ats-jobs-direct-api"],
    ecom: ["tiktok-shop-products-sellers-api", "tiktok-shop-best-sellers-scraper", "tiktok-shop-seller-store-scraper", "shopify-app-store-intel-api"],
    rag: ["youtube-transcript-chapters-pro-api", "substack-newsletters-rag-api", "pubmed-arxiv-research-rag-api"],
  };

  let selected = new Set(PRESETS.b2b.filter(function (s) { return !!bySlug[s]; }));
  if (!selected.size && actors.length) selected.add(actors[0].slug);
  let primarySlug = Array.from(selected)[0] || (actors[0] && actors[0].slug) || "";
  let activeTab = "mcp";
  let customSamples = {};

  function getSamplePayload(slug) {
    if (customSamples[slug]) return customSamples[slug];
    return (bySlug[slug] && bySlug[slug].sample) || { maxItems: 10 };
  }

  function renderActorList() {
    if (!actorListEl) return;
    const q = (filterEl ? filterEl.value : "").trim().toLowerCase();
    const groups = [];
    const grouped = {};
    actors.forEach(function (a) {
      if (q && !(a.slug.toLowerCase().includes(q) || a.title.toLowerCase().includes(q) || a.job.toLowerCase().includes(q) || a.groupTitle.toLowerCase().includes(q))) {
        return;
      }
      if (!grouped[a.group]) { grouped[a.group] = { title: a.groupTitle, items: [] }; groups.push(grouped[a.group]); }
      grouped[a.group].items.push(a);
    });
    if (!groups.length) {
      actorListEl.innerHTML = '<p class="muted" style="padding:10px;font-size:12.5px">No matching live Actors.</p>';
      return;
    }
    actorListEl.innerHTML = groups.map(function (g) {
      return '<div class="actor-group-lbl">' + esc(g.title) + "</div>" + g.items.map(function (a) {
        const checked = selected.has(a.slug) ? " checked" : "";
        const isPrim = a.slug === primarySlug ? " primary" : "";
        return '<label class="actor-row' + isPrim + '">' +
          '<input type="checkbox" data-slug="' + esc(a.slug) + '"' + checked + ">" +
          '<span><div class="actor-row-slug">' + esc(a.slug) + '</div><div class="actor-row-meta">' + esc(a.price) + "</div></span>" +
          "</label>";
      }).join("");
    }).join("");

    actorListEl.querySelectorAll('input[type="checkbox"][data-slug]').forEach(function (cb) {
      cb.addEventListener("change", function () {
        const slug = cb.getAttribute("data-slug");
        if (cb.checked) {
          selected.add(slug);
          primarySlug = slug;
        } else {
          selected.delete(slug);
          if (primarySlug === slug) {
            primarySlug = Array.from(selected)[0] || (actors[0] && actors[0].slug) || "";
          }
        }
        syncBuilderUI();
      });
    });
  }

  function syncPrimarySelect() {
    if (!primarySel) return;
    const ordered = Array.from(selected).concat(
      actors.map(function (a) { return a.slug; }).filter(function (s) { return !selected.has(s); })
    );
    primarySel.innerHTML = ordered.map(function (s) {
      const a = bySlug[s];
      if (!a) return "";
      const mark = selected.has(s) ? "★ " : "";
      return '<option value="' + esc(s) + '"' + (s === primarySlug ? " selected" : "") + ">" + esc(mark + s) + "</option>";
    }).join("");
  }

  function buildMcpUrl() {
    const slugs = selected.size ? Array.from(selected) : [primarySlug].filter(Boolean);
    const prefix = helpersChk && helpersChk.checked ? ["actors", "docs", "tasks"] : ["fetch-actor-details"];
    const ids = slugs.map(function (s) { return catalog.namespace + "/" + s; });
    return "https://mcp.apify.com/?tools=" + prefix.concat(ids).join(",");
  }

  function generateSnippet() {
    const actor = bySlug[primarySlug] || actors[0];
    if (!actor) return { caption: "", code: "", storeUrl: "https://apify.com/studio001" };
    const standbyUrl = "https://" + catalog.namespace + "--" + actor.slug + ".apify.actor/api/run";
    const syncApiUrl = "https://api.apify.com/v2/acts/" + catalog.namespace + "~" + actor.slug + "/run-sync-get-dataset-items";
    const payload = getSamplePayload(actor.slug);
    const payloadJson = JSON.stringify(payload, null, 2);

    if (activeTab === "mcp") {
      const url = buildMcpUrl();
      const selCount = selected.size || 1;
      const cursorObj = {
        mcpServers: {
          "studio001-apify": {
            url: url,
            headers: { Authorization: "Bearer ${env:APIFY_TOKEN}" },
          },
        },
      };
      const desktopObj = {
        mcpServers: {
          "studio001-apify": {
            command: "npx",
            args: ["-y", "mcp-remote", url, "--header", "Authorization:${APIFY_AUTH_HEADER}"],
            env: { APIFY_AUTH_HEADER: "Bearer YOUR_APIFY_TOKEN" },
          },
        },
      };
      const cli = 'claude mcp add --transport http studio001-apify "' + url + '" --header "Authorization: Bearer $APIFY_TOKEN"';
      return {
        caption: "Pinned " + selCount + " Actor(s) in one Streamable HTTP MCP URL (Cursor / Claude Code / Claude Desktop).",
        storeUrl: actor.url,
        code:
          "// 1) Cursor (.cursor/mcp.json) or Claude Code (.mcp.json)\n" +
          JSON.stringify(cursorObj, null, 2) +
          "\n\n// 2) Claude Desktop (claude_desktop_config.json via mcp-remote)\n" +
          JSON.stringify(desktopObj, null, 2) +
          "\n\n# 3) Claude Code one-line CLI install\n" +
          cli,
      };
    }

    if (activeTab === "curl") {
      return {
        caption: "Real-time Standby REST endpoint for " + actor.id + " (" + actor.price + ").",
        storeUrl: actor.url,
        code:
          "# Real-time Standby REST (/api/run) — low latency\n" +
          'curl -sS -X POST "' + standbyUrl + '" \\\n' +
          '  -H "Authorization: Bearer $APIFY_TOKEN" \\\n' +
          '  -H "Content-Type: application/json" \\\n' +
          "  -d '" + payloadJson.replace(/'/g, "'\\''") + "'\n\n" +
          "# Alternative: Apify v2 batch sync run (dataset items JSON array)\n" +
          '# curl -sS -X POST "' + syncApiUrl + '?token=$APIFY_TOKEN" \\\n' +
          '#   -H "Content-Type: application/json" \\\n' +
          "#   -d '" + JSON.stringify(payload).replace(/'/g, "'\\''") + "'",
      };
    }

    if (activeTab === "python") {
      function toPy(v, depth) {
        const pad = "    ".repeat(depth);
        const padIn = "    ".repeat(depth + 1);
        if (v === null) return "None";
        if (typeof v === "boolean") return v ? "True" : "False";
        if (typeof v === "number") return String(v);
        if (typeof v === "string") return JSON.stringify(v);
        if (Array.isArray(v)) {
          if (!v.length) return "[]";
          return "[" + v.map(function (x) { return toPy(x, depth + 1); }).join(", ") + "]";
        }
        const entries = Object.keys(v).map(function (k) {
          return padIn + JSON.stringify(k) + ": " + toPy(v[k], depth + 1);
        });
        return entries.length ? "{\n" + entries.join(",\n") + ",\n" + pad + "}" : "{}";
      }
      return {
        caption: "Zero-dependency Python 3 snippet calling Standby /api/run for " + actor.id + ".",
        storeUrl: actor.url,
        code:
          'import json, os, urllib.request\n\n' +
          'URL = "' + standbyUrl + '"\n' +
          'TOKEN = os.environ["APIFY_TOKEN"]\n' +
          "PAYLOAD = " + toPy(payload, 0) + "\n\n" +
          "req = urllib.request.Request(\n" +
          "    URL,\n" +
          '    data=json.dumps(PAYLOAD).encode("utf-8"),\n' +
          '    headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"},\n' +
          '    method="POST",\n' +
          ")\n" +
          "with urllib.request.urlopen(req, timeout=90) as resp:\n" +
          '    print(json.dumps(json.loads(resp.read().decode("utf-8")), indent=2))',
      };
    }

    // n8n HTTP Request node JSON
    const n8nNode = {
      name: "Studio 001 - " + actor.slug,
      type: "n8n-nodes-base.httpRequest",
      typeVersion: 4.2,
      parameters: {
        method: "POST",
        url: standbyUrl,
        sendHeaders: true,
        headerParameters: {
          parameters: [
            { name: "Authorization", value: "=Bearer {{ $env.APIFY_TOKEN }}" },
            { name: "Content-Type", value: "application/json" },
          ],
        },
        sendBody: true,
        specifyBody: "json",
        jsonBody: JSON.stringify(payload, null, 2),
        options: { timeout: 90000 },
      },
    };
    return {
      caption: "Importable n8n HTTP Request node for " + actor.id + " (set APIFY_TOKEN in n8n env vars).",
      storeUrl: actor.url,
      code: JSON.stringify(n8nNode, null, 2),
    };
  }

  function syncBuilderUI() {
    renderActorList();
    syncPrimarySelect();
    if (selectedCountEl) {
      selectedCountEl.textContent = selected.size + " of " + actors.length + " live Actors selected for MCP pinning.";
    }
    const res = generateSnippet();
    if (snippetCaption) snippetCaption.textContent = res.caption;
    if (snippetOut) snippetOut.textContent = res.code;
    if (snippetStoreLink) snippetStoreLink.href = res.storeUrl;
  }

  if (filterEl) filterEl.addEventListener("input", renderActorList);
  if (primarySel) {
    primarySel.addEventListener("change", function () {
      primarySlug = primarySel.value;
      syncBuilderUI();
    });
  }
  if (helpersChk) helpersChk.addEventListener("change", syncBuilderUI);

  document.querySelectorAll(".tab-btn[data-tab]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      activeTab = btn.getAttribute("data-tab");
      document.querySelectorAll(".tab-btn[data-tab]").forEach(function (b) {
        const on = b === btn;
        b.classList.toggle("active", on);
        b.setAttribute("aria-selected", on ? "true" : "false");
      });
      syncBuilderUI();
    });
  });

  document.querySelectorAll(".preset-btn[data-preset]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      const p = btn.getAttribute("data-preset");
      if (p === "all") {
        selected = new Set(actors.map(function (a) { return a.slug; }));
      } else if (p === "clear") {
        selected = new Set(["b2b-email-finder-smtp-mx-verifier"].filter(function (s) { return !!bySlug[s]; }));
      } else if (PRESETS[p]) {
        selected = new Set(PRESETS[p].filter(function (s) { return !!bySlug[s]; }));
      }
      primarySlug = Array.from(selected)[0] || primarySlug;
      syncBuilderUI();
    });
  });

  if (copySnippetBtn && snippetOut) {
    copySnippetBtn.addEventListener("click", function () {
      copyText(snippetOut.textContent, copySnippetBtn, "Copy Config");
    });
  }

  if (sendToBuilderBtn) {
    sendToBuilderBtn.addEventListener("click", function () {
      if (!lastDiagTarget) return;
      if (lastDiagTarget.mode === "email") {
        customSamples["b2b-email-finder-smtp-mx-verifier"] = {
          emailsToVerify: [lastDiagTarget.email],
          smtpMode: "auto",
        };
        customSamples["website-tech-stack-whois-profiler"] = {
          domains: [lastDiagTarget.domain],
          includeDns: true,
          includeRdap: true,
        };
        selected.add("b2b-email-finder-smtp-mx-verifier");
        primarySlug = "b2b-email-finder-smtp-mx-verifier";
      } else {
        customSamples["website-tech-stack-whois-profiler"] = {
          domains: [lastDiagTarget.domain],
          includeDns: true,
          includeRdap: true,
        };
        customSamples["b2b-email-finder-smtp-mx-verifier"] = {
          domainsToHarvest: [lastDiagTarget.domain],
          smtpMode: "auto",
        };
        selected.add("website-tech-stack-whois-profiler");
        primarySlug = "website-tech-stack-whois-profiler";
      }
      activeTab = "curl";
      document.querySelectorAll(".tab-btn[data-tab]").forEach(function (b) {
        const on = b.getAttribute("data-tab") === "curl";
        b.classList.toggle("active", on);
        b.setAttribute("aria-selected", on ? "true" : "false");
      });
      syncBuilderUI();
      const targetSec = document.getElementById("mcp-builder");
      if (targetSec && targetSec.scrollIntoView) targetSec.scrollIntoView({ behavior: "smooth" });
    });
  }

  syncBuilderUI();

  // Auto-run if ?q= query parameter is provided in URL
  const urlQ = new URLSearchParams(window.location.search).get("q");
  if (urlQ && diagInput) {
    diagInput.value = urlQ;
    runDiagnostic(urlQ);
  }
})();
"""


def render_tools_script(data):
    payload = json.dumps(_catalog_payload_for_js(data), ensure_ascii=False).replace("</", "<\\/")
    return (
        f'<script id="s001-catalog" type="application/json">{payload}</script>\n'
        f"<script>{TOOLS_JS}</script>"
    )


def render_footer(standalone=False):
    nav_part = (
        '<a href="./">Honest Apify Store Price Comparison</a> · '
        if standalone
        else '<a href="./diagnostic.html">Standalone Diagnostic Tool</a> · '
    )
    return (
        f'<footer class="footer">'
        f'<div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap">'
        f'<div>Studio 001 · {nav_part}'
        f'<a href="{_esc(STORE_BASE)}">apify.com/studio001</a> · '
        f'<a href="{_esc(REPO_URL)}">GitHub</a> · '
        f'<a href="{_esc(GLAMA_CONNECTOR_URL)}">Glama MCP Connector</a> · '
        f'<a href="{_esc(GLAMA_SERVER_URL)}">Glama MCP Server</a> · '
        f'<a href="mailto:{_esc(CONTACT)}">{_esc(CONTACT)}</a></div>'
        f'<a href="{_esc(GLAMA_CONNECTOR_URL)}" aria-label="Studio 001 Apify Agent Tools on Glama">'
        f'<img src="{_esc(GLAMA_BADGE_URL)}" width="110" height="20" alt="Studio 001 MCP Server on Glama" loading="lazy" style="vertical-align:middle"></a>'
        f'</div>'
        f'<p style="margin:8px 0 0">Spotted a wrong number? Open an issue in <a href="{_esc(REPO_URL)}">the repo</a>. '
        f'Zero cookies, zero tracking, zero analytics. Diagnostic queries run directly in your browser via public DNS-over-HTTPS (Cloudflare / Google) and RDAP.</p>'
        f'</footer>'
    )


def render_standalone_diagnostic_html(data):
    canonical = PAGES_URL.rstrip("/") + "/diagnostic.html"
    return "\n".join([
        '<!doctype html><html lang="en"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width,initial-scale=1">',
        "<title>Free Instant Domain, B2B Email &amp; DNS Tech-Stack Diagnostic · Studio 001</title>",
        '<meta name="description" content="Zero-login, 100% browser-side live DNS/MX/SPF/DMARC, '
        'SaaS tech-stack, and RDAP domain age diagnostic plus interactive Apify MCP/API config builder.">',
        f'<link rel="canonical" href="{_esc(canonical)}"><style>{TOOLS_CSS}</style></head><body>',
        render_site_header(active_page="diagnostic"),
        "<main>",
        render_tools_section(data, standalone=True),
        render_footer(standalone=True),
        "</main>",
        render_tools_script(data),
        "</body></html>",
        "",
    ])
