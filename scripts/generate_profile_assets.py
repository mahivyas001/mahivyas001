#!/usr/bin/env python3
"""
Custom GitHub Profile Asset Generator for Mahi Vyas (mahivyas001)
Inspired by Profile-README-Guide.pdf
Generates self-hosted, dual-themed SVG assets with real GitHub API data:
- assets/contributions-dark.svg & assets/contributions-light.svg (Animated diagonal wave)
- assets/stats-dark.svg & assets/stats-light.svg (Custom self-hosted stats card)
- assets/languages-dark.svg & assets/languages-light.svg (Honest repository language breakdown)
"""

import os
import sys
import json
import math
import subprocess
import urllib.request
from datetime import datetime

USERNAME = "mahivyas001"
OUTPUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets"))

def get_auth_token():
    """Retrieve auth token from environment or GitHub CLI."""
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        return token.strip()
    try:
        p = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True)
        if p.returncode == 0 and p.stdout.strip():
            return p.stdout.strip()
    except Exception:
        pass
    return None

def fetch_data():
    """Fetch contribution calendar, repos, and language data via GitHub APIs."""
    token = get_auth_token()
    headers = {"User-Agent": "MahiVyas-ProfileUpdater/1.0"}
    if token:
        headers["Authorization"] = f"bearer {token}"

    # 1. Fetch Contributions via GraphQL
    gql_query = """{
      user(login: "%s") {
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
                contributionLevel
              }
            }
          }
        }
      }
    }""" % USERNAME

    req = urllib.request.Request(
        "https://api.github.com/graphql",
        headers=headers,
        data=json.dumps({"query": gql_query}).encode("utf-8"),
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            gql_res = json.loads(resp.read().decode("utf-8"))
            cal = gql_res["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    except Exception as e:
        print(f"Warning: GraphQL query failed ({e}). Checking local fallback...")
        fallback_file = os.path.join(os.path.dirname(__file__), "calendar_cache.json")
        if os.path.exists(fallback_file):
            with open(fallback_file, "r") as f:
                cal = json.load(f)
        else:
            raise

    # 2. Fetch Repos & Languages via REST
    rest_url = f"https://api.github.com/users/{USERNAME}/repos?per_page=100"
    req_repos = urllib.request.Request(rest_url, headers=headers)
    repos = []
    try:
        with urllib.request.urlopen(req_repos, timeout=10) as resp:
            repos = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print(f"Warning: REST repos query failed ({e})")

    lang_totals = {}
    for r in repos:
        if r.get("fork"):
            continue
        lang_url = r.get("languages_url")
        if not lang_url:
            continue
        try:
            req_l = urllib.request.Request(lang_url, headers=headers)
            with urllib.request.urlopen(req_l, timeout=5) as resp:
                l_data = json.loads(resp.read().decode("utf-8"))
                for l_name, b_count in l_data.items():
                    lang_totals[l_name] = lang_totals.get(l_name, 0) + b_count
        except Exception:
            continue

    return cal, repos, lang_totals

def calculate_streaks(weeks):
    """Compute active streak and longest streak from calendar weeks."""
    days = [d for w in weeks for d in w["contributionDays"]]
    days.sort(key=lambda x: x["date"])

    max_streak = 0
    curr_streak = 0
    temp_streak = 0

    for d in days:
        if d["contributionCount"] > 0:
            temp_streak += 1
            if temp_streak > max_streak:
                max_streak = temp_streak
        else:
            temp_streak = 0

    # Current streak ending at the end of the list
    for d in reversed(days):
        if d["contributionCount"] > 0:
            curr_streak += 1
        else:
            break

    return curr_streak, max_streak

def render_contributions_svg(cal, curr_streak, is_dark=True):
    """Generate self-contained animated contribution grid SVG with diagonal wave."""
    weeks = cal["weeks"]
    total = cal["totalContributions"]

    if is_dark:
        bg_start, bg_end = "#2e3440", "#3b4252"
        border_col = "#7dd3fc"
        title_col = "#7dd3fc"
        sub_col = "#d8dee9"
        lbl_col = "#81a1c1"
        badge_bg = "#242933"
        badge_text = "#eceff4"
        colors = {
            "NONE": "#3b4252",
            "FIRST_QUARTILE": "#0369a1",
            "SECOND_QUARTILE": "#0284c7",
            "THIRD_QUARTILE": "#38bdf8",
            "FOURTH_QUARTILE": "#7dd3fc",
        }
        accent_glow = "#7dd3fc"
    else:
        bg_start, bg_end = "#ffffff", "#f8fafc"
        border_col = "#0284c7"
        title_col = "#0284c7"
        sub_col = "#475569"
        lbl_col = "#64748b"
        badge_bg = "#f1f5f9"
        badge_text = "#0f172a"
        colors = {
            "NONE": "#f1f5f9",
            "FIRST_QUARTILE": "#bae6fd",
            "SECOND_QUARTILE": "#38bdf8",
            "THIRD_QUARTILE": "#0284c7",
            "FOURTH_QUARTILE": "#0369a1",
        }
        accent_glow = "#0284c7"

    WIDTH = 840
    HEIGHT = 215
    GRID_X = 45
    GRID_Y = 62
    CELL_SIZE = 11
    CELL_GAP = 3
    STEP = CELL_SIZE + CELL_GAP

    # Month label positioning
    month_labels = []
    last_m = None
    last_col = -10
    for c_idx, w in enumerate(weeks):
        f_day = w["contributionDays"][0]
        m_name = datetime.strptime(f_day["date"], "%Y-%m-%d").strftime("%b")
        if m_name != last_m and (c_idx - last_col >= 3):
            month_labels.append((c_idx, m_name))
            last_m = m_name
            last_col = c_idx

    months_xml = "\n".join([
        f'    <text x="{GRID_X + c * STEP}" y="{GRID_Y - 8}" class="lbl">{m}</text>'
        for c, m in month_labels
    ])

    # Weekday labels
    weekdays_xml = f"""    <text x="{GRID_X - 10}" y="{GRID_Y + 1 * STEP + 8}" text-anchor="end" class="lbl">Mon</text>
    <text x="{GRID_X - 10}" y="{GRID_Y + 3 * STEP + 8}" text-anchor="end" class="lbl">Wed</text>
    <text x="{GRID_X - 10}" y="{GRID_Y + 5 * STEP + 8}" text-anchor="end" class="lbl">Fri</text>"""

    # Cells with diagonal wave delay: (col + row * 1.5) * 0.032s
    cells_xml = []
    for c_idx, w in enumerate(weeks):
        for r_idx, d in enumerate(w["contributionDays"]):
            cnt = d["contributionCount"]
            lvl = d["contributionLevel"]
            fill_c = colors.get(lvl, colors["NONE"])
            delay = round((c_idx + r_idx * 1.5) * 0.032, 3)
            x = GRID_X + c_idx * STEP
            y = GRID_Y + r_idx * STEP
            plural = "s" if cnt != 1 else ""
            tooltip = f"{cnt} contribution{plural} on {d['date']}"
            cells_xml.append(
                f'    <rect class="cell" x="{x}" y="{y}" width="{CELL_SIZE}" height="{CELL_SIZE}" '
                f'rx="2.5" fill="{fill_c}" style="animation-delay: {delay}s;">'
                f'<title>{tooltip}</title></rect>'
            )

    cells_str = "\n".join(cells_xml)
    legend_x = WIDTH - 200
    legend_y = HEIGHT - 20

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="100%" height="auto">
  <defs>
    <linearGradient id="bg-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg_start}" />
      <stop offset="100%" stop-color="{bg_end}" />
    </linearGradient>
  </defs>

  <style>
    .card {{
      fill: url(#bg-grad);
      stroke: {border_col};
      stroke-width: 1.2;
      rx: 10px;
    }}
    .title {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
      font-size: 15px;
      font-weight: 700;
      fill: {title_col};
    }}
    .sub {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
      font-size: 12px;
      font-weight: 500;
      fill: {sub_col};
    }}
    .lbl {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
      font-size: 10px;
      font-weight: 500;
      fill: {lbl_col};
    }}
    .badge-txt {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
      font-size: 11px;
      font-weight: 600;
      fill: {badge_text};
    }}
    .cell {{
      transform-box: fill-box;
      transform-origin: center;
      animation: wave 6.5s ease-in-out infinite;
      cursor: pointer;
    }}
    .cell:hover {{
      stroke: #ffffff;
      stroke-width: 1.5;
      transform: scale(1.3);
    }}
    @keyframes wave {{
      0%, 10% {{
        opacity: 0.15;
        transform: scale(0.35);
      }}
      30% {{
        opacity: 1;
        transform: scale(1.18);
        filter: drop-shadow(0 0 3px {accent_glow});
      }}
      40%, 88% {{
        opacity: 1;
        transform: scale(1);
        filter: none;
      }}
      94%, 100% {{
        opacity: 0.15;
        transform: scale(0.35);
      }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .cell {{
        animation: none !important;
        opacity: 1 !important;
        transform: none !important;
      }}
    }}
  </style>

  <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" class="card" />

  <!-- Header -->
  <g transform="translate(24, 20)">
    <svg width="18" height="18" viewBox="0 0 16 16" fill="{title_col}">
      <path d="M10.5 8a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0Zm.93-1a3.501 3.501 0 0 0-6.86 0H1.75a.75.75 0 0 0 0 1.5h2.82a3.501 3.501 0 0 0 6.86 0h2.82a.75.75 0 0 0 0-1.5h-2.82Z"/>
    </svg>
    <text x="26" y="14" class="title">GitHub Contributions</text>
    <text x="200" y="14" class="sub">• {total} contributions in the last year</text>
  </g>

  <!-- Streak Pill -->
  <g transform="translate({WIDTH - 170}, 18)">
    <rect width="146" height="24" rx="12" fill="{badge_bg}" stroke="{border_col}" stroke-width="1" />
    <text x="73" y="16" text-anchor="middle" class="badge-txt">🔥 {curr_streak}-Day Streak Active</text>
  </g>

  <!-- Labels & Grid -->
{months_xml}
{weekdays_xml}

  <g id="grid">
{cells_str}
  </g>

  <!-- Legend -->
  <g transform="translate({legend_x}, {legend_y})">
    <text x="-8" y="9" text-anchor="end" class="lbl">Less</text>
    <rect x="0" y="0" width="10" height="10" rx="2" fill="{colors['NONE']}" />
    <rect x="14" y="0" width="10" height="10" rx="2" fill="{colors['FIRST_QUARTILE']}" />
    <rect x="28" y="0" width="10" height="10" rx="2" fill="{colors['SECOND_QUARTILE']}" />
    <rect x="42" y="0" width="10" height="10" rx="2" fill="{colors['THIRD_QUARTILE']}" />
    <rect x="56" y="0" width="10" height="10" rx="2" fill="{colors['FOURTH_QUARTILE']}" />
    <text x="74" y="9" class="lbl">More</text>
  </g>
</svg>"""

def render_stats_svg(total_contribs, curr_streak, max_streak, repo_count, is_dark=True):
    """Generate self-contained custom GitHub statistics card."""
    if is_dark:
        bg_start, bg_end = "#2e3440", "#3b4252"
        border_col = "#7dd3fc"
        title_col = "#7dd3fc"
        text_main = "#eceff4"
        text_sub = "#81a1c1"
        tile_bg = "#242933"
        accent_col = "#7dd3fc"
    else:
        bg_start, bg_end = "#ffffff", "#f8fafc"
        border_col = "#0284c7"
        title_col = "#0284c7"
        text_main = "#0f172a"
        text_sub = "#64748b"
        tile_bg = "#f1f5f9"
        accent_col = "#0284c7"

    WIDTH = 410
    HEIGHT = 200

    items = [
        ("Total Contributions", f"{total_contribs}", "Past 12 months"),
        ("Public Repositories", f"{repo_count}", "Active codebases"),
        ("Current Streak", f"{curr_streak} Days", "Consecutive days active"),
        ("Longest Streak", f"{max_streak} Days", "Personal best record"),
    ]

    tiles_xml = []
    positions = [(20, 60), (210, 60), (20, 125), (210, 125)]
    for idx, (label, val, sub) in enumerate(items):
        tx, ty = positions[idx]
        tiles_xml.append(f"""    <g transform="translate({tx}, {ty})">
      <rect width="180" height="55" rx="8" fill="{tile_bg}" />
      <text x="14" y="24" class="stat-val">{val}</text>
      <text x="14" y="42" class="stat-lbl">{label}</text>
    </g>""")

    tiles_str = "\n".join(tiles_xml)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="100%" height="auto">
  <defs>
    <linearGradient id="bg-grad-stats" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg_start}" />
      <stop offset="100%" stop-color="{bg_end}" />
    </linearGradient>
  </defs>

  <style>
    .card {{
      fill: url(#bg-grad-stats);
      stroke: {border_col};
      stroke-width: 1.2;
      rx: 10px;
    }}
    .title {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
      font-size: 15px;
      font-weight: 700;
      fill: {title_col};
    }}
    .stat-val {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
      font-size: 18px;
      font-weight: 700;
      fill: {accent_col};
    }}
    .stat-lbl {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
      font-size: 11px;
      font-weight: 500;
      fill: {text_sub};
    }}
  </style>

  <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" class="card" />

  <!-- Header -->
  <g transform="translate(20, 24)">
    <svg width="18" height="18" viewBox="0 0 16 16" fill="{title_col}">
      <path d="M8 0a8 8 0 1 0 0 16A8 8 0 0 0 8 0ZM1.5 8a6.5 6.5 0 1 1 13 0 6.5 6.5 0 0 1-13 0Zm7-4.75a.75.75 0 0 0-1.5 0v5c0 .2.08.39.22.53l3 3a.75.75 0 0 0 1.06-1.06L8.5 7.94V3.25Z"/>
    </svg>
    <text x="26" y="14" class="title">Activity Statistics</text>
  </g>

{tiles_str}
</svg>"""

def render_languages_svg(lang_totals, is_dark=True):
    """Generate self-contained honest language distribution card."""
    if is_dark:
        bg_start, bg_end = "#2e3440", "#3b4252"
        border_col = "#7dd3fc"
        title_col = "#7dd3fc"
        text_main = "#eceff4"
        text_sub = "#81a1c1"
        bar_bg = "#242933"
    else:
        bg_start, bg_end = "#ffffff", "#f8fafc"
        border_col = "#0284c7"
        title_col = "#0284c7"
        text_main = "#0f172a"
        text_sub = "#64748b"
        bar_bg = "#e2e8f0"

    LANG_COLORS = {
        "Python": "#3572A5",
        "TypeScript": "#3178C6",
        "JavaScript": "#F7DF1E",
        "Java": "#B07219",
        "CSS": "#563D7C",
        "HTML": "#E34C26",
        "PLpgSQL": "#336791",
    }

    WIDTH = 410
    HEIGHT = 200

    total_bytes = sum(lang_totals.values()) if lang_totals else 1
    top_langs = sorted(lang_totals.items(), key=lambda x: x[1], reverse=True)[:4]

    other_bytes = total_bytes - sum(b for _, b in top_langs)
    if other_bytes > 0:
        top_langs.append(("Others", other_bytes))

    rows_xml = []
    y_start = 62
    y_gap = 26

    for idx, (lang_name, b_count) in enumerate(top_langs):
        pct = (b_count / total_bytes) * 100
        pct_str = f"{pct:.1f}%"
        color = LANG_COLORS.get(lang_name, "#7dd3fc" if is_dark else "#0284c7")
        bar_w = int((pct / 100) * 190)
        y = y_start + idx * y_gap

        rows_xml.append(f"""    <g transform="translate(20, {y})">
      <circle cx="5" cy="5" r="4.5" fill="{color}" />
      <text x="16" y="9" class="lang-name">{lang_name}</text>
      <text x="140" y="9" text-anchor="end" class="lang-pct">{pct_str}</text>
      <rect x="150" y="2" width="220" height="8" rx="4" fill="{bar_bg}" />
      <rect x="150" y="2" width="{max(bar_w, 4)}" height="8" rx="4" fill="{color}" />
    </g>""")

    rows_str = "\n".join(rows_xml)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="100%" height="auto">
  <defs>
    <linearGradient id="bg-grad-lang" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg_start}" />
      <stop offset="100%" stop-color="{bg_end}" />
    </linearGradient>
  </defs>

  <style>
    .card {{
      fill: url(#bg-grad-lang);
      stroke: {border_col};
      stroke-width: 1.2;
      rx: 10px;
    }}
    .title {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
      font-size: 15px;
      font-weight: 700;
      fill: {title_col};
    }}
    .lang-name {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
      font-size: 12px;
      font-weight: 600;
      fill: {text_main};
    }}
    .lang-pct {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
      font-size: 11px;
      font-weight: 500;
      fill: {text_sub};
    }}
  </style>

  <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" class="card" />

  <!-- Header -->
  <g transform="translate(20, 24)">
    <svg width="18" height="18" viewBox="0 0 16 16" fill="{title_col}">
      <path d="M5.05 4.05a.75.75 0 1 1 1.06 1.06L2.31 8.9l3.8 3.79a.75.75 0 1 1-1.06 1.06l-4.33-4.32a.75.75 0 0 1 0-1.06l4.33-4.32Zm5.9 0a.75.75 0 0 1 1.06 0l4.33 4.32a.75.75 0 0 1 0 1.06l-4.33 4.32a.75.75 0 0 1-1.06-1.06l3.8-3.79-3.8-3.79a.75.75 0 0 1 0-1.06Z"/>
    </svg>
    <text x="26" y="14" class="title">Languages by Volume</text>
  </g>

