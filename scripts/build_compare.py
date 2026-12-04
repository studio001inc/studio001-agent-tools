"""Build the Studio 001 GitHub Pages site (docs/index.html + docs/diagnostic.html), its data
snapshot (docs/compare.json), the actor table in README.md and llms.txt, all from LIVE
anonymous Apify Store API data.

Run: python scripts/build_compare.py            (live Store API refresh)
     python scripts/build_compare.py --from-cache  (rebuild HTML/docs from existing docs/compare.json)
Needs network access to api.apify.com only (unless --from-cache). Zero cookies, zero analytics.

Method (also printed on the page):
  * Our prices, users and ratings: GET https://api.apify.com/v2/store?username=studio001
  * Competitors: GET https://api.apify.com/v2/store?search=<query>&limit=10, keep the first 3
    results (Store order) that are not ours and whose title/name/description mention every
    word in the actor's `must` list (drops unrelated search hits).
  * Main price = the actor's primary pay-per-event event, shown per 1,000 events for the
    FREE-plan tier and the GOLD tier. Per-run-only pricing is shown as per run.
"""
import argparse
import datetime as dt
import html
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from catalog import (ACTORS, CONTACT, GROUPS, NAMESPACE, PAGES_URL, REPO_URL,  # noqa: E402
                     STORE_BASE, mcp_url, store_url)
from tools_ui import (GLAMA_CONNECTOR_URL, GLAMA_SERVER_URL, TOOLS_CSS,  # noqa: E402
                      render_footer, render_site_header,
                      render_standalone_diagnostic_html, render_tools_script,
                      render_tools_section)

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://api.apify.com/v2"
UA = {"User-Agent": "studio001-agent-tools-compare/1.0 (+https://github.com/yeongjunyoo/studio001-agent-tools)"}


def get_json(url, tries=4):
    last = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)
        except Exception as e:  # network hiccup or 5xx: back off and retry
            last = e
            time.sleep(2 * (i + 1))
    raise last


def now_iso():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


# ---------- pricing -------------------------------------------------------------------------

def _tier_prices(ev):
    tiers = ev.get("eventTieredPricingUsd")
    if tiers:
        vals = {k: v.get("tieredEventPriceUsd") for k, v in tiers.items() if v.get("tieredEventPriceUsd") is not None}
        free = vals.get("FREE", min(vals.values()) if vals else None)
        gold = vals.get("GOLD", min(vals.values()) if vals else None)
        return free, gold, True
    p = ev.get("eventPriceUsd")
    return p, p, False


def main_price(pi):
    """Return a normalised description of an actor's main price."""
    out = {"model": None, "event": None, "event_title": None, "free_per_1k": None, "gold_per_1k": None,
           "tiered": False, "per_run": False, "start_fee": None, "monthly": None, "note": ""}
    if not pi:
        out["note"] = "no pricing info"
        return out
    model = pi.get("pricingModel")
    out["model"] = model
    if model == "PAY_PER_EVENT":
        evs = (pi.get("pricingPerEvent") or {}).get("actorChargeEvents") or {}
        start = evs.get("apify-actor-start")
        if start:
            out["start_fee"] = _tier_prices(start)[0]
        non_start = [k for k in evs if k != "apify-actor-start"]
        prim = [k for k, v in evs.items() if v.get("isPrimaryEvent") and k != "apify-actor-start"]
        if prim:
            key = prim[0]
        elif "apify-default-dataset-item" in evs:
            key = "apify-default-dataset-item"
        elif non_start:
            key = non_start[0]
        else:
            key = "apify-actor-start"
        ev = evs.get(key) or {}
        free, gold, tiered = _tier_prices(ev)
        out.update(event=key, event_title=ev.get("eventTitle") or key, tiered=tiered)
        if key == "apify-actor-start":
            out.update(per_run=True, free_per_1k=None, gold_per_1k=None)
            out["note"] = f"charged per run (${free:g} per run), not per item"
            out["run_free"], out["run_gold"] = free, gold
        else:
            out["free_per_1k"] = None if free is None else round(free * 1000, 4)
            out["gold_per_1k"] = None if gold is None else round(gold * 1000, 4)
            if out["start_fee"] and out["start_fee"] >= 0.001:
                out["note"] = f"plus ${out['start_fee']:g} per run (start fee)"
    elif model == "PRICE_PER_DATASET_ITEM":
        unit = pi.get("pricePerUnitUsd")
        out["event_title"] = pi.get("unitName") or "result"
        out["free_per_1k"] = out["gold_per_1k"] = None if unit is None else round(unit * 1000, 4)
    elif model == "FLAT_PRICE_PER_MONTH":
        out["monthly"] = pi.get("pricePerUnitUsd")
        out["note"] = f"monthly rental ${out['monthly']:g}/month + platform usage"
    elif model == "FREE":
        out["free_per_1k"] = out["gold_per_1k"] = 0.0
        out["note"] = "free Actor; you pay only Apify platform usage"
    else:
        out["note"] = f"pricing model {model}"
    return out


