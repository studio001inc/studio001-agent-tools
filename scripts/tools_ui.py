"""Compatibility facade re-exporting Studio 001 v2.0 UI components from scripts/ui/."""
from ui import (CLIENTS_REPO, ELSINORE_URL, GLAMA_BADGE_URL, GLAMA_CONNECTOR_URL,
                GLAMA_SERVER_URL, GROUP_SHORT_LABELS, OG_IMAGE_URL, SAMPLE_INPUTS,
                STUDIO_KR_URL, TOOLS_CSS, render_diagnostic_section, render_footer,
                render_head_meta, render_mcp_builder, render_privacy_html,
                render_site_header,
                render_standalone_diagnostic_html as _render_standalone,
                render_storefront_hero, render_tools_script)


def render_tools_section(data, standalone=False):
    if standalone:
        return render_diagnostic_section(data, standalone=True) + "\n" + render_mcp_builder(data)
    return render_mcp_builder(data) + "\n" + render_diagnostic_section(data, standalone=False)


def render_standalone_diagnostic_html(data):
    return _render_standalone(data, render_tools_script)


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
    "render_diagnostic_section",
    "render_footer",
    "render_head_meta",
    "render_mcp_builder",
    "render_privacy_html",
    "render_site_header",
    "render_standalone_diagnostic_html",
    "render_storefront_hero",
    "render_tools_script",
    "render_tools_section",
]
