#!/usr/bin/env python3
"""Generates translucent or deep orange-gridded TVA Employee Card, Loki, Miss Minutes & AYUSH Snake SVGs."""

import html
import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone

USERNAME = os.getenv("GH_USERNAME", "chatterjeeayush0007")
TOKEN = os.getenv("GITHUB_TOKEN", "")
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

# Switch between "translucent" (more transparent glass) and "deep" (deeper burnt amber)
PANEL_MODE = "translucent"

OPACITY_PRESETS = {
    "translucent": {
        "top": "0.42",
        "mid": "0.35",
        "bot": "0.50",
        "inset": "0.62",
        "subgrid": "0.34",
        "grid": "0.38",
    },
    "deep": {
        "top": "0.86",
        "mid": "0.80",
        "bot": "0.92",
        "inset": "0.80",
        "subgrid": "0.24",
        "grid": "0.28",
    },
}
OP = OPACITY_PRESETS[PANEL_MODE]

# Translucent Tangerine-Orange Grid & Loki Emerald Palette
PANEL_TOP = "#EA580C"
PANEL_MID = "#B43E09"
PANEL_BOT = "#451604"
PANEL_INSET = "#1A0802"
BORDER = "#FB923C"
BORDER_DIM = "#9A3412"
TVA_ORANGE = "#FF7A1A"
TVA_GOLD = "#FDE047"
TVA_AMBER = "#FDBA74"
TVA_RUST = "#7C2D12"
LOKI_GREEN = "#10B981"
LOKI_GLOW = "#34D399"
REDLINE = "#FCA5A5"
REDLINE_DOT = "#EF4444"
CREAM = "#FFF8EE"
MUTED = "#FED7AA"

FONT_MONO = "'Consolas', 'Courier New', monospace"
FONT_SANS = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"

PROJECTS = [
    {
        "file": "project-nershield.svg",
        "case": "CASE FILE // TVA-01",
        "status": "SACRED BUILD",
        "status_color": TVA_GOLD,
        "title": "NER-SHIELD",
        "line1": "AI landslide risk prediction & road-network",
        "line2": "bypass routing for India's North East.",
        "spec_k1": "ENGINE",
        "spec_v1": "RF + GRAPH",
        "spec_k2": "SECTOR",
        "spec_v2": "NE-INDIA",
        "tags": ["FastAPI", "Random Forest", "NetworkX", "React"],
    },
    {
        "file": "project-briefready.svg",
        "case": "CASE FILE // TVA-02",
        "status": "COLLAB BUILD",
        "status_color": TVA_AMBER,
        "title": "BRIEFREADY",
        "line1": "Backend & Trust Check turning vague client",
        "line2": "messages into briefs (Collab w/ @sayanm24).",
        "spec_k1": "PIPELINE",
        "spec_v1": "LLM + RULES",
        "spec_k2": "STORAGE",
        "spec_v2": "PG + REDIS",
        "tags": ["Python", "AI Extraction", "PostgreSQL", "Redis"],
    },
    {
        "file": "project-vibesync.svg",
        "case": "CASE FILE // TVA-03",
        "status": "VARIANT NEXUS",
        "status_color": LOKI_GLOW,
        "title": "VIBESYNC",
        "line1": "Browser virtual DJ mixer with dual audio",
        "line2": "routing, YouTube audio & AI mood picks.",
        "spec_k1": "ROUTING",
        "spec_v1": "DUAL-DECK",
        "spec_k2": "SYNTH",
        "spec_v2": "WEB AUDIO",
        "tags": ["Web Audio API", "YouTube Audio", "React", "AI Mood"],
    },
    {
        "file": "project-pehra.svg",
        "case": "CASE FILE // TVA-04",
        "status": "DEPLOYED",
        "status_color": REDLINE,
        "title": "PEHRA",
        "line1": "Zero-touch transit distress web app with",
        "line2": "Web Audio detection & ERSS 112 decoy UI.",
        "spec_k1": "TRIGGER",
        "spec_v1": "0-TOUCH",
        "spec_k2": "PROTOCOL",
        "spec_v2": "ERSS-112",
        "tags": ["Web Audio API", "React", "Netlify", "Zero-Touch"],
    },
]

STACK_ROWS = [
    ("AI / ML CORE", ["Python", "Scikit-learn", "NetworkX", "AI Extraction"]),
    ("BACKEND", ["FastAPI", "Uvicorn", "Node.js", "Socket.IO"]),
    ("FRONTEND & DJ", ["React", "Vite", "JavaScript", "Web Audio API"]),
    ("DATA & MEDIA", ["PostgreSQL", "Redis", "MongoDB", "Firebase", "FFmpeg"]),
]


def esc(val: object) -> str:
    return html.escape(str(val), quote=True)