def money(v):
    if v is None:
        return "n/a"
    if v == 0:
        return "$0"
    if v >= 1:
        return f"${v:,.2f}"
    s = f"{v:.3f}"
    return "$" + (s if not s.endswith("0") else f"{v:.2f}")


def price_label(p):
    if p.get("per_run"):
        return f"{money(p['run_free'])} per run" + ("" if p["run_free"] == p["run_gold"] else f" (Gold {money(p['run_gold'])})")
    if p.get("monthly") is not None:
        return f"${p['monthly']:g}/month rental"
    if p["free_per_1k"] is None:
        return "n/a"
    if p["tiered"] and p["free_per_1k"] != p["gold_per_1k"]:
        return f"{money(p['free_per_1k'])} Free / {money(p['gold_per_1k'])} Gold per 1K"
    return f"{money(p['free_per_1k'])} per 1K (all tiers)"


# ---------- data collection -----------------------------------------------------------------

def item_text(it):
    return " ".join(str(it.get(k) or "") for k in ("title", "name", "description")).lower()


def summarize_item(it):
    st = it.get("stats") or {}
    return {
        "id": f"{it['username']}/{it['name']}",
        "title": it.get("title"),
        "url": it.get("url") or f"https://apify.com/{it['username']}/{it['name']}",
        "description": it.get("description") or "",
        "users30d": st.get("totalUsers30Days"),
        "rating": st.get("actorReviewRating"),
        "reviews": st.get("actorReviewCount"),
        "price": main_price(it.get("currentPricingInfo")),
    }


def collect():
    started = now_iso()
    ours_raw = get_json(f"{API}/store?username={NAMESPACE}&limit=100")["data"]["items"]
    ours = {it["name"]: it for it in ours_raw}
    rows = []
    for a in ACTORS:
        q = a["query"]
        fetched = now_iso()
        res = get_json(f"{API}/store?" + urllib.parse.urlencode({"search": q, "limit": 10}))["data"]["items"]
        pos = next((i + 1 for i, it in enumerate(res) if it["username"] == NAMESPACE and it["name"] == a["slug"]), None)
        comps = [summarize_item(it) for it in res
                 if it["username"] != NAMESPACE and all(m in item_text(it) for m in a["must"])][:3]
        me = ours.get(a["slug"])
        if me is None and a.get("status") == "live":
            # Anonymous /v2/store?username=... can lag behind newly published Actors while /v2/acts/<slug> is already live.
            try:
                act_data = (get_json(f"{API}/acts/{NAMESPACE}~{a['slug']}", tries=2) or {}).get("data") or {}
                if act_data.get("isPublic") is True:
                    pi = act_data.get("currentPricingInfo") or ((act_data.get("pricingInfos") or [None])[-1])
                    me = dict(
                        act_data,
                        username=act_data.get("username") or NAMESPACE,
                        url=act_data.get("url") or store_url(a["slug"]),
                        currentPricingInfo=pi,
                    )
            except Exception:
                me = None
        if me:
            mine = summarize_item(me)
            status = "live"
        else:
            mine = {"id": f"{NAMESPACE}/{a['slug']}", "title": a.get("fallback_title", a["slug"]),
                    "url": store_url(a["slug"]), "description": a["job"], "users30d": None,
                    "rating": None, "reviews": None, "price": None,
                    "price_label": a.get("fallback_price", "announced at launch")}
            status = "launching"
        rows.append({"slug": a["slug"], "group": a["group"], "job": a["job"], "query": q, "must": a["must"],
                     "status": status, "fetched_at": fetched, "our_search_position": pos,
                     "ours": mine, "competitors": comps})
        time.sleep(0.5)
    return {"fetched_at": started, "finished_at": now_iso(), "source": f"{API}/store", "rows": rows}


