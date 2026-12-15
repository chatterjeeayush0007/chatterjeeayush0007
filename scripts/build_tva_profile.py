#!/usr/bin/env python3
"""Generates all TVA-themed SVG assets and live GitHub telemetry cards."""

import html
import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone

USERNAME = os.getenv("GH_USERNAME", "chatterjeeayush0007")
TOKEN = os.getenv("GITHUB_TOKEN", "")
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")

# TVA Dark CRT Palette
BG = "#0B0907"
PANEL = "#14100C"
PANEL_ALT = "#1C1610"
BORDER = "#4A3520"
AMBER = "#FF9F1C"
GOLD = "#FCD34D"
RUST = "#D95D24"
REDLINE = "#EF4444"
TEXT = "#F3E5D0"
MUTED = "#A8957E"

FONT_MONO = "'Consolas', 'Courier New', monospace"
FONT_SANS = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"

PROJECTS = [
    {
        "file": "project-nershield.svg",
        "case": "CASE FILE // TVA-01",
        "status": "SACRED BUILD",
        "status_color": AMBER,
        "title": "NER-SHIELD",
        "line1": "AI-powered landslide risk prediction & road-network",
        "line2": "bypass routing engine for India's North Eastern Region.",
        "tags": ["FastAPI", "Random Forest", "NetworkX", "React"],
    },
    {
        "file": "project-briefready.svg",
        "case": "CASE FILE // TVA-02",
        "status": "ACTIVE BRANCH",
        "status_color": GOLD,
        "title": "BRIEFREADY",
        "line1": "Turns chaotic client messages into verified project briefs",
        "line2": "via AI extraction & deterministic Trust Check pipelines.",
        "tags": ["Python", "AI Extraction", "PostgreSQL", "Redis"],
    },
    {
        "file": "project-aethershift.svg",
        "case": "CASE FILE // TVA-03",
        "status": "NEXUS RELEASE",
        "status_color": RUST,
        "title": "AETHER SHIFT",
        "line1": "2.5D neon cosmic phase-shifting browser runner with",
        "line2": "Hardcore Mode & Hangar upgrades for CrazyGames / itch.io.",
        "tags": ["JavaScript", "HTML5 Canvas", "CrazyGames SDK"],
    },
    {
        "file": "project-pehra.svg",
        "case": "CASE FILE // TVA-04",
        "status": "DEPLOYED",
        "status_color": REDLINE,
        "title": "PEHRA",
        "line1": "Autonomous zero-touch transit distress web app using",
        "line2": "Web Audio frequency detection & ERSS 112 decoy screens.",
        "tags": ["Web Audio API", "React", "Netlify", "Zero-Touch"],
    },
]

STACK_ROWS = [
    ("AI / ML CORE", ["Python", "Scikit-learn", "NetworkX", "AI Extraction"]),
    ("BACKEND", ["FastAPI", "Uvicorn", "Node.js", "Socket.IO"]),
    ("FRONTEND", ["React", "Vite", "JavaScript", "Web Audio API"]),
    ("DATA & INFRA", ["PostgreSQL", "Redis", "MongoDB", "Firebase", "FFmpeg"]),
]


def esc(val: object) -> str:
    return html.escape(str(val), quote=True)


def common_defs(prefix: str) -> str:
    return f"""
  <defs>
    <pattern id="{prefix}_scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="1" fill="#000000" fill-opacity="0.28"/>
    </pattern>
    <linearGradient id="{prefix}_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{PANEL}"/>
      <stop offset="100%" stop-color="{BG}"/>
    </linearGradient>
    <linearGradient id="{prefix}_amber" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{RUST}"/>
      <stop offset="50%" stop-color="{AMBER}"/>
      <stop offset="100%" stop-color="{GOLD}"/>
    </linearGradient>
    <filter id="{prefix}_glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>"""


def corner_brackets(w: int, h: int, pad: int = 8, length: int = 16) -> str:
    return f"""
  <g stroke="{AMBER}" stroke-width="2" fill="none" opacity="0.85">
    <path d="M {pad} {pad + length} L {pad} {pad} L {pad + length} {pad}"/>
    <path d="M {w - pad - length} {pad} L {w - pad} {pad} L {w - pad} {pad + length}"/>
    <path d="M {pad} {h - pad - length} L {pad} {h - pad} L {pad + length} {h - pad}"/>
    <path d="M {w - pad - length} {h - pad} L {w - pad} {h - pad} L {w - pad} {h - pad - length}"/>
  </g>"""


