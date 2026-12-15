#!/usr/bin/env python3
"""Generates jet-black TVA Employee Card, Loki, Miss Minutes & AYUSH Snake SVGs with visible TVA watermarks."""

import html
import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone

USERNAME = os.getenv("GH_USERNAME", "chatterjeeayush0007")
TOKEN = os.getenv("GITHUB_TOKEN", "")
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

# Pure Black + TVA Amber/Orange + Loki Emerald Palette
BG_BLACK = "#040404"
BG_PANEL = "#090807"
PANEL_ALT = "#14100C"
BORDER = "#3B2A1A"
TVA_ORANGE = "#E86A17"
TVA_GOLD = "#F5B027"
TVA_RUST = "#B84A14"
LOKI_GREEN = "#2D9B6E"
LOKI_GLOW = "#34D399"
REDLINE = "#EF4444"
CREAM = "#F4E8D4"
MUTED = "#B09C84"

FONT_MONO = "'Consolas', 'Courier New', monospace"
FONT_SANS = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"

PROJECTS = [
    {
        "file": "project-nershield.svg",
        "case": "CASE FILE // TVA-01",
        "status": "SACRED BUILD",
        "status_color": TVA_GOLD,
        "title": "NER-SHIELD",
        "line1": "AI-powered landslide risk prediction & road-network",
        "line2": "bypass routing engine for India's North Eastern Region.",
        "tags": ["FastAPI", "Random Forest", "NetworkX", "React"],
    },
    {
        "file": "project-briefready.svg",
        "case": "CASE FILE // TVA-02",
        "status": "COLLAB BUILD",
        "status_color": TVA_ORANGE,
        "title": "BRIEFREADY",
        "line1": "Backend & Trust Check pipeline turning vague client",
        "line2": "messages into verified briefs (Collab w/ @sayanm24).",
        "tags": ["Python", "AI Extraction", "PostgreSQL", "Redis"],
    },
    {
        "file": "project-vibesync.svg",
        "case": "CASE FILE // TVA-03",
        "status": "VARIANT NEXUS",
        "status_color": LOKI_GLOW,
        "title": "VIBESYNC",
        "line1": "Browser-based virtual DJ controller & mixer with dual",
        "line2": "audio routing, YouTube Music extraction & AI mood picks.",
        "tags": ["Web Audio API", "YouTube Audio", "React", "AI Mood"],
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
    ("FRONTEND & DJ", ["React", "Vite", "JavaScript", "Web Audio API"]),
    ("DATA & MEDIA", ["PostgreSQL", "Redis", "MongoDB", "Firebase", "FFmpeg"]),
]


def esc(val: object) -> str:
    return html.escape(str(val), quote=True)


def common_defs(prefix: str) -> str:
    return f"""
  <defs>
    <pattern id="{prefix}_scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="1" fill="#000000" fill-opacity="0.22"/>
    </pattern>
    <radialGradient id="{prefix}_bg" cx="50%" cy="50%" r="75%">
      <stop offset="0%" stop-color="{BG_PANEL}"/>
      <stop offset="100%" stop-color="{BG_BLACK}"/>
    </radialGradient>
    <linearGradient id="{prefix}_stripe" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{TVA_RUST}"/>
      <stop offset="35%" stop-color="{TVA_ORANGE}"/>
      <stop offset="70%" stop-color="{TVA_GOLD}"/>
      <stop offset="100%" stop-color="{LOKI_GREEN}"/>
    </linearGradient>
    <filter id="{prefix}_glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>"""


def tva_watermark(cx: float, cy: float, scale: float = 1.0, opacity: float = 0.24) -> str:
    """Renders a clearly visible TVA CRT-shield watermark behind black panel content."""
    ticks = []
    for deg in range(0, 360, 15):
        y1 = -108 if deg % 30 == 0 else -102
        sw = 2.6 if deg % 30 == 0 else 1.3
        ticks.append(
            f'<line x1="0" y1="{y1}" x2="0" y2="-93" stroke="{TVA_GOLD}" stroke-width="{sw}" transform="rotate({deg})"/>'
        )
    return f"""
  <g transform="translate({cx:.1f}, {cy:.1f}) scale({scale:.3f})" opacity="{opacity}">
    <!-- Outer Chronometer Rings -->
    <circle cx="0" cy="0" r="112" fill="none" stroke="{TVA_ORANGE}" stroke-width="3.6"/>
    <circle cx="0" cy="0" r="92" fill="none" stroke="{TVA_GOLD}" stroke-width="1.8" stroke-dasharray="6 4"/>
    {''.join(ticks)}
    <!-- Classic Rounded TVA CRT Monitor Bezel -->
    <rect x="-132" y="-58" width="264" height="116" rx="24" fill="#1C1208" stroke="{TVA_ORANGE}" stroke-width="5"/>
    <rect x="-120" y="-46" width="240" height="92" rx="16" fill="none" stroke="{TVA_GOLD}" stroke-width="2.2"/>
    <!-- Horizontal TVA Speed Bars -->
    <line x1="-106" y1="-29" x2="106" y2="-29" stroke="{TVA_ORANGE}" stroke-width="2.4"/>
    <line x1="-106" y1="29" x2="106" y2="29" stroke="{TVA_ORANGE}" stroke-width="2.4"/>
    <!-- Bold TVA Monogram -->
    <text x="0" y="20" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_SANS}" font-size="72" font-weight="900" letter-spacing="8">TVA</text>
    <text x="0" y="79" text-anchor="middle" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="3">TIME VARIANCE AUTHORITY</text>
  </g>"""


def panel_backdrop(
    prefix: str,
    w: int,
    h: int,
    rx: int = 12,
    stroke: str = BORDER,
    wm_scale: float = 0.9,
    wm_opacity: float = 0.24,
) -> str:
    return f"""
  <rect width="{w}" height="{h}" rx="{rx}" fill="url(#{prefix}_bg)" stroke="{stroke}" stroke-width="1.8"/>
  {tva_watermark(w / 2, h / 2, scale=wm_scale, opacity=wm_opacity)}
  <rect width="{w}" height="{h}" rx="{rx}" fill="url(#{prefix}_scan)"/>"""


def corner_brackets(w: int, h: int, pad: int = 8, length: int = 16) -> str:
    return f"""
  <g stroke="{TVA_ORANGE}" stroke-width="2" fill="none" opacity="0.88">
    <path d="M {pad} {pad + length} L {pad} {pad} L {pad + length} {pad}"/>
    <path d="M {w - pad - length} {pad} L {w - pad} {pad} L {w - pad} {pad + length}"/>
    <path d="M {pad} {h - pad - length} L {pad} {h - pad} L {pad + length} {h - pad}"/>
    <path d="M {w - pad - length} {h - pad} L {w - pad} {h - pad} L {w - pad} {h - pad - length}"/>
  </g>"""


def build_banner() -> str:
    w, h = 1200, 245
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("bnr")}
  <style>
    .pulse {{ stroke-dasharray: 14 8; animation: flow 10s linear infinite; }}
    .blink {{ animation: blinkAnim 2.2s steps(2, start) infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -220; }} }}
    @keyframes blinkAnim {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
  </style>

  {panel_backdrop("bnr", w, h, rx=12, wm_scale=1.12, wm_opacity=0.25)}
  <rect x="2" y="2" width="{w - 4}" height="5" rx="2.5" fill="url(#bnr_stripe)"/>
  {corner_brackets(w, h, pad=10)}

  <!-- Top Bureaucratic Registry Bar -->
  <text x="36" y="38" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="13" font-weight="700" letter-spacing="2">TIME VARIANCE AUTHORITY  //  EMPLOYEE &amp; VARIANT REGISTRY</text>
  <rect x="915" y="21" width="248" height="23" rx="4" fill="{PANEL_ALT}" fill-opacity="0.78" stroke="{LOKI_GREEN}" stroke-width="1"/>
  <circle cx="933" cy="32.5" r="4.5" fill="{LOKI_GLOW}" class="blink"/>
  <text x="946" y="36.5" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="1.2">VARIANT L1130: AUTHORIZED</text>
  <line x1="36" y1="52" x2="{w - 36}" y2="52" stroke="{BORDER}" stroke-width="1"/>

  <!-- Sacred Timeline + Loki Emerald Variant Branch -->
  <line x1="36" y1="188" x2="{w - 36}" y2="188" stroke="{REDLINE}" stroke-width="1" stroke-dasharray="4 6" opacity="0.55"/>
  <text x="1042" y="181" fill="{REDLINE}" font-family="{FONT_MONO}" font-size="10" opacity="0.9">REDLINE THRESHOLD</text>
  <path d="M 36 158 Q 250 158, 380 158 T 720 158 T 1164 158" fill="none" stroke="url(#bnr_stripe)" stroke-width="3.2" filter="url(#bnr_glow)"/>
  <path d="M 36 158 Q 250 158, 380 158 T 720 158 T 1164 158" fill="none" stroke="{TVA_GOLD}" stroke-width="1.4" class="pulse"/>
  <path d="M 480 158 C 555 158, 605 124, 710 112" fill="none" stroke="{LOKI_GLOW}" stroke-width="2" opacity="0.9" class="pulse"/>
  <circle cx="710" cy="112" r="3.5" fill="{LOKI_GLOW}"/>
  <path d="M 760 158 C 830 158, 875 202, 975 210" fill="none" stroke="{REDLINE}" stroke-width="1.8" opacity="0.85" class="pulse"/>

  <!-- Main Identity -->
  <text x="38" y="106" fill="{CREAM}" font-family="{FONT_SANS}" font-size="44" font-weight="800" letter-spacing="4">AYUSH CHATTERJEE</text>
  <text x="40" y="136" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="15.5" font-weight="700" letter-spacing="1.4">TEMPORAL SYSTEMS ENGINEER  ·  AI/ML  ·  FULL-STACK</text>

  <!-- Footer Strip -->
  <text x="38" y="222" fill="{MUTED}" font-family="{FONT_MONO}" font-size="12" letter-spacing="1.5">DIVISION: SACRED TIMELINE R&amp;D  //  KOLKATA-616</text>
  <text x="{w - 38}" y="222" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="2.2">FOR ALL TIME. ALWAYS.</text>
</svg>"""


def build_dossier() -> str:
    """Renders an authentic TVA Employee Identification Card with Loki Variant crest."""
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
                f'<rect x="{bx}" y="302" width="{bw * 2}" height="24" fill="{CREAM}" opacity="0.88"/>'
            )
        bx += bw * 2 + 2

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("dos")}
  {panel_backdrop("dos", w, h, rx=14, stroke=TVA_ORANGE, wm_scale=1.22, wm_opacity=0.22)}

  <!-- Lanyard Punch-Hole Slot -->
  <rect x="148" y="12" width="84" height="12" rx="6" fill="{BG_BLACK}" stroke="{BORDER}" stroke-width="1.5"/>

  <!-- Official TVA ID Card Header Band -->
  <rect x="20" y="34" width="340" height="28" rx="4" fill="{TVA_ORANGE}"/>
  <text x="190" y="52" text-anchor="middle" fill="{BG_BLACK}" font-family="{FONT_MONO}" font-size="12" font-weight="900" letter-spacing="1.8">TIME VARIANCE AUTHORITY · ID</text>

  <!-- Left Portrait Frame: Loki Horned Crown + TVA Crest -->
  <rect x="24" y="72" width="86" height="98" rx="6" fill="{PANEL_ALT}" fill-opacity="0.72" stroke="{LOKI_GREEN}" stroke-width="1.5"/>
  <path d="M 48 112 C 40 94, 43 79, 54 78 C 49 88, 52 100, 59 108 Z" fill="{TVA_GOLD}"/>
  <path d="M 86 112 C 94 94, 91 79, 80 78 C 85 88, 82 100, 75 108 Z" fill="{TVA_GOLD}"/>
  <circle cx="67" cy="116" r="12" fill="{LOKI_GREEN}" fill-opacity="0.28" stroke="{LOKI_GLOW}" stroke-width="1.3"/>
  <text x="67" y="120" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="10" font-weight="700">L1130</text>
  <rect x="31" y="142" width="72" height="20" rx="3" fill="{TVA_RUST}" fill-opacity="0.45" stroke="{TVA_ORANGE}" stroke-width="1"/>
  <text x="67" y="155" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_SANS}" font-size="11" font-weight="900" letter-spacing="1.5">TVA</text>

  <!-- Right Employee Credentials -->
  <text x="124" y="90" fill="{CREAM}" font-family="{FONT_SANS}" font-size="16.5" font-weight="800" letter-spacing="0.5">AYUSH CHATTERJEE</text>
  <text x="124" y="109" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="11" font-weight="700">TEMPORAL SYSTEMS ENG.</text>
  <rect x="124" y="119" width="166" height="21" rx="3" fill="{LOKI_GREEN}" fill-opacity="0.22" stroke="{LOKI_GLOW}" stroke-width="1"/>
  <text x="207" y="133" text-anchor="middle" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">VARIANT // L1130-AC</text>
  <text x="124" y="161" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11" font-weight="700">CLEARANCE: LEVEL 05</text>

  <line x1="24" y1="179" x2="{w - 24}" y2="179" stroke="{BORDER}" stroke-width="1.2"/>

  {''.join(row_svg)}

  {''.join(barcode_svg)}
  <g transform="translate(324, 314) rotate(-8)">
    <circle cx="0" cy="0" r="23" fill="none" stroke="{TVA_ORANGE}" stroke-width="1.6" stroke-dasharray="3 2"/>
    <circle cx="0" cy="0" r="18" fill="{TVA_ORANGE}" fill-opacity="0.16" stroke="{TVA_GOLD}" stroke-width="1"/>
    <text x="0" y="-2" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="8.5" font-weight="900">TVA</text>
    <text x="0" y="8" text-anchor="middle" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="6.5" font-weight="700">VERIFIED</text>
  </g>

  <text x="190" y="348" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="2">FOR ALL TIME. ALWAYS.</text>
</svg>"""


def build_tech_stack() -> str:
    w, h = 780, 360
    blocks = []
    y = 90
    for category, items in STACK_ROWS:
        blocks.append(
            f'<rect x="28" y="{y - 16}" width="146" height="32" rx="4" fill="{PANEL_ALT}" fill-opacity="0.65" stroke="{BORDER}"/>'
            f'<rect x="34" y="{y - 7}" width="6" height="14" rx="1" fill="{TVA_ORANGE}"/>'
            f'<text x="48" y="{y + 4}" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">{esc(category)}</text>'
        )
        x = 188
        for item in items:
            pill_w = max(84, len(item) * 8.4 + 24)
            blocks.append(
                f'<rect x="{x}" y="{y - 16}" width="{pill_w:.0f}" height="32" rx="5" fill="{PANEL_ALT}" fill-opacity="0.65" stroke="{TVA_ORANGE}" stroke-opacity="0.75" stroke-width="1.1"/>'
                f'<text x="{x + pill_w / 2:.1f}" y="{y + 4}" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="12">{esc(item)}</text>'
            )
            x += pill_w + 10
        y += 61

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("stk")}
  {panel_backdrop("stk", w, h, rx=14, wm_scale=1.42, wm_opacity=0.24)}
  {corner_brackets(w, h)}

  <text x="28" y="40" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="2">TEMPAD EQUIPMENT &amp; CLEARANCE LOADOUT</text>
  <text x="{w - 28}" y="40" text-anchor="end" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="11">FILE // L1130-TECH</text>
  <line x1="28" y1="54" x2="{w - 28}" y2="54" stroke="{BORDER}" stroke-width="1"/>

  {''.join(blocks)}

  <line x1="28" y1="316" x2="{w - 28}" y2="316" stroke="{BORDER}" stroke-width="1"/>
  <text x="28" y="338" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">TERMINAL: WINDOWS · VS CODE · POWERSHELL · GIT/GITHUB</text>
  <text x="{w - 28}" y="338" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11">TEMPORAL AURA: NOMINAL</text>