# ---------- verdicts ------------------------------------------------------------------------

def verdict(mine, c):
    notes = []
    mp, cp = mine.get("price"), c["price"]
    if mp and cp and not cp.get("per_run") and cp.get("monthly") is None and cp["free_per_1k"] is not None:
        cheaper = []
        if mp["free_per_1k"] is not None and cp["free_per_1k"] < mp["free_per_1k"]:
            cheaper.append("Free plan")
        if mp["gold_per_1k"] is not None and cp["gold_per_1k"] < mp["gold_per_1k"]:
            cheaper.append("Gold")
        if cheaper:
            notes.append(("worse", f"Cheaper than us at {' and '.join(cheaper)} tier"))
        elif mp["free_per_1k"] is not None and (cp["free_per_1k"] > mp["free_per_1k"] or cp["gold_per_1k"] > mp["gold_per_1k"]):
            notes.append(("better", "We charge less per main event (what one event contains differs by Actor)"))
        else:
            notes.append(("same", "Same main-event price as ours"))
    elif cp and (cp.get("per_run") or cp.get("monthly") is not None):
        notes.append(("same", "Different pricing model; not directly comparable per item"))
    elif mp is None:
        notes.append(("same", "Our Actor is not live yet; price comparison after launch"))
    u = c.get("users30d") or 0
    if u > 0:
        notes.append(("worse", f"More established: {u:,} users in the last 30 days (ours is new)"))
    if (c.get("reviews") or 0) > 0:
        notes.append(("worse", f"Has {c['reviews']} review(s), rated {c['rating']:.1f}/5 (we have none yet)"))
    return notes


# ---------- rendering -----------------------------------------------------------------------