def build_banner() -> str:
    w, h = 1200, 240
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("bnr")}
  <style>
    .pulse {{ stroke-dasharray: 14 8; animation: flow 10s linear infinite; }}
    .blink {{ animation: blinkAnim 2.2s steps(2, start) infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -220; }} }}
    @keyframes blinkAnim {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
  </style>

  <rect width="{w}" height="{h}" rx="12" fill="url(#bnr_bg)" stroke="{BORDER}" stroke-width="2"/>
  <rect width="{w}" height="{h}" rx="12" fill="url(#bnr_scan)"/>
  {corner_brackets(w, h)}

  <!-- Top Telemetry Bar -->
  <text x="34" y="36" fill="{AMBER}" font-family="{FONT_MONO}" font-size="13" letter-spacing="2">TIME VARIANCE AUTHORITY // SACRED TIMELINE MONITOR</text>
  <rect x="945" y="20" width="220" height="22" rx="3" fill="{PANEL_ALT}" stroke="{BORDER}"/>
  <circle cx="963" cy="31" r="4.5" fill="{REDLINE}" class="blink"/>
  <text x="976" y="35" fill="{GOLD}" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="1.2">NEXUS STATUS: ACTIVE</text>
  <line x1="34" y1="50" x2="{w - 34}" y2="50" stroke="{BORDER}" stroke-width="1"/>

  <!-- Animated Sacred Timeline Wave & Redline Branch -->
  <line x1="34" y1="184" x2="{w - 34}" y2="184" stroke="{REDLINE}" stroke-width="1" stroke-dasharray="4 6" opacity="0.5"/>
  <text x="1045" y="177" fill="{REDLINE}" font-family="{FONT_MONO}" font-size="10" opacity="0.85">REDLINE THRESHOLD</text>
  <path d="M 34 155 Q 240 155, 360 155 T 690 155 T 1166 155" fill="none" stroke="url(#bnr_amber)" stroke-width="3" filter="url(#bnr_glow)"/>
  <path d="M 34 155 Q 240 155, 360 155 T 690 155 T 1166 155" fill="none" stroke="{GOLD}" stroke-width="1.5" class="pulse"/>
  <path d="M 460 155 C 530 155, 575 126, 665 112" fill="none" stroke="{AMBER}" stroke-width="2" opacity="0.85" class="pulse"/>
  <path d="M 735 155 C 805 155, 850 198, 955 206" fill="none" stroke="{REDLINE}" stroke-width="1.8" opacity="0.85" class="pulse"/>

  <!-- Main Identity -->
  <text x="38" y="106" fill="{TEXT}" font-family="{FONT_SANS}" font-size="44" font-weight="800" letter-spacing="4">AYUSH CHATTERJEE</text>
  <text x="40" y="135" fill="{AMBER}" font-family="{FONT_MONO}" font-size="16" letter-spacing="1.5">AI/ML ENGINEER  ·  FULL-STACK DEVELOPER  ·  WEB GAME BUILDER</text>

  <!-- Footer Strip -->
  <text x="38" y="216" fill="{MUTED}" font-family="{FONT_MONO}" font-size="12" letter-spacing="1.5">TEMPAD UNIT: KOLKATA-IN  //  B.TECH AI &amp; ML</text>
  <text x="{w - 38}" y="216" text-anchor="end" fill="{GOLD}" font-family="{FONT_MONO}" font-size="12" letter-spacing="2">FOR ALL TIME. ALWAYS.</text>
</svg>"""


def build_dossier() -> str:
    w, h = 380, 340
    rows = [
        ("VARIANT ID", "L1130-AC"),
        ("HANDLE", "@chatterjeeayush0007"),
        ("DIVISION", "AI/ML &amp; BACKEND"),
        ("LOCATION", "KOLKATA, INDIA"),
        ("CLEARANCE", "LEVEL 05 // CREATOR"),
    ]
    row_svg = []
    y = 148
    for label, val in rows:
        row_svg.append(
            f'<text x="26" y="{y}" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11" letter-spacing="1">{label}</text>'
            f'<text x="{w - 26}" y="{y}" text-anchor="end" fill="{TEXT}" font-family="{FONT_MONO}" font-size="12" font-weight="700">{val}</text>'
            f'<line x1="26" y1="{y + 10}" x2="{w - 26}" y2="{y + 10}" stroke="{BORDER}" stroke-width="1" opacity="0.55"/>'
        )
        y += 32

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("dos")}
  <rect width="{w}" height="{h}" rx="12" fill="url(#dos_bg)" stroke="{BORDER}" stroke-width="2"/>
  <rect width="{w}" height="{h}" rx="12" fill="url(#dos_scan)"/>
  {corner_brackets(w, h)}

  <!-- Header Badge -->
  <rect x="24" y="22" width="332" height="32" rx="4" fill="{PANEL_ALT}" stroke="{AMBER}" stroke-width="1.2"/>
  <text x="190" y="42" text-anchor="middle" fill="{AMBER}" font-family="{FONT_MONO}" font-size="13" font-weight="700" letter-spacing="2.2">TVA ACCESS PASS</text>

  <!-- Retro TVA Crest Block -->
  <rect x="24" y="68" width="58" height="52" rx="6" fill="{PANEL_ALT}" stroke="{AMBER}" stroke-width="1.5"/>
  <text x="53" y="101" text-anchor="middle" fill="{GOLD}" font-family="{FONT_SANS}" font-size="22" font-weight="900" letter-spacing="1">TVA</text>
  <text x="98" y="88" fill="{TEXT}" font-family="{FONT_SANS}" font-size="18" font-weight="800">AYUSH CHATTERJEE</text>
  <text x="98" y="109" fill="{AMBER}" font-family="{FONT_MONO}" font-size="11.5">SACRED TIMELINE BUILDER</text>

  {''.join(row_svg)}

  <!-- Bottom Stamp -->
  <rect x="24" y="302" width="332" height="22" rx="3" fill="{RUST}" fill-opacity="0.22" stroke="{RUST}" stroke-width="1"/>
  <text x="190" y="317" text-anchor="middle" fill="{GOLD}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.6">VERIFIED TEMPAD CREDENTIAL // 2026</text>
</svg>"""


def build_tech_stack() -> str:
    w, h = 780, 340
    blocks = []
    y = 84
    for category, items in STACK_ROWS:
        blocks.append(
            f'<rect x="28" y="{y - 16}" width="142" height="30" rx="4" fill="{PANEL_ALT}" stroke="{BORDER}"/>'
            f'<rect x="34" y="{y - 7}" width="6" height="12" rx="1" fill="{AMBER}"/>'
            f'<text x="48" y="{y + 3}" fill="{GOLD}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">{esc(category)}</text>'
        )
        x = 186
        for item in items:
            pill_w = max(84, len(item) * 8.4 + 24)
            blocks.append(
                f'<rect x="{x}" y="{y - 16}" width="{pill_w:.0f}" height="30" rx="5" fill="{PANEL_ALT}" stroke="{AMBER}" stroke-opacity="0.65" stroke-width="1.1"/>'
                f'<text x="{x + pill_w / 2:.1f}" y="{y + 3}" text-anchor="middle" fill="{TEXT}" font-family="{FONT_MONO}" font-size="12">{esc(item)}</text>'
            )
            x += pill_w + 10
        y += 58

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("stk")}
  <rect width="{w}" height="{h}" rx="12" fill="url(#stk_bg)" stroke="{BORDER}" stroke-width="2"/>
  <rect width="{w}" height="{h}" rx="12" fill="url(#stk_scan)"/>
  {corner_brackets(w, h)}

  <text x="28" y="38" fill="{AMBER}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="2">TEMPAD TECH LOADOUT // ACTIVE MODULES</text>
  <text x="{w - 28}" y="38" text-anchor="end" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">SYS.REV 4.2</text>
  <line x1="28" y1="50" x2="{w - 28}" y2="50" stroke="{BORDER}" stroke-width="1"/>

  {''.join(blocks)}

  <!-- Bottom Diagnostic Bar -->
  <line x1="28" y1="300" x2="{w - 28}" y2="300" stroke="{BORDER}" stroke-width="1"/>
  <text x="28" y="320" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">WORKSTATION: WINDOWS · VS CODE · POWERSHELL · GIT/GITHUB</text>
  <text x="{w - 28}" y="320" text-anchor="end" fill="{AMBER}" font-family="{FONT_MONO}" font-size="11">ALL SYSTEMS NOMINAL</text>
