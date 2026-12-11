#!/usr/bin/env python3
"""Render the VectoCode Pulse Monolith Bento hero banner with authentic vendor logos."""

from __future__ import annotations

import base64
import mimetypes
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
HERO_OUTPUT_PATH = ROOT / "assets" / "vectocode-hero.png"
EMBLEM_PATH = ROOT / "assets" / "logos" / "vectocode-logo.png"
VENDORS_DIR = ROOT / "assets" / "logos" / "vendors"


def asset_data_uri(path: Path) -> str:
    """Convert an asset file into a self-contained base64 data URI."""
    if not path.is_file():
        raise FileNotFoundError(f"Asset not found: {path}")
    suffix = path.suffix.lower()
    if suffix == ".svg":
        mime = "image/svg+xml"
    else:
        guessed, _ = mimetypes.guess_type(str(path))
        mime = guessed or "image/png"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def build_vectocode_hero_html() -> str:
    """Build self-contained HTML for the 1344x756 Pulse Monolith Bento hero."""
    emblem_uri = asset_data_uri(EMBLEM_PATH)
    claude_uri = asset_data_uri(VENDORS_DIR / "claude.svg")
    codex_uri = asset_data_uri(VENDORS_DIR / "codex.svg")
    agy_uri = asset_data_uri(VENDORS_DIR / "antigravity.svg")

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
    width: 1344px;
    height: 756px;
    overflow: hidden;
    background: #09090B;
    color: #FAFAFA;
    font-family: "Segoe UI Variable", "Segoe UI", -apple-system, BlinkMacSystemFont, "Inter", sans-serif;
    -webkit-font-smoothing: antialiased;
  }}
  .canvas {{
    position: relative;
    width: 1344px;
    height: 756px;
    padding: 46px 56px;
    background: #09090B;
    display: grid;
    grid-template-columns: 440px 1fr;
    gap: 24px;
  }}
  .canvas::before {{
    content: "";
    position: absolute;
    inset: 0;
    background-image:
      linear-gradient(to right, rgba(255, 255, 255, 0.035) 1px, transparent 1px),
      linear-gradient(to bottom, rgba(255, 255, 255, 0.035) 1px, transparent 1px);
    background-size: 96px 96px;
    mask-image: radial-gradient(ellipse 76% 70% at 50% 50%, #000 30%, rgba(0, 0, 0, 0.35) 100%);
    pointer-events: none;
  }}
  .panel {{
    position: relative;
    z-index: 2;
    background: #101115;
    border: 1px solid rgba(255, 255, 255, 0.10);
    border-radius: 20px;
  }}
  .pillar {{
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 36px 32px;
    background:
      radial-gradient(circle at 50% 34%, rgba(245, 158, 11, 0.22) 0%, rgba(245, 158, 11, 0.05) 38%, rgba(16, 17, 21, 0) 68%),
      #101115;
  }}
  .emblem-frame {{
    width: 246px;
    height: 246px;
    border-radius: 52px;
    overflow: hidden;
    box-shadow:
      0 20px 52px rgba(0, 0, 0, 0.72),
      0 0 64px rgba(245, 158, 11, 0.14),
      0 0 0 1px rgba(255, 255, 255, 0.16);
    margin-bottom: 34px;
  }}
  .emblem-frame img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
  }}
  .brand-title {{
    font-size: 56px;
    line-height: 1.06;
    font-weight: 700;
    letter-spacing: -0.03em;
    color: #FAFAFA;
    margin-bottom: 16px;
  }}
  .status-pill {{
    display: inline-flex;
    align-items: center;
    padding: 8px 20px;
    border-radius: 999px;
    background: rgba(245, 158, 11, 0.10);
    border: 1px solid rgba(245, 158, 11, 0.44);
    color: #FBBF24;
    font-family: "Cascadia Mono", "Consolas", ui-monospace, monospace;
    font-size: 14.5px;
    font-weight: 600;
    letter-spacing: 0.07em;
    margin-bottom: 22px;
  }}
  .tagline-main {{
    font-size: 19px;
    line-height: 1.38;
    font-weight: 500;
    color: #D4D4D8;
  }}
  .tagline-sub {{
    font-size: 15.5px;
    line-height: 1.4;
    font-weight: 400;
    color: #71717A;
    margin-top: 6px;
  }}
  .bento-right {{
    position: relative;
    z-index: 2;
    display: grid;
    grid-template-rows: auto 1fr;
    gap: 24px;
  }}
  .wide-card {{
    padding: 32px 34px 34px;
    display: flex;
    flex-direction: column;
    justify-content: center;
  }}
  .card-head {{
    display: flex;
    align-items: center;
    gap: 16px;
    margin-bottom: 24px;
  }}
  .icon-box {{
    width: 44px;
    height: 44px;
    flex-shrink: 0;
    border-radius: 12px;
    background: rgba(245, 158, 11, 0.10);
    border: 1px solid rgba(245, 158, 11, 0.30);
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .card-h2 {{
    font-size: 27px;
    line-height: 1.18;
    font-weight: 600;
    letter-spacing: -0.02em;
    color: #FAFAFA;
  }}
  .chips-wrap {{
    display: flex;
    flex-wrap: wrap;
    gap: 14px;
  }}
  .chip {{
    display: inline-flex;
    align-items: center;
    gap: 11px;
    padding: 13px 20px;
    border-radius: 12px;
    background: #17181D;
    border: 1px solid rgba(255, 255, 255, 0.11);
    font-size: 18px;
    font-weight: 500;
    color: #F4F4F5;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04);
  }}
  .chip-icon {{
    width: 24px;
    height: 24px;
    object-fit: contain;
    display: block;
    flex-shrink: 0;
  }}
  .sub-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 24px;
  }}
  .sub-card {{
    padding: 30px 30px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .sub-head {{
    display: flex;
    align-items: flex-start;
    gap: 15px;
    margin-bottom: 22px;
  }}
  .sub-h2 {{
    font-size: 25px;
    line-height: 1.18;
    font-weight: 600;
    letter-spacing: -0.02em;
    color: #FAFAFA;
  }}
  .rows {{
    display: flex;
    flex-direction: column;
    gap: 13px;
  }}
  .row-pill {{
    display: flex;
    align-items: center;
    gap: 13px;
    padding: 15px 18px;
    border-radius: 11px;
    background: #17181D;
    border: 1px solid rgba(255, 255, 255, 0.09);
    font-size: 17.5px;
    font-weight: 500;
    color: #E4E4E7;
  }}
  .dot {{
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #F59E0B;
    box-shadow: 0 0 10px rgba(245, 158, 11, 0.65);
    flex-shrink: 0;
  }}
</style>
</head>
<body>
  <main class="canvas">
    <section class="panel pillar">
      <div class="emblem-frame">
        <img src="{emblem_uri}" alt="VectoCode Pulse Monolith emblem" />
      </div>
      <h1 class="brand-title">VectoCode</h1>
      <div class="status-pill">COMING NEXT &middot; MIT</div>
      <p class="tagline-main">Local-First Multi-Agent AI Coding App</p>
      <p class="tagline-sub">Your Binaries &middot; Your Keys &middot; Your Swarms</p>
    </section>

    <section class="bento-right">
      <article class="panel wide-card">
        <div class="card-head">
          <div class="icon-box" aria-hidden="true">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#F59E0B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M12 22v-5" />
              <path d="M9 8V2" />
              <path d="M15 8V2" />
              <path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z" />
            </svg>
          </div>
          <h2 class="card-h2">Plug In Your Local CLIs &amp; Keys</h2>
        </div>
        <div class="chips-wrap">
          <div class="chip">
            <img class="chip-icon" src="{claude_uri}" alt="Claude Code logo" />
            <span>Claude Code</span>
          </div>
          <div class="chip">
            <img class="chip-icon" src="{codex_uri}" alt="OpenAI Codex logo" />
            <span>Codex</span>
          </div>
          <div class="chip">
            <img class="chip-icon" src="{agy_uri}" alt="Antigravity logo" />
            <span>Antigravity</span>
          </div>
          <div class="chip">
            <svg class="chip-icon" viewBox="0 0 24 24" fill="none" stroke="#F59E0B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <circle cx="7.5" cy="15.5" r="4.5" />
              <path d="m21 2-9.6 9.6" />
              <path d="m15.5 7.5 3 3L22 7l-3-3" />
            </svg>
            <span>API Keys</span>
          </div>
          <div class="chip">
            <svg class="chip-icon" viewBox="0 0 24 24" fill="none" stroke="#F59E0B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z" />
              <path d="m3.3 7 8.7 5 8.7-5" />
              <path d="M12 22V12" />
            </svg>
            <span>Local Models</span>
          </div>
        </div>
      </article>

      <div class="sub-grid">
        <article class="panel sub-card">
          <div class="sub-head">
            <div class="icon-box" aria-hidden="true">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#F59E0B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="6" cy="6" r="2.5" />
                <circle cx="18" cy="6" r="2.5" />
                <circle cx="6" cy="18" r="2.5" />
                <circle cx="18" cy="18" r="2.5" />
                <path d="M8.2 8.2 15.8 15.8" />
                <path d="M15.8 8.2 8.2 15.8" />
              </svg>
            </div>
            <h2 class="sub-h2">Swarm &amp;<br />Orchestration</h2>
          </div>
          <div class="rows">
            <div class="row-pill"><span class="dot"></span><span>Quick</span></div>
            <div class="row-pill"><span class="dot"></span><span>VectoFlow (Plan &rarr; Build)</span></div>
            <div class="row-pill"><span class="dot"></span><span>VectoHive (Parallel Swarms)</span></div>
          </div>
        </article>

        <article class="panel sub-card">
          <div class="sub-head">
            <div class="icon-box" aria-hidden="true">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#F59E0B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="7" y="3" width="10" height="18" rx="2.5" />
                <path d="M12 8v8" />
                <path d="M9.5 10.5v3" />
                <path d="M14.5 10.5v3" />
                <path d="M3.5 9.5v5" />
                <path d="M20.5 9.5v5" />
              </svg>
            </div>
            <h2 class="sub-h2">Live Voice &amp;<br />Previews</h2>
          </div>
          <div class="rows">
            <div class="row-pill"><span class="dot"></span><span>Voice Steering</span></div>
            <div class="row-pill"><span class="dot"></span><span>Desktop &amp; Phone Previews</span></div>
            <div class="row-pill"><span class="dot"></span><span>Phone Companion</span></div>
          </div>
        </article>
      </div>
    </section>
  </main>
</body>
</html>
"""


def render_hero(output_path: Path = HERO_OUTPUT_PATH) -> None:
    """Render the hero HTML into a sharp 2x Retina PNG (2688x1512) via headless Chromium."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    markup = build_vectocode_hero_html()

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
            page = browser.new_page(viewport={"width": 1344, "height": 756}, device_scale_factor=2)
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


if __name__ == "__main__":
    render_hero()
    print(f"Rendered VectoCode hero: {HERO_OUTPUT_PATH}")
