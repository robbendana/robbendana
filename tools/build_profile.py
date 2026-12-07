#!/usr/bin/env python3
"""Render the Vecto Suite GitHub profile banner and sync project tables from tools/projects.json."""

from __future__ import annotations

import argparse
import base64
import html
import json
import mimetypes
import re
from pathlib import Path
from typing import Any

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = ROOT / "tools" / "projects.json"
BANNER_OUTPUT_PATH = ROOT / "assets" / "vecto-suite-banner.png"
README_PATH = ROOT / "README.md"

START_MARKER = "<!-- PROJECTS:START -->"
END_MARKER = "<!-- PROJECTS:END -->"


def logo_data_uri(logo_rel_path: str) -> str:
    """Convert a local SVG/raster logo file into an isolated base64 data URI."""
    logo_path = ROOT / logo_rel_path
    if not logo_path.is_file():
        raise FileNotFoundError(f"Logo file not found: {logo_path}")

    suffix = logo_path.suffix.lower()
    if suffix == ".svg":
        mime = "image/svg+xml"
    else:
        guessed, _ = mimetypes.guess_type(str(logo_path))
        mime = guessed or "image/png"

    encoded = base64.b64encode(logo_path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def build_banner_html(data: dict[str, Any], theme: str = "carbon") -> str:
    """Build self-contained HTML for the 1200x560 banner canvas in 'light' or 'carbon'."""
    is_light = theme == "light"
    bg_canvas = "#FAFAF8" if is_light else "#09090B"
    title_col = "#111111" if is_light else "#FAFAFA"
    sub_col = "#575755" if is_light else "#A1A1AA"
    grid_line = "rgba(17, 17, 17, 0.045)" if is_light else "rgba(255, 255, 255, 0.04)"
    card_bg = "#FFFFFF" if is_light else "#141416"
    card_border = "rgba(17, 17, 17, 0.11)" if is_light else "rgba(255, 255, 255, 0.12)"
    card_shadow = "0 1px 3px rgba(0, 0, 0, 0.04)" if is_light else "none"
    logo_wrap_bg = "transparent" if is_light else "#1D1D21"
    logo_wrap_ring = "none" if is_light else "1px solid rgba(255, 255, 255, 0.16)"
    logo_shadow = "0 6px 14px rgba(0, 0, 0, 0.12)" if is_light else "none"
    rail_bg = "rgba(17, 17, 17, 0.16)" if is_light else "rgba(255, 255, 255, 0.14)"
    dot_bg = "#111111" if is_light else "#71717A"
    dot_ring = "rgba(17, 17, 17, 0.08)" if is_light else "rgba(255, 255, 255, 0.08)"
    pill_bg = "#FFFFFF" if is_light else "#111113"
    pill_border = "rgba(17, 17, 17, 0.12)" if is_light else "rgba(255, 255, 255, 0.12)"
    pill_col = "#575755" if is_light else "#A1A1AA"

    banner_cfg = data.get("banner", {})
    title = html.escape(banner_cfg.get("title", "The Vecto Suite"))
    subtitle = html.escape(
        banner_cfg.get("subtitle", "Open-Source AI Systems, Guardrails & Agent Workspaces")
    )
    footer_pills = [html.escape(item) for item in banner_cfg.get("footer_pills", []) if item]
    footer_text = " &nbsp;&middot;&nbsp; ".join(footer_pills)

    featured = [p for p in data.get("projects", []) if p.get("featured_in_banner", True)]
    count = len(featured)

    if count <= 3:
        card_pad = "30px 22px 28px"
        logo_size = 96
        title_size = 27
        tag_size = 16
        gap = 52
        show_rail = count >= 2
        grid_max_width = 980
        card_basis = None
    elif count == 4:
        card_pad = "18px 20px 18px"
        logo_size = 64
        title_size = 22
        tag_size = 14
        gap = 20
        show_rail = False
        grid_max_width = 760
        card_basis = "calc((100% - 20px) / 2)"
    else:
        card_pad = "16px 16px 16px"
        logo_size = 56
        title_size = 20
        tag_size = 13
        gap = 18
        show_rail = False
        grid_max_width = 980
        card_basis = "calc((100% - 36px) / 3)"

    cards_html = []
    for index, proj in enumerate(featured):
        name = html.escape(proj["name"])
        tagline = html.escape(proj.get("tagline", ""))
        uri = logo_data_uri(proj["logo"])
        cards_html.append(
            f"""
            <article class="card">
              <div class="logo-wrap">
                <img src="{uri}" alt="{name} logo" />
              </div>
              <h2 class="card-title">{name}</h2>
              <p class="card-tag">{tagline}</p>
            </article>
            """
        )
        if show_rail and index < count - 1:
            cards_html.append(
                '<div class="connector" aria-hidden="true"><span class="dot"></span></div>'
            )

    compact_mode = count >= 4
    header_mb = "20px" if compact_mode else "38px"
    footer_mt = "20px" if compact_mode else "38px"
    grid_cols = (
        "minmax(0, 1fr) 52px minmax(0, 1fr) 52px minmax(0, 1fr)"
        if (show_rail and count == 3)
        else ("minmax(0, 1fr) 52px minmax(0, 1fr)" if (show_rail and count == 2) else f"repeat({max(count, 1)}, minmax(0, 1fr))")
    )
    grid_css = (
        f"""
    display: grid;
    grid-template-columns: {grid_cols};
    gap: 0px;
    align-items: stretch;
        """
        if show_rail
        else f"""
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: {gap}px;
        """
    )
    card_width_css = f"flex: 0 0 {card_basis}; max-width: {card_basis};" if card_basis else ""

    rail_backdrop = (
        '<div class="rail-track" aria-hidden="true"></div>'
        if show_rail
        else ""
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<style>
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}
  html, body {{
    width: 1200px;
    height: 560px;
    overflow: hidden;
    background: {bg_canvas};
    color: {title_col};
    font-family: "Segoe UI Variable", "Segoe UI", -apple-system, BlinkMacSystemFont, "Inter", sans-serif;
    -webkit-font-smoothing: antialiased;
  }}
  .canvas {{
    position: relative;
    width: 1200px;
    height: 560px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 40px 64px;
    background: {bg_canvas};
  }}
  .canvas::before {{
    content: "";
    position: absolute;
    inset: 0;
    background-image:
      linear-gradient(to right, {grid_line} 1px, transparent 1px),
      linear-gradient(to bottom, {grid_line} 1px, transparent 1px);
    background-size: 96px 96px;
    mask-image: radial-gradient(ellipse 66% 56% at 50% 44%, transparent 24%, rgba(0, 0, 0, 0.85) 74%, rgba(0, 0, 0, 0.25) 100%);
    pointer-events: none;
  }}
  header {{
    position: relative;
    z-index: 2;
    text-align: center;
    margin-bottom: {header_mb};
  }}
  h1 {{
    font-size: 54px;
    line-height: 1.08;
    font-weight: 700;
    letter-spacing: -0.028em;
    color: {title_col};
    margin-bottom: 10px;
  }}
  .subtitle {{
    font-size: 21px;
    line-height: 1.35;
    font-weight: 400;
    letter-spacing: -0.005em;
    color: {sub_col};
  }}
  .stage {{
    position: relative;
    z-index: 2;
    width: 100%;
    max-width: {grid_max_width}px;
  }}
  .rail-track {{
    position: absolute;
    left: -80px;
    right: -80px;
    top: 50%;
    transform: translateY(-50%);
    height: 1px;
    z-index: 1;
    background: {rail_bg};
    mask-image: linear-gradient(90deg, transparent 0%, #000 12%, #000 88%, transparent 100%);
    pointer-events: none;
  }}
  .grid {{
    position: relative;
    z-index: 2;
{grid_css}
  }}
  .connector {{
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
  }}
  .connector .dot {{
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: {dot_bg};
    box-shadow: 0 0 0 4px {dot_ring};
  }}
  .card {{
    {card_width_css}
    background: {card_bg};
    border: 1px solid {card_border};
    border-radius: 14px;
    padding: {card_pad};
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    box-shadow: {card_shadow};
  }}
  .logo-wrap {{
    width: {logo_size}px;
    height: {logo_size}px;
    border-radius: 22%;
    background: {logo_wrap_bg};
    border: {logo_wrap_ring};
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: {"12px" if compact_mode else "18px"};
    filter: drop-shadow({logo_shadow});
  }}
  .logo-wrap img {{
    width: 100%;
    height: 100%;
    object-fit: contain;
    display: block;
  }}
  .card-title {{
    font-size: {title_size}px;
    line-height: 1.2;
    font-weight: 700;
    letter-spacing: -0.015em;
    color: {title_col};
    margin-bottom: 6px;
  }}
  .card-tag {{
    font-size: {tag_size}px;
    line-height: 1.35;
    font-weight: 400;
    color: {sub_col};
  }}
  footer {{
    position: relative;
    z-index: 2;
    margin-top: {footer_mt};
  }}
  .pill {{
    display: inline-flex;
    align-items: center;
    padding: 9px 22px;
    border-radius: 999px;
    background: {pill_bg};
    border: 1px solid {pill_border};
    font-family: "Cascadia Mono", "Consolas", ui-monospace, monospace;
    font-size: 13.5px;
    letter-spacing: 0.01em;
    color: {pill_col};
  }}
</style>
</head>
<body>
  <main class="canvas">
    <header>
      <h1>{title}</h1>
      <p class="subtitle">{subtitle}</p>
    </header>
    <section class="stage">
      {rail_backdrop}
      <div class="grid">
        {"".join(cards_html)}
      </div>
    </section>
    <footer>
      <div class="pill">{footer_text}</div>
    </footer>
  </main>
</body>
</html>
"""


def render_banner(
    data: dict[str, Any],
    output_path: Path = BANNER_OUTPUT_PATH,
    theme: str = "carbon",
) -> None:
    """Render the banner HTML into a crisp 2400x1120 PNG via headless Chromium."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    markup = build_banner_html(data, theme=theme)

    with sync_playwright() as p:
        browser = None
        last_err = None
        for kwargs in (
            {"channel": "chrome", "headless": True},
            {"channel": "msedge", "headless": True},
            {"headless": True},
        ):
            try:
                browser = p.chromium.launch(**kwargs)
                break
            except Exception as exc:  # noqa: BLE001
                last_err = exc
        if browser is None:
            raise RuntimeError(f"Could not launch Chromium/Chrome/Edge: {last_err}")

        try:
            page = browser.new_page(viewport={"width": 1200, "height": 560}, device_scale_factor=2)
            page.set_content(markup, wait_until="load")
            page.evaluate(
                """async () => {
                  await document.fonts.ready;
                  await Promise.all(
                    Array.from(document.images).map(img =>
                      img.complete
                        ? Promise.resolve()
                        : new Promise((res, rej) => {
                            img.onload = res;
                            img.onerror = rej;
                          })
                    )
                  );
                }"""
            )
            page.screenshot(path=str(output_path), type="png")
        finally:
            browser.close()


def format_table(projects: list[dict[str, Any]]) -> str:
    """Render a 5-column Markdown project table with original clickable logos."""
    lines = [
        "| | Project | What it does | Stack | Link |",
        "| :---: | :--- | :--- | :--- | :--- |",
    ]
    for proj in projects:
        name = proj["name"]
        logo = proj["logo"]
        repo_url = proj["repo_url"]
        summary = proj["summary"]
        stack = proj["stack"]
        logo_cell = f'<a href="{repo_url}"><img src="{logo}" alt="{name} logo" width="32" height="32" /></a>'
        name_cell = f"**[{name}]({repo_url})**"
        links = [f"[Repo]({repo_url})"]
        if proj.get("live_url"):
            live_label = proj.get("live_label", "Live")
            links.append(f"[{live_label}]({proj['live_url']})")
        link_cell = " &middot; ".join(links)
        lines.append(f"| {logo_cell} | {name_cell} | {summary} | {stack} | {link_cell} |")
    return "\n".join(lines)


def build_projects_markdown(data: dict[str, Any]) -> str:
    """Build the Markdown block placed between PROJECTS:START and PROJECTS:END."""
    all_projects = data.get("projects", [])
    suite = [p for p in all_projects if p.get("section", "suite") == "suite"]
    more = [p for p in all_projects if p.get("section") == "more"]

    blocks = ["## The Vecto Suite", "", format_table(suite)]
    if more:
        blocks.extend(["", "## More Projects", "", format_table(more)])
    return "\n".join(blocks)


def update_readme_file(data: dict[str, Any], readme_path: Path = README_PATH) -> bool:
    """Update README.md between PROJECTS markers. Returns True if markers were found and updated."""
    content = readme_path.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"({re.escape(START_MARKER)}\r?\n)(.*?)(?={re.escape(END_MARKER)})",
        re.DOTALL,
    )
    if not pattern.search(content):
        return False

    generated = build_projects_markdown(data) + "\n"
    updated = pattern.sub(rf"\g<1>{generated}", content, count=1)
    readme_path.write_text(updated, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Vecto Suite banner and README project tables.")
    parser.add_argument("--config", type=Path, default=REGISTRY_PATH, help="Path to projects JSON.")
    parser.add_argument("--banner-only", action="store_true", help="Only render the banner PNG.")
    parser.add_argument("--output", type=Path, default=BANNER_OUTPUT_PATH, help="Banner output PNG path.")
    parser.add_argument("--theme", choices=("light", "carbon"), default="carbon", help="Banner surface theme.")
    args = parser.parse_args()

    data = json.loads(args.config.read_text(encoding="utf-8"))
    render_banner(data, args.output, theme=args.theme)
    print(f"Rendered banner: {args.output}")

    if not args.banner_only:
        if update_readme_file(data):
            print(f"Synced README tables: {README_PATH}")
        else:
            print(f"Skipped README table sync ({START_MARKER} ... {END_MARKER} not present yet).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
