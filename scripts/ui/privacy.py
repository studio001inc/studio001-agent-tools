"""Privacy policy page, docs/privacy.html, served at https://studio001.dev/privacy."""
from catalog import CONTACT, PAGES_URL
from ui.chrome import render_footer, render_head_meta, render_site_header
from ui.js_app import THEME_JS
from ui.samples import esc

EFFECTIVE_ISO = "2026-12-18"
EFFECTIVE_TEXT = "December 18, 2026"
OPEN_ENDPOINTS = [
    "agent-tools",
    "shopify-app-store-mcp",
    "oliveyoung-kbeauty-mcp",
    "tiktok-shop-us-mcp",
    "coupang-korea-mcp",
]

GITHUB_PAGES_DATA = "https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection"
GITHUB_PRIVACY = "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"
CLOUDFLARE_PRIVACY = "https://www.cloudflare.com/privacypolicy/"
CLOUDFLARE_SAMPLED_LOGS = "https://developers.cloudflare.com/observability/logs/datasets/#sampled-analytics-datasets"
CLOUDFLARE_DNS_PRIVACY = "https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/"
GOOGLE_DNS_PRIVACY = "https://developers.google.com/speed/public-dns/privacy"
RDAP_ORG = "https://about.rdap.org/"
APIFY_PRIVACY = "https://docs.apify.com/legal/privacy-policy"
APIFY_ACTOR_TERMS = "https://docs.apify.com/legal/actor-terms-and-conditions"
APIFY_ANALYTICS = "https://docs.apify.com/actors/monetize#actor-analytics"
APIFY_RUN_SHARING = ("https://docs.apify.com/account/collaboration/general-resource-access"
                     "#automatically-sharing-runs-with-public-actor-creators")
GLAMA_PRIVACY = "https://glama.ai/policies/privacy-policy"
OPENROUTER_PRIVACY = "https://openrouter.ai/privacy"
OPENDART_TERMS = "https://opendart.fss.or.kr/intro/terms.do"


def _a(href, text):
    return f'<a href="{esc(href)}">{text}</a>'


def _section(sid, title, body):
    return (f'<section class="policy-section" id="{sid}" aria-labelledby="{sid}-h">\n'
            f'<h2 id="{sid}-h">{title}</h2>\n{body}\n</section>')


def _ul(items):
    return "<ul>\n" + "\n".join(f"<li>{i}</li>" for i in items) + "\n</ul>"


