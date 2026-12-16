"""Official Studio 001 v2.0 Design System CSS — Architectural Verdigris & Carbon Mineral.

Dark mode is the default canvas (:root); crisp light mode activates via :root[data-theme="light"].
Zero external CDNs, zero box-shadow bloat, zero nested cards, WCAG AA/AAA contrast verified.
"""

TOOLS_CSS = """
:root{
  --bg:#0B0E0D;
  --surface:#131817;
  --surface-2:#1B2220;
  --text:#F2F4F3;
  --text-muted:#98A5A0;
  --placeholder:#8E9C97;
  --accent:#4AC2A6;
  --accent-ink:#071713;
  --accent-hover:#63D1B7;
  --accent-soft:#132A25;
  --accent-soft-muted:#A8CEC4;
  --accent-border:#24574B;
  --border:#5C6D67;
  --border-interactive:#5C6D67;
  --hairline:#252E2B;
  --good:#4AC2A6;
  --good-bg:#102621;
  --good-border:#24574B;
  --warn:#E0B45C;
  --warn-bg:#292111;
  --warn-border:#634E23;
  --bad:#F07167;
  --bad-bg:#2B1514;
  --bad-border:#6B2C28;
  --code-bg:#070908;
  --code-fg:#E6ECEA;
  --mark-bg:#0B0E0D;
  --mark-ring:#252E2B;
  --mark-ink:#F2F4F3;
  --sans:'IBM Plex Sans','Pretendard',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
  --mono:'IBM Plex Mono','JetBrains Mono',ui-monospace,monospace;
  color-scheme:dark;
}
:root[data-theme="light"]{
  --bg:#F6F6F3;
  --surface:#FFFFFF;
  --surface-2:#ECEEEB;
  --text:#111615;
  --text-muted:#4A5753;
  --placeholder:#54625D;
  --accent:#1D6B5B;
  --accent-ink:#FFFFFF;
  --accent-hover:#155447;
  --accent-soft:#E5F1EE;
  --accent-soft-muted:#244E45;
  --accent-border:#A3CFC4;
  --border:#C8D0CD;
  --border-interactive:#8B9893;
  --hairline:#DCE2DF;
  --good:#1D6B5B;
  --good-bg:#E5F2EE;
  --good-border:#A3CFC4;
  --warn:#8A5A00;
  --warn-bg:#FBF3E2;
  --warn-border:#DFC080;
  --bad:#B42318;
  --bad-bg:#FCECEB;
  --bad-border:#E8A5A0;
  --code-bg:#101514;
  --code-fg:#EBF0EE;
  --mark-bg:#F6F6F3;
  --mark-ring:#C8D0CD;
  --mark-ink:#111615;
  color-scheme:light;
}

*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth;scrollbar-color:var(--border) var(--bg)}
body{
  margin:0;
  font:400 15px/1.6 var(--sans);
  color:var(--text);
  background:var(--bg);
  -webkit-font-smoothing:antialiased;
  text-rendering:optimizeLegibility;
}
::selection{background:var(--accent-soft);color:var(--text)}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
a{color:var(--accent);text-decoration:none;text-underline-offset:3px;text-decoration-thickness:1px}
a:hover{color:var(--accent-hover);text-decoration:underline}
code,pre{font-family:var(--mono);font-variant-numeric:tabular-nums slashed-zero}
code{
  background:var(--surface-2);
  color:var(--text);
  padding:2px 6px;
  border-radius:4px;
  font-size:13px;
  border:1px solid var(--hairline);
}
h1,h2,h3,h4{color:var(--text);text-wrap:balance;font-weight:600}
p,li{text-wrap:pretty}
p{margin:8px 0}
ul{margin:8px 0 8px 20px;padding:0}
input::placeholder,textarea::placeholder{color:var(--placeholder);opacity:1}
.muted{color:var(--text-muted)}
.num{font-family:var(--mono);font-variant-numeric:tabular-nums slashed-zero}
.hidden{display:none !important}
.sr-only{
  position:absolute;width:1px;height:1px;padding:0;margin:-1px;
  overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0;
}

main{max-width:1180px;margin:0 auto;padding:24px 20px 80px}

/* Sticky Topbar */
.topbar{
  position:sticky;top:0;z-index:40;
  background:var(--bg);
  border-bottom:1px solid var(--hairline);
}
.topbar-in{
  max-width:1180px;margin:0 auto;padding:12px 20px;
  display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;
}
.brand{
  display:inline-flex;align-items:center;gap:10px;
  color:var(--text);font-weight:700;font-size:15px;letter-spacing:-0.015em;
  min-width:0;
}
.brand:hover{text-decoration:none;color:var(--text)}
.brand-mark{display:block;flex:0 0 auto;border-radius:6px}
.brand-word{display:inline-flex;align-items:baseline;gap:6px}
.brand-name{font-weight:700;letter-spacing:-0.02em;color:var(--text)}
.brand-num{
  font-family:var(--mono);font-weight:600;color:var(--accent);
  font-variant-numeric:tabular-nums slashed-zero;letter-spacing:0.02em;
}
.nav-links{display:flex;align-items:center;gap:16px;flex-wrap:wrap;font-size:14px;min-width:0}
.nav-links a{color:var(--text-muted);font-weight:500;padding:4px 0}
.nav-links a:hover,.nav-links a.active{color:var(--text);text-decoration:none}
.theme-btn{
  border:1px solid var(--border-interactive);
  background:var(--surface);color:var(--text);
  border-radius:6px;padding:7px 12px;
  font:500 13px/1.1 var(--mono);cursor:pointer;
  font-variant-numeric:tabular-nums slashed-zero;
}
.theme-btn:hover{border-color:var(--accent);color:var(--accent)}

/* Buttons & Badges */
.btn{
  display:inline-flex;align-items:center;justify-content:center;gap:6px;
  padding:9px 14px;border-radius:6px;
  border:1px solid var(--border-interactive);
  background:var(--surface);color:var(--text);
  font:600 13.5px/1.2 var(--sans);cursor:pointer;text-decoration:none;
  white-space:nowrap;
}
.btn:hover{border-color:var(--accent);color:var(--accent);text-decoration:none}
.btn-primary{background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}
.btn-primary:hover{background:var(--accent-hover);border-color:var(--accent-hover);color:var(--accent-ink)}
.btn-sm{padding:6px 11px;font-size:12.5px}
.btn:disabled{opacity:.55;cursor:wait}

.badge{
  display:inline-flex;align-items:center;gap:5px;
  font:600 12px/1.2 var(--mono);
  font-variant-numeric:tabular-nums slashed-zero;
  padding:4px 9px;border-radius:4px;
  border:1px solid var(--hairline);
  background:var(--surface-2);color:var(--text-muted);
  white-space:nowrap;
}
.badge-good{background:var(--good-bg);border-color:var(--good-border);color:var(--good)}
.badge-warn{background:var(--warn-bg);border-color:var(--warn-border);color:var(--warn)}
.badge-bad{background:var(--bad-bg);border-color:var(--bad-border);color:var(--bad)}
.badge-accent{background:var(--accent-soft);border-color:var(--accent-border);color:var(--accent)}

/* Storefront Hero (Zero eyebrow pills) */
.hero{padding:28px 0 12px}
.hero h1{
  font-size:clamp(26px,3.2vw,38px);
  line-height:1.15;letter-spacing:-0.025em;
  margin:0 0 14px;max-width:26ch;
}
.hero-sub{
  color:var(--text-muted);font-size:16px;line-height:1.58;
  max-width:62ch;margin:0 0 22px;
}

/* Live Proof Strip */
.proof-strip{
  display:flex;flex-wrap:wrap;align-items:center;gap:12px 24px;
  padding:14px 0;
  border-top:1px solid var(--hairline);
  border-bottom:1px solid var(--hairline);
  margin-bottom:20px;
}
.proof-item{display:inline-flex;align-items:baseline;gap:7px;font-size:13.5px;color:var(--text-muted)}
.proof-val{
  font:600 14px/1.2 var(--mono);
  font-variant-numeric:tabular-nums slashed-zero;
  color:var(--text);
}
.proof-val.accent{color:var(--accent)}

/* Hero Copyable MCP URL Bar */
.mcp-bar{
  background:var(--surface);
  border:1px solid var(--hairline);
  border-radius:6px;
  padding:16px 18px;
  min-width:0;max-width:100%;
}
.mcp-bar-top{
  display:flex;align-items:center;justify-content:space-between;
  gap:12px;flex-wrap:wrap;margin-bottom:12px;
}
.mcp-bar-label{
  font:600 13px/1.3 var(--mono);color:var(--text);
  font-variant-numeric:tabular-nums slashed-zero;
}
.mode-switch{display:inline-flex;gap:6px;flex-wrap:wrap}
.mode-btn{
  border:1px solid var(--border-interactive);
  background:var(--surface-2);color:var(--text-muted);
  border-radius:4px;padding:6px 11px;
  font:600 12.5px/1.2 var(--mono);cursor:pointer;
  font-variant-numeric:tabular-nums slashed-zero;
}
.mode-btn.active{background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}
.mcp-url-row{display:flex;gap:10px;align-items:stretch;flex-wrap:wrap;min-width:0}
.mcp-url-input{
  flex:1 1 240px;min-width:0;width:100%;max-width:100%;
  padding:10px 12px;border-radius:6px;
  border:1px solid var(--border-interactive);
  background:var(--bg);color:var(--text);
  font:400 13px/1.35 var(--mono);
  font-variant-numeric:tabular-nums slashed-zero;
  overflow-x:auto;
}
.mcp-bar-actions{
  display:flex;align-items:center;gap:12px;flex-wrap:wrap;
  margin-top:12px;padding-top:12px;border-top:1px solid var(--hairline);
  font-size:13.5px;
}
.mcp-bar-actions a{font-weight:500}

/* Top-level Transparent Sections (NO nested cards) */
.page-section{
  margin-top:52px;padding-top:36px;
  border-top:1px solid var(--hairline);
  scroll-margin-top:72px;
  min-width:0;
}
.section-head{
  display:flex;align-items:flex-end;justify-content:space-between;
  gap:16px;flex-wrap:wrap;margin-bottom:16px;
}
.section-head h2{
  font-size:24px;line-height:1.25;letter-spacing:-0.02em;
  margin:0 0 6px;
}
.section-lead{color:var(--text-muted);font-size:15px;max-width:65ch;margin:0}

/* Catalog Controls & Transparency Note */
.catalog-controls{display:flex;flex-direction:column;gap:12px;margin:20px 0 16px;min-width:0}
.catalog-search-row{display:flex;gap:10px;align-items:center;flex-wrap:wrap;min-width:0}
.search-input{
  flex:1 1 260px;min-width:0;width:100%;
  padding:10px 13px;border-radius:6px;
  border:1px solid var(--border-interactive);
  background:var(--surface);color:var(--text);
  font:400 14px/1.3 var(--sans);
}
.filter-pills{display:flex;gap:6px;flex-wrap:wrap;align-items:center;min-width:0}
.pill-btn{
  border:1px solid var(--border-interactive);
  background:var(--surface);color:var(--text-muted);
  border-radius:6px;padding:6px 11px;
  font:500 13px/1.2 var(--sans);cursor:pointer;
  font-variant-numeric:tabular-nums slashed-zero;
}
.pill-btn:hover{border-color:var(--accent);color:var(--text)}
.pill-btn.active{background:var(--accent);border-color:var(--accent);color:var(--accent-ink);font-weight:600}
.catalog-meta-row{
  display:flex;align-items:center;justify-content:space-between;
  gap:10px;flex-wrap:wrap;font-size:13px;color:var(--text-muted);
}
.catalog-meta-actions{display:flex;gap:8px;flex-wrap:wrap;align-items:center}

.audit-note{
  padding:14px 16px;margin:0 0 18px;
  background:var(--surface);border:1px solid var(--hairline);border-radius:6px;
}
.audit-note p{max-width:65ch;font-size:14px;margin:0 0 6px;color:var(--text-muted)}
.audit-note p:last-child{margin-bottom:0}
.audit-note b{color:var(--text)}
.method-details{margin:10px 0 0;padding-top:10px;border-top:1px solid var(--hairline)}
.method-details summary{cursor:pointer;font-size:13.5px;font-weight:600;color:var(--text)}
.method-details ul{max-width:65ch;font-size:13.5px;color:var(--text-muted);margin-top:8px}
.method-details li{margin:4px 0}

/* 55-Actor High-Density Master Catalog + Collapsible Comparison */
.catalog-head{
  display:grid;
  grid-template-columns:minmax(0,1fr) 114px 86px 86px 96px 96px 76px;
  gap:16px;align-items:center;
  padding:10px 14px;
  border-top:1px solid var(--hairline);
  border-bottom:1px solid var(--border);
  font:600 12px/1.2 var(--mono);color:var(--text-muted);
  text-transform:uppercase;letter-spacing:0.04em;
}
.catalog-head .col-r{text-align:right}
.catalog-list{min-width:0}
.catalog-row{
  border-bottom:1px solid var(--hairline);
  scroll-margin-top:72px;
  transition:background-color 120ms ease-out;
  min-width:0;
}
.catalog-row:hover{background:var(--surface)}
.cat-main{
  display:grid;
  grid-template-columns:minmax(0,1fr) 114px 86px 86px 96px 96px 76px;
  gap:16px;align-items:center;
  padding:13px 14px;min-width:0;
}
.cat-col-actor{min-width:0}
.cat-title-line{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;min-width:0}
.cat-title{font-weight:600;font-size:15px;color:var(--text);text-wrap:balance}
.cat-title:hover{color:var(--accent)}
.cat-slug{
  font:400 12.5px/1.3 var(--mono);color:var(--text-muted);
  word-break:break-word;
}
.cat-job{
  margin:4px 0 0;font-size:13.5px;line-height:1.45;
  color:var(--text-muted);max-width:64ch;
}
.cat-col-num{
  font:500 13.5px/1.2 var(--mono);
  font-variant-numeric:tabular-nums slashed-zero;
  text-align:right;color:var(--text);white-space:nowrap;
}
.cat-col-num.muted-num{color:var(--text-muted)}
.cat-col-actions{display:flex;justify-content:flex-end}
.cat-col-group,.cat-col-status{min-width:0}
.cat-meta-strip{display:contents}
.cat-mobile-lbl{display:none}

.cmp-details{border-top:1px solid var(--hairline);min-width:0}
.cmp-summary{
  list-style:none;cursor:pointer;
  display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;
  padding:8px 14px;font-size:13px;color:var(--text-muted);
}
.cmp-summary::-webkit-details-marker{display:none}
.cmp-summary:hover{color:var(--accent)}
.cmp-toggle-txt{font-weight:500;display:inline-flex;align-items:center;gap:6px}
.cmp-caret{font-family:var(--mono);font-size:12px;color:var(--accent);display:inline-block}
.cmp-details[open] .cmp-caret{transform:rotate(90deg)}
.cmp-summary-meta{
  font:400 12.5px/1.3 var(--mono);color:var(--text-muted);
  font-variant-numeric:tabular-nums slashed-zero;
}
.cmp-body{padding:10px 14px 18px;background:var(--surface);min-width:0}
.table-scroll{overflow-x:auto;max-width:100%;min-width:0;-webkit-overflow-scrolling:touch}
table.cmp-table{
  width:100%;border-collapse:collapse;font-size:13.5px;min-width:700px;
  border-top:1px solid var(--hairline);
}
.cmp-table th,.cmp-table td{
  border-bottom:1px solid var(--hairline);
  padding:10px 12px;text-align:left;vertical-align:top;
}
.cmp-table th{
  font:600 12px/1.2 var(--mono);color:var(--text-muted);
  text-transform:uppercase;letter-spacing:0.04em;
  background:var(--surface-2);
}
.cmp-table td.num-cell{
  font-family:var(--mono);font-variant-numeric:tabular-nums slashed-zero;white-space:nowrap;
}
.cmp-table td.desc-cell{max-width:42ch;line-height:1.45}
.cmp-table td.num-cell .also{display:block;white-space:normal;min-width:26ch;max-width:36ch;line-height:1.45}
.cmp-table tr.ours td{background:var(--accent-soft);color:var(--text)}
.cmp-table tr.ours .muted{color:var(--accent-soft-muted)}
.cmp-table tr.ours a{color:var(--accent)}
.worse{color:var(--bad)}.better{color:var(--good)}.same{color:var(--text-muted)}

/* Non-Nested 9-Tab MCP & API Builder */
.builder-frame{
  background:var(--surface);
  border:1px solid var(--hairline);
  border-radius:6px;
  padding:20px;
  display:grid;
  grid-template-columns:minmax(270px,350px) minmax(0,1fr);
  gap:24px;
  align-items:start;
  min-width:0;max-width:100%;
}
.builder-left{min-width:0;display:flex;flex-direction:column;gap:10px}
.builder-right{
  min-width:0;
  border-left:1px solid var(--hairline);
  padding-left:24px;
  display:flex;flex-direction:column;gap:12px;
}
.picker-search{
  width:100%;min-width:0;
  padding:9px 12px;border-radius:6px;
  border:1px solid var(--border-interactive);
  background:var(--bg);color:var(--text);
  font:400 13.5px/1.3 var(--sans);
}
.preset-row{display:flex;flex-wrap:wrap;gap:6px;min-width:0}
.preset-btn{
  border:1px solid var(--border-interactive);
  background:var(--surface-2);color:var(--text);
  border-radius:4px;padding:5px 9px;
  font:500 12.5px/1.2 var(--sans);cursor:pointer;
}
.preset-btn:hover{border-color:var(--accent);color:var(--accent)}
.actor-list{
  max-height:390px;overflow-y:auto;
  border-top:1px solid var(--hairline);
  border-bottom:1px solid var(--hairline);
  padding:6px 0;
  display:flex;flex-direction:column;gap:2px;
  min-width:0;
}
.actor-group-lbl{
  font:600 12px/1.2 var(--mono);text-transform:uppercase;letter-spacing:0.04em;
  color:var(--text-muted);padding:10px 6px 4px;
}
.actor-row{
  display:flex;align-items:flex-start;gap:8px;
  padding:7px 8px;border-radius:4px;cursor:pointer;
  font-size:13px;border:1px solid transparent;min-width:0;
}
.actor-row:hover{background:var(--surface-2)}
.actor-row.primary{background:var(--accent-soft);border-color:var(--accent-border)}
.actor-row.primary .actor-row-meta{color:var(--accent-soft-muted)}
.actor-row input{margin-top:3px;cursor:pointer;accent-color:var(--accent);flex:0 0 auto}
.actor-row-body{min-width:0;flex:1}
.actor-row-slug{
  font:600 12.5px/1.35 var(--mono);color:var(--text);
  word-break:break-word;
}
.actor-row-meta{
  font:400 12px/1.3 var(--mono);color:var(--text-muted);
  font-variant-numeric:tabular-nums slashed-zero;
}
.budget-row{
  display:flex;align-items:center;justify-content:space-between;
  gap:8px;flex-wrap:wrap;padding-top:4px;
}
.budget-text{font:500 12.5px/1.4 var(--mono);color:var(--text-muted);font-variant-numeric:tabular-nums slashed-zero}

.builder-controls{
  display:flex;align-items:center;justify-content:space-between;
  gap:12px;flex-wrap:wrap;min-width:0;
}
.primary-wrap{display:flex;align-items:center;gap:8px;flex-wrap:wrap;min-width:0;flex:1 1 220px}
.primary-lbl{font-size:13px;font-weight:600;color:var(--text-muted);white-space:nowrap}
.primary-select{
  min-width:0;max-width:100%;flex:1 1 180px;
  padding:7px 28px 7px 10px;border-radius:6px;
  border:1px solid var(--border-interactive);
  background:var(--bg);color:var(--text);
  font:500 13px/1.25 var(--mono);
  text-overflow:ellipsis;
}
.toggle-lbl{
  display:inline-flex;align-items:center;gap:7px;
  font-size:13px;color:var(--text-muted);cursor:pointer;
}
.toggle-lbl input{accent-color:var(--accent)}

.tab-bar{
  display:flex;gap:6px;flex-wrap:wrap;
  border-bottom:1px solid var(--hairline);
  padding-bottom:12px;min-width:0;
}
.tab-btn{
  border:1px solid var(--border-interactive);
  background:var(--surface-2);color:var(--text-muted);
  border-radius:4px;padding:7px 11px;
  font:600 12.5px/1.2 var(--sans);cursor:pointer;
}
.tab-btn:hover{border-color:var(--accent);color:var(--text)}
.tab-btn.active{background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}

.snippet-head{
  display:flex;align-items:center;justify-content:space-between;
  gap:10px;flex-wrap:wrap;font-size:13px;color:var(--text-muted);min-width:0;
}
.snippet-actions{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.code-pre{
  margin:0;padding:16px;border-radius:6px;
  background:var(--code-bg);color:var(--code-fg);
  overflow:auto;max-height:420px;max-width:100%;min-width:0;
  font:400 13px/1.55 var(--mono);
  font-variant-numeric:tabular-nums slashed-zero;
  border:1px solid var(--hairline);
}

/* Flat Non-Nested DNS Diagnostic */
.diag-frame{
  background:var(--surface);
  border:1px solid var(--hairline);
  border-radius:6px;
  padding:20px;
  min-width:0;max-width:100%;
}
.diag-form{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 12px;min-width:0}
.diag-input{
  flex:1 1 260px;min-width:0;width:100%;
  padding:10px 13px;border-radius:6px;
  border:1px solid var(--border-interactive);
  background:var(--bg);color:var(--text);
  font:400 14px/1.3 var(--mono);
}
.example-row{
  display:flex;align-items:center;gap:8px;flex-wrap:wrap;
  font-size:13px;color:var(--text-muted);
}
.example-btn{
  border:1px solid var(--border-interactive);
  background:var(--surface-2);color:var(--text);
  border-radius:4px;padding:5px 10px;
  font:500 12.5px/1.2 var(--mono);cursor:pointer;
}
.example-btn:hover{border-color:var(--accent);color:var(--accent)}
.diag-status{
  font-size:13.5px;color:var(--text-muted);margin:12px 0 0;min-height:20px;
  display:flex;align-items:center;gap:8px;flex-wrap:wrap;
}
.diag-error{
  margin-top:12px;padding:12px 14px;border-radius:6px;
  background:var(--bad-bg);border:1px solid var(--bad-border);
  color:var(--bad);font-size:13.5px;
}
.diag-out{margin-top:20px;padding-top:20px;border-top:1px solid var(--hairline);min-width:0}
.diag-grid{
  display:grid;
  grid-template-columns:minmax(260px,340px) minmax(0,1fr);
  gap:24px;align-items:start;min-width:0;
}
.diag-col-left{min-width:0}
.diag-col-right{
  min-width:0;
  border-left:1px solid var(--hairline);
  padding-left:24px;
  display:flex;flex-direction:column;gap:20px;
}
.diag-block h3{
  margin:0 0 10px;font:600 13px/1.2 var(--mono);
  text-transform:uppercase;letter-spacing:0.04em;color:var(--text-muted);
}
.diag-block + .diag-block{padding-top:18px;border-top:1px solid var(--hairline)}

/* Flat Monospace Score Block (replaces decorative circular ring) */
.score-header{margin-bottom:14px}
.score-line{display:flex;align-items:baseline;gap:8px;margin-bottom:6px}
.score-num{
  font:700 32px/1 var(--mono);
  font-variant-numeric:tabular-nums slashed-zero;
  color:var(--text);
}
.score-num.good{color:var(--good)}
.score-num.warn{color:var(--warn)}
.score-num.bad{color:var(--bad)}
.score-den{
  font:500 14px/1 var(--mono);
  font-variant-numeric:tabular-nums slashed-zero;
  color:var(--text-muted);
}
.score-bar-track{
  height:5px;width:100%;background:var(--surface-2);
  border-radius:2px;overflow:hidden;margin:8px 0 10px;
}
.score-bar-fill{height:100%;background:var(--accent);width:0;transition:width 180ms ease-out}
.score-bar-fill.good{background:var(--good)}
.score-bar-fill.warn{background:var(--warn)}
.score-bar-fill.bad{background:var(--bad)}
.score-grade{margin:0;font-size:15px;font-weight:600;color:var(--text)}
.score-target{margin:4px 0 0;font:400 13px/1.4 var(--mono);color:var(--text-muted);word-break:break-word}

.check-list{list-style:none;margin:12px 0 0;padding:0;border-top:1px solid var(--hairline)}
.check-item{
  display:flex;align-items:flex-start;justify-content:space-between;gap:10px;
  font-size:13.5px;padding:9px 0;border-bottom:1px solid var(--hairline);
}
.ci-left{display:flex;gap:8px;align-items:flex-start;min-width:0}
.ci-mark{font:700 13px/1.3 var(--mono);flex:0 0 auto}
.ci-mark.good{color:var(--good)}.ci-mark.warn{color:var(--warn)}.ci-mark.bad{color:var(--bad)}
.ci-pts{
  font:600 12.5px/1.3 var(--mono);
  font-variant-numeric:tabular-nums slashed-zero;
  color:var(--text-muted);white-space:nowrap;
}
.stack-wrap{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.stack-badge{
  display:inline-flex;align-items:center;gap:6px;
  padding:5px 10px;border-radius:4px;
  border:1px solid var(--hairline);
  background:var(--bg);font-size:13px;font-weight:500;color:var(--text);
}
.stack-cat{
  font:600 12px/1.1 var(--mono);text-transform:uppercase;letter-spacing:0.03em;
  color:var(--accent);
}
.stack-cat.mail{color:var(--good)}
.stack-cat.send{color:var(--warn)}

.kv-grid{
  display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));
  gap:12px 16px;margin-top:8px;
}
.kv{padding:8px 0;border-bottom:1px solid var(--hairline);min-width:0}
.kv-k{font:600 12px/1.2 var(--mono);color:var(--text-muted);text-transform:uppercase;letter-spacing:0.04em}
.kv-v{
  font:500 13.5px/1.35 var(--mono);
  font-variant-numeric:tabular-nums slashed-zero;
  margin-top:4px;word-break:break-word;color:var(--text);
}
.dns-block{display:flex;flex-direction:column;border-top:1px solid var(--hairline)}
.rec-box{padding:10px 0;border-bottom:1px solid var(--hairline);font-size:13px}
.rec-box summary{cursor:pointer;font-weight:600;color:var(--text)}
.rec-list{
  margin:8px 0 0;padding-left:18px;
  font:400 12.5px/1.5 var(--mono);word-break:break-all;color:var(--text-muted);
}
.rec-list li{margin:3px 0}
.rec-mono{margin:8px 0 0;font:400 12.5px/1.5 var(--mono);word-break:break-all;color:var(--text)}
.rec-sub{margin:4px 0 0;font-size:12.5px;color:var(--text-muted)}
.raw-bar{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:12px}

.diag-cta{
  margin-top:20px;padding-top:20px;border-top:1px solid var(--hairline);
}
.diag-cta h3{margin:0 0 8px;font-size:16px}
.diag-cta p{max-width:65ch;font-size:14px;color:var(--text-muted);margin:0 0 14px}
.diag-cta-grid{
  display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));
  gap:16px;margin-bottom:14px;
}
.diag-cta-item{
  padding:12px 0;border-top:1px solid var(--hairline);
  display:flex;flex-direction:column;justify-content:space-between;gap:10px;min-width:0;
}
.diag-cta-slug{font:600 13.5px/1.35 var(--mono);color:var(--text);word-break:break-word}
.diag-cta-price{
  font:600 13px/1.3 var(--mono);
  font-variant-numeric:tabular-nums slashed-zero;
  color:var(--good);margin-top:3px;
}
.diag-cta-desc{font-size:13.5px;color:var(--text-muted);margin-top:4px;max-width:54ch}
.diag-cta-links{display:flex;flex-wrap:wrap;gap:8px;align-items:center}

/* Footer */
.footer{
  margin-top:64px;padding-top:24px;
  border-top:1px solid var(--hairline);
  font-size:13.5px;color:var(--text-muted);
}
.footer-top{
  display:flex;align-items:center;justify-content:space-between;
  gap:16px;flex-wrap:wrap;margin-bottom:12px;
}
.footer-links{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center}
.footer-links a{color:var(--text-muted);font-weight:500}
.footer-links a:hover{color:var(--accent)}
.footer-vertical{
  padding:10px 0;margin:8px 0;
  border-top:1px solid var(--hairline);
  border-bottom:1px solid var(--hairline);
  font-size:13.5px;color:var(--text-muted);
}
.footer-vertical b{color:var(--text);font-weight:600}
.footer-note{margin:10px 0 0;max-width:65ch;font-size:13px;color:var(--text-muted)}
.glama-badge{display:block;border-radius:4px}

/* Privacy Policy (long-form reading page) */
.policy{max-width:72ch;margin:0 auto;padding:20px 0 0}
.policy-head h1{
  font-size:clamp(28px,3.4vw,38px);line-height:1.15;letter-spacing:-0.025em;
  margin:0 0 12px;
}
.policy-lead{font-size:17px;line-height:1.55;color:var(--text-muted);margin:0 0 10px}
.policy-date{font:500 13px/1.4 var(--mono);color:var(--text-muted);margin:0}
.policy-summary{
  margin-top:28px;padding:16px 20px;
  background:var(--surface);border:1px solid var(--hairline);border-radius:6px;
}
.policy-summary h2{font-size:18px;line-height:1.35;letter-spacing:-0.01em;margin:0 0 8px}
.policy-summary ul{margin:0 0 0 20px}
.policy-summary li{margin:5px 0;font-size:15px;line-height:1.6}
.policy-section{margin-top:40px;padding-top:28px;border-top:1px solid var(--hairline);scroll-margin-top:72px}
.policy-section h2{font-size:21px;line-height:1.3;letter-spacing:-0.015em;margin:0 0 10px}
.policy-section p,.policy-section li{font-size:15.5px;line-height:1.7}
.policy-section p{margin:10px 0}
.policy-section ul{margin:10px 0 10px 22px}
.policy-section li{margin:6px 0}
.policy code{overflow-wrap:anywhere}

/* Responsive Breakpoints */
@media (max-width:960px){
  .catalog-head{display:none}
  .cat-main{
    grid-template-columns:minmax(0,1fr);
    gap:10px;padding:14px 12px;
  }
  .cat-meta-strip{
    display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;
    padding-top:4px;
  }
  .cat-col-num{text-align:left;display:inline-flex;gap:6px;align-items:baseline}
  .cat-mobile-lbl{
    display:inline;font:500 12px/1.2 var(--mono);color:var(--text-muted);
  }
  .cat-col-actions{justify-content:flex-start}
  .builder-frame{grid-template-columns:minmax(0,1fr);padding:16px}
  .builder-right{border-left:none;border-top:1px solid var(--hairline);padding-left:0;padding-top:20px}
  .diag-grid{grid-template-columns:minmax(0,1fr)}
  .diag-col-right{border-left:none;border-top:1px solid var(--hairline);padding-left:0;padding-top:20px}
}
@media (max-width:480px){
  main{padding:18px 16px 64px}
  .topbar-in{padding:10px 16px;gap:10px}
  .nav-links{gap:10px 12px;font-size:13px}
  .hero{padding:18px 0 8px}
  .mcp-bar{padding:14px}
  .diag-frame{padding:16px}
  .cmp-body{padding:10px 10px 14px}
}
@media (prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{transition-duration:0.01ms !important;animation-duration:0.01ms !important}
}
"""
