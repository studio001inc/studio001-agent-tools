"""Regenerate every MCP client config in this repo from scripts/catalog.py.

Run: python scripts/build_configs.py
No network access, no secrets: configs reference the APIFY_TOKEN environment variable
(or prompt for it) and never contain a token value.
"""
import hashlib
import json
import pathlib
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from catalog import (ACTORS, GROUPS, NAMESPACE, NO_ACCOUNT_TOOLS, OPEN_MCP_URL, PAGES_URL,  # noqa: E402
                     REPO_URL, STORE_BASE, STORE_PROFILE_URL, actor_ids, mcp_url, store_url)

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = "studio001-apify"
URL = mcp_url()
LEAN_URL = mcp_url(lean=True)
VERSION = "2.0.8"
ASSETS_BASE = PAGES_URL.rstrip("/") + "/assets"
PUBLIC_CONTACT = "hello@studio001.co.kr"
DESC = (f"{len(ACTORS)} pay-per-event Studio 001 Apify Actors in one MCP server: TikTok Shop, Shopify App Store, "
        "Y Combinator startups, SEC EDGAR filings & Form 4, website tech stack/WHOIS, Substack RAG, "
        "Google Ads Transparency, Similarweb, AI-search visibility, B2B email verification, ATS jobs, "
        "YouTube/Instagram transcripts, Korean e-commerce. Needs an Apify API token.")


def _skill_frontmatter(skill_md_path):
    """Extract name & description from SKILL.md YAML frontmatter without external deps."""
    text = skill_md_path.read_text(encoding="utf-8")
    meta = {}
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            for line in parts[1].splitlines():
                if ":" in line and not line.startswith(" "):
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip().strip('"').strip("'")
    digest = "sha256:" + hashlib.sha256(skill_md_path.read_bytes()).hexdigest()
    return meta, digest


ICONS = [
    {
        "src": f"{ASSETS_BASE}/studio001-icon-96-dark.png",
        "mimeType": "image/png",
        "sizes": ["96x96"],
        "theme": "dark",
    },
    {
        "src": f"{ASSETS_BASE}/studio001-icon-96-light.png",
        "mimeType": "image/png",
        "sizes": ["96x96"],
        "theme": "light",
    },
    {
        "src": f"{ASSETS_BASE}/studio001-mark-dark.svg",
        "mimeType": "image/svg+xml",
        "sizes": ["any"],
        "theme": "dark",
    },
    {
        "src": f"{ASSETS_BASE}/studio001-mark-light.svg",
        "mimeType": "image/svg+xml",
        "sizes": ["any"],
        "theme": "light",
    },
]


def write(rel, obj):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote", rel)


