"""Modular Studio 001 v2.0 web storefront, MCP builder, and DNS diagnostic UI package."""
from ui.chrome import (render_footer, render_head_meta, render_site_header,
                       render_storefront_hero)
from ui.diagnostic import (render_diagnostic_hero, render_diagnostic_section,
                           render_standalone_diagnostic_html)
from ui.js_app import render_tools_script
from ui.mcp_builder import render_mcp_builder
from ui.privacy import render_privacy_html
from ui.samples import (CLIENTS_REPO, ELSINORE_URL, GLAMA_BADGE_URL, GLAMA_CONNECTOR_URL,
                        GLAMA_SERVER_URL, GROUP_SHORT_LABELS, OG_IMAGE_URL, SAMPLE_INPUTS,
                        STUDIO_KR_URL, catalog_payload_for_js, esc, format_actor_price,
                        live_price_snippet)
from ui.tokens_css import TOOLS_CSS

__all__ = [
    "CLIENTS_REPO",
    "ELSINORE_URL",
    "GLAMA_BADGE_URL",
    "GLAMA_CONNECTOR_URL",
    "GLAMA_SERVER_URL",
    "GROUP_SHORT_LABELS",
    "OG_IMAGE_URL",
    "SAMPLE_INPUTS",
    "STUDIO_KR_URL",
    "TOOLS_CSS",
    "catalog_payload_for_js",
    "esc",
    "format_actor_price",
    "live_price_snippet",
    "render_diagnostic_hero",
    "render_diagnostic_section",
    "render_footer",
    "render_head_meta",
    "render_mcp_builder",
    "render_privacy_html",
    "render_site_header",
    "render_standalone_diagnostic_html",
    "render_storefront_hero",
    "render_tools_script",
]
