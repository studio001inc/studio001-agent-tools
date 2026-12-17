"""Non-nested 9-tab interactive Apify MCP & Standby REST Quick-Config Builder."""
from catalog import STORE_PROFILE_URL
from ui.samples import esc


def render_mcp_builder(data):
    rows = data.get("rows", [])
    live_count = sum(1 for r in rows if r.get("status") == "live")
    total_count = len(rows)

    return f"""<section id="mcp-builder" class="page-section" aria-labelledby="builder-heading">
  <div class="section-head">
    <div>
      <h2 id="builder-heading">Interactive MCP &amp; API Config Builder</h2>
      <p class="section-lead">Pin a focused Actor subset for your agent context window and copy ready-to-paste configs for nine MCP clients, Standby REST, Python, or n8n.</p>
    </div>
    <span class="badge badge-accent">{total_count} Schemas Verified</span>
  </div>

  <div class="builder-frame">
    <div class="builder-left">
      <input id="actor-filter" class="picker-search" type="search" placeholder="Filter {total_count} Actors (e.g. email, tiktok, coupang, dart, zillow)..." aria-label="Filter Actors in MCP Builder">
      <div class="preset-row" aria-label="Domain presets">
        <button type="button" class="preset-btn" data-preset="b2b">B2B Leads</button>
        <button type="button" class="preset-btn" data-preset="ecom">E-Commerce</button>
        <button type="button" class="preset-btn" data-preset="rag">AI / RAG</button>
        <button type="button" class="preset-btn" data-preset="finance">Finance &amp; Filings</button>
        <button type="button" class="preset-btn" data-preset="devsec">Dev &amp; Security</button>
        <button type="button" class="preset-btn" data-preset="korea">Korea Market</button>
        <button type="button" class="preset-btn" data-preset="all">All Live ({live_count})</button>
        <button type="button" class="preset-btn" data-preset="clear">Reset</button>
      </div>
      <div id="actor-list" class="actor-list" role="group" aria-label="Select Studio 001 Actors"></div>
      <div class="budget-row">
        <span id="selected-count" class="budget-text"></span>
        <span id="context-budget" class="badge badge-good"></span>
      </div>
    </div>

    <div class="builder-right">
      <div class="builder-controls">
        <div class="primary-wrap">
          <label class="primary-lbl" for="primary-actor">Active Actor:</label>
          <select id="primary-actor" class="primary-select"></select>
        </div>
        <label class="toggle-lbl">
          <input type="checkbox" id="mcp-include-helpers" checked>
          <span>Include helpers (<code>actors,docs,tasks</code>)</span>
        </label>
      </div>

      <div class="tab-bar" role="tablist" aria-label="Client configuration format">
        <button type="button" class="tab-btn active" role="tab" aria-selected="true" data-tab="claude-code">Claude Code</button>
        <button type="button" class="tab-btn" role="tab" aria-selected="false" data-tab="cursor">Cursor</button>
        <button type="button" class="tab-btn" role="tab" aria-selected="false" data-tab="claude-desktop">Claude Desktop</button>
        <button type="button" class="tab-btn" role="tab" aria-selected="false" data-tab="vscode">VS Code</button>
        <button type="button" class="tab-btn" role="tab" aria-selected="false" data-tab="windsurf">Windsurf</button>
        <button type="button" class="tab-btn" role="tab" aria-selected="false" data-tab="gemini">Gemini CLI</button>
        <button type="button" class="tab-btn" role="tab" aria-selected="false" data-tab="curl">Standby cURL</button>
        <button type="button" class="tab-btn" role="tab" aria-selected="false" data-tab="python">Python</button>
        <button type="button" class="tab-btn" role="tab" aria-selected="false" data-tab="n8n">n8n</button>
      </div>

      <div class="snippet-head">
        <span id="snippet-caption"></span>
        <div class="snippet-actions">
          <a id="snippet-store-link" class="btn btn-sm" href="{esc(STORE_PROFILE_URL)}">Actor Store Page</a>
          <button type="button" id="copy-snippet" class="btn btn-primary btn-sm">Copy Config</button>
        </div>
      </div>
      <pre id="snippet-output" class="code-pre"></pre>
    </div>
  </div>
</section>"""
