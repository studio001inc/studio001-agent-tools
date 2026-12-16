"""Shared page chrome: head meta/favicons/OG tags, inline Ø0/—1 mark header, Storefront Hero, Footer."""
from catalog import CONTACT, PAGES_URL, REPO_URL, STORE_PROFILE_URL, mcp_url
from ui.samples import (CLIENTS_REPO, ELSINORE_URL, GLAMA_BADGE_URL, GLAMA_CONNECTOR_URL,
                        GLAMA_SERVER_URL, OG_IMAGE_URL, SERVERDEX_URL, STUDIO_KR_URL, esc)
from ui.tokens_css import TOOLS_CSS

BRAND_MARK_SVG = (
    '<svg class="brand-mark" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" '
    'width="28" height="28" fill="none" aria-hidden="true">'
    '<rect width="512" height="512" rx="96" fill="var(--mark-bg)" stroke="var(--mark-ring)" stroke-width="20"/>'
    '<rect x="119" y="117" width="108" height="110" rx="28" stroke="var(--mark-ink)" stroke-width="30"/>'
    '<line x1="138" y1="208" x2="208" y2="136" stroke="var(--mark-ink)" stroke-width="22" stroke-linecap="butt"/>'
    '<rect x="285" y="117" width="108" height="110" rx="28" stroke="var(--mark-ink)" stroke-width="30"/>'
    '<rect x="104" y="322" width="138" height="38" rx="7" fill="var(--accent)"/>'
    '<path d="M290 314 L338 272 H376 V410 H336 V318 L302 346 Z" fill="var(--mark-ink)"/>'
    '</svg>'
)

# Naver Search Advisor ownership check for https://studio001.dev (HTML tag method).
NAVER_SITE_VERIFICATION = "4ec6eb2ccfde6f5cd2716c0feb70323f040ea6ee"

THEME_BOOT_SCRIPT = (
    '<script>(function(){try{var t=localStorage.getItem("s001_theme");'
    'if(t==="light")document.documentElement.setAttribute("data-theme","light");'
    '}catch(_){}})();</script>'
)


def render_head_meta(title, description, canonical):
    return "\n".join([
        '<!doctype html>',
        '<html lang="en">',
        '<head>',
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width,initial-scale=1">',
        f'<title>{title}</title>',
        f'<meta name="description" content="{esc(description)}">',
        f'<link rel="canonical" href="{esc(canonical)}">',
        '<meta name="theme-color" content="#0B0E0D">',
        f'<meta name="naver-site-verification" content="{NAVER_SITE_VERIFICATION}">',
        '<link rel="icon" href="./assets/studio001-favicon.svg" type="image/svg+xml">',
        '<link rel="icon" href="./favicon.ico" sizes="any">',
        '<link rel="apple-touch-icon" href="./assets/apple-touch-icon.png">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{esc(description)}">',
        f'<meta property="og:url" content="{esc(canonical)}">',
        f'<meta property="og:image" content="{esc(OG_IMAGE_URL)}">',
        '<meta property="og:image:width" content="1280">',
        '<meta property="og:image:height" content="640">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{title}">',
        f'<meta name="twitter:description" content="{esc(description)}">',
        f'<meta name="twitter:image" content="{esc(OG_IMAGE_URL)}">',
        THEME_BOOT_SCRIPT,
        f'<style>{TOOLS_CSS}</style>',
        '</head>',
    ])


def render_site_header(active_page="index"):
    """active_page: "index", "diagnostic" or "privacy" (the privacy page has no catalog or builder)."""
    is_home = active_page == "index"
    is_diag = active_page == "diagnostic"
    catalog_href = "#compare" if is_home else "./#compare"
    builder_href = "./#mcp-builder" if active_page == "privacy" else "#mcp-builder"
    diag_href = "#diagnostic" if is_diag else "./diagnostic.html"
    return f"""<header class="topbar">
  <div class="topbar-in">
    <a class="brand" href="./" aria-label="Studio 001 Home">
      {BRAND_MARK_SVG}
      <span class="brand-word"><span class="brand-name">STUDIO</span><span class="brand-num">001</span></span>
    </a>
    <nav class="nav-links" aria-label="Primary">
      <a href="{catalog_href}" class="{'active' if is_home else ''}">Catalog</a>
      <a href="{builder_href}">MCP Builder</a>
      <a href="{diag_href}" class="{'active' if is_diag else ''}">DNS Diagnostic</a>
      <a href="{esc(STORE_PROFILE_URL)}">Apify Store</a>
      <a href="{esc(REPO_URL)}">GitHub</a>
      <button type="button" id="theme-toggle" class="theme-btn" aria-label="Switch color theme" aria-pressed="false">Light</button>
    </nav>
  </div>
</header>"""