def common_defs(prefix: str) -> str:
    return f"""
  <defs>
    <!-- Fine 20px Orange Blueprint Sub-Grid -->
    <pattern id="{prefix}_subgrid" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="{TVA_AMBER}" stroke-width="0.7" stroke-opacity="{OP['subgrid']}"/>
    </pattern>
    <!-- Major 80px TVA Coordinate Grid + Crosshair Dots -->
    <pattern id="{prefix}_grid" width="80" height="80" patternUnits="userSpaceOnUse">
      <rect width="80" height="80" fill="url(#{prefix}_subgrid)"/>
      <path d="M 80 0 L 0 0 0 80" fill="none" stroke="{TVA_GOLD}" stroke-width="1" stroke-opacity="{OP['grid']}"/>
      <circle cx="0" cy="0" r="1.4" fill="{TVA_GOLD}" fill-opacity="0.48"/>
    </pattern>
    <!-- Subtle CRT Scanlines -->
    <pattern id="{prefix}_scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="1" fill="#000000" fill-opacity="0.12"/>
    </pattern>
    <!-- Configurable Tangerine-to-Burnt-Amber Glass Gradient -->
    <linearGradient id="{prefix}_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{PANEL_TOP}" stop-opacity="{OP['top']}"/>
      <stop offset="52%" stop-color="{PANEL_MID}" stop-opacity="{OP['mid']}"/>
      <stop offset="100%" stop-color="{PANEL_BOT}" stop-opacity="{OP['bot']}"/>
    </linearGradient>
    <linearGradient id="{prefix}_stripe" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{TVA_AMBER}"/>
      <stop offset="45%" stop-color="{TVA_GOLD}"/>
      <stop offset="80%" stop-color="{CREAM}"/>
      <stop offset="100%" stop-color="{LOKI_GLOW}"/>
    </linearGradient>
    <filter id="{prefix}_glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>"""


def panel_backdrop(prefix: str, w: int, h: int, rx: int = 12, stroke: str = BORDER) -> str:
    return f"""
  <rect width="{w}" height="{h}" rx="{rx}" fill="url(#{prefix}_bg)" stroke="{stroke}" stroke-width="2"/>
  <rect width="{w}" height="{h}" rx="{rx}" fill="url(#{prefix}_grid)"/>
  <rect width="{w}" height="{h}" rx="{rx}" fill="url(#{prefix}_scan)"/>"""


def corner_brackets(w: int, h: int, pad: int = 8, length: int = 16) -> str:
    return f"""
  <g stroke="{TVA_GOLD}" stroke-width="2" fill="none" opacity="0.92">
    <path d="M {pad} {pad + length} L {pad} {pad} L {pad + length} {pad}"/>
    <path d="M {w - pad - length} {pad} L {w - pad} {pad} L {w - pad} {pad + length}"/>
    <path d="M {pad} {h - pad - length} L {pad} {h - pad} L {pad + length} {h - pad}"/>
    <path d="M {w - pad - length} {h - pad} L {w - pad} {h - pad} L {w - pad} {h - pad - length}"/>
  </g>"""