{rows_str}
</svg>"""

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print("Fetching real GitHub data for mahivyas001...")
    cal, repos, lang_totals = fetch_data()
    curr_streak, max_streak = calculate_streaks(cal["weeks"])
    total_contribs = cal["totalContributions"]
    repo_count = len([r for r in repos if not r.get("fork")])

    print(f"Stats: {total_contribs} contributions, {repo_count} repos, {curr_streak}d current streak, {max_streak}d max streak")

    # Render Dark & Light SVGs
    print("Generating assets...")
    assets = [
        ("contributions-dark.svg", render_contributions_svg(cal, curr_streak, is_dark=True)),
        ("contributions-light.svg", render_contributions_svg(cal, curr_streak, is_dark=False)),
        ("stats-dark.svg", render_stats_svg(total_contribs, curr_streak, max_streak, repo_count, is_dark=True)),
        ("stats-light.svg", render_stats_svg(total_contribs, curr_streak, max_streak, repo_count, is_dark=False)),
        ("languages-dark.svg", render_languages_svg(lang_totals, is_dark=True)),
        ("languages-light.svg", render_languages_svg(lang_totals, is_dark=False)),
    ]

    for fname, svg_content in assets:
        path = os.path.join(OUTPUT_DIR, fname)
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg_content)
        print(f"  [OK] Saved {fname} ({len(svg_content):,} bytes)")

    print("All profile assets generated successfully!")

if __name__ == "__main__":
    main()
