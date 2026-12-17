"""Repo self-check: every JSON file parses, the README pins exactly the catalog URL, every page links the
privacy policy, and every link in README.md, llms.txt, SETUP-style docs, skills and docs/*.html answers HTTP 200
(links to studio001.dev itself must exist in docs/).

Run: python scripts/check.py            (exit code 1 on any failure)
Links to Actors whose catalog status is "launching" are reported as WARN, not failures.
"""
import html.parser
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from catalog import ACTORS, PAGES_URL, mcp_url, store_url  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = {"User-Agent": "Mozilla/5.0 (studio001-agent-tools link check)"}
LAUNCHING = {store_url(a["slug"]) for a in ACTORS if a["status"] == "launching"}
SKIP_HOSTS = ("mcp.apify.com",)  # API endpoints, not pages (need auth)
# Search-engine ownership files (Naver Search Advisor, Google) are one-line tokens, not storefront pages.
OWNERSHIP_FILE = re.compile(r"^(naver[0-9a-f]{32}|google[0-9a-f]{16})\.html$")
# Pages that carry the catalog, the MCP builder and the DNS diagnostic. Every page links ./privacy in its footer.
STOREFRONT_PAGES = ("index.html", "diagnostic.html")


class Hrefs(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k == "href" and v:
                self.links.append(v)
            elif tag == "img" and k == "src" and v:
                self.links.append(v)


def local_target(base, link):
    """Resolve a relative link; an extensionless page link resolves to x.html, as GitHub Pages serves /x."""
    target = (base / link.split("#")[0].split("?")[0]).resolve()
    if not target.exists() and not target.suffix:
        return target.with_suffix(".html")
    return target


def md_links(text):
    links = re.findall(r"\]\(([^)\s]+)\)", text)
    links += re.findall(r"<(https?://[^>\s]+)>", text)
    return links


def status(url):
    clean = url.split("#")[0]
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(clean, headers=UA, method=method)
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status
        except urllib.error.HTTPError as e:
            # Some servers refuse or loop on HEAD (opendart.fss.or.kr answers every HEAD with a 302 to an error
            # page); those links are judged by a real GET, which must still succeed.
            if method == "HEAD" and e.code in (301, 302, 303, 307, 308, 403, 405, 404, 429):
                continue
            return e.code
        except Exception as e:
            if method == "HEAD":
                continue
            return f"ERR {type(e).__name__}: {e}"
    return "ERR"


def main():
    failures = []
    for p in sorted(ROOT.rglob("*.json")):
        if ".git" in p.parts:
            continue
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:
            failures.append(f"JSON {p.relative_to(ROOT)}: {e}")
    print("json files checked")

    for srv_path in [ROOT / "server.json"] + sorted((ROOT / "registry").glob("*/server.json")):
        srv = json.loads(srv_path.read_text(encoding="utf-8"))
        srv_desc = srv.get("description") or ""
        if len(srv_desc) > 100:
            failures.append(f"{srv_path.relative_to(ROOT)} description exceeds 100 chars ({len(srv_desc)}): {srv_desc}")
    for crawl in ("robots.txt", "sitemap.xml"):
        if not (ROOT / "docs" / crawl).exists():
            failures.append(f"docs/{crawl} missing")

    snapshot = (ROOT / "endpoint" / "src" / "tools.js").read_text(encoding="utf-8")
    stale = [a["slug"] for a in ACTORS if f'"name": "studio001--{a["slug"]}"' not in snapshot]
    if stale:
        failures.append(f"endpoint/src/tools.js lacks {len(stale)} catalog Actors ({', '.join(stale[:3])}...): "
                        "run `npm run sync-tools` and `npm test` in endpoint/, then deploy the Worker")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if mcp_url() not in readme:
        failures.append("README.md does not contain the exact pinned URL from catalog.mcp_url()")
    glama_url = "https://glama.ai/mcp/connectors/io.github.studio001inc/studio001-agent-tools"
    if glama_url not in readme:
        failures.append("README.md missing Glama connector backlink")

    sources = [ROOT / "README.md", ROOT / "llms.txt"] + list((ROOT / "skills").rglob("*.md"))
    links = {}
    for src in sources:
        if not src.exists():
            continue
        base = src.parent
        for link in md_links(src.read_text(encoding="utf-8")):
            links.setdefault(link, set()).add((src, base))
    html_pages = sorted(p for p in (ROOT / "docs").glob("*.html") if not OWNERSHIP_FILE.match(p.name))
    for token_file in sorted(p for p in (ROOT / "docs").glob("*.html") if OWNERSHIP_FILE.match(p.name)):
        body = token_file.read_text(encoding="utf-8").strip()
        if token_file.name not in body or "<" in body:
            failures.append(f"{token_file.relative_to(ROOT)} is not a bare ownership token file")
    for req_name in STOREFRONT_PAGES + ("privacy.html",):
        if not (ROOT / "docs" / req_name).exists():
            failures.append(f"docs/{req_name} missing")
    live_expected = sum(1 for a in ACTORS if a["status"] == "live")
    for page in html_pages:
        raw_html = page.read_text(encoding="utf-8")
        if 'href="./privacy"' not in raw_html:
            failures.append(f"{page.relative_to(ROOT)} footer lacks the ./privacy link")
        if page.name in STOREFRONT_PAGES:
            for needle in ('id="diagnostic"', 'id="mcp-builder"', glama_url):
                if needle not in raw_html:
                    failures.append(f"{page.relative_to(ROOT)} missing {needle}")
            m = re.search(r'<script id="s001-catalog" type="application/json">(.*?)</script>', raw_html, re.S)
            if not m:
                failures.append(f"{page.relative_to(ROOT)} missing embedded s001-catalog JSON")
            else:
                try:
                    cat_data = json.loads(m.group(1))
                    n_live = len(cat_data.get("actors") or [])
                    if n_live < live_expected:
                        failures.append(f"{page.relative_to(ROOT)} catalog has {n_live} live actors, expected >= {live_expected}")
                except Exception as e:
                    failures.append(f"{page.relative_to(ROOT)} invalid s001-catalog JSON: {e}")
        hp = Hrefs()
        hp.feed(raw_html)
        for link in hp.links:
            links.setdefault(link, set()).add((page, page.parent))

    # Our own pages are checked against docs/, which is what the next Pages deploy serves; the live root
    # stays in the remote check so a broken custom domain still fails.
    remote = [PAGES_URL]
    for link, refs in links.items():
        if link.startswith("mailto:") or link.startswith("#"):
            continue
        if link.startswith(PAGES_URL):
            for src, _base in refs:
                if not local_target(ROOT / "docs", link[len(PAGES_URL):] or "./").exists():
                    failures.append(f"LOCAL {src.relative_to(ROOT)} -> {link} not in docs/")
            continue
        if link.startswith("http"):
            if any(h in link for h in SKIP_HOSTS):
                continue
            remote.append(link)
        else:
            for src, base in refs:
                if not local_target(base, link).exists():
                    failures.append(f"LOCAL {src.relative_to(ROOT)} -> {link} missing")
    with ThreadPoolExecutor(8) as ex:
        results = dict(zip(remote, ex.map(status, remote)))
    for url, st in sorted(results.items()):
        if st == 200:
            continue
        if url.rstrip("/") in LAUNCHING:
            print(f"WARN {st} {url} (actor still launching)")
        else:
            failures.append(f"LINK {st} {url}")
    print(f"remote links checked: {len(remote)}, ok: {sum(1 for s in results.values() if s == 200)}")
    for f in failures:
        print("FAIL", f)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
