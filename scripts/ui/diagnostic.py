"""Client-side zero-login DNS/MX/SPF/DMARC/SaaS Stack + RDAP diagnostic section and standalone page."""
from catalog import PAGES_URL, store_url
from ui.chrome import render_footer, render_head_meta, render_site_header
from ui.mcp_builder import render_mcp_builder
from ui.samples import (GLAMA_CONNECTOR_URL, N8N_EMAIL_TEMPLATE_URL, N8N_TECHSTACK_TEMPLATE_URL,
                        N8N_TEMPLATES_URL, esc, live_price_snippet)


def render_diagnostic_hero(data):
    live_count = sum(1 for r in data.get("rows", []) if r.get("status") == "live")
    return f"""<section class="hero" aria-labelledby="diag-hero-heading">
  <h1 id="diag-hero-heading">Instant browser DNS, B2B email and SaaS stack diagnostic.</h1>
  <p class="hero-sub">Inspect live MX, SPF, DMARC, DNS-inferred cloud stack, and IANA RDAP domain age directly from your browser with zero login and zero cookies.</p>
  <div class="proof-strip" aria-label="Diagnostic capabilities">
    <span class="proof-item"><span class="proof-val accent">DoH + RDAP</span> Direct Browser</span>
    <span class="proof-item"><span class="proof-val">60+</span> Stack Signatures</span>
    <span class="proof-item"><span class="proof-val">{live_count}</span> Paired Apify APIs</span>
    <span class="proof-item"><span class="proof-val">0</span> Cookies</span>
  </div>
</section>"""


