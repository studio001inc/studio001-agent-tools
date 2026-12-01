"""Repo self-check: every JSON file parses, the README pins exactly the catalog URL, and every
link in README.md, llms.txt, SETUP-style docs, skills and docs/index.html answers HTTP 200.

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
from catalog import ACTORS, mcp_url, store_url  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = {"User-Agent": "Mozilla/5.0 (studio001-agent-tools link check)"}
LAUNCHING = {store_url(a["slug"]) for a in ACTORS if a["status"] == "launching"}
SKIP_HOSTS = ("mcp.apify.com",)  # API endpoints, not pages (need auth)


class Hrefs(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k == "href" and v:
                self.links.append(v)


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
            if method == "HEAD" and e.code in (403, 405, 404, 429):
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

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if mcp_url() not in readme:
        failures.append("README.md does not contain the exact pinned URL from catalog.mcp_url()")

    sources = [ROOT / "README.md", ROOT / "llms.txt"] + list((ROOT / "skills").rglob("*.md"))
    links = {}
    for src in sources:
        if not src.exists():
            continue
        base = src.parent
        for link in md_links(src.read_text(encoding="utf-8")):
            links.setdefault(link, set()).add((src, base))
    idx = ROOT / "docs" / "index.html"
    if idx.exists():
        hp = Hrefs()
        hp.feed(idx.read_text(encoding="utf-8"))
        for link in hp.links:
            links.setdefault(link, set()).add((idx, idx.parent))

    remote = []
    for link, refs in links.items():
        if link.startswith("mailto:") or link.startswith("#"):
            continue
        if link.startswith("http"):
            if any(h in link for h in SKIP_HOSTS):
                continue
            remote.append(link)
        else:
            for src, base in refs:
                target = (base / link.split("#")[0]).resolve()
                if not target.exists():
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