def build_banner() -> str:
    w, h = 1200, 245
    bars = []
    bar_heights = [14, 24, 18, 28, 22, 12, 26, 20, 16, 25]
    for i, bh in enumerate(bar_heights):
        bx = 1044 + i * 10
        by = 126 - bh
        col = LOKI_GLOW if i in (3, 6) else TVA_GOLD
        bars.append(
            f'<rect x="{bx}" y="{by}" width="6" height="{bh}" rx="1.5" fill="{col}" opacity="0.92"/>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("bnr")}
  <style>
    .pulse {{ stroke-dasharray: 14 8; animation: flow 10s linear infinite; }}
    .blink {{ animation: blinkAnim 2.2s steps(2, start) infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -220; }} }}
    @keyframes blinkAnim {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
  </style>

  {panel_backdrop("bnr", w, h, rx=12)}
  <rect x="2" y="2" width="{w - 4}" height="6" rx="3" fill="url(#bnr_stripe)"/>
  {corner_brackets(w, h, pad=10)}

  <!-- Top Bureaucratic Registry Bar -->
  <text x="36" y="38" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="13" font-weight="700" letter-spacing="2">TIME VARIANCE AUTHORITY  //  EMPLOYEE &amp; VARIANT REGISTRY</text>
  <rect x="915" y="21" width="248" height="23" rx="4" fill="{PANEL_INSET}" fill-opacity="{OP['inset']}" stroke="{LOKI_GLOW}" stroke-width="1"/>
  <circle cx="933" cy="32.5" r="4.5" fill="{LOKI_GLOW}" class="blink"/>
  <text x="946" y="36.5" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="1.2">VARIANT L1130: AUTHORIZED</text>
  <line x1="36" y1="52" x2="{w - 36}" y2="52" stroke="{BORDER}" stroke-width="1" opacity="0.7"/>

  <!-- Right-Side Temporal Telemetry Box -->
  <rect x="812" y="64" width="351" height="74" rx="6" fill="{PANEL_INSET}" fill-opacity="{OP['inset']}" stroke="{BORDER}" stroke-width="1.2"/>
  <line x1="1028" y1="72" x2="1028" y2="130" stroke="{BORDER_DIM}" stroke-width="1"/>
  <text x="826" y="83" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10">BRANCH STABILITY</text>
  <text x="1014" y="83" text-anchor="end" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="11" font-weight="700">99.98%</text>
  <text x="826" y="104" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10">NEXUS EVENTS</text>
  <text x="1014" y="104" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11" font-weight="700">0 DETECTED</text>
  <text x="826" y="125" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10">TEMPAD UNIT</text>
  <text x="1014" y="125" text-anchor="end" fill="{CREAM}" font-family="{FONT_MONO}" font-size="11" font-weight="700">MK-IV // 616</text>
  <text x="1044" y="83" fill="{TVA_AMBER}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">AURA SIGNAL</text>
  {''.join(bars)}

  <!-- Sacred Timeline + Loki Emerald Variant Branch -->
  <line x1="36" y1="188" x2="{w - 36}" y2="188" stroke="{CREAM}" stroke-width="1" stroke-dasharray="4 6" opacity="0.45"/>
  <text x="1042" y="181" fill="{CREAM}" font-family="{FONT_MONO}" font-size="10" font-weight="700" opacity="0.9">REDLINE THRESHOLD</text>
  <path d="M 36 158 Q 250 158, 380 158 T 720 158 T 1164 158" fill="none" stroke="{PANEL_INSET}" stroke-width="5" opacity="0.5"/>
  <path d="M 36 158 Q 250 158, 380 158 T 720 158 T 1164 158" fill="none" stroke="url(#bnr_stripe)" stroke-width="3.2" filter="url(#bnr_glow)"/>
  <path d="M 36 158 Q 250 158, 380 158 T 720 158 T 1164 158" fill="none" stroke="{CREAM}" stroke-width="1.4" class="pulse"/>
  <path d="M 480 158 C 555 158, 605 124, 710 112" fill="none" stroke="{LOKI_GLOW}" stroke-width="2.2" class="pulse"/>
  <circle cx="710" cy="112" r="4" fill="{LOKI_GLOW}"/>
  <path d="M 760 158 C 830 158, 875 202, 975 210" fill="none" stroke="{TVA_GOLD}" stroke-width="1.8" opacity="0.9" class="pulse"/>

  <!-- Main Identity -->
  <text x="38" y="106" fill="{CREAM}" font-family="{FONT_SANS}" font-size="44" font-weight="800" letter-spacing="4">AYUSH CHATTERJEE</text>
  <text x="40" y="136" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="15.5" font-weight="700" letter-spacing="1.4">TEMPORAL SYSTEMS ENGINEER  ·  AI/ML  ·  FULL-STACK</text>

  <!-- Footer Strip -->
  <text x="38" y="222" fill="{MUTED}" font-family="{FONT_MONO}" font-size="12" letter-spacing="1.5">DIVISION: SACRED TIMELINE R&amp;D  //  KOLKATA-616</text>
  <text x="{w - 38}" y="222" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="2.2">FOR ALL TIME. ALWAYS.</text>
</svg>"""


def build_dossier() -> str:
    """Renders a translucent or deep orange-gridded TVA Employee ID Card with Loki Variant crest."""
    w, h = 380, 360
    rows = [
        ("EMPLOYEE NO.", "TVA-0007-IND"),
        ("DIVISION", "AI/ML &amp; BACKEND"),
        ("TIMELINE", "EARTH-616 // KOLKATA"),
        ("HANDLE", "@chatterjeeayush0007"),
    ]
    row_svg = []
    y = 198
    for label, val in rows:
        row_svg.append(
            f'<text x="26" y="{y}" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1">{label}</text>'
            f'<text x="{w - 26}" y="{y}" text-anchor="end" fill="{CREAM}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">{val}</text>'
            f'<line x1="26" y1="{y + 8}" x2="{w - 26}" y2="{y + 8}" stroke="{BORDER}" stroke-width="1" opacity="0.55"/>'
        )
        y += 25

    bar_widths = [3, 1, 2, 4, 1, 2, 1, 3, 2, 1, 4, 2, 1, 2, 3, 1, 2, 1, 3, 2, 4, 1, 2]
    barcode_svg = []
    bx = 28
    for i, bw in enumerate(bar_widths):
        if i % 2 == 0:
            barcode_svg.append(
                f'<rect x="{bx}" y="302" width="{bw * 2}" height="24" fill="{CREAM}" opacity="0.92"/>'
            )
        bx += bw * 2 + 2

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("dos")}
  {panel_backdrop("dos", w, h, rx=14, stroke=TVA_GOLD)}

  <!-- Lanyard Punch-Hole Slot -->
  <rect x="148" y="12" width="84" height="12" rx="6" fill="#0D0A07" fill-opacity="0.82" stroke="{BORDER}" stroke-width="1.5"/>

  <!-- Official TVA ID Card Header Band -->
  <rect x="20" y="34" width="340" height="28" rx="4" fill="{PANEL_INSET}" fill-opacity="{OP['inset']}"/>
  <text x="190" y="52" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="12" font-weight="900" letter-spacing="1.8">TIME VARIANCE AUTHORITY · ID</text>

  <!-- Left Portrait Frame: Loki Horned Crown + TVA Crest -->
  <rect x="24" y="72" width="86" height="98" rx="6" fill="{PANEL_INSET}" fill-opacity="{OP['inset']}" stroke="{LOKI_GLOW}" stroke-width="1.6"/>
  <path d="M 48 112 C 40 94, 43 79, 54 78 C 49 88, 52 100, 59 108 Z" fill="{TVA_GOLD}"/>
  <path d="M 86 112 C 94 94, 91 79, 80 78 C 85 88, 82 100, 75 108 Z" fill="{TVA_GOLD}"/>
  <circle cx="67" cy="116" r="12" fill="{LOKI_GREEN}" fill-opacity="0.3" stroke="{LOKI_GLOW}" stroke-width="1.4"/>
  <text x="67" y="120" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="10" font-weight="700">L1130</text>
  <rect x="31" y="142" width="72" height="20" rx="3" fill="{TVA_RUST}" fill-opacity="0.82" stroke="{TVA_GOLD}" stroke-width="1"/>
  <text x="67" y="155" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_SANS}" font-size="11" font-weight="900" letter-spacing="1.5">TVA</text>

  <!-- Right Employee Credentials -->
  <text x="124" y="90" fill="{CREAM}" font-family="{FONT_SANS}" font-size="16.5" font-weight="800" letter-spacing="0.5">AYUSH CHATTERJEE</text>
  <text x="124" y="109" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11" font-weight="700">TEMPORAL SYSTEMS ENG.</text>
  <rect x="124" y="119" width="166" height="21" rx="3" fill="{PANEL_INSET}" fill-opacity="{OP['inset']}" stroke="{LOKI_GLOW}" stroke-width="1.1"/>
  <text x="207" y="133" text-anchor="middle" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">VARIANT // L1130-AC</text>
  <text x="124" y="161" fill="{CREAM}" font-family="{FONT_MONO}" font-size="11" font-weight="700">CLEARANCE: LEVEL 05</text>

  <line x1="24" y1="179" x2="{w - 24}" y2="179" stroke="{BORDER}" stroke-width="1.2" opacity="0.75"/>

  {''.join(row_svg)}

  {''.join(barcode_svg)}
  <g transform="translate(324, 314) rotate(-8)">
    <circle cx="0" cy="0" r="23" fill="{PANEL_INSET}" fill-opacity="0.82" stroke="{TVA_GOLD}" stroke-width="1.6" stroke-dasharray="3 2"/>
    <circle cx="0" cy="0" r="18" fill="none" stroke="{BORDER}" stroke-width="1"/>
    <text x="0" y="-2" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="8.5" font-weight="900">TVA</text>
    <text x="0" y="8" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="6.5" font-weight="700">VERIFIED</text>
  </g>

  <text x="190" y="348" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="2">FOR ALL TIME. ALWAYS.</text>
</svg>"""


def build_tech_stack() -> str:
    w, h = 780, 360
    blocks = []
    y = 90
    for category, items in STACK_ROWS:
        blocks.append(
            f'<rect x="28" y="{y - 16}" width="146" height="32" rx="4" fill="{PANEL_INSET}" fill-opacity="{OP["inset"]}" stroke="{BORDER}"/>'
            f'<rect x="34" y="{y - 7}" width="6" height="14" rx="1" fill="{TVA_GOLD}"/>'
            f'<text x="48" y="{y + 4}" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">{esc(category)}</text>'
        )
        x = 188
        for item in items:
            pill_w = max(84, len(item) * 8.4 + 24)
            blocks.append(
                f'<rect x="{x}" y="{y - 16}" width="{pill_w:.0f}" height="32" rx="5" fill="{PANEL_INSET}" fill-opacity="{OP["inset"]}" stroke="{TVA_AMBER}" stroke-opacity="0.8" stroke-width="1.1"/>'
                f'<text x="{x + pill_w / 2:.1f}" y="{y + 4}" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="12">{esc(item)}</text>'
            )
            x += pill_w + 10
        y += 61

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("stk")}
  {panel_backdrop("stk", w, h, rx=14)}
  {corner_brackets(w, h)}

  <text x="28" y="40" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="2">TEMPAD EQUIPMENT &amp; CLEARANCE LOADOUT</text>
  <text x="{w - 28}" y="40" text-anchor="end" fill="{CREAM}" font-family="{FONT_MONO}" font-size="11" font-weight="700">FILE // L1130-TECH</text>
  <line x1="28" y1="54" x2="{w - 28}" y2="54" stroke="{BORDER}" stroke-width="1" opacity="0.75"/>

  {''.join(blocks)}

  <!-- Right-Side TemPad Subsystem Status Module -->
  <rect x="656" y="74" width="96" height="154" rx="6" fill="{PANEL_INSET}" fill-opacity="{OP['inset']}" stroke="{BORDER}" stroke-width="1.2"/>
  <text x="704" y="93" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1">SYS.CORE</text>
  <line x1="666" y1="101" x2="742" y2="101" stroke="{BORDER_DIM}" stroke-width="1"/>
  <text x="704" y="122" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5">RUNTIME</text>
  <text x="704" y="138" text-anchor="middle" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="12" font-weight="700">100%</text>
  <text x="704" y="162" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5">CLEARANCE</text>
  <text x="704" y="178" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="12" font-weight="700">LVL-05</text>
  <text x="704" y="202" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5">UPLINK</text>
  <text x="704" y="218" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">ACTIVE</text>

  <line x1="28" y1="316" x2="{w - 28}" y2="316" stroke="{BORDER}" stroke-width="1" opacity="0.75"/>
  <text x="28" y="338" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">TERMINAL: WINDOWS · VS CODE · POWERSHELL · GIT/GITHUB</text>
  <text x="{w - 28}" y="338" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11" font-weight="700">TEMPORAL AURA: NOMINAL</text>