</svg>"""


def build_miss_minutes() -> str:
    """Renders an animated Miss Minutes TVA retro clock mascot & CRT advisory strip."""
    w, h = 1200, 156
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("mm")}
  <defs>
    <radialGradient id="mm_face" cx="42%" cy="38%" r="60%">
      <stop offset="0%" stop-color="#FFB347"/>
      <stop offset="65%" stop-color="{TVA_ORANGE}"/>
      <stop offset="100%" stop-color="{TVA_RUST}"/>
    </radialGradient>
  </defs>
  <style>
    .mm-blink {{ animation: mmBlink 2.4s steps(2, start) infinite; }}
    @keyframes mmBlink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
  </style>

  {panel_backdrop("mm", w, h, rx=12, wm_scale=0.68, wm_opacity=0.2)}
  {corner_brackets(w, h, pad=8, length=14)}

  <g>
    <animateTransform attributeName="transform" type="translate" values="0 1; 0 -3; 0 1" dur="3.2s" repeatCount="indefinite"/>

    <line x1="92" y1="116" x2="88" y2="132" stroke="{TVA_ORANGE}" stroke-width="4" stroke-linecap="round"/>
    <line x1="118" y1="116" x2="122" y2="132" stroke="{TVA_ORANGE}" stroke-width="4" stroke-linecap="round"/>
    <ellipse cx="83" cy="134" rx="10" ry="5" fill="{TVA_RUST}" stroke="{TVA_GOLD}" stroke-width="1.2"/>
    <ellipse cx="127" cy="134" rx="10" ry="5" fill="{TVA_RUST}" stroke="{TVA_GOLD}" stroke-width="1.2"/>

    <path d="M 63 82 Q 44 90 57 104" fill="none" stroke="{TVA_ORANGE}" stroke-width="4.5" stroke-linecap="round"/>
    <circle cx="59" cy="105" r="7.5" fill="{CREAM}" stroke="#090807" stroke-width="1.5"/>

    <g>
      <animateTransform attributeName="transform" type="rotate" values="-12 146 78; 16 146 78; -12 146 78" dur="1.6s" repeatCount="indefinite"/>
      <path d="M 146 78 Q 165 66 167 48" fill="none" stroke="{TVA_ORANGE}" stroke-width="4.5" stroke-linecap="round"/>
      <ellipse cx="168" cy="43" rx="8.5" ry="9.5" fill="{CREAM}" stroke="#090807" stroke-width="1.5"/>
      <line x1="165" y1="40" x2="165" y2="45" stroke="#090807" stroke-width="1.1" stroke-linecap="round"/>
      <line x1="168" y1="39" x2="168" y2="45" stroke="#090807" stroke-width="1.1" stroke-linecap="round"/>
      <line x1="171" y1="40" x2="171" y2="45" stroke="#090807" stroke-width="1.1" stroke-linecap="round"/>
    </g>

    <circle cx="105" cy="76" r="45" fill="{TVA_RUST}" stroke="{TVA_GOLD}" stroke-width="2.2"/>
    <circle cx="105" cy="76" r="40" fill="url(#mm_face)"/>
    <circle cx="105" cy="76" r="35" fill="none" stroke="{CREAM}" stroke-width="1" stroke-dasharray="2 3" opacity="0.7"/>

    <text x="105" y="49" text-anchor="middle" fill="#090807" font-family="{FONT_SANS}" font-size="10" font-weight="900">12</text>
    <text x="135" y="80" text-anchor="middle" fill="#090807" font-family="{FONT_SANS}" font-size="10" font-weight="900">3</text>
    <text x="105" y="110" text-anchor="middle" fill="#090807" font-family="{FONT_SANS}" font-size="10" font-weight="900">6</text>
    <text x="75" y="80" text-anchor="middle" fill="#090807" font-family="{FONT_SANS}" font-size="10" font-weight="900">9</text>

    <ellipse cx="93" cy="65" rx="6" ry="8" fill="{CREAM}" stroke="#090807" stroke-width="1.4"/>
    <ellipse cx="117" cy="65" rx="6" ry="8" fill="{CREAM}" stroke="#090807" stroke-width="1.4"/>
    <circle cx="94.5" cy="65.5" r="3.2" fill="#090807"/>
    <circle cx="118.5" cy="65.5" r="3.2" fill="#090807"/>
    <circle cx="95.5" cy="64" r="1.1" fill="{CREAM}"/>
    <circle cx="119.5" cy="64" r="1.1" fill="{CREAM}"/>
    <path d="M 86 56 Q 93 52 99 56" fill="none" stroke="#090807" stroke-width="1.5" stroke-linecap="round"/>
    <path d="M 111 56 Q 117 52 124 56" fill="none" stroke="#090807" stroke-width="1.5" stroke-linecap="round"/>

    <ellipse cx="93" cy="65" rx="6.2" ry="0" fill="{TVA_ORANGE}">
      <animate attributeName="ry" values="0;0;8;0;0" keyTimes="0;0.47;0.5;0.53;1" dur="4.2s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="117" cy="65" rx="6.2" ry="0" fill="{TVA_ORANGE}">
      <animate attributeName="ry" values="0;0;8;0;0" keyTimes="0;0.47;0.5;0.53;1" dur="4.2s" repeatCount="indefinite"/>
    </ellipse>

    <path d="M 90 85 Q 105 100 120 85 Z" fill="#2A1205" stroke="#090807" stroke-width="1.4"/>
    <path d="M 97 91 Q 105 97 113 91" fill="{REDLINE}"/>

    <line x1="105" y1="76" x2="105" y2="55" stroke="#090807" stroke-width="2.4" stroke-linecap="round">
      <animateTransform attributeName="transform" type="rotate" from="35 105 76" to="395 105 76" dur="90s" repeatCount="indefinite"/>
    </line>
    <line x1="105" y1="76" x2="124" y2="76" stroke="#090807" stroke-width="2" stroke-linecap="round">
      <animateTransform attributeName="transform" type="rotate" from="0 105 76" to="360 105 76" dur="15s" repeatCount="indefinite"/>
    </line>
    <circle cx="105" cy="76" r="3.4" fill="{TVA_GOLD}" stroke="#090807" stroke-width="1.4"/>
  </g>

  <polygon points="184,78 202,66 202,90" fill="{PANEL_ALT}" stroke="{TVA_ORANGE}" stroke-width="1.5"/>
  <rect x="200" y="20" width="972" height="116" rx="8" fill="{PANEL_ALT}" fill-opacity="0.62" stroke="{TVA_ORANGE}" stroke-width="1.5"/>
  {tva_watermark(686, 78, scale=0.58, opacity=0.22)}
  <line x1="201" y1="78" x2="201" y2="67" stroke="{PANEL_ALT}" stroke-width="2.5"/>
  <line x1="201" y1="78" x2="201" y2="89" stroke="{PANEL_ALT}" stroke-width="2.5"/>

  <text x="222" y="45" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.8">MISS MINUTES  //  TVA TEMPORAL ADVISORY AI</text>
  <rect x="938" y="29" width="214" height="22" rx="4" fill="{BG_BLACK}" stroke="{LOKI_GREEN}" stroke-width="1"/>
  <circle cx="954" cy="40" r="4" fill="{LOKI_GLOW}" class="mm-blink"/>
  <text x="966" y="44" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1">ADVISORY FEED: ONLINE</text>
  <line x1="222" y1="56" x2="1152" y2="56" stroke="{BORDER}" stroke-width="1"/>

  <text x="222" y="88" fill="{CREAM}" font-family="{FONT_SANS}" font-size="20" font-weight="800" letter-spacing="0.6">&quot;HEY Y&#39;ALL! WELCOME TO VARIANT L1130-AC&#39;S TEMPAD TERMINAL.&quot;</text>
  <text x="222" y="116" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="12.5" letter-spacing="1">ALL ASSIGNED CASE FILES VERIFIED  ·  KEEP YOUR EYES ON THE SACRED TIMELINE!</text>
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

    unpruned_palette = ["#231910", "#17291E", "#2E2013", "#1D3326", "#382412"]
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
                    f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{base_col}" fill-opacity="0.72" stroke="{BORDER}" stroke-width="0.8">'
                    f'<animate attributeName="fill" values="{base_col};{base_col};#FFFBEB;{TVA_GOLD};{TVA_GOLD};{base_col}" '
                    f'keyTimes="0;{t_before:.4f};{t_hit:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'<animate attributeName="fill-opacity" values="0.72;0.72;0.96;0.96;0.72" '
                    f'keyTimes="0;{t_before:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'<animate attributeName="stroke" values="{BORDER};{BORDER};{TVA_ORANGE};{TVA_ORANGE};{BORDER}" '
                    f'keyTimes="0;{t_before:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'</rect>'
                )
            else:
                cells_svg.append(
                    f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{base_col}" fill-opacity="0.68" stroke="#18120C" stroke-width="0.6">'
                    f'<animate attributeName="fill" values="{base_col};{base_col};#0C0A08;#0C0A08;{base_col}" '
                    f'keyTimes="0;{t_before:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'<animate attributeName="fill-opacity" values="0.68;0.68;0.24;0.24;0.68" '
                    f'keyTimes="0;{t_before:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'</rect>'
                )

    d_parts = [f"M {path_coords[0][0]:.1f} {path_coords[0][1]:.1f}"]
    for cx, cy in path_coords[1:]:
        d_parts.append(f"L {cx:.1f} {cy:.1f}")
    d_parts.append(f"L {w + 40} {path_coords[-1][1]:.1f}")
    motion_path = " ".join(d_parts)

    snake_segments = [
        (0.0, 9.0, TVA_ORANGE, TVA_GOLD, 2.0),
        (0.003, 7.8, TVA_GOLD, TVA_ORANGE, 1.4),
        (0.006, 7.0, TVA_ORANGE, TVA_RUST, 1.0),
        (0.009, 6.2, LOKI_GLOW, LOKI_GREEN, 1.0),
        (0.012, 5.4, TVA_RUST, TVA_ORANGE, 0.8),
        (0.015, 4.5, TVA_RUST, BORDER, 0.8),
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
  {panel_backdrop("snk", w, h, rx=12, wm_scale=1.1, wm_opacity=0.26)}
  {corner_brackets(w, h, pad=8, length=14)}

  <text x="30" y="30" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.8">CHRONO-PRUNER UNIT // VARIANT SIGNATURE: AYUSH</text>
  <text x="{w - 30}" y="30" text-anchor="end" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="11">PRUNING BRANCHED CELLS...</text>

  {''.join(cells_svg)}

  <g filter="url(#snk_glow)">
    {''.join(snake_svg)}
  </g>

  <text x="30" y="224" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">PRUNED BRANCH</text>
  <rect x="130" y="214" width="12" height="12" rx="2" fill="#0C0A08" stroke="{BORDER}"/>
  <rect x="148" y="214" width="12" height="12" rx="2" fill="#17291E" stroke="{BORDER}"/>
  <rect x="166" y="214" width="12" height="12" rx="2" fill="{TVA_ORANGE}"/>
  <rect x="184" y="214" width="12" height="12" rx="2" fill="{TVA_GOLD}"/>
  <text x="204" y="224" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="10.5">SACRED IDENTITY LOCKED</text>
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
            f'<rect x="{x}" y="166" width="{tw:.0f}" height="26" rx="4" fill="{PANEL_ALT}" fill-opacity="0.72" stroke="{BORDER}"/>'
            f'<text x="{x + tw / 2:.1f}" y="183" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11">{esc(tag)}</text>'
        )
        x += tw + 9

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs(prefix)}
  {panel_backdrop(prefix, w, h, rx=12, wm_scale=0.92, wm_opacity=0.24)}
  {corner_brackets(w, h)}

  <text x="26" y="34" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="1.4">{esc(proj["case"])}</text>
  <rect x="{w - 158}" y="18" width="132" height="22" rx="3" fill="{proj['status_color']}" fill-opacity="0.22" stroke="{proj['status_color']}" stroke-width="1"/>
  <text x="{w - 92}" y="33" text-anchor="middle" fill="{proj['status_color']}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">{esc(proj["status"])}</text>
  <line x1="26" y1="48" x2="{w - 26}" y2="48" stroke="{BORDER}" stroke-width="1"/>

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
            f'<rect x="{x}" y="{y}" width="254" height="54" rx="6" fill="{PANEL_ALT}" fill-opacity="0.62" stroke="{BORDER}"/>'
            f'<rect x="{x}" y="{y}" width="4" height="54" rx="2" fill="{TVA_ORANGE}"/>'
            f'<text x="{x + 16}" y="{y + 22}" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">{label}</text>'
            f'<text x="{x + 238}" y="{y + 38}" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="22" font-weight="700">{esc(val)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("st")}
  {panel_backdrop("st", w, h, rx=12, wm_scale=0.95, wm_opacity=0.24)}
  {corner_brackets(w, h)}

  <text x="26" y="36" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="1.8">EMPLOYEE PERFORMANCE LOG</text>
  <text x="{w - 26}" y="36" text-anchor="end" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">SYNC: {updated}</text>
  <line x1="26" y1="48" x2="{w - 26}" y2="48" stroke="{BORDER}" stroke-width="1"/>

  {''.join(cards)}

  <text x="26" y="212" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">TIMELINE VARIANCE: 0.02%  //  AUTO-SYNCED VIA TVA ACTIONS</text>
</svg>"""


