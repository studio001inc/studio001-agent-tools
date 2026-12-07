"""Regenerate every MCP client config in this repo from scripts/catalog.py.

Run: python scripts/build_configs.py
No network access, no secrets: configs reference the APIFY_TOKEN environment variable
(or prompt for it) and never contain a token value.
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from catalog import ACTORS, PAGES_URL, REPO_URL, STORE_BASE, mcp_url  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = "studio001-apify"
URL = mcp_url()
VERSION = "2.0.0"
ASSETS_BASE = PAGES_URL.rstrip("/") + "/assets"
DESC = (f"{len(ACTORS)} pay-per-event Studio 001 Apify Actors in one MCP server: TikTok Shop, Shopify App Store, "
        "Y Combinator startups, SEC EDGAR filings & Form 4, website tech stack/WHOIS, Substack RAG, "
        "Google Ads Transparency, Similarweb, AI-search visibility, B2B email verification, ATS jobs, "
        "YouTube/Instagram transcripts, Korean e-commerce. Needs an Apify API token.")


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

    write("server.json", {
        "$schema": "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json",
        "name": "io.github.studio001inc/studio001-agent-tools",
        "title": "Studio 001 Apify Agent Tools",
        "description": f"{len(ACTORS)} pay-per-event Studio 001 Apify Actors in one MCP: e-commerce, B2B, YC, SEC, RAG.",
        "version": VERSION,
        "websiteUrl": PAGES_URL,
        "icons": [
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
        ],
        "repository": {"url": REPO_URL, "source": "github"},
        "remotes": [{
            "type": "streamable-http",
            "url": URL,
            "headers": [{
                "name": "Authorization",
                "description": "Apify API token (Bearer auth)",
                "value": "Bearer {apify_token}",
                "isRequired": True,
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


if __name__ == "__main__":
    main()