def _min_gold_label(data):
    prices = [
        (r.get("ours") or {}).get("price", {}).get("gold_per_1k")
        for r in data.get("rows", [])
        if r.get("status") == "live" and isinstance((r.get("ours") or {}).get("price"), dict)
    ]
    valid = [p for p in prices if isinstance(p, (int, float)) and p > 0]
    if not valid:
        return "$0.49"
    return f"${min(valid):.2f}"


def render_storefront_hero(data):
    rows = data.get("rows", [])
    live_count = sum(1 for r in rows if r.get("status") == "live")
    launching_count = sum(1 for r in rows if r.get("status") != "live")
    total_count = len(rows)
    min_gold = _min_gold_label(data)
    full_url = mcp_url(lean=False)
    lean_url = mcp_url(lean=True)

    return f"""<section class="hero" aria-labelledby="hero-heading">
  <h1 id="hero-heading">Zero-browser data APIs and MCP servers for AI agents.</h1>
  <p class="hero-sub">Structured web data across 20+ domains. Pay per delivered item with hard USD spend caps and live competitor pricing.</p>

  <div class="proof-strip" aria-label="Catalog metrics">
    <span class="proof-item"><span class="proof-val accent">{live_count}</span> Live</span>
    <span class="proof-item"><span class="proof-val">{launching_count}</span> Launching</span>
    <span class="proof-item"><span class="proof-val">1</span> MCP URL</span>
    <span class="proof-item">From <span class="proof-val">{esc(min_gold)} / 1K</span> Gold</span>
    <span class="proof-item"><span class="proof-val">0</span> Cookies</span>
  </div>

  <div class="mcp-bar" data-full-url="{esc(full_url)}" data-lean-url="{esc(lean_url)}">
    <div class="mcp-bar-top">
      <label class="mcp-bar-label" for="hero-mcp-url">Pinned Streamable HTTP MCP Endpoint</label>
      <div class="mode-switch" role="group" aria-label="MCP URL tool scope">
        <button type="button" class="mode-btn active" data-mcp-mode="full" aria-pressed="true">Full ({total_count} + helpers)</button>
        <button type="button" class="mode-btn" data-mcp-mode="lean" aria-pressed="false">Lean ({total_count} + details)</button>
      </div>
    </div>
    <div class="mcp-url-row">
      <input id="hero-mcp-url" class="mcp-url-input" type="text" readonly value="{esc(full_url)}" aria-label="Pinned Studio 001 MCP server URL">
      <button type="button" id="hero-copy-mcp" class="btn btn-primary">Copy MCP URL</button>
    </div>
    <div class="mcp-bar-actions">
      <button type="button" id="hero-copy-cli" class="btn btn-sm">Copy Claude Code CLI</button>
      <a href="#mcp-builder">Customize Actor subset</a>
      <a href="./diagnostic.html">Run free DNS diagnostic</a>
      <a href="{esc(GLAMA_CONNECTOR_URL)}">Glama MCP Connector</a>
    </div>
  </div>
</section>"""


def render_footer(standalone=False):
    nav_link = (
        '<a href="./">Storefront &amp; Price Comparison</a>'
        if standalone
        else '<a href="./diagnostic.html">Standalone DNS Diagnostic</a>'
    )
    return f"""<footer class="footer">
  <div class="footer-top">
    <div class="footer-links">
      {nav_link}
      <a href="{esc(STORE_PROFILE_URL)}">apify.com/studio001</a>
      <a href="{esc(REPO_URL)}">studio001-agent-tools</a>
      <a href="{esc(CLIENTS_REPO)}">studio001-apify-clients</a>
      <a href="{esc(GLAMA_CONNECTOR_URL)}">Glama Connector</a>
      <a href="{esc(GLAMA_SERVER_URL)}">Glama Server</a>
      <a href="{esc(SERVERDEX_URL)}">Serverdex</a>
      <a href="{esc(STUDIO_KR_URL)}">studio001.co.kr</a>
      <a href="mailto:{esc(CONTACT)}">{esc(CONTACT)}</a>
      <a href="./privacy">Privacy Policy</a>
    </div>
    <a href="{esc(GLAMA_CONNECTOR_URL)}" aria-label="Studio 001 Apify Agent Tools on Glama">
      <img class="glama-badge" src="{esc(GLAMA_BADGE_URL)}" width="110" height="20" alt="Studio 001 MCP Server score on Glama" loading="lazy">
    </a>
  </div>
  <div class="footer-vertical">
    <b>Vertical Product:</b> <a href="{esc(ELSINORE_URL)}">Elsinore</a> &mdash; TikTok Shop US competitive store monitoring, by STUDIO 001.
  </div>
  <p class="footer-note">Spotted an outdated figure? Open an issue in <a href="{esc(REPO_URL)}">studio001-agent-tools</a>. Zero cookies, zero tracking, zero analytics. Diagnostic queries run directly in your browser via public DNS-over-HTTPS and IANA RDAP.</p>
</footer>"""