def render_privacy_html():
    canonical = PAGES_URL.rstrip("/") + "/privacy"
    title = "Privacy Policy | Studio 001"
    desc = ("How Studio 001 handles data on studio001.dev, its open MCP endpoints and its Apify Actors: "
            "no cookies, no stored tokens, Worker logs off.")
    endpoints = "\n".join(f"<li><code>https://{name}.studio001.dev/mcp</code></li>" for name in OPEN_ENDPOINTS)
    contact = f'<a href="mailto:{esc(CONTACT)}">{esc(CONTACT)}</a>'

    summary = (
        '<section class="policy-summary" aria-labelledby="summary-h">\n<h2 id="summary-h">In short</h2>\n'
        + _ul([
            "This website sets no cookies and runs no analytics or advertising scripts.",
            "Our MCP endpoints do not store your Apify token. They pass it to Apify only when you call a tool.",
            "Our endpoint code writes no logs, and Cloudflare Workers logging is off. Cloudflare still keeps its own "
            "sampled request records, including IP addresses, for at least 31 days.",
            "Actor runs happen in your own Apify account, under Apify's terms.",
            "We do not sell information about you or use it for advertising.",
        ])
        + "\n</section>"
    )

    scope = _section("scope", "What this policy covers", "\n".join([
        "<p>This policy covers what Studio 001 operates: the website at <code>studio001.dev</code>, "
        "the five open MCP endpoints below, and the Studio 001 Actors on Apify that you call through them.</p>",
        f"<ul>\n{endpoints}\n</ul>",
    ]))

    website = _section("website", "The website", _ul([
        "GitHub Pages hosts the site. GitHub says it logs and stores the IP address of every visitor to a "
        f"GitHub Pages site for security purposes ({_a(GITHUB_PAGES_DATA, 'GitHub Pages data collection')}).",
        "The site sets no cookies and loads no analytics, advertising, or tracking scripts.",
        "If you switch between the light and dark themes, your choice is saved in your browser's local storage "
        "under <code>s001_theme</code>. It stays on your device.",
        "The footer shows a score badge image from <code>glama.ai</code>. When your browser loads it, Glama "
        "receives the usual request details, such as your IP address and browser type.",
        "The DNS diagnostic runs in your browser. When you run a check, your browser sends the domain to "
        "Cloudflare's public DNS resolver (<code>cloudflare-dns.com</code>), or to Google Public DNS "
        "(<code>dns.google</code>) if that request fails, and to <code>rdap.org</code> for registration data. "
        "If you enter an email address, only the part after the @ is sent. Nothing you enter is sent to Studio 001.",
        "The Copy Share Link button puts what you entered into the copied link. Anyone who opens that link sends "
        "it to GitHub Pages and runs the same check.",
        "The catalog search, the MCP config builder, and the copy buttons work inside your browser and send nothing.",
    ]))

    endpoints_section = _section("endpoints", "Open MCP endpoints", "\n".join([
        "<p>Each endpoint is a Cloudflare Worker, a small program that runs on Cloudflare's network.</p>",
        _ul([
            "The Worker answers requests such as <code>initialize</code>, <code>ping</code> and "
            "<code>tools/list</code> by itself, from a tool list built into its code. Only <code>tools/call</code> "
            "requests go to Apify.",
            "A <code>tools/call</code> request is forwarded to Apify's hosted MCP server, <code>mcp.apify.com</code>, "
            "with its tool name and arguments, together with the Apify token from your "
            "<code>Authorization: Bearer</code> header if you sent one. Apify's reply is streamed back to you.",
            "The Worker does not store your token, your requests, or Apify's replies. It has no storage attached "
            "(no KV, D1, R2, Durable Objects, Queues, or Analytics Engine), and its code writes no logs.",
            "The endpoints hold no Studio 001 Apify token, so every Actor run uses your token and your account.",
            "Some tools run without a token. The agent-tools endpoint also offers Apify's general tools, such as "
            "<code>call-actor</code>, which can run Actors from other developers. Those runs follow Apify's terms "
            "and those developers' own policies.",
        ]),
    ]))

    logs = _section("logs", "Logs", _ul([
        "For all five endpoints, Workers Logs, traces, Logpush, and tail consumers are turned off, and no log "
        "export is set up.",
        "Cloudflare keeps its own records of requests that pass through its network. Its dashboard shows us "
        "sampled records of requests to the endpoints with the time, host, path, method, status code, IP address, "
        "country, and user agent. Cloudflare says these records are kept for at least 31 days "
        f"({_a(CLOUDFLARE_SAMPLED_LOGS, 'Cloudflare documentation')}).",
        "When we troubleshoot an endpoint, we may watch a live stream of its requests with Cloudflare's tail "
        "tool. From it we keep only the time, HTTP method, URL, status code and outcome, user agent, processing "
        "time, error count, and whether an Authorization header was present. We do not keep header values, "
        "tokens, IP addresses, or request bodies.",
    ]))

    actors = _section("actors", "Apify and our Actors", "\n".join([
        _ul([
            "Apify runs our Actors and bills you for them. A run happens in your own Apify account. Its input, "
            f"results, and log are stored there under Apify's terms and {_a(APIFY_PRIVACY, 'privacy policy')}.",
            "Every Studio 001 Actor offered through these endpoints uses Apify's limited permissions. Apify's "
            "Actor terms describe this as access to the Actor's own storage, the data it generates, and resources "
            f"you make available to it, rather than your whole account ({_a(APIFY_ACTOR_TERMS, 'Apify Actor terms')}).",
            "Our Actors use your input to collect the data you asked for from the websites and services each "
            "Actor is built for.",
            "The email verification Actor (<code>b2b-email-finder-smtp-mx-verifier</code>) checks each address's "
            "syntax and its domain's DNS records (MX, SPF, DMARC). It looks up the domain, not the full address, "
            "through Cloudflare's public DNS resolver, or Google Public DNS if that request fails. It does not ask "
            "mail servers whether a mailbox exists, and we run no relay server for it. If you give it the address "
            "of your own SMTP relay, it sends each address to that relay.",
            "The AI search visibility Actor (<code>ai-search-aeo-brand-monitor</code>) sends your queries to the "
            "search and AI answer services you choose, with Google as the default. For Perplexity, it can use "
            "OpenRouter with our API key when you do not provide your own key "
            f"({_a(OPENROUTER_PRIVACY, 'OpenRouter privacy policy')}).",
            "The Korean DART filings Actor (<code>dart-korea-filings-intel-api</code>) gets filing lists from the "
            "OpenDART API run by Korea's Financial Supervisory Service, using our API key when you do not provide "
            f"your own key ({_a(OPENDART_TERMS, 'OpenDART terms')}). It matches company names to DART company codes "
            "inside the run, so OpenDART receives those codes and date ranges, not the names or title keywords you "
            "entered.",
            "If you give an Actor your own API key for another service, the Actor sends that service the data it "
            "needs for the job, using your key.",
        ]),
        "<p>What Apify shows us: according to Apify's documentation, Actor developers see metrics aggregated across "
        "all runs, such as revenue, costs, user counts, and run success rates "
        f"({_a(APIFY_ANALYTICS, 'Actor analytics')}). A developer can also see a run's input, log, and output when "
        "the user shares that run, for example by turning on “Share run data with developers” in Apify settings "
        f"or by including a run link in an issue report ({_a(APIFY_RUN_SHARING, 'run sharing')}).</p>",
    ]))

    providers = _section("providers", "Service providers", _ul([
        "<b>Cloudflare</b> runs the five endpoints and provides DNS for <code>studio001.dev</code>. To deliver "
        "traffic and protect it from abuse, Cloudflare processes connection data such as IP addresses "
        f"({_a(CLOUDFLARE_PRIVACY, 'Cloudflare privacy policy')}).",
        f"<b>GitHub</b> hosts the website on GitHub Pages ({_a(GITHUB_PRIVACY, 'GitHub privacy statement')}).",
        "<b>Apify</b> runs the Actors, stores your runs in your Apify account, and handles billing "
        f"({_a(APIFY_PRIVACY, 'Apify privacy policy')}).",
        f"<b>Glama</b> serves the score badge in the footer ({_a(GLAMA_PRIVACY, 'Glama privacy policy')}).",
        f"The DNS diagnostic and the email verification Actor use {_a(CLOUDFLARE_DNS_PRIVACY, 'Cloudflare public DNS')} "
        f"and {_a(GOOGLE_DNS_PRIVACY, 'Google Public DNS')}. The diagnostic also uses {_a(RDAP_ORG, 'rdap.org')}.",
    ]))

    contact_section = _section("contact", "Contact", (
        f"<p>Questions or requests about this policy: {contact}. For data that Apify, Cloudflare, GitHub, or "
        "Glama hold, you can also contact them directly.</p>"
    ))
    changes = _section("changes", "Changes", (
        "<p>If our practices change, we will update this page and its effective date.</p>"
    ))

    return "\n".join([
        render_head_meta(title, desc, canonical),
        "<body>",
        render_site_header(active_page="privacy"),
        "<main>",
        '<article class="policy" aria-labelledby="policy-title">',
        '<header class="policy-head">',
        '<h1 id="policy-title">Privacy Policy</h1>',
        '<p class="policy-lead">How Studio 001 handles data on this website, on our open MCP endpoints, '
        "and in our Apify Actors.</p>",
        f'<p class="policy-date">Effective <time datetime="{EFFECTIVE_ISO}">{EFFECTIVE_TEXT}</time></p>',
        "</header>",
        summary,
        scope,
        website,
        endpoints_section,
        logs,
        actors,
        providers,
        contact_section,
        changes,
        "</article>",
        render_footer(standalone=True),
        "</main>",
        f'<script>(function () {{\n  "use strict";\n{THEME_JS}}})();</script>',
        "</body></html>",
        "",
    ])
