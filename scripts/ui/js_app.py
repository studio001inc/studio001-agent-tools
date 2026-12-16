"""Client-side interactivity JS: theme toggle, Hero MCP bar, 55-Actor catalog filter, and 9-tab MCP builder."""
import json

from ui.js_diag import DIAG_JS
from ui.samples import catalog_payload_for_js

THEME_JS = r"""
  // ---------- Theme Toggle (Dark default, no cookies) ----------
  const root = document.documentElement;
  const themeBtn = document.getElementById("theme-toggle");
  const themeMeta = document.querySelector('meta[name="theme-color"]');

  function isLight() {
    return root.getAttribute("data-theme") === "light";
  }
  function syncThemeUI() {
    const light = isLight();
    if (themeBtn) {
      themeBtn.textContent = light ? "Dark" : "Light";
      themeBtn.setAttribute("aria-pressed", light ? "true" : "false");
    }
    if (themeMeta) themeMeta.setAttribute("content", light ? "#F6F6F3" : "#0B0E0D");
  }
  syncThemeUI();
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      if (isLight()) {
        root.removeAttribute("data-theme");
        try { localStorage.setItem("s001_theme", "dark"); } catch (_) {}
      } else {
        root.setAttribute("data-theme", "light");
        try { localStorage.setItem("s001_theme", "light"); } catch (_) {}
      }
      syncThemeUI();
    });
  }
"""

APP_JS_HEAD = r"""
(function () {
  "use strict";
""" + THEME_JS + r"""
  // ---------- Utilities ----------
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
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

  function copyText(text, btn, defaultLabel) {
    const done = function () {
      if (!btn) return;
      const orig = defaultLabel || btn.textContent;
      btn.textContent = "Copied";
      setTimeout(function () { btn.textContent = orig; }, 1600);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done).catch(function () { fallbackCopy(text); done(); });
    } else {
      fallbackCopy(text);
      done();
    }
  }

  // ---------- Hero Copyable MCP URL Bar ----------
  const mcpBar = document.querySelector(".mcp-bar");
  const heroUrlInput = document.getElementById("hero-mcp-url");
  const heroCopyBtn = document.getElementById("hero-copy-mcp");
  const heroCliBtn = document.getElementById("hero-copy-cli");
  if (mcpBar && heroUrlInput) {
    mcpBar.querySelectorAll(".mode-btn[data-mcp-mode]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        const mode = btn.getAttribute("data-mcp-mode");
        const nextUrl = mode === "lean" ? mcpBar.getAttribute("data-lean-url") : mcpBar.getAttribute("data-full-url");
        if (nextUrl) heroUrlInput.value = nextUrl;
        mcpBar.querySelectorAll(".mode-btn[data-mcp-mode]").forEach(function (b) {
          const on = b === btn;
          b.classList.toggle("active", on);
          b.setAttribute("aria-pressed", on ? "true" : "false");
        });
      });
    });
    if (heroCopyBtn) {
      heroCopyBtn.addEventListener("click", function () {
        copyText(heroUrlInput.value, heroCopyBtn, "Copy MCP URL");
      });
    }
    if (heroCliBtn) {
      heroCliBtn.addEventListener("click", function () {
        const cmd = 'claude mcp add --transport http studio001-apify "' + heroUrlInput.value + '" --header "Authorization: Bearer $APIFY_TOKEN"';
        copyText(cmd, heroCliBtn, "Copy Claude Code CLI");
      });
    }
  }
"""