def main():
    # Claude Desktop: the config file only launches local (stdio) servers, so bridge with mcp-remote.
    # The header value has no space inside the arg (Windows/Cursor arg-splitting quirk); the space
    # lives in the env value instead.
    write("configs/claude_desktop_config.json", {"mcpServers": {NAME: {
        "command": "npx",
        "args": ["-y", "mcp-remote", URL, "--header", "Authorization:${APIFY_AUTH_HEADER}"],
        "env": {"APIFY_AUTH_HEADER": "Bearer YOUR_APIFY_TOKEN"}}}})

    claude_code = {"mcpServers": {NAME: {"type": "http", "url": URL,
                                          "headers": {"Authorization": "Bearer ${APIFY_TOKEN}"}}}}
    write("configs/claude_code.mcp.json", claude_code)
    write(".mcp.json", claude_code)

    write("configs/cursor_mcp.json", {"mcpServers": {NAME: {
        "url": URL, "headers": {"Authorization": "Bearer ${env:APIFY_TOKEN}"}}}})

    write("configs/vscode_mcp.json", {
        "inputs": [{"type": "promptString", "id": "apify-token",
                    "description": "Apify API token (Console > Settings > API & Integrations)",
                    "password": True}],
        "servers": {NAME: {"type": "http", "url": URL,
                           "headers": {"Authorization": "Bearer ${input:apify-token}"}}}})

    write("configs/windsurf_mcp_config.json", {"mcpServers": {NAME: {
        "serverUrl": URL, "headers": {"Authorization": "Bearer ${env:APIFY_TOKEN}"}}}})

    write("configs/gemini_settings.json", {"mcpServers": {NAME: {
        "httpUrl": URL, "headers": {"Authorization": "Bearer ${APIFY_TOKEN}"}}}})

    write("configs/lean_url.json", {
        "description": "Smaller tool list: only fetch-actor-details plus the Studio 001 Actors (no Store search, no docs, no tasks).",
        "url": mcp_url(lean=True)})

    write(".claude-plugin/plugin.json", {
        "name": "studio001-agent-tools", "version": VERSION, "description": DESC,
        "author": {"name": "Studio 001", "email": "studio001.kr@gmail.com"},
        "homepage": STORE_BASE, "repository": REPO_URL, "license": "MIT",
        "keywords": ["apify", "mcp", "web-scraping", "tiktok-shop", "ecommerce", "lead-generation",
                     "google-ads", "transcripts"],
        "mcpServers": "./.mcp.json"})
    write(".claude-plugin/marketplace.json", {
        "name": "studio001",
        "owner": {"name": "Studio 001", "email": "studio001.kr@gmail.com"},
        "description": "Studio 001 Apify Actors packaged for agents.",
        "plugins": [{"name": "studio001-agent-tools", "source": "./", "description": DESC,
                     "version": VERSION, "homepage": STORE_BASE, "license": "MIT",
                     "category": "data",
                     "tags": ["apify", "mcp", "tiktok-shop", "web-scraping", "lead-generation"]}]})

    write("gemini-extension.json", {
        "name": "studio001-agent-tools", "version": VERSION, "description": DESC,
        "mcpServers": {NAME: {"httpUrl": URL, "headers": {"Authorization": "Bearer ${APIFY_TOKEN}"}}},
        "settings": [{"name": "Apify API token",
                      "description": "Create one in Apify Console > Settings > API & Integrations.",
                      "envVar": "APIFY_TOKEN", "sensitive": True}]})

    # Two Official MCP Registry names share one body: io.github.* is published by the tag workflow
    # (GitHub OIDC), dev.studio001/* by `mcp-publisher login dns --domain studio001.dev` by hand.
    # The only remote is the open endpoint: directories that health-check without a token (Glama)
    # get initialize and tools/list, and a directory listing that still points at mcp.apify.com
    # moves to it only when no remote carries the mcp.apify.com URL any more.
    title = "Studio 001 Apify Agent Tools"
    short_desc = f"{len(ACTORS)} pay-per-event Studio 001 Apify Actors in one MCP: e-commerce, B2B leads, ads, travel, RAG."
    for rel, server_name in (("server.json", "io.github.studio001inc/studio001-agent-tools"),
                             ("registry/dev.studio001/server.json", "dev.studio001/agent-tools")):
        write(rel, {
            "$schema": "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json",
            "name": server_name,
            "title": title,
            "description": short_desc,
            "version": VERSION,
            "websiteUrl": PAGES_URL,
            "icons": ICONS,
            "repository": {"url": REPO_URL, "source": "github"},
            "remotes": [{
                "type": "streamable-http",
                "url": OPEN_MCP_URL,
                "headers": [{
                    "name": "Authorization",
                    "description": (f"Apify API token (Bearer auth). Not needed to list tools or to run "
                                    f"{', '.join(NO_ACCOUNT_TOOLS)}; needed for every other tool, which runs "
                                    "on your Apify account."),
                    "value": "Bearer {apify_token}",
                    "isRequired": False,
                    "isSecret": True,
                    "variables": {
                        "apify_token": {
                            "description": "Apify API token from Console > Settings > API & Integrations",
                            "isRequired": True,
                            "isSecret": True,
                        }
                    },
                }],
            }],
        })

    connector = {
        "name": "studio001-agent-tools",
        "registryName": "dev.studio001/agent-tools",
        "title": title,
        "version": VERSION,
        "description": short_desc,
        "website": PAGES_URL,
        "repository": REPO_URL,
        "upstreamTools": URL.split("?tools=", 1)[1],
        "noAccountTools": NO_ACCOUNT_TOOLS,
        "actors": actor_ids(),
    }
    js = "".join(f"  {k}: {json.dumps(v, ensure_ascii=False)},\n" for k, v in connector.items())
    (ROOT / "endpoint" / "src" / "connector.js").write_text(
        "// Generated by scripts/build_configs.py from scripts/catalog.py. Do not edit by hand.\n"
        "// After the Actor list changes, run `npm run sync-tools` in endpoint/ to refresh src/tools.js.\n"
        f"export const CONNECTOR = {{\n{js}}};\n", encoding="utf-8", newline="\n")
    print("wrote endpoint/src/connector.js")

    # Ensure GitHub Pages serves docs/.well-known/* dot-directories without Jekyll stripping them.
    nojekyll = ROOT / "docs" / ".nojekyll"
    nojekyll.parent.mkdir(parents=True, exist_ok=True)
    nojekyll.write_text("", encoding="utf-8")
    print("wrote docs/.nojekyll")

    pages_base = PAGES_URL.rstrip("/")
    live_count = sum(1 for a in ACTORS if a["status"] == "live")
    grouped_actors = [
        {
            "domain": g,
            "label": label,
            "actors": [
                {
                    "name": f"{NAMESPACE}/{a['slug']}",
                    "status": a["status"],
                    "description": a["job"],
                    "url": store_url(a["slug"]),
                }
                for a in ACTORS
                if a["group"] == g
            ],
        }
        for g, label in GROUPS
        if any(a["group"] == g for a in ACTORS)
    ]

    write("docs/.well-known/mcp/server-card.json", {
        "name": "io.github.studio001inc/studio001-agent-tools",
        "title": "Studio 001 Apify Agent Tools",
        "version": VERSION,
        "description": DESC,
        "serverInfo": {"name": NAME, "version": VERSION},
        "endpoint": {"full": URL, "lean": LEAN_URL},
        "transport": {"type": "streamable-http", "endpoint": URL},
        "remotes": [
            {
                "name": "full",
                "type": "streamable-http",
                "url": URL,
                "headers": [
                    {
                        "name": "Authorization",
                        "description": "Apify API token sent as Bearer (or use Apify OAuth).",
                        "isRequired": True,
                        "isSecret": True,
                    }
                ],
            },
            {
                "name": "lean",
                "type": "streamable-http",
                "url": LEAN_URL,
                "headers": [
                    {
                        "name": "Authorization",
                        "description": "Apify API token sent as Bearer (or use Apify OAuth).",
                        "isRequired": True,
                        "isSecret": True,
                    }
                ],
            },
        ],
        "authentication": {
            "schemes": ["bearer", "oauth"],
            "bearer": {
                "header": "Authorization",
                "prefix": "Bearer ",
                "tokenUrl": "https://console.apify.com/settings/integrations",
            },
            "oauth": {
                "provider": "apify",
                "supported": True,
            },
        },
        "website": PAGES_URL,
        "websiteUrl": PAGES_URL,
        "repository": {"url": REPO_URL, "source": "github"},
        "icons": ICONS,
        "toolCount": len(ACTORS),
        "liveToolCount": live_count,
        "domains": [g for g, _ in GROUPS],
        "contact": PUBLIC_CONTACT,
        "llmsTxt": f"{pages_base}/llms.txt",
        "agentSkillsIndex": f"{pages_base}/.well-known/agent-skills/index.json",
        "actors": grouped_actors,
    })

    skills_entries = []
    skills_dir = ROOT / "skills"
    if skills_dir.exists():
        for skill_md in sorted(skills_dir.glob("*/SKILL.md")):
            slug = skill_md.parent.name
            meta, digest = _skill_frontmatter(skill_md)
            skills_entries.append({
                "name": meta.get("name") or slug,
                "type": "skill-md",
                "description": meta.get("description") or f"Studio 001 agent skill: {slug}",
                "url": f"https://raw.githubusercontent.com/studio001inc/studio001-agent-tools/main/skills/{slug}/SKILL.md",
                "repositoryUrl": f"{REPO_URL}/blob/main/skills/{slug}/SKILL.md",
                "digest": digest,
            })

    write("docs/.well-known/agent-skills/index.json", {
        "$schema": "https://schemas.agentskills.io/discovery/0.2.0/schema.json",
        "publisher": {
            "name": "Studio 001",
            "website": PAGES_URL,
            "repository": REPO_URL,
            "contact": PUBLIC_CONTACT,
        },
        "skills": skills_entries,
        "catalog": {
            "name": "Studio 001 Apify Agent Tools",
            "serverName": "io.github.studio001inc/studio001-agent-tools",
            "version": VERSION,
            "toolCount": len(ACTORS),
            "liveToolCount": live_count,
            "llmsTxt": f"{pages_base}/llms.txt",
            "diagnosticUrl": f"{pages_base}/diagnostic.html",
            "mcpServerCard": f"{pages_base}/.well-known/mcp/server-card.json",
            "storefrontUrl": PAGES_URL,
            "apifyStoreUrl": STORE_PROFILE_URL,
            "endpoints": {"full": URL, "lean": LEAN_URL},
            "domains": [
                {
                    "id": g,
                    "label": label,
                    "actorCount": sum(1 for a in ACTORS if a["group"] == g),
                }
                for g, label in GROUPS
            ],
        },
    })

    root_llms = ROOT / "llms.txt"
    if root_llms.exists():
        shutil.copyfile(root_llms, ROOT / "docs" / "llms.txt")
        print("wrote docs/llms.txt")


if __name__ == "__main__":
    main()