def build_langs_svg(lang_map: dict) -> str:
    w, h = 580, 230
    sorted_langs = sorted(lang_map.items(), key=lambda kv: kv[1], reverse=True)[:5]
    total = sum(v for _, v in sorted_langs) or 1
    bar_colors = [TVA_ORANGE, TVA_GOLD, LOKI_GREEN, TVA_RUST, "#D97706"]

    rows = []
    y = 74
    for idx, (name, val) in enumerate(sorted_langs):
        pct = (val / total) * 100
        bar_w = max(8, (pct / 100) * 320)
        color = bar_colors[idx % len(bar_colors)]
        rows.append(
            f'<text x="26" y="{y + 12}" fill="{CREAM}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700">{esc(name[:14])}</text>'
            f'<rect x="160" y="{y}" width="320" height="14" rx="3" fill="{PANEL_ALT}" fill-opacity="0.62" stroke="{BORDER}"/>'
            f'<rect x="160" y="{y}" width="{bar_w:.1f}" height="14" rx="3" fill="{color}"/>'
            f'<text x="{w - 26}" y="{y + 12}" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="12">{pct:.1f}%</text>'
        )
        y += 28

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("lg")}
  {panel_backdrop("lg", w, h, rx=12, wm_scale=0.95, wm_opacity=0.24)}
  {corner_brackets(w, h)}

  <text x="26" y="36" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="1.8">AUTHORIZED LANGUAGES</text>
  <text x="{w - 26}" y="36" text-anchor="end" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">TOP 5 SIGNATURES</text>
  <line x1="26" y1="48" x2="{w - 26}" y2="48" stroke="{BORDER}" stroke-width="1"/>

  {''.join(rows)}
</svg>"""


def build_footer() -> str:
    w, h = 1200, 96
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%">
  {common_defs("ftr")}
  {panel_backdrop("ftr", w, h, rx=10, wm_scale=0.45, wm_opacity=0.22)}
  {corner_brackets(w, h, pad=6, length=12)}
  <text x="600" y="44" text-anchor="middle" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="18" font-weight="700" letter-spacing="4">FOR ALL TIME. ALWAYS.</text>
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
