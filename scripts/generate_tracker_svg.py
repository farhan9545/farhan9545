#!/usr/bin/env python3
"""Generate dual-theme (dark/light) engineering telemetry & active build SVGs.

Zero third-party dependencies (Python 3 stdlib only). Queries the GitHub Search API
with GITHUB_TOKEN when available and falls back cleanly to verified baselines.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

USERNAME = "farhan9545"
DEFAULT_OPEN_PRS = 16
DEFAULT_MERGED_PRS = 1
DEFAULT_ACTIVE_PLATFORMS = 15
DEFAULT_EXPERIENCE_YEARS = "8+"


def github_search_count(query: str, token: str | None) -> int | None:
    url = f"https://api.github.com/search/issues?q={urllib.parse.quote(query)}&per_page=1"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "farhan9545-profile-telemetry",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            count = data.get("total_count")
            return int(count) if isinstance(count, int) else None
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError):
        return None


def render_tracker_svg(
    theme: str,
    open_prs: int,
    merged_prs: int,
    updated_utc: str,
) -> str:
    if theme == "dark":
        bg = "#0D1117"
        card = "#161B22"
        border = "#30363D"
        ink = "#F0F6FC"
        muted = "#8B949E"
        accent = "#58A6FF"
        green = "#3FB950"
        amber = "#D29922"
        teal = "#39C5CF"
        track = "#21262D"
    else:
        bg = "#FFFFFF"
        card = "#F6F8FA"
        border = "#D0D7DE"
        ink = "#1F2328"
        muted = "#59636E"
        accent = "#0969DA"
        green = "#1A7F37"
        amber = "#9A6700"
        teal = "#0B7285"
        track = "#E6EDF3"

    u_open = html.escape(str(open_prs))
    u_merged = html.escape(str(merged_prs))
    u_total_oss = html.escape(str(open_prs + merged_prs))
    u_time = html.escape(updated_utc)

    builds = [
        (
            "NaviGait / Navi Mini v1.3",
            "Embodied Care Robot · Pydantic AI · Jetson / DGX Spark",
            92,
            green,
            "ACTIVE R&amp;D",
        ),
        (
            "Sovereign B2B Systems of Action",
            "15+ U.S. &amp; EU Compliance Platforms · PG16 FORCE RLS · MCP",
            88,
            accent,
            "PRODUCTION",
        ),
        (
            "Open-Source AI Agent Core",
            "Google Gemini · LiveKit · Qdrant · Browser Use · LangExtract",
            84,
            teal,
            f"{u_open} OPEN · {u_merged} MERGED",
        ),
        (
            "Multi-Factor Quant Alpha Desk",
            "5-Pillar Crypto Engine · TFT Signals · LLM Macro Gate",
            76,
            amber,
            "LIVE TELEMETRY",
        ),
    ]

    rows_svg = []
    y0 = 136
    row_h = 44
    bar_x = 448
    bar_w = 200
    for idx, (title, subtitle, pct, color, badge) in enumerate(builds):
        y = y0 + idx * row_h
        fill_w = int(bar_w * pct / 100)
        rows_svg.append(
            f"""  <g transform="translate(24, {y})">
    <text x="0" y="13" font-size="13" font-weight="600" fill="{ink}">{title}</text>
    <text x="0" y="29" font-size="11" fill="{muted}">{subtitle}</text>
    <rect x="{bar_x}" y="8" width="{bar_w}" height="8" rx="4" fill="{track}"/>
    <rect x="{bar_x}" y="8" width="{fill_w}" height="8" rx="4" fill="{color}"/>
    <text x="{bar_x + bar_w + 14}" y="16" font-size="10.5" font-weight="600" fill="{color}" letter-spacing="0.4">{badge}</text>
  </g>"""
        )

    rows_block = "\n".join(rows_svg)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 326" width="840" height="326" role="img" aria-label="Farhan Azhar live engineering telemetry and active builds">
  <style>
    text {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace; }}
  </style>
  <rect x="0.5" y="0.5" width="839" height="325" rx="12" fill="{bg}" stroke="{border}"/>

  <!-- Header -->
  <text x="24" y="34" font-size="15" font-weight="700" fill="{ink}">LIVE ENGINEERING TELEMETRY &amp; ACTIVE BUILDS</text>
  <circle cx="634" cy="29" r="4" fill="{green}"/>
  <text x="644" y="33" font-size="11" class="mono" fill="{muted}">SYNCED {u_time}</text>
  <line x1="24" y1="48" x2="816" y2="48" stroke="{border}" stroke-width="1"/>

  <!-- KPI Strip -->
  <g transform="translate(24, 62)">
    <rect x="0" y="0" width="186" height="54" rx="8" fill="{card}" stroke="{border}"/>
    <text x="14" y="21" font-size="10.5" font-weight="600" fill="{muted}" letter-spacing="0.6">EXPERIENCE</text>
    <text x="14" y="43" font-size="20" font-weight="700" class="mono" fill="{ink}">{DEFAULT_EXPERIENCE_YEARS} YRS</text>

    <rect x="202" y="0" width="186" height="54" rx="8" fill="{card}" stroke="{border}"/>
    <text x="216" y="21" font-size="10.5" font-weight="600" fill="{muted}" letter-spacing="0.6">OSS AI PRs TRACKED</text>
    <text x="216" y="43" font-size="20" font-weight="700" class="mono" fill="{accent}">{u_total_oss} ACTIVE</text>

    <rect x="404" y="0" width="186" height="54" rx="8" fill="{card}" stroke="{border}"/>
    <text x="418" y="21" font-size="10.5" font-weight="600" fill="{muted}" letter-spacing="0.6">SOVEREIGN PLATFORMS</text>
    <text x="418" y="43" font-size="20" font-weight="700" class="mono" fill="{green}">{DEFAULT_ACTIVE_PLATFORMS}+ BUILT</text>

    <rect x="606" y="0" width="186" height="54" rx="8" fill="{card}" stroke="{border}"/>
    <text x="620" y="21" font-size="10.5" font-weight="600" fill="{muted}" letter-spacing="0.6">EDGE SOAK TELEMETRY</text>
    <text x="620" y="43" font-size="20" font-weight="700" class="mono" fill="{teal}">37.7 MB RSS</text>
  </g>

  <!-- Active Build Rows -->
{rows_block}
</svg>
"""


def main() -> None:
    token = os.environ.get("GITHUB_TOKEN")
    open_prs = github_search_count(f"is:pr author:{USERNAME} is:open", token)
    merged_prs = github_search_count(f"is:pr author:{USERNAME} is:merged", token)

    if open_prs is None:
        open_prs = DEFAULT_OPEN_PRS
    if merged_prs is None:
        merged_prs = DEFAULT_MERGED_PRS

    updated_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    assets_dir = Path(__file__).resolve().parent.parent / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    for theme in ("dark", "light"):
        svg = render_tracker_svg(theme, open_prs, merged_prs, updated_utc)
        (assets_dir / f"tracker-{theme}.svg").write_text(svg, encoding="utf-8")

    print(f"Generated tracker SVGs: open_prs={open_prs}, merged_prs={merged_prs}, updated={updated_utc}")


if __name__ == "__main__":
    main()