APP_JS_TAIL = r"""
  // ---------- 55-Actor Master Catalog Search, Filters & Collapsible Comparison ----------
  const catSearch = document.getElementById("catalog-search");
  const catRows = Array.from(document.querySelectorAll(".catalog-row"));
  const catCountEl = document.getElementById("catalog-count");
  const catResetBtn = document.getElementById("catalog-reset");
  const catExpandBtn = document.getElementById("catalog-expand-all");
  const catCollapseBtn = document.getElementById("catalog-collapse-all");
  let activeGroup = "all";
  let activeStatus = "all";

  function applyCatalogFilter() {
    if (!catRows.length) return;
    const q = (catSearch ? catSearch.value : "").trim().toLowerCase();
    let shown = 0;
    catRows.forEach(function (row) {
      const gOk = activeGroup === "all" || row.getAttribute("data-group") === activeGroup;
      const st = row.getAttribute("data-status");
      const sOk = activeStatus === "all" || st === activeStatus;
      const hay = row.getAttribute("data-search") || "";
      const qOk = !q || hay.includes(q);
      const vis = gOk && sOk && qOk;
      row.classList.toggle("hidden", !vis);
      if (vis) shown += 1;
    });
    if (catCountEl) {
      catCountEl.textContent = "Showing " + shown + " of " + catRows.length + " Actors";
    }
  }

  if (catSearch) {
    catSearch.addEventListener("input", applyCatalogFilter);
    document.addEventListener("keydown", function (e) {
      if (e.key === "/" && !e.ctrlKey && !e.metaKey && !e.altKey) {
        const tag = (document.activeElement && document.activeElement.tagName) || "";
        if (tag !== "INPUT" && tag !== "TEXTAREA" && tag !== "SELECT") {
          e.preventDefault();
          catSearch.focus();
        }
      }
    });
  }
  document.querySelectorAll(".pill-btn[data-filter-group]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      activeGroup = btn.getAttribute("data-filter-group");
      document.querySelectorAll(".pill-btn[data-filter-group]").forEach(function (b) {
        b.classList.toggle("active", b === btn);
      });
      applyCatalogFilter();
    });
  });
  document.querySelectorAll(".pill-btn[data-filter-status]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      activeStatus = btn.getAttribute("data-filter-status");
      document.querySelectorAll(".pill-btn[data-filter-status]").forEach(function (b) {
        b.classList.toggle("active", b === btn);
      });
      applyCatalogFilter();
    });
  });
  if (catResetBtn) {
    catResetBtn.addEventListener("click", function () {
      activeGroup = "all";
      activeStatus = "all";
      if (catSearch) catSearch.value = "";
      document.querySelectorAll(".pill-btn[data-filter-group]").forEach(function (b) {
        b.classList.toggle("active", b.getAttribute("data-filter-group") === "all");
      });
      document.querySelectorAll(".pill-btn[data-filter-status]").forEach(function (b) {
        b.classList.toggle("active", b.getAttribute("data-filter-status") === "all");
      });
      applyCatalogFilter();
    });
  }
  if (catExpandBtn) {
    catExpandBtn.addEventListener("click", function () {
      catRows.forEach(function (row) {
        if (!row.classList.contains("hidden")) {
          const det = row.querySelector("details.cmp-details");
          if (det) det.open = true;
        }
      });
    });
  }
  if (catCollapseBtn) {
    catCollapseBtn.addEventListener("click", function () {
      catRows.forEach(function (row) {
        const det = row.querySelector("details.cmp-details");
        if (det) det.open = false;
      });
    });
  }

  function openHashActor() {
    const hash = (window.location.hash || "").replace(/^#/, "");
    if (!hash) return;
    const el = document.getElementById(hash);
    if (el && el.classList.contains("catalog-row")) {
      const det = el.querySelector("details.cmp-details");
      if (det) det.open = true;
    }
  }
  openHashActor();
  window.addEventListener("hashchange", openHashActor);

  // ---------- 9-Tab Interactive Apify MCP & API Config Builder ----------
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
  const budgetEl = document.getElementById("context-budget");
  const snippetOut = document.getElementById("snippet-output");
  const snippetCaption = document.getElementById("snippet-caption");
  const snippetStoreLink = document.getElementById("snippet-store-link");
  const copySnippetBtn = document.getElementById("copy-snippet");
  const sendToBuilderBtn = document.getElementById("send-to-builder");

  const PRESETS = {
    b2b: ["b2b-email-finder-smtp-mx-verifier", "website-tech-stack-whois-profiler", "ycombinator-companies-founders-api", "ats-jobs-direct-api"],
    ecom: ["tiktok-shop-products-sellers-api", "tiktok-shop-best-sellers-scraper", "tiktok-shop-seller-store-scraper", "shopify-app-store-intel-api"],
    rag: ["youtube-transcript-chapters-pro-api", "substack-newsletters-rag-api", "pubmed-arxiv-research-rag-api", "crossref-scholarly-citations-api"],
    finance: ["sec-edgar-filings-insider-api", "polymarket-markets-orderbook-intel-api", "defillama-tvl-yields-intel-api", "dexscreener-pairs-tokens-intel-api", "dart-korea-filings-intel-api"],
    devsec: ["github-trending-repos-intel-api", "npm-pypi-package-health-intel-api", "crates-io-rust-packages-intel-api", "docker-hub-images-tags-intel-api", "website-llms-txt-sitemap-ai-audit-api"],
    korea: ["oliveyoung-global-kr-beauty-api", "coupang-search-detail-pro-api", "musinsa-kr-fashion-ranking-api", "naver-blog-cafe-pro-scraper", "saramin-wanted-korea-jobs-api", "dart-korea-filings-intel-api"],
  };

  let selected = new Set(PRESETS.b2b.filter(function (s) { return !!bySlug[s]; }));
  if (!selected.size && actors.length) selected.add(actors[0].slug);
  let primarySlug = Array.from(selected)[0] || (actors[0] && actors[0].slug) || "";
  let activeTab = "claude-code";
  let customSamples = {};

  function getSamplePayload(slug) {
    if (customSamples[slug]) return customSamples[slug];
    return (bySlug[slug] && bySlug[slug].sample) || {};
  }

  function renderActorList() {
    if (!actorListEl) return;
    const q = (filterEl ? filterEl.value : "").trim().toLowerCase();
    const groups = [];
    const grouped = {};
    actors.forEach(function (a) {
      if (q && !(a.slug.toLowerCase().includes(q) || a.title.toLowerCase().includes(q) || a.job.toLowerCase().includes(q) || a.groupShort.toLowerCase().includes(q))) {
        return;
      }
      if (!grouped[a.group]) { grouped[a.group] = { title: a.groupShort, items: [] }; groups.push(grouped[a.group]); }
      grouped[a.group].items.push(a);
    });
    if (!groups.length) {
      actorListEl.innerHTML = '<p class="muted">No matching Actors.</p>';
      return;
    }
    actorListEl.innerHTML = groups.map(function (g) {
      return '<div class="actor-group-lbl">' + esc(g.title) + "</div>" + g.items.map(function (a) {
        const checked = selected.has(a.slug) ? " checked" : "";
        const isPrim = a.slug === primarySlug ? " primary" : "";
        const stTag = a.status !== "live" ? " · launching" : "";
        return '<label class="actor-row' + isPrim + '">' +
          '<input type="checkbox" data-slug="' + esc(a.slug) + '"' + checked + ">" +
          '<span class="actor-row-body"><span class="actor-row-slug">' + esc(a.slug) + '</span><br><span class="actor-row-meta">' + esc(a.price + stTag) + "</span></span>" +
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
          if (primarySlug === slug) primarySlug = Array.from(selected)[0] || (actors[0] && actors[0].slug) || "";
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
      const prefix = selected.has(s) ? "[Pinned] " : "";
      return '<option value="' + esc(s) + '"' + (s === primarySlug ? " selected" : "") + ">" + esc(prefix + s) + "</option>";
    }).join("");
  }

  function buildMcpUrl() {
    const slugs = selected.size ? Array.from(selected) : [primarySlug].filter(Boolean);
    const prefix = helpersChk && helpersChk.checked ? ["actors", "docs", "tasks"] : ["fetch-actor-details"];
    const ids = slugs.map(function (s) { return catalog.namespace + "/" + s; });
    return "https://mcp.apify.com/?tools=" + prefix.concat(ids).join(",");
  }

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
    const entries = Object.keys(v).map(function (k) { return padIn + JSON.stringify(k) + ": " + toPy(v[k], depth + 1); });
    return entries.length ? "{\n" + entries.join(",\n") + ",\n" + pad + "}" : "{}";
  }

  function generateSnippet() {
    const actor = bySlug[primarySlug] || actors[0];
    if (!actor) return { caption: "", code: "", storeUrl: "https://apify.com/studio001?fpr=fp2m8h" };
    const url = buildMcpUrl();
    const selCount = selected.size || 1;
    const standbyUrl = "https://" + catalog.namespace + "--" + actor.slug + ".apify.actor/api/run";
    const syncApiUrl = "https://api.apify.com/v2/acts/" + catalog.namespace + "~" + actor.slug + "/run-sync-get-dataset-items";
    const payload = getSamplePayload(actor.slug);
    const payloadJson = JSON.stringify(payload, null, 2);

    if (activeTab === "claude-code") {
      return {
        caption: "One-line Claude Code CLI pinning " + selCount + " Actor(s). Requires APIFY_TOKEN in shell env.",
        storeUrl: actor.url,
        code: 'claude mcp add --transport http studio001-apify "' + url + '" --header "Authorization: Bearer $APIFY_TOKEN"',
      };
    }
    if (activeTab === "cursor") {
      return {
        caption: "Paste into .cursor/mcp.json or ~/.cursor/mcp.json (" + selCount + " pinned Actor(s)).",
        storeUrl: actor.url,
        code: JSON.stringify({ mcpServers: { "studio001-apify": { url: url, headers: { Authorization: "Bearer ${env:APIFY_TOKEN}" } } } }, null, 2),
      };
    }
    if (activeTab === "claude-desktop") {
      return {
        caption: "Paste into claude_desktop_config.json (bridges Streamable HTTP via mcp-remote).",
        storeUrl: actor.url,
        code: JSON.stringify({
          mcpServers: {
            "studio001-apify": {
              command: "npx",
              args: ["-y", "mcp-remote", url, "--header", "Authorization:${APIFY_AUTH_HEADER}"],
              env: { APIFY_AUTH_HEADER: "Bearer YOUR_APIFY_TOKEN" },
            },
          },
        }, null, 2),
      };
    }
    if (activeTab === "vscode") {
      return {
        caption: "Paste into .vscode/mcp.json (prompts securely for APIFY_TOKEN on first run).",
        storeUrl: actor.url,
        code: JSON.stringify({
          inputs: [{ type: "promptString", id: "apify-token", description: "Apify API token", password: true }],
          servers: { "studio001-apify": { type: "http", url: url, headers: { Authorization: "Bearer ${input:apify-token}" } } },
        }, null, 2),
      };
    }
    if (activeTab === "windsurf") {
      return {
        caption: "Merge into ~/.codeium/windsurf/mcp_config.json (" + selCount + " pinned Actor(s)).",
        storeUrl: actor.url,
        code: JSON.stringify({ mcpServers: { "studio001-apify": { serverUrl: url, headers: { Authorization: "Bearer ${env:APIFY_TOKEN}" } } } }, null, 2),
      };
    }
    if (activeTab === "gemini") {
      return {
        caption: "Merge into ~/.gemini/settings.json (or install via gemini extensions install).",
        storeUrl: actor.url,
        code: JSON.stringify({ mcpServers: { "studio001-apify": { httpUrl: url, headers: { Authorization: "Bearer ${APIFY_TOKEN}" } } } }, null, 2),
      };
    }
    if (activeTab === "curl") {
      return {
        caption: "Standby REST /api/run for " + actor.id + " (" + actor.price + ").",
        storeUrl: actor.url,
        code:
          "# Real-time Standby REST (/api/run)\n" +
          'curl -sS -X POST "' + standbyUrl + '" \\\n' +
          '  -H "Authorization: Bearer $APIFY_TOKEN" \\\n' +
          '  -H "Content-Type: application/json" \\\n' +
          "  -d '" + payloadJson.replace(/'/g, "'\\''") + "'\n\n" +
          "# Alternative: Apify v2 sync dataset items\n" +
          '# curl -sS -X POST "' + syncApiUrl + '?token=$APIFY_TOKEN" \\\n' +
          '#   -H "Content-Type: application/json" \\\n' +
          "#   -d '" + JSON.stringify(payload).replace(/'/g, "'\\''") + "'",
      };
    }
    if (activeTab === "python") {
      return {
        caption: "Zero-dependency Python 3 Standby REST client for " + actor.id + ".",
        storeUrl: actor.url,
        code:
          "import json, os, urllib.request\n\n" +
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
        jsonBody: payloadJson,
        options: { timeout: 90000 },
      },
    };
    return {
      caption: "Importable n8n HTTP Request v4.2 node for " + actor.id + ".",
      storeUrl: actor.url,
      code: JSON.stringify(n8nNode, null, 2),
    };
  }

  function syncBuilderUI() {
    renderActorList();
    syncPrimarySelect();
    const helperTools = helpersChk && helpersChk.checked ? 5 : 1;
    const totalTools = (selected.size || 1) + helperTools;
    if (selectedCountEl) {
      selectedCountEl.textContent = selected.size + " / " + actors.length + " selected";
    }
    if (budgetEl) {
      if (totalTools <= 15) {
        budgetEl.className = "badge badge-good";
        budgetEl.textContent = totalTools + " tools · lean context";
      } else if (totalTools <= 30) {
        budgetEl.className = "badge badge-warn";
        budgetEl.textContent = totalTools + " tools · moderate";
      } else {
        budgetEl.className = "badge badge-bad";
        budgetEl.textContent = totalTools + " tools · heavy context";
      }
    }
    const res = generateSnippet();
    if (snippetCaption) snippetCaption.textContent = res.caption;
    if (snippetOut) snippetOut.textContent = res.code;
    if (snippetStoreLink) snippetStoreLink.href = res.storeUrl;
  }

  function selectTab(tabId) {
    activeTab = tabId;
    document.querySelectorAll(".tab-btn[data-tab]").forEach(function (b) {
      const on = b.getAttribute("data-tab") === tabId;
      b.classList.toggle("active", on);
      b.setAttribute("aria-selected", on ? "true" : "false");
    });
  }

  if (filterEl) filterEl.addEventListener("input", renderActorList);
  if (primarySel) {
    primarySel.addEventListener("change", function () { primarySlug = primarySel.value; syncBuilderUI(); });
  }
  if (helpersChk) helpersChk.addEventListener("change", syncBuilderUI);

  document.querySelectorAll(".tab-btn[data-tab]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      selectTab(btn.getAttribute("data-tab"));
      syncBuilderUI();
    });
  });

  document.querySelectorAll(".preset-btn[data-preset]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      const p = btn.getAttribute("data-preset");
      if (p === "all") {
        selected = new Set(actors.filter(function (a) { return a.status === "live"; }).map(function (a) { return a.slug; }));
      } else if (p === "clear") {
        selected = new Set(["b2b-email-finder-smtp-mx-verifier"].filter(function (s) { return !!bySlug[s]; }));
      } else if (PRESETS[p]) {
        selected = new Set(PRESETS[p].filter(function (s) { return !!bySlug[s]; }));
      }
      primarySlug = Array.from(selected)[0] || primarySlug;
      syncBuilderUI();
    });
  });

  document.querySelectorAll(".add-mcp-btn[data-add-mcp]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      const slug = btn.getAttribute("data-add-mcp");
      if (!bySlug[slug]) return;
      selected.add(slug);
      primarySlug = slug;
      syncBuilderUI();
      const targetSec = document.getElementById("mcp-builder");
      if (targetSec && targetSec.scrollIntoView) targetSec.scrollIntoView({ behavior: "smooth" });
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
        customSamples["b2b-email-finder-smtp-mx-verifier"] = { emailsToVerify: [lastDiagTarget.email], smtpMode: "auto" };
        customSamples["website-tech-stack-whois-profiler"] = { domains: [lastDiagTarget.domain], includeDns: true, includeRdap: true };
        selected.add("b2b-email-finder-smtp-mx-verifier");
        primarySlug = "b2b-email-finder-smtp-mx-verifier";
      } else {
        customSamples["website-tech-stack-whois-profiler"] = { domains: [lastDiagTarget.domain], includeDns: true, includeRdap: true };
        customSamples["b2b-email-finder-smtp-mx-verifier"] = { domainsToHarvest: [lastDiagTarget.domain], smtpMode: "auto" };
        selected.add("website-tech-stack-whois-profiler");
        primarySlug = "website-tech-stack-whois-profiler";
      }
      selectTab("curl");
      syncBuilderUI();
      const targetSec = document.getElementById("mcp-builder");
      if (targetSec && targetSec.scrollIntoView) targetSec.scrollIntoView({ behavior: "smooth" });
    });
  }

  // Optional query params (?actors=a,b&client=cursor&q=stripe.com)
  const params = new URLSearchParams(window.location.search);
  const urlActors = params.get("actors");
  if (urlActors) {
    const valid = urlActors.split(",").map(function (s) { return s.trim(); }).filter(function (s) { return !!bySlug[s]; });
    if (valid.length) {
      selected = new Set(valid);
      primarySlug = valid[0];
    }
  }
  const urlClient = params.get("client");
  if (urlClient && document.querySelector('.tab-btn[data-tab="' + urlClient + '"]')) {
    selectTab(urlClient);
  }

  syncBuilderUI();
  applyCatalogFilter();

  const urlQ = params.get("q");
  if (urlQ && diagInput) {
    diagInput.value = urlQ;
    runDiagnostic(urlQ);
  }
})();
"""


def render_tools_script(data):
    payload = json.dumps(catalog_payload_for_js(data), ensure_ascii=False).replace("</", "<\\/")
    return (
        f'<script id="s001-catalog" type="application/json">{payload}</script>\n'
        f"<script>{APP_JS_HEAD}\n{DIAG_JS}\n{APP_JS_TAIL}</script>"
    )