def esc(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def short(s, n=170):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def users_cell(u, ours=False):
    if u is None:
        return "not live yet"
    if ours and u == 0:
        return "0 (new)"
    return f"{u:,}"


def rating_cell(c):
    if not c.get("reviews"):
        return "no reviews"
    return f"{c['rating']:.1f}/5 ({c['reviews']})"


def render_html(data):
    rows_by_group = {}
    for r in data["rows"]:
        rows_by_group.setdefault(r["group"], []).append(r)
    cheaper_count = sum(1 for r in data["rows"] for c in r["competitors"]
                        if any(k == "worse" and t.startswith("Cheaper") for k, t in verdict(r["ours"], c)))
    total_comp = sum(len(r["competitors"]) for r in data["rows"])
    out = []
    out.append("<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
               "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
               "<title>Studio 001: Free Instant DNS/Email Diagnostic, MCP Config Builder &amp; Honest Apify Price Comparison</title>"
               "<meta name=\"description\" content=\"Free zero-login browser DNS/MX/SPF/DMARC, tech-stack &amp; RDAP "
               "diagnostic, interactive Apify MCP/API config builder, and live honest comparison of Studio 001 "
               "Apify Actors against the top 3 Apify Store alternatives.\">"
               f"<link rel=\"canonical\" href=\"{esc(PAGES_URL)}\"><style>{TOOLS_CSS}</style></head><body>")
    out.append(render_site_header(active_page="index"))
    out.append("<main>")
    out.append(render_tools_section(data, standalone=False))
    out.append("<section id=\"compare\">")
    out.append("<h2 class=\"section-h\">Studio 001 vs the top Apify Store alternatives</h2>")
    out.append("<p>An honest, regenerated-from-live-data comparison of every Studio 001 Actor against the first three "
               "competing Actors the Apify Store shows for the same job. Where a competitor is cheaper or more "
               "established, this page says so.</p>")
    out.append(f"<div class=\"box\"><p><b>Data fetched:</b> {esc(data['fetched_at'])} (UTC) from the public, anonymous "
               f"Apify Store API (<code>{esc(data['source'])}</code>). Prices and usage change daily; the Store page "
               "linked on every row is the source of truth.</p>"
               f"<p><b>Our usage is honest:</b> our Actors are new. 30-day users shown for Studio 001 are the real Store "
               "numbers (currently 0 for most), and we have no reviews yet.</p>"
               f"<p><b>Summary:</b> {cheaper_count} of the {total_comp} competitor listings below are cheaper than us "
               "on at least one tier, and almost all of them have more users and reviews than we do.</p></div>")
    out.append("<h2 class=\"section-h\" id=\"method\">How this comparison is built</h2><ul>"
               "<li>For each of our Actors we run one Store search with the query a buyer would type for that job "
               "(shown above each table) and keep the first 3 results that are not ours and whose title or "
               "description mention the job's key words.</li>"
               "<li><b>Main price</b> is the Actor's primary pay-per-event charge, shown per 1,000 events at the "
               "<b>Free</b>-plan tier and the <b>Gold</b> tier (Apify gives discounts by subscription tier). Per-run "
               "fees and monthly rentals are shown as-is. What one event contains differs between Actors, so a lower "
               "number is not automatically better value.</li>"
               "<li><b>Search position</b> is where our own Actor appears in the same Store search (top 10 only).</li>"
               f"<li>Rebuild it yourself: <code>python scripts/build_compare.py</code> in <a href=\"{esc(REPO_URL)}\">the repo</a>.</li></ul>")
    out.append("<p>Jump to: " + " · ".join(f"<a href=\"#{g}\">{esc(t)}</a>" for g, t in GROUPS if g in rows_by_group) + "</p>")
    for g, title in GROUPS:
        if g not in rows_by_group:
            continue
        out.append(f"<h2 class=\"section-h\" id=\"{g}\">{esc(title)}</h2>")
        for r in rows_by_group[g]:
            mine = r["ours"]
            pos = r["our_search_position"]
            pos_txt = f"#{pos}" if pos else "not in the top 10"
            status = "" if r["status"] == "live" else " <span class=\"tag\">launching</span>"
            out.append(f"<h3 class=\"actor-h\" id=\"{esc(r['slug'])}\"><a href=\"{esc(mine['url'])}\">{esc(mine['title'])}</a>{status}</h3>")
            out.append(f"<p>{esc(r['job'])}</p>")
            out.append(f"<p class=\"muted\">Store search <code>{esc(r['query'])}</code> fetched {esc(r['fetched_at'])}. "
                       f"Our position in that search: {esc(pos_txt)}.</p>")
            out.append("<div class=\"table-wrap\"><table><thead><tr><th>Actor</th><th>Main price</th><th>Users (30 days)</th><th>Rating</th>"
                       "<th>What it returns (Store description)</th><th>Honest take</th></tr></thead><tbody>")
            mine_price = price_label(mine["price"]) if mine.get("price") else mine.get("price_label", "n/a")
            ev = f"<br><span class=\"muted\">per {esc(mine['price']['event_title'])}</span>" if mine.get("price") and mine["price"].get("event_title") else ""
            out.append(f"<tr class=\"ours\"><td><a href=\"{esc(mine['url'])}\">{esc(mine['id'])}</a><br><span class=\"tag\">ours</span></td>"
                       f"<td>{esc(mine_price)}{ev}</td><td>{esc(users_cell(mine['users30d'], ours=True))}</td>"
                       f"<td>{esc(rating_cell(mine) if mine.get('reviews') is not None else 'no reviews')}</td>"
                       f"<td>{esc(short(mine['description']))}</td><td class=\"muted\">Baseline</td></tr>")
            if not r["competitors"]:
                out.append("<tr><td colspan=\"6\" class=\"muted\">No matching competitor in the top 10 results.</td></tr>")
            for c in r["competitors"]:
                p = c["price"]
                ev = f"<br><span class=\"muted\">per {esc(p['event_title'])}</span>" if p.get("event_title") and not p.get("per_run") else ""
                note = f"<br><span class=\"muted\">{esc(p['note'])}</span>" if p.get("note") else ""
                takes = "<br>".join(f"<span class=\"{k}\">{esc(t)}</span>" for k, t in verdict(mine, c)) or "<span class=\"same\">—</span>"
                out.append(f"<tr><td><a href=\"{esc(c['url'])}\">{esc(c['id'])}</a><br><span class=\"muted\">{esc(short(c['title'], 70))}</span></td>"
                           f"<td>{esc(price_label(p))}{ev}{note}</td><td>{esc(users_cell(c['users30d']))}</td>"
                           f"<td>{esc(rating_cell(c))}</td><td>{esc(short(c['description']))}</td><td>{takes}</td></tr>")
            out.append("</tbody></table></div>")
    out.append("</section>")
    out.append("<h2 class=\"section-h\" id=\"use\">Use our Actors from an AI agent</h2>"
               f"<p>All Studio 001 Actors are pinned in one MCP server URL; setup for Claude, Cursor, VS Code and Windsurf is in "
               f"<a href=\"{esc(REPO_URL)}\">studio001-agent-tools</a>, or build a custom subset in the "
               "<a href=\"#mcp-builder\">interactive MCP &amp; API builder above</a>. Also listed on "
               f"<a href=\"{esc(GLAMA_CONNECTOR_URL)}\">Glama MCP Connectors</a> and "
               f"<a href=\"{esc(GLAMA_SERVER_URL)}\">Glama MCP Servers</a>.</p>"
               f"<p style=\"word-break:break-all\"><code>{esc(mcp_url())}</code></p>")
    out.append(render_footer(standalone=False))
    out.append("</main>")
    out.append(render_tools_script(data))
    out.append("</body></html>\n")
    return "\n".join(out)


def readme_table(data):
    by = {r["slug"]: r for r in data["rows"]}
    lines = []
    for g, title in GROUPS:
        group = [a for a in ACTORS if a["group"] == g]
        if not group:
            continue
        lines.append(f"### {title}\n")
        lines.append("| Actor | What it does | Main price (Free / Gold tier) | Status |")
        lines.append("|---|---|---|---|")
        for a in group:
            r = by[a["slug"]]
            mine = r["ours"]
            price = price_label(mine["price"]) if mine.get("price") else mine.get("price_label")
            ev = f" (event: {mine['price']['event_title']})" if mine.get("price") and mine["price"].get("event_title") else ""
            status = "Live" if r["status"] == "live" else "Launching"
            lines.append(f"| [`{NAMESPACE}/{a['slug']}`]({store_url(a['slug'])}) | {a['job']} | {price}{ev} | {status} |")
        lines.append("")
    lines.append(f"_Prices read live from the Apify Store API at {data['fetched_at']} (UTC). The Store page is the source of truth._")
    return "\n".join(lines)


def replace_block(path, start, end, body):
    text = path.read_text(encoding="utf-8")
    pat = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pat.search(text):
        raise SystemExit(f"markers {start} / {end} not found in {path.name}")
    path.write_text(pat.sub(lambda _: f"{start}\n{body}\n{end}", text), encoding="utf-8")


def render_llms(data):
    by = {r["slug"]: r for r in data["rows"]}
    out = ["# Studio 001 agent tools", "",
           "> One MCP server URL that pins all Studio 001 pay-per-event Apify Actors (TikTok Shop, Google Ads "
           "Transparency, Similarweb, AI-search visibility, B2B email verification, ATS jobs, YouTube and Instagram "
           "transcripts, Korean e-commerce, Google Hotels). Needs an Apify API token sent as `Authorization: Bearer <token>`.",
           "", f"MCP URL (streamable HTTP): {mcp_url()}", "",
           f"Lean MCP URL (no Store search, docs or tasks): {mcp_url(lean=True)}", "",
           "## Docs & Free Browser Tools", "",
           f"- [Free Instant DNS/MX/SPF/DMARC & Tech-Stack Diagnostic (zero login)]({PAGES_URL}#diagnostic): live client-side browser diagnostic via DoH + RDAP",
           f"- [Interactive MCP & API Quick-Config Builder]({PAGES_URL}#mcp-builder): generate Claude/Cursor MCP, Standby cURL, Python and n8n configs",
           f"- [README]({REPO_URL}#readme): install for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Gemini CLI",
           f"- [Honest comparison vs top Apify Store alternatives]({PAGES_URL}#compare): live prices, 30-day users, ratings",
           f"- [Glama MCP Connector Listing]({GLAMA_CONNECTOR_URL})",
           f"- [Glama MCP Server Listing]({GLAMA_SERVER_URL})",
           f"- [Studio 001 on Apify Store]({STORE_BASE})", "", "## Actors by job", ""]
    for g, title in GROUPS:
        out.append(f"### {title}")
        out.append("")
        for a in [x for x in ACTORS if x["group"] == g]:
            r = by[a["slug"]]
            mine = r["ours"]
            price = price_label(mine["price"]) if mine.get("price") else mine.get("price_label")
            st = "" if r["status"] == "live" else " (launching)"
            out.append(f"- [{NAMESPACE}/{a['slug']}]({store_url(a['slug'])}){st}: {a['job']} Price: {price}.")
        out.append("")
    out.append(f"Contact: {CONTACT}")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Build Studio 001 GitHub Pages site, compare.json, README table and llms.txt.")
    ap.add_argument("--from-cache", action="store_true", help="Reuse existing docs/compare.json instead of fetching live Store API.")
    args = ap.parse_args()

    compare_path = ROOT / "docs" / "compare.json"
    if args.from_cache:
        if not compare_path.exists():
            raise SystemExit("docs/compare.json not found; run without --from-cache first.")
        data = json.loads(compare_path.read_text(encoding="utf-8"))
    else:
        data = collect()

    (ROOT / "docs").mkdir(exist_ok=True)
    if not args.from_cache:
        compare_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (ROOT / "docs" / "index.html").write_text(render_html(data), encoding="utf-8")
    (ROOT / "docs" / "diagnostic.html").write_text(render_standalone_diagnostic_html(data), encoding="utf-8")
    (ROOT / "docs" / ".nojekyll").write_text("", encoding="utf-8")
    replace_block(ROOT / "README.md", "<!-- ACTOR-TABLE:START -->", "<!-- ACTOR-TABLE:END -->", readme_table(data))
    (ROOT / "llms.txt").write_text(render_llms(data), encoding="utf-8")
    print("fetched_at", data["fetched_at"], "finished_at", data["finished_at"])
    for r in data["rows"]:
        print(f"{r['slug']}: status={r['status']} pos={r['our_search_position']} comps={[c['id'] for c in r['competitors']]}")


if __name__ == "__main__":
    main()