</svg>"""


def build_miss_minutes() -> str:
    """Renders an animated Miss Minutes TVA retro clock mascot & CRT advisory strip."""
    w, h = 1200, 156
    eq_bars = []
    eq_specs = [
        (1004, 14, 34, "0.9s"),
        (1018, 28, 12, "0.7s"),
        (1032, 18, 38, "1.1s"),
        (1046, 34, 16, "0.8s"),
        (1060, 12, 32, "1.0s"),
        (1074, 30, 14, "0.75s"),
        (1088, 20, 36, "0.95s"),
        (1102, 36, 18, "0.85s"),
        (1116, 16, 30, "1.05s"),
        (1130, 26, 14, "0.8s"),
    ]
    for bx, h1, h2, dur in eq_specs:
        y1 = 118 - h1
        y2 = 118 - h2
        eq_bars.append(
            f'<rect x="{bx}" y="{y1}" width="8" height="{h1}" rx="2" fill="{TVA_GOLD}" opacity="0.9">'
            f'<animate attributeName="height" values="{h1};{h2};{h1}" dur="{dur}" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{y1};{y2};{y1}" dur="{dur}" repeatCount="indefinite"/>'
            f'</rect>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("mm")}
  <defs>
    <radialGradient id="mm_face" cx="42%" cy="38%" r="60%">
      <stop offset="0%" stop-color="#FFD166"/>
      <stop offset="65%" stop-color="#FF8C24"/>
      <stop offset="100%" stop-color="#C84B11"/>
    </radialGradient>
  </defs>
  <style>
    .mm-blink {{ animation: mmBlink 2.4s steps(2, start) infinite; }}
    @keyframes mmBlink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
  </style>

  {panel_backdrop("mm", w, h, rx=12)}
  {corner_brackets(w, h, pad=8, length=14)}

  <!-- Smoked-Glass Aura Behind Miss Minutes -->
  <circle cx="105" cy="80" r="62" fill="{PANEL_INSET}" fill-opacity="{OP['inset']}" stroke="{TVA_GOLD}" stroke-width="1.5"/>

  <g>
    <animateTransform attributeName="transform" type="translate" values="0 1; 0 -3; 0 1" dur="3.2s" repeatCount="indefinite"/>

    <line x1="92" y1="116" x2="88" y2="132" stroke="{TVA_ORANGE}" stroke-width="4" stroke-linecap="round"/>
    <line x1="118" y1="116" x2="122" y2="132" stroke="{TVA_ORANGE}" stroke-width="4" stroke-linecap="round"/>
    <ellipse cx="83" cy="134" rx="10" ry="5" fill="{TVA_RUST}" stroke="{TVA_GOLD}" stroke-width="1.2"/>
    <ellipse cx="127" cy="134" rx="10" ry="5" fill="{TVA_RUST}" stroke="{TVA_GOLD}" stroke-width="1.2"/>

    <path d="M 63 82 Q 44 90 57 104" fill="none" stroke="{TVA_ORANGE}" stroke-width="4.5" stroke-linecap="round"/>
    <circle cx="59" cy="105" r="7.5" fill="{CREAM}" stroke="#18120C" stroke-width="1.5"/>

    <g>
      <animateTransform attributeName="transform" type="rotate" values="-12 146 78; 16 146 78; -12 146 78" dur="1.6s" repeatCount="indefinite"/>
      <path d="M 146 78 Q 165 66 167 48" fill="none" stroke="{TVA_ORANGE}" stroke-width="4.5" stroke-linecap="round"/>
      <ellipse cx="168" cy="43" rx="8.5" ry="9.5" fill="{CREAM}" stroke="#18120C" stroke-width="1.5"/>
      <line x1="165" y1="40" x2="165" y2="45" stroke="#18120C" stroke-width="1.1" stroke-linecap="round"/>
      <line x1="168" y1="39" x2="168" y2="45" stroke="#18120C" stroke-width="1.1" stroke-linecap="round"/>
      <line x1="171" y1="40" x2="171" y2="45" stroke="#18120C" stroke-width="1.1" stroke-linecap="round"/>
    </g>

    <circle cx="105" cy="76" r="44" fill="{TVA_RUST}" stroke="{TVA_GOLD}" stroke-width="2.2"/>
    <circle cx="105" cy="76" r="39" fill="url(#mm_face)"/>
    <circle cx="105" cy="76" r="34" fill="none" stroke="{CREAM}" stroke-width="1" stroke-dasharray="2 3" opacity="0.75"/>

    <text x="105" y="49" text-anchor="middle" fill="#18120C" font-family="{FONT_SANS}" font-size="10" font-weight="900">12</text>
    <text x="135" y="80" text-anchor="middle" fill="#18120C" font-family="{FONT_SANS}" font-size="10" font-weight="900">3</text>
    <text x="105" y="110" text-anchor="middle" fill="#18120C" font-family="{FONT_SANS}" font-size="10" font-weight="900">6</text>
    <text x="75" y="80" text-anchor="middle" fill="#18120C" font-family="{FONT_SANS}" font-size="10" font-weight="900">9</text>

    <ellipse cx="93" cy="65" rx="6" ry="8" fill="{CREAM}" stroke="#18120C" stroke-width="1.4"/>
    <ellipse cx="117" cy="65" rx="6" ry="8" fill="{CREAM}" stroke="#18120C" stroke-width="1.4"/>
    <circle cx="94.5" cy="65.5" r="3.2" fill="#18120C"/>
    <circle cx="118.5" cy="65.5" r="3.2" fill="#18120C"/>
    <circle cx="95.5" cy="64" r="1.1" fill="{CREAM}"/>
    <circle cx="119.5" cy="64" r="1.1" fill="{CREAM}"/>
    <path d="M 86 56 Q 93 52 99 56" fill="none" stroke="#18120C" stroke-width="1.5" stroke-linecap="round"/>
    <path d="M 111 56 Q 117 52 124 56" fill="none" stroke="#18120C" stroke-width="1.5" stroke-linecap="round"/>

    <ellipse cx="93" cy="65" rx="6.2" ry="0" fill="#FF8C24">
      <animate attributeName="ry" values="0;0;8;0;0" keyTimes="0;0.47;0.5;0.53;1" dur="4.2s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="117" cy="65" rx="6.2" ry="0" fill="#FF8C24">
      <animate attributeName="ry" values="0;0;8;0;0" keyTimes="0;0.47;0.5;0.53;1" dur="4.2s" repeatCount="indefinite"/>
    </ellipse>

    <path d="M 90 85 Q 105 100 120 85 Z" fill="#2A1205" stroke="#18120C" stroke-width="1.4"/>
    <path d="M 97 91 Q 105 97 113 91" fill="{REDLINE_DOT}"/>

    <line x1="105" y1="76" x2="105" y2="55" stroke="#18120C" stroke-width="2.4" stroke-linecap="round">
      <animateTransform attributeName="transform" type="rotate" from="35 105 76" to="395 105 76" dur="90s" repeatCount="indefinite"/>
    </line>
    <line x1="105" y1="76" x2="124" y2="76" stroke="#18120C" stroke-width="2" stroke-linecap="round">
      <animateTransform attributeName="transform" type="rotate" from="0 105 76" to="360 105 76" dur="15s" repeatCount="indefinite"/>
    </line>
    <circle cx="105" cy="76" r="3.4" fill="{TVA_GOLD}" stroke="#18120C" stroke-width="1.4"/>
  </g>

  <polygon points="184,78 202,66 202,90" fill="{PANEL_INSET}" fill-opacity="{OP['inset']}" stroke="{TVA_GOLD}" stroke-width="1.5"/>
  <rect x="200" y="20" width="972" height="116" rx="8" fill="{PANEL_INSET}" fill-opacity="{OP['inset']}" stroke="{TVA_GOLD}" stroke-width="1.5"/>

  <text x="222" y="45" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.8">MISS MINUTES  //  TVA TEMPORAL ADVISORY AI</text>
  <rect x="938" y="29" width="214" height="22" rx="4" fill="#120501" fill-opacity="0.78" stroke="{LOKI_GLOW}" stroke-width="1"/>
  <circle cx="954" cy="40" r="4" fill="{LOKI_GLOW}" class="mm-blink"/>
  <text x="966" y="44" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1">ADVISORY FEED: ONLINE</text>
  <line x1="222" y1="56" x2="1152" y2="56" stroke="{BORDER_DIM}" stroke-width="1"/>

  <text x="222" y="88" fill="{CREAM}" font-family="{FONT_SANS}" font-size="19.5" font-weight="800" letter-spacing="0.5">&quot;HEY Y&#39;ALL! WELCOME TO VARIANT L1130-AC&#39;S TEMPAD TERMINAL.&quot;</text>
  <text x="222" y="116" fill="{TVA_AMBER}" font-family="{FONT_MONO}" font-size="12.5" letter-spacing="1">ALL ASSIGNED CASE FILES VERIFIED  ·  KEEP YOUR EYES ON THE SACRED TIMELINE!</text>

  <!-- Right-End Voice Cadence Visualizer -->
  <line x1="986" y1="68" x2="986" y2="124" stroke="{BORDER_DIM}" stroke-width="1"/>
  <text x="1071" y="75" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9" letter-spacing="1">VOICE CADENCE</text>
  {''.join(eq_bars)}
</svg>"""