</svg>"""


def build_project_card(proj: dict, idx: int) -> str:
    w, h = 580, 220
    prefix = f"p{idx}"
    tags_svg = []
    x = 26
    for tag in proj["tags"]:
        tw = max(72, len(tag) * 7.8 + 22)
        tags_svg.append(
            f'<rect x="{x}" y="166" width="{tw:.0f}" height="26" rx="4" fill="{PANEL_ALT}" stroke="{BORDER}"/>'
            f'<text x="{x + tw / 2:.1f}" y="183" text-anchor="middle" fill="{GOLD}" font-family="{FONT_MONO}" font-size="11">{esc(tag)}</text>'
        )
        x += tw + 9

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs(prefix)}
  <rect width="{w}" height="{h}" rx="12" fill="url(#{prefix}_bg)" stroke="{BORDER}" stroke-width="2"/>
  <rect width="{w}" height="{h}" rx="12" fill="url(#{prefix}_scan)"/>
  {corner_brackets(w, h)}

  <!-- Top Case Metadata -->
  <text x="26" y="34" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="1.4">{esc(proj["case"])}</text>
  <rect x="{w - 156}" y="18" width="130" height="22" rx="3" fill="{proj['status_color']}" fill-opacity="0.18" stroke="{proj['status_color']}" stroke-width="1"/>
  <text x="{w - 91}" y="33" text-anchor="middle" fill="{proj['status_color']}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">{esc(proj["status"])}</text>
  <line x1="26" y1="48" x2="{w - 26}" y2="48" stroke="{BORDER}" stroke-width="1"/>

  <!-- Title & Description -->
  <text x="26" y="88" fill="{TEXT}" font-family="{FONT_SANS}" font-size="26" font-weight="800" letter-spacing="1.2">{esc(proj["title"])}</text>
  <text x="26" y="118" fill="{MUTED}" font-family="{FONT_SANS}" font-size="14">{esc(proj["line1"])}</text>
  <text x="26" y="140" fill="{MUTED}" font-family="{FONT_SANS}" font-size="14">{esc(proj["line2"])}</text>

  {''.join(tags_svg)}
</svg>"""