def render_diagnostic_section(data, standalone=False):
    email_price = live_price_snippet(data, "b2b-email-finder-smtp-mx-verifier", "$0.49", "$0.75")
    tech_price = live_price_snippet(data, "website-tech-stack-whois-profiler", "$2.00", "$3.00")
    section_cls = "page-section" if not standalone else "diag-standalone-sec"
    standalone_link = (
        '<a class="btn btn-sm" href="./diagnostic.html">Open Standalone Page</a>'
        if not standalone
        else '<a class="btn btn-sm" href="./#compare">Browse 55-Actor Catalog</a>'
    )

    return f"""<section id="diagnostic" class="{section_cls}" aria-labelledby="diag-heading">
  <div class="section-head">
    <div>
      <h2 id="diag-heading">Free Instant DNS, Email &amp; Tech-Stack Diagnostic</h2>
      <p class="section-lead">Runs live MX, SPF, DMARC, SaaS DNS fingerprinting, and IANA RDAP age checks locally via Cloudflare DoH with automatic Google DoH failover.</p>
    </div>
    {standalone_link}
  </div>

  <div class="diag-frame">
    <form id="diag-form" class="diag-form" novalidate>
      <input id="diag-input" class="diag-input" type="text" autocomplete="off" spellcheck="false"
        placeholder="Enter domain or email (e.g. stripe.com or founder@stripe.com)"
        aria-label="Domain or email address" value="apify.com">
      <button id="diag-submit" class="btn btn-primary" type="submit">Run Diagnostic</button>
      <button id="diag-share" class="btn" type="button" title="Copy direct shareable URL">Copy Share Link</button>
    </form>

    <div class="example-row" aria-label="One-click domain examples">
      <span>Try live:</span>
      <button type="button" class="example-btn" data-example="stripe.com">stripe.com</button>
      <button type="button" class="example-btn" data-example="apify.com">apify.com</button>
      <button type="button" class="example-btn" data-example="linear.app">linear.app</button>
      <button type="button" class="example-btn" data-example="hello@notion.so">hello@notion.so</button>
    </div>

    <div id="diag-status" class="diag-status" aria-live="polite"></div>
    <div id="diag-error" class="diag-error hidden" role="alert"></div>

    <div id="diag-results" class="diag-out hidden">
      <div class="diag-grid">
        <div class="diag-col-left">
          <div class="diag-block">
            <h3>Deliverability &amp; Posture Score</h3>
            <div class="score-header">
              <div class="score-line">
                <span id="score-val" class="score-num">--</span>
                <span class="score-den">/ 100</span>
              </div>
              <div class="score-bar-track" aria-hidden="true">
                <div id="score-bar" class="score-bar-fill"></div>
              </div>
              <p id="score-grade" class="score-grade">&mdash;</p>
              <p id="score-target" class="score-target"></p>
            </div>
            <div id="email-flags" class="stack-wrap"></div>
            <ul id="score-breakdown" class="check-list"></ul>
          </div>
        </div>

        <div class="diag-col-right">
          <div class="diag-block">
            <h3>Detected Mail, Cloud &amp; Marketing Stack</h3>
            <p class="muted">Inferred from live MX, NS, and TXT records. Hover any item to inspect the matched record.</p>
            <div id="stack-badges" class="stack-wrap"></div>
          </div>

          <div class="diag-block">
            <h3>RDAP Domain Registration &amp; Age</h3>
            <div id="rdap-content" class="kv-grid"></div>
          </div>

          <div class="diag-block">
            <h3>Live DNS Records (MX, SPF, DMARC, NS, A)</h3>
            <div id="dns-records" class="dns-block"></div>
            <div class="raw-bar">
              <button type="button" id="toggle-raw-json" class="btn btn-sm">Show Raw DNS/RDAP JSON</button>
              <button type="button" id="copy-raw-json" class="btn btn-sm">Copy JSON</button>
            </div>
            <pre id="raw-json-pre" class="code-pre hidden"></pre>
          </div>
        </div>
      </div>

      <div class="diag-cta">
        <h3>Need checks a browser cannot execute?</h3>
        <p>Browser DoH cannot run port-25 SMTP <code>RCPT TO</code> handshakes (mailbox-exists and catch-all checks), read CORS-blocked HTTP headers or <code>llms.txt</code>, inspect TLS certificates, or batch 10,000 domains. Run our pay-per-event Actors ($0 on errors):</p>
        <div class="diag-cta-grid">
          <div class="diag-cta-item">
            <div>
              <div class="diag-cta-slug">studio001/b2b-email-finder-smtp-mx-verifier</div>
              <div class="diag-cta-price">{esc(email_price)} &middot; $0 on invalid</div>
              <div class="diag-cta-desc">Port-25 SMTP verification, catch-all detection, corporate email pattern discovery, and bulk MX/SPF/DMARC.</div>
            </div>
            <div class="diag-cta-links">
              <a class="btn btn-primary btn-sm" href="{esc(store_url('b2b-email-finder-smtp-mx-verifier'))}">Apify Store</a>
              <a class="btn btn-sm" href="{esc(N8N_EMAIL_TEMPLATE_URL)}">n8n Workflow</a>
            </div>
          </div>
          <div class="diag-cta-item">
            <div>
              <div class="diag-cta-slug">studio001/website-tech-stack-whois-profiler</div>
              <div class="diag-cta-price">{esc(tech_price)} &middot; $0 on errors</div>
              <div class="diag-cta-desc">50+ HTML and header technology signatures, DNS/MX/SPF/DMARC, IANA RDAP age, TLS expiry, and <code>llms.txt</code> readiness.</div>
            </div>
            <div class="diag-cta-links">
              <a class="btn btn-primary btn-sm" href="{esc(store_url('website-tech-stack-whois-profiler'))}">Apify Store</a>
              <a class="btn btn-sm" href="{esc(N8N_TECHSTACK_TEMPLATE_URL)}">n8n Workflow</a>
            </div>
          </div>
        </div>
        <div class="diag-cta-links">
          <button type="button" id="send-to-builder" class="btn btn-sm">Use this target in MCP &amp; API Builder</button>
          <a class="btn btn-sm" href="{esc(N8N_TEMPLATES_URL)}">All n8n Templates</a>
          <a class="btn btn-sm" href="{esc(GLAMA_CONNECTOR_URL)}">Glama MCP Connector</a>
        </div>
      </div>
    </div>
  </div>
</section>"""


def render_standalone_diagnostic_html(data, render_script_fn):
    canonical = PAGES_URL.rstrip("/") + "/diagnostic.html"
    title = "Free Instant DNS, B2B Email &amp; Tech-Stack Diagnostic · Studio 001"
    desc = (
        "Zero-login browser DNS/MX/SPF/DMARC, SaaS tech-stack, and IANA RDAP domain age diagnostic "
        "plus interactive 9-client Apify MCP and Standby REST config builder."
    )
    return "\n".join([
        render_head_meta(title, desc, canonical),
        "<body>",
        render_site_header(active_page="diagnostic"),
        "<main>",
        render_diagnostic_hero(data),
        render_diagnostic_section(data, standalone=True),
        render_mcp_builder(data),
        render_footer(standalone=True),
        "</main>",
        render_script_fn(data),
        "</body></html>",
        "",
    ])
