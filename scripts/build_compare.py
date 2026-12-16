"""Build the Studio 001 GitHub Pages site (docs/index.html, docs/diagnostic.html, docs/privacy.html), its data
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
    FREE-plan tier and the GOLD tier. Per-run-only pricing is shown as per run. Every other paid
    event (extra minutes, detail add-ons) is listed after it as "also".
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
                     STORE_BASE, STORE_PROFILE_URL, mcp_url, store_url)
from ui.privacy import EFFECTIVE_ISO as PRIVACY_EFFECTIVE  # noqa: E402
from tools_ui import (GLAMA_CONNECTOR_URL, GLAMA_SERVER_URL, GROUP_SHORT_LABELS,  # noqa: E402
                      render_diagnostic_section, render_footer, render_head_meta,
                      render_mcp_builder, render_privacy_html, render_site_header,
                      render_standalone_diagnostic_html, render_storefront_hero,
                      render_tools_script)

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://api.apify.com/v2"
UA = {"User-Agent": "studio001-agent-tools-compare/1.0 (+https://github.com/studio001inc/studio001-agent-tools)"}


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
           "tiered": False, "per_run": False, "start_fee": None, "monthly": None, "note": "", "extras": []}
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
        for other, other_ev in evs.items():
            if other in ("apify-actor-start", key):
                continue
            o_free, o_gold, _ = _tier_prices(other_ev)
            if o_free is None:
                continue
            out["extras"].append({"event": other, "title": other_ev.get("eventTitle") or other,
                                  "free_per_1k": round(o_free * 1000, 4),
                                  "gold_per_1k": None if o_gold is None else round(o_gold * 1000, 4)})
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


def extras_label(p):
    """Every paid event besides the main one, e.g. "Extra audio minute $3.00 per 1K (all tiers)"."""
    parts = []
    for e in (p or {}).get("extras") or []:
        free, gold = e["free_per_1k"], e["gold_per_1k"]
        price = (f"{money(free)} Free / {money(gold)} Gold per 1K" if gold is not None and gold != free
                 else f"{money(free)} per 1K (all tiers)")
        parts.append(f"{e['title']} {price}")
    return "; ".join(parts)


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


def short(s, n=120):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def users_cell(u, ours=False):
    if u is None:
        return "launching"
    if ours and u == 0:
        return "0 (new)"
    return f"{u:,}"


def rating_cell(c):
    if not c.get("reviews"):
        return "no reviews"
    return f"{c['rating']:.1f}/5 ({c['reviews']})"


def _tier_cell(mine, tier):
    p = mine.get("price")
    if not p:
        lbl = mine.get("price_label") or ""
        m = re.search(r"\$[0-9]+(?:\.[0-9]+)?", lbl)
        return m.group(0) if (m and tier == "gold") else "TBA"
    if p.get("per_run"):
        return money(p["run_gold"] if tier == "gold" else p["run_free"]) + "/run"
    if p.get("monthly") is not None:
        return f"${p['monthly']:g}/mo"
    val = p.get("gold_per_1k") if tier == "gold" else p.get("free_per_1k")
    return money(val)


def _render_comparison_table(r):
    mine = r["ours"]
    mine_price = price_label(mine["price"]) if mine.get("price") else mine.get("price_label", "n/a")
    ev = (
        f'<br><span class="muted">per {esc(mine["price"]["event_title"])}</span>'
        if mine.get("price") and mine["price"].get("event_title")
        else ""
    )
    mine_extras = extras_label(mine.get("price"))
    if mine_extras:
        ev += f'<span class="muted also">also {esc(mine_extras)}</span>'
    parts = [
        '<div class="table-scroll"><table class="cmp-table"><thead><tr>',
        "<th>Actor</th><th>Main price</th><th>30d users</th><th>Rating</th>",
        "<th>Store summary</th><th>Honest take</th></tr></thead><tbody>",
        f'<tr class="ours"><td><a href="{esc(store_url(r["slug"]))}">{esc(mine["id"])}</a><br><span class="muted">Studio 001</span></td>'
        f'<td class="num-cell">{esc(mine_price)}{ev}</td>'
        f'<td class="num-cell">{esc(users_cell(mine["users30d"], ours=True))}</td>'
        f'<td class="num-cell">{esc(rating_cell(mine) if mine.get("reviews") is not None else "no reviews")}</td>'
        f'<td class="desc-cell">{esc(short(mine["description"]))}</td>'
        '<td class="muted">Baseline</td></tr>',
    ]
    if not r["competitors"]:
        parts.append('<tr><td colspan="6" class="muted">No matching competitor in the top 10 Store results.</td></tr>')
    for c in r["competitors"]:
        p = c["price"]
        cev = (
            f'<br><span class="muted">per {esc(p["event_title"])}</span>'
            if p.get("event_title") and not p.get("per_run")
            else ""
        )
        note = f'<br><span class="muted">{esc(p["note"])}</span>' if p.get("note") else ""
        if extras_label(p):
            note += f'<span class="muted also">also {esc(extras_label(p))}</span>'
        takes = (
            "<br>".join(f'<span class="{k}">{esc(t)}</span>' for k, t in verdict(mine, c))
            or '<span class="same">&mdash;</span>'
        )
        parts.append(
            f'<tr><td><a href="{esc(c["url"])}">{esc(c["id"])}</a><br><span class="muted">{esc(short(c["title"], 64))}</span></td>'
            f'<td class="num-cell">{esc(price_label(p))}{cev}{note}</td>'
            f'<td class="num-cell">{esc(users_cell(c["users30d"]))}</td>'
            f'<td class="num-cell">{esc(rating_cell(c))}</td>'
            f'<td class="desc-cell">{esc(short(c["description"]))}</td>'
            f"<td>{takes}</td></tr>"
        )
    parts.append("</tbody></table></div>")
    return "".join(parts)


def render_html(data):
    rows = data["rows"]
    group_counts = {}
    for r in rows:
        group_counts[r["group"]] = group_counts.get(r["group"], 0) + 1
    live_count = sum(1 for r in rows if r["status"] == "live")
    launching_count = len(rows) - live_count
    cheaper_count = sum(
        1 for r in rows for c in r["competitors"]
        if any(k == "worse" and t.startswith("Cheaper") for k, t in verdict(r["ours"], c))
    )
    total_comp = sum(len(r["competitors"]) for r in rows)

    title = "Studio 001 · Zero-Browser Data APIs, MCP Hub &amp; Live Apify Price Audit"
    desc = (
        f"Zero-browser pay-per-event data APIs and one-URL MCP server across {len(rows)} Apify Actors. "
        "Search the live catalog, inspect honest 3-competitor Store pricing, build 9-client MCP configs, "
        "or run the zero-login browser DNS diagnostic."
    )

    out = [
        render_head_meta(title, desc, PAGES_URL),
        "<body>",
        render_site_header(active_page="index"),
        "<main>",
        render_storefront_hero(data),
        '<section id="compare" class="page-section" aria-labelledby="compare-heading">',
        '<div class="section-head"><div>',
        f'<h2 id="compare-heading">{len(rows)}-Actor Catalog &amp; Honest Competitor Pricing</h2>',
        '<p class="section-lead">Every Studio 001 Actor compared against the first three matching Apify Store '
        "alternatives fetched live from the anonymous Store API. Where competitors are cheaper or more established, "
        "each row says so.</p></div>",
        f'<span class="badge">Snapshot {esc(data["fetched_at"][:10])} UTC</span></div>',
        '<div class="audit-note">'
        f'<p><b>Live Store audit:</b> Fetched <code>{esc(data["fetched_at"])}</code> from '
        f'<code>{esc(data["source"])}</code>. {cheaper_count} of {total_comp} competitor listings are cheaper '
        "than ours on at least one tier, and most have more 30-day users and reviews than our new listings.</p>"
        '<details class="method-details"><summary>How this comparison is built</summary><ul>'
        "<li>For each Actor we query the anonymous Apify Store API with the search phrase a buyer would type "
        "and keep the first 3 non-Studio-001 results matching the required domain terms.</li>"
        "<li><b>Gold / 1K</b> and <b>Free / 1K</b> reflect each Actor's primary pay-per-event charge. Per-run "
        "fees and monthly rentals are shown as-is. Event granularity differs across Actors.</li>"
        f'<li>Rebuild locally: <code>python scripts/build_compare.py</code> in <a href="{esc(REPO_URL)}">the repo</a>.</li>'
        "</ul></details></div>",
    ]

    # Controls bar
    group_pills = [f'<button type="button" class="pill-btn active" data-filter-group="all">All ({len(rows)})</button>']
    for g, _label in GROUPS:
        cnt = group_counts.get(g, 0)
        if cnt:
            short_lbl = GROUP_SHORT_LABELS.get(g, g.title())
            group_pills.append(
                f'<button type="button" class="pill-btn" data-filter-group="{esc(g)}">{esc(short_lbl)} ({cnt})</button>'
            )

    out.append(
        '<div class="catalog-controls">'
        '<div class="catalog-search-row">'
        f'<input id="catalog-search" class="search-input" type="search" '
        f'placeholder="Search {len(rows)} Actors by name, domain, or task (press /)..." '
        'aria-label="Search Studio 001 Actor catalog">'
        '<div class="filter-pills" role="group" aria-label="Filter by launch status">'
        f'<button type="button" class="pill-btn active" data-filter-status="all">All Status</button>'
        f'<button type="button" class="pill-btn" data-filter-status="live">Live ({live_count})</button>'
        f'<button type="button" class="pill-btn" data-filter-status="launching">Launching ({launching_count})</button>'
        "</div></div>"
        f'<div class="filter-pills" role="group" aria-label="Filter by category">{"".join(group_pills)}</div>'
        '<div class="catalog-meta-row">'
        f'<span id="catalog-count" class="num">Showing {len(rows)} of {len(rows)} Actors</span>'
        '<div class="catalog-meta-actions">'
        '<button type="button" id="catalog-expand-all" class="btn btn-sm">Expand visible</button>'
        '<button type="button" id="catalog-collapse-all" class="btn btn-sm">Collapse all</button>'
        '<button type="button" id="catalog-reset" class="btn btn-sm">Reset filters</button>'
        "</div></div></div>"
    )

    # Column header + 55 high-density Actor rows with inline collapsible comparison tables
    out.append(
        '<div class="catalog-head" aria-hidden="true">'
        "<span>Actor</span><span>Category</span><span class=\"col-r\">Gold / 1K</span>"
        "<span class=\"col-r\">Free / 1K</span><span class=\"col-r\">30d Users</span>"
        "<span>Status</span><span class=\"col-r\">MCP</span></div>"
        '<div class="catalog-list">'
    )

    for r in rows:
        mine = r["ours"]
        slug = r["slug"]
        grp = r["group"]
        grp_short = GROUP_SHORT_LABELS.get(grp, grp.title())
        st = r["status"]
        st_badge = '<span class="badge badge-good">Live</span>' if st == "live" else '<span class="badge badge-warn">Launching</span>'
        gold_str = _tier_cell(mine, "gold")
        free_str = _tier_cell(mine, "free")
        users_str = users_cell(mine["users30d"], ours=True)
        pos = r["our_search_position"]
        pos_txt = f"#{pos}" if pos else "outside top 10"
        comp_n = len(r["competitors"])
        comp_lbl = (
            f"Compare vs {comp_n} Apify Store alternative{'s' if comp_n != 1 else ''}"
            if comp_n
            else "No direct Store alternative in top 10"
        )
        search_blob = " ".join([
            slug, mine.get("title") or "", r.get("job") or "", grp, grp_short, r.get("query") or "",
            " ".join(c["id"] for c in r["competitors"]),
        ]).lower()

        out.append(
            f'<article class="catalog-row" id="{esc(slug)}" data-group="{esc(grp)}" '
            f'data-status="{esc(st)}" data-search="{esc(search_blob)}">'
            '<div class="cat-main">'
            '<div class="cat-col-actor">'
            f'<div class="cat-title-line"><a class="cat-title" href="{esc(store_url(slug))}">{esc(mine["title"])}</a>'
            f'<span class="cat-slug">{esc(mine["id"])}</span></div>'
            f'<p class="cat-job">{esc(r["job"])}</p></div>'
            '<div class="cat-meta-strip">'
            f'<div class="cat-col-group"><span class="badge">{esc(grp_short)}</span></div>'
            f'<div class="cat-col-num"><span class="cat-mobile-lbl">Gold</span>{esc(gold_str)}</div>'
            f'<div class="cat-col-num muted-num"><span class="cat-mobile-lbl">Free</span>{esc(free_str)}</div>'
            f'<div class="cat-col-num muted-num"><span class="cat-mobile-lbl">30d</span>{esc(users_str)}</div>'
            f'<div class="cat-col-status">{st_badge}</div>'
            f'<div class="cat-col-actions"><button type="button" class="btn btn-sm add-mcp-btn" data-add-mcp="{esc(slug)}">+ MCP</button></div>'
            "</div></div>"
            '<details class="cmp-details">'
            '<summary class="cmp-summary">'
            f'<span class="cmp-toggle-txt"><span class="cmp-caret" aria-hidden="true">&gt;</span> {esc(comp_lbl)}</span>'
            f'<span class="cmp-summary-meta">Query: <code>{esc(r["query"])}</code> &middot; Store rank: {esc(pos_txt)}</span>'
            "</summary>"
            f'<div class="cmp-body">{_render_comparison_table(r)}</div>'
            "</details></article>"
        )

    out.extend([
        "</div></section>",
        render_mcp_builder(data),
        render_diagnostic_section(data, standalone=False),
        render_footer(standalone=False),
        "</main>",
        render_tools_script(data),
        "</body></html>",
        "",
    ])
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
            if extras_label(mine.get("price")):
                ev += f"; also {extras_label(mine['price'])}"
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
           f"- [Studio 001 on Apify Store]({STORE_PROFILE_URL})", "", "## Actors by job", ""]
    for g, title in GROUPS:
        out.append(f"### {title}")
        out.append("")
        for a in [x for x in ACTORS if x["group"] == g]:
            r = by[a["slug"]]
            mine = r["ours"]
            price = price_label(mine["price"]) if mine.get("price") else mine.get("price_label")
            st = "" if r["status"] == "live" else " (launching)"
            also = f"; also {extras_label(mine.get('price'))}" if extras_label(mine.get("price")) else ""
            out.append(f"- [{NAMESPACE}/{a['slug']}]({store_url(a['slug'])}){st}: {a['job']} Price: {price}{also}.")
        out.append("")
    out.append(f"Contact: {CONTACT}")
    return "\n".join(out) + "\n"


def write_crawl_files(data):
    """robots.txt and sitemap.xml at the custom-domain root (the github.io project path could not own them)."""
    base = PAGES_URL.rstrip("/")
    lastmod = data["fetched_at"][:10]
    pages = [(f"{base}/", lastmod), (f"{base}/diagnostic.html", lastmod), (f"{base}/privacy", PRIVACY_EFFECTIVE)]
    urls = "".join(f"  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in pages)
    (ROOT / "docs" / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n", encoding="utf-8")
    (ROOT / "docs" / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")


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
    (ROOT / "docs" / "privacy.html").write_text(render_privacy_html(), encoding="utf-8")
    (ROOT / "docs" / ".nojekyll").write_text("", encoding="utf-8")
    replace_block(ROOT / "README.md", "<!-- ACTOR-TABLE:START -->", "<!-- ACTOR-TABLE:END -->", readme_table(data))
    llms_body = render_llms(data)
    (ROOT / "llms.txt").write_text(llms_body, encoding="utf-8")
    (ROOT / "docs" / "llms.txt").write_text(llms_body, encoding="utf-8")
    write_crawl_files(data)
    print("fetched_at", data["fetched_at"], "finished_at", data["finished_at"])
    for r in data["rows"]:
        print(f"{r['slug']}: status={r['status']} pos={r['our_search_position']} comps={[c['id'] for c in r['competitors']]}")


if __name__ == "__main__":
    main()