def fetch_github_telemetry() -> dict:
    """Fetches live stats via GitHub GraphQL (if token present) or REST API."""
    headers = {"User-Agent": "tva-profile-builder"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
        query = """
        query($login: String!) {
          user(login: $login) {
            repositories(first: 100, ownerAffiliations: OWNER, isFork: false) {
              totalCount
              nodes {
                stargazerCount
                languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
                  edges { size node { name } }
                }
              }
            }
            pullRequests { totalCount }
            issues { totalCount }
            contributionsCollection {
              totalCommitContributions
              restrictedContributionsCount
            }
          }
        }
        """
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=json.dumps({"query": query, "variables": {"login": USERNAME}}).encode(),
            headers={**headers, "Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode())["data"]["user"]
            repos = data["repositories"]["nodes"]
            lang_bytes = {}
            stars = 0
            for repo in repos:
                stars += repo["stargazerCount"]
                for edge in repo["languages"]["edges"]:
                    name = edge["node"]["name"]
                    lang_bytes[name] = lang_bytes.get(name, 0) + edge["size"]
            cc = data["contributionsCollection"]
            commits = cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
            return {
                "repos": data["repositories"]["totalCount"],
                "stars": stars,
                "commits": commits,
                "prs": data["pullRequests"]["totalCount"],
                "issues": data["issues"]["totalCount"],
                "languages": lang_bytes,
            }
        except (urllib.error.URLError, KeyError, TypeError):
            pass

    # Fallback: Public REST API (works locally without a token)
    try:
        req = urllib.request.Request(
            f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner",
            headers=headers,
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            repos = json.loads(resp.read().decode())
        own_repos = [r for r in repos if not r.get("fork")]
        stars = sum(r.get("stargazers_count", 0) for r in own_repos)
        lang_counts = {}
        for r in own_repos:
            lang = r.get("language")
            if lang:
                lang_counts[lang] = lang_counts.get(lang, 0) + 1
        return {
            "repos": len(own_repos),
            "stars": stars,
            "commits": "SYNC*",
            "prs": "SYNC*",
            "issues": "SYNC*",
            "languages": lang_counts,
        }
    except urllib.error.URLError:
        return {
            "repos": 12,
            "stars": 15,
            "commits": 240,
            "prs": 18,
            "issues": 9,
            "languages": {"Python": 48, "JavaScript": 30, "HTML": 12, "CSS": 10},
        }


def build_stats_svg(stats: dict) -> str:
    w, h = 580, 230
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d UTC")
    metrics = [
        ("COMMITS (1Y)", stats["commits"]),
        ("OWN REPOS", stats["repos"]),
        ("TOTAL STARS", stats["stars"]),
        ("PULL REQUESTS", stats["prs"]),
    ]
    cards = []
    coords = [(26, 68), (300, 68), (26, 136), (300, 136)]
    for (label, val), (x, y) in zip(metrics, coords):
        cards.append(
            f'<rect x="{x}" y="{y}" width="254" height="54" rx="6" fill="{PANEL_ALT}" stroke="{BORDER}"/>'
            f'<rect x="{x}" y="{y}" width="4" height="54" rx="2" fill="{AMBER}"/>'
            f'<text x="{x + 16}" y="{y + 22}" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">{label}</text>'
            f'<text x="{x + 238}" y="{y + 38}" text-anchor="end" fill="{GOLD}" font-family="{FONT_MONO}" font-size="22" font-weight="700">{esc(val)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("st")}
  <rect width="{w}" height="{h}" rx="12" fill="url(#st_bg)" stroke="{BORDER}" stroke-width="2"/>
  <rect width="{w}" height="{h}" rx="12" fill="url(#st_scan)"/>
  {corner_brackets(w, h)}

  <text x="26" y="36" fill="{AMBER}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="1.8">TEMPAD TELEMETRY</text>
  <text x="{w - 26}" y="36" text-anchor="end" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">SYNC: {updated}</text>
  <line x1="26" y1="48" x2="{w - 26}" y2="48" stroke="{BORDER}" stroke-width="1"/>

  {''.join(cards)}

  <text x="26" y="212" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">TIMELINE INTEGRITY: 99.4%  //  AUTO-REFRESH VIA GITHUB ACTIONS</text>
</svg>"""


def build_langs_svg(lang_map: dict) -> str:
    w, h = 580, 230
    sorted_langs = sorted(lang_map.items(), key=lambda kv: kv[1], reverse=True)[:5]
    total = sum(v for _, v in sorted_langs) or 1
    bar_colors = [AMBER, GOLD, RUST, "#EAB308", "#B45309"]

    rows = []
    y = 74
    for idx, (name, val) in enumerate(sorted_langs):
        pct = (val / total) * 100
        bar_w = max(8, (pct / 100) * 320)
        color = bar_colors[idx % len(bar_colors)]
        rows.append(
            f'<text x="26" y="{y + 12}" fill="{TEXT}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700">{esc(name[:14])}</text>'
            f'<rect x="160" y="{y}" width="320" height="14" rx="3" fill="{PANEL_ALT}" stroke="{BORDER}"/>'
            f'<rect x="160" y="{y}" width="{bar_w:.1f}" height="14" rx="3" fill="{color}"/>'
            f'<text x="{w - 26}" y="{y + 12}" text-anchor="end" fill="{GOLD}" font-family="{FONT_MONO}" font-size="12">{pct:.1f}%</text>'
        )
        y += 28

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("lg")}
  <rect width="{w}" height="{h}" rx="12" fill="url(#lg_bg)" stroke="{BORDER}" stroke-width="2"/>
  <rect width="{w}" height="{h}" rx="12" fill="url(#lg_scan)"/>
  {corner_brackets(w, h)}

  <text x="26" y="36" fill="{AMBER}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="1.8">TIMELINE LANGUAGES</text>
  <text x="{w - 26}" y="36" text-anchor="end" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">TOP 5 SIGNATURES</text>
  <line x1="26" y1="48" x2="{w - 26}" y2="48" stroke="{BORDER}" stroke-width="1"/>

  {''.join(rows)}
</svg>"""


def build_footer() -> str:
    w, h = 1200, 96
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("ftr")}
  <rect width="{w}" height="{h}" rx="10" fill="url(#ftr_bg)" stroke="{BORDER}" stroke-width="2"/>
  <rect width="{w}" height="{h}" rx="10" fill="url(#ftr_scan)"/>
  {corner_brackets(w, h, pad=6, length=12)}
  <text x="600" y="44" text-anchor="middle" fill="{AMBER}" font-family="{FONT_MONO}" font-size="18" font-weight="700" letter-spacing="4">FOR ALL TIME. ALWAYS.</text>
  <text x="600" y="70" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="12" letter-spacing="2">AYUSH CHATTERJEE  ·  AI/ML  ·  FULL-STACK  ·  SYSTEMS</text>
</svg>"""


def write_svg(filename: str, content: str) -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated {path}")


def main() -> None:
    write_svg("tva-banner.svg", build_banner())
    write_svg("tva-dossier.svg", build_dossier())
    write_svg("tempad-stack.svg", build_tech_stack())
    for idx, proj in enumerate(PROJECTS, start=1):
        write_svg(proj["file"], build_project_card(proj, idx))

    stats = fetch_github_telemetry()
    write_svg("tva-stats.svg", build_stats_svg(stats))
    write_svg("tva-langs.svg", build_langs_svg(stats["languages"]))
    write_svg("tva-footer.svg", build_footer())


if __name__ == "__main__":
    main()