def build_chrono_pruner_snake() -> str:
    """Renders a TVA Chrono-Pruner snake pruning the contribution board to spell AYUSH."""
    w, h = 1200, 240
    cols, rows = 39, 7
    cell, gap = 18, 5
    pitch = cell + gap
    grid_w = cols * pitch - gap
    start_x = (w - grid_w) // 2
    start_y = 48

    letters = {
        "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
        "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
        "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
        "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
        "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    }

    lit_cells = set()
    col_offset = 3
    for ch in "AYUSH":
        bitmap = letters[ch]
        for r in range(7):
            for dc in range(5):
                if bitmap[r][dc] == "#":
                    lit_cells.add((r, col_offset + dc))
        col_offset += 7

    path_coords = []
    step_index = {}
    for c in range(cols):
        r_seq = range(rows) if c % 2 == 0 else range(rows - 1, -1, -1)
        for r in r_seq:
            step_index[(r, c)] = len(path_coords)
            cx = start_x + c * pitch + cell / 2
            cy = start_y + r * pitch + cell / 2
            path_coords.append((cx, cy))

    total_steps = len(path_coords) - 1
    sweep_end = 0.72
    dur = "12s"

    unpruned_palette = ["#3B1406", "#163B2C", "#4A1A08", "#1D4D39", "#57200A"]
    cells_svg = []
    for r in range(rows):
        for c in range(cols):
            x = start_x + c * pitch
            y = start_y + r * pitch
            idx = step_index[(r, c)]
            t_hit = (idx / total_steps) * sweep_end
            t_before = max(0.0, t_hit - 0.002)
            t_after = min(0.93, t_hit + 0.018)
            base_col = unpruned_palette[(r * 7 + c * 3) % len(unpruned_palette)]

            if (r, c) in lit_cells:
                cells_svg.append(
                    f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{base_col}" fill-opacity="0.78" stroke="{BORDER_DIM}" stroke-width="0.8">'
                    f'<animate attributeName="fill" values="{base_col};{base_col};#FFFFFF;{TVA_GOLD};{TVA_GOLD};{base_col}" '
                    f'keyTimes="0;{t_before:.4f};{t_hit:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'<animate attributeName="fill-opacity" values="0.78;0.78;0.96;0.96;0.78" '
                    f'keyTimes="0;{t_before:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'<animate attributeName="stroke" values="{BORDER_DIM};{BORDER_DIM};{CREAM};{CREAM};{BORDER_DIM}" '
                    f'keyTimes="0;{t_before:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'</rect>'
                )
            else:
                cells_svg.append(
                    f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{base_col}" fill-opacity="0.74" stroke="#2B0E04" stroke-width="0.6">'
                    f'<animate attributeName="fill" values="{base_col};{base_col};{PANEL_INSET};{PANEL_INSET};{base_col}" '
                    f'keyTimes="0;{t_before:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'<animate attributeName="fill-opacity" values="0.74;0.74;0.42;0.42;0.74" '
                    f'keyTimes="0;{t_before:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'</rect>'
                )

    d_parts = [f"M {path_coords[0][0]:.1f} {path_coords[0][1]:.1f}"]
    for cx, cy in path_coords[1:]:
        d_parts.append(f"L {cx:.1f} {cy:.1f}")
    d_parts.append(f"L {w + 40} {path_coords[-1][1]:.1f}")
    motion_path = " ".join(d_parts)

    snake_segments = [
        (0.0, 9.0, CREAM, TVA_GOLD, 2.0),
        (0.003, 7.8, TVA_GOLD, CREAM, 1.4),
        (0.006, 7.0, LOKI_GLOW, PANEL_INSET, 1.0),
        (0.009, 6.2, LOKI_GREEN, LOKI_GLOW, 1.0),
        (0.012, 5.4, TVA_GOLD, PANEL_INSET, 0.8),
        (0.015, 4.5, TVA_AMBER, PANEL_INSET, 0.8),
    ]
    snake_svg = []
    for offset, radius, fill_c, stroke_c, sw in snake_segments:
        t1 = min(0.73, sweep_end + offset)
        snake_svg.append(
            f'<circle r="{radius}" fill="{fill_c}" stroke="{stroke_c}" stroke-width="{sw}">'
            f'<animateMotion path="{motion_path}" keyPoints="0;1;1" keyTimes="0;{t1:.4f};1" calcMode="linear" dur="{dur}" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{sweep_end:.4f};{t1 + 0.01:.4f};1" dur="{dur}" repeatCount="indefinite"/>'
            f'</circle>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("snk")}
  {panel_backdrop("snk", w, h, rx=12)}
  {corner_brackets(w, h, pad=8, length=14)}

  <text x="30" y="30" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.8">CHRONO-PRUNER UNIT // VARIANT SIGNATURE: AYUSH</text>
  <text x="{w - 30}" y="30" text-anchor="end" fill="{CREAM}" font-family="{FONT_MONO}" font-size="11" font-weight="700">PRUNING BRANCHED CELLS...</text>

  <!-- Left Flanking Telemetry Sidebar -->
  <rect x="28" y="48" width="108" height="156" rx="6" fill="{PANEL_INSET}" fill-opacity="{OP['inset']}" stroke="{BORDER}"/>
  <text x="82" y="69" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">PRUNE CHARGE</text>
  <line x1="38" y1="77" x2="126" y2="77" stroke="{BORDER_DIM}"/>
  <text x="82" y="102" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="18" font-weight="700">100%</text>
  <text x="82" y="128" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9">MATRIX CELLS</text>
  <text x="82" y="145" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="13" font-weight="700">39 × 7</text>
  <rect x="42" y="164" width="80" height="22" rx="3" fill="#064E3B" stroke="{LOKI_GLOW}"/>
  <text x="82" y="179" text-anchor="middle" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">ACTIVE</text>

  <!-- Right Flanking Telemetry Sidebar -->
  <rect x="1064" y="48" width="108" height="156" rx="6" fill="{PANEL_INSET}" fill-opacity="{OP['inset']}" stroke="{BORDER}"/>
  <text x="1118" y="69" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">TARGET SIG</text>
  <line x1="1074" y1="77" x2="1162" y2="77" stroke="{BORDER_DIM}"/>
  <text x="1118" y="104" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="16" font-weight="700">AYUSH</text>
  <text x="1118" y="128" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9">ACTIVE NODES</text>
  <text x="1118" y="145" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="13" font-weight="700">79 / 273</text>
  <rect x="1078" y="164" width="80" height="22" rx="3" fill="{TVA_RUST}" stroke="{TVA_GOLD}"/>
  <text x="1118" y="179" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">LOCKED</text>

  {''.join(cells_svg)}

  <g filter="url(#snk_glow)">
    {''.join(snake_svg)}
  </g>

  <text x="30" y="224" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">PRUNED BRANCH</text>
  <rect x="130" y="214" width="12" height="12" rx="2" fill="{PANEL_INSET}" fill-opacity="0.65" stroke="{BORDER}"/>
  <rect x="148" y="214" width="12" height="12" rx="2" fill="#163B2C" stroke="{BORDER}"/>
  <rect x="166" y="214" width="12" height="12" rx="2" fill="{TVA_AMBER}"/>
  <rect x="184" y="214" width="12" height="12" rx="2" fill="{TVA_GOLD}"/>
  <text x="204" y="224" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">SACRED IDENTITY LOCKED</text>
  <text x="{w - 30}" y="224" text-anchor="end" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">AYUSH.EXE // TVA TEMPORAL GRAPH</text>
</svg>"""


def build_project_card(proj: dict, idx: int) -> str:
    w, h = 580, 220
    prefix = f"p{idx}"
    tags_svg = []
    x = 26
    for tag in proj["tags"]:
        tw = max(72, len(tag) * 7.8 + 22)
        tags_svg.append(
            f'<rect x="{x}" y="166" width="{tw:.0f}" height="26" rx="4" fill="{PANEL_INSET}" fill-opacity="{OP["inset"]}" stroke="{BORDER}"/>'
            f'<text x="{x + tw / 2:.1f}" y="183" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11">{esc(tag)}</text>'
        )
        x += tw + 9

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs(prefix)}
  {panel_backdrop(prefix, w, h, rx=12)}
  {corner_brackets(w, h)}

  <text x="26" y="34" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="1.4">{esc(proj["case"])}</text>
  <rect x="{w - 158}" y="18" width="132" height="22" rx="3" fill="{PANEL_INSET}" fill-opacity="{OP['inset']}" stroke="{proj['status_color']}" stroke-width="1.1"/>
  <text x="{w - 92}" y="33" text-anchor="middle" fill="{proj['status_color']}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">{esc(proj["status"])}</text>
  <line x1="26" y1="48" x2="{w - 26}" y2="48" stroke="{BORDER}" stroke-width="1" opacity="0.7"/>

  <!-- Right-Hand Case Spec Box -->
  <rect x="438" y="60" width="116" height="92" rx="6" fill="{PANEL_INSET}" fill-opacity="{OP['inset']}" stroke="{BORDER}" stroke-width="1.1"/>
  <text x="496" y="77" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9">{esc(proj["spec_k1"])}</text>
  <text x="496" y="93" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{esc(proj["spec_v1"])}</text>
  <line x1="448" y1="104" x2="544" y2="104" stroke="{BORDER_DIM}" stroke-width="1"/>
  <text x="496" y="121" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9">{esc(proj["spec_k2"])}</text>
  <text x="496" y="137" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{esc(proj["spec_v2"])}</text>

  <text x="26" y="88" fill="{CREAM}" font-family="{FONT_SANS}" font-size="26" font-weight="800" letter-spacing="1.2">{esc(proj["title"])}</text>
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
            f'<rect x="{x}" y="{y}" width="254" height="54" rx="6" fill="{PANEL_INSET}" fill-opacity="{OP["inset"]}" stroke="{BORDER}"/>'
            f'<rect x="{x}" y="{y}" width="4" height="54" rx="2" fill="{TVA_GOLD}"/>'
            f'<text x="{x + 16}" y="{y + 22}" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">{label}</text>'
            f'<text x="{x + 238}" y="{y + 38}" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="22" font-weight="700">{esc(val)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("st")}
  {panel_backdrop("st", w, h, rx=12)}
  {corner_brackets(w, h)}

  <text x="26" y="36" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="1.8">EMPLOYEE PERFORMANCE LOG</text>
  <text x="{w - 26}" y="36" text-anchor="end" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">SYNC: {updated}</text>
  <line x1="26" y1="48" x2="{w - 26}" y2="48" stroke="{BORDER}" stroke-width="1" opacity="0.7"/>

  {''.join(cards)}

  <text x="26" y="212" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">TIMELINE VARIANCE: 0.02%  //  AUTO-SYNCED VIA TVA ACTIONS</text>
</svg>"""


def build_langs_svg(lang_map: dict) -> str:
    w, h = 580, 230
    sorted_langs = sorted(lang_map.items(), key=lambda kv: kv[1], reverse=True)[:5]
    total = sum(v for _, v in sorted_langs) or 1
    bar_colors = [TVA_GOLD, CREAM, LOKI_GLOW, TVA_AMBER, "#F59E0B"]

    rows = []
    y = 74
    for idx, (name, val) in enumerate(sorted_langs):
        pct = (val / total) * 100
        bar_w = max(8, (pct / 100) * 320)
        color = bar_colors[idx % len(bar_colors)]
        rows.append(
            f'<text x="26" y="{y + 12}" fill="{CREAM}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700">{esc(name[:14])}</text>'
            f'<rect x="160" y="{y}" width="320" height="14" rx="3" fill="{PANEL_INSET}" fill-opacity="{OP["inset"]}" stroke="{BORDER}"/>'
            f'<rect x="160" y="{y}" width="{bar_w:.1f}" height="14" rx="3" fill="{color}"/>'
            f'<text x="{w - 26}" y="{y + 12}" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="12">{pct:.1f}%</text>'
        )
        y += 28

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("lg")}
  {panel_backdrop("lg", w, h, rx=12)}
  {corner_brackets(w, h)}

  <text x="26" y="36" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="1.8">AUTHORIZED LANGUAGES</text>
  <text x="{w - 26}" y="36" text-anchor="end" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">TOP 5 SIGNATURES</text>
  <line x1="26" y1="48" x2="{w - 26}" y2="48" stroke="{BORDER}" stroke-width="1" opacity="0.7"/>

  {''.join(rows)}
</svg>"""


def build_footer() -> str:
    w, h = 1200, 96
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("ftr")}
  {panel_backdrop("ftr", w, h, rx=10)}
  {corner_brackets(w, h, pad=6, length=12)}
  <line x1="48" y1="48" x2="360" y2="48" stroke="{BORDER}" stroke-width="1" stroke-dasharray="6 4" opacity="0.7"/>
  <line x1="840" y1="48" x2="1152" y2="48" stroke="{BORDER}" stroke-width="1" stroke-dasharray="6 4" opacity="0.7"/>
  <text x="600" y="44" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="18" font-weight="700" letter-spacing="4">FOR ALL TIME. ALWAYS.</text>
  <text x="600" y="70" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="12" letter-spacing="2">TIME VARIANCE AUTHORITY  ·  EMPLOYEE FILE #L1130-AC  ·  AYUSH CHATTERJEE</text>
</svg>"""


def write_svg(filename: str, content: str) -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated {path}")


def main() -> None:
    old_aether = os.path.join(OUT_DIR, "project-aethershift.svg")
    if os.path.exists(old_aether):
        os.remove(old_aether)

    write_svg("tva-banner.svg", build_banner())
    write_svg("tva-dossier.svg", build_dossier())
    write_svg("tempad-stack.svg", build_tech_stack())
    write_svg("miss-minutes.svg", build_miss_minutes())
    write_svg("tva-snake.svg", build_chrono_pruner_snake())
    for idx, proj in enumerate(PROJECTS, start=1):
        write_svg(proj["file"], build_project_card(proj, idx))

    stats = fetch_github_telemetry()
    write_svg("tva-stats.svg", build_stats_svg(stats))
    write_svg("tva-langs.svg", build_langs_svg(stats["languages"]))
    write_svg("tva-footer.svg", build_footer())


if __name__ == "__main__":
    main()
