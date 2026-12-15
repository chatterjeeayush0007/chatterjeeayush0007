#!/usr/bin/env python3
"""Generates sideways-animated, temporal-glitch 1200px TVA & Loki profile SVGs."""

import html
import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone

USERNAME = os.getenv("GH_USERNAME", "chatterjeeayush0007")
TOKEN = os.getenv("GITHUB_TOKEN", "")
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

# Dark Translucent Glass + Sparse Orange Gridlines + Loki Glitch Palette
BG_TOP = "#140F0B"
BG_BOT = "#090706"
PANEL_INSET = "#110C08"
GRID_ORANGE = "#E86A17"
BORDER = "#E86A17"
BORDER_DIM = "#543B24"
TVA_ORANGE = "#FF7A1A"
TVA_GOLD = "#F5B027"
TVA_AMBER = "#FDBA74"
TVA_RUST = "#9A3412"
LOKI_GREEN = "#10B981"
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
        "status_color": TVA_ORANGE,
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
    <!-- Single Sparse 52px Orange Grid -->
    <pattern id="{prefix}_grid" width="52" height="52" patternUnits="userSpaceOnUse">
      <path d="M 52 0 L 0 0 0 52" fill="none" stroke="{GRID_ORANGE}" stroke-width="0.85" stroke-opacity="0.34"/>
      <circle cx="0" cy="0" r="1.2" fill="{TVA_ORANGE}" fill-opacity="0.52"/>
    </pattern>
    <!-- Subtle CRT Scanlines -->
    <pattern id="{prefix}_scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="1" fill="#000000" fill-opacity="0.18"/>
    </pattern>
    <!-- Dark Translucent Smoked-Glass Panel Fill -->
    <linearGradient id="{prefix}_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{BG_TOP}" stop-opacity="0.82"/>
      <stop offset="100%" stop-color="{BG_BOT}" stop-opacity="0.88"/>
    </linearGradient>
    <linearGradient id="{prefix}_stripe" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{TVA_RUST}"/>
      <stop offset="35%" stop-color="{TVA_ORANGE}"/>
      <stop offset="70%" stop-color="{TVA_GOLD}"/>
      <stop offset="100%" stop-color="{LOKI_GLOW}"/>
    </linearGradient>
    <linearGradient id="{prefix}_beam" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{TVA_GOLD}" stop-opacity="0.2"/>
      <stop offset="25%" stop-color="{TVA_ORANGE}" stop-opacity="1"/>
      <stop offset="50%" stop-color="#FFFBEB" stop-opacity="1"/>
      <stop offset="75%" stop-color="{LOKI_GLOW}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{TVA_GOLD}" stop-opacity="0.2"/>
    </linearGradient>
    <filter id="{prefix}_glow" x="-25%" y="-25%" width="150%" height="150%">
      <feGaussianBlur stdDeviation="2.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>"""


def reveal_clip(clip_id: str, w: int, h: int, mode: str = "center", delay: float = 0.0, dur: float = 0.85) -> str:
    """SMIL clipPath that unfolds a panel sideways ('center', 'ltr', or 'rtl')."""
    total = delay + dur
    if delay > 0:
        kt = f"0;{delay / total:.3f};1"
        splines = "0 0 1 1; 0.16 1 0.3 1"
        if mode == "center":
            mid = w / 2
            x_vals = f"{mid:.1f};{mid:.1f};0"
            w_vals = f"0;0;{w}"
            x0 = f"{mid:.1f}"
        elif mode == "rtl":
            x_vals = f"{w};{w};0"
            w_vals = f"0;0;{w}"
            x0 = str(w)
        else:  # ltr
            x_vals = "0;0;0"
            w_vals = f"0;0;{w}"
            x0 = "0"
    else:
        kt = "0;1"
        splines = "0.16 1 0.3 1"
        if mode == "center":
            mid = w / 2
            x_vals = f"{mid:.1f};0"
            w_vals = f"0;{w}"
            x0 = f"{mid:.1f}"
        elif mode == "rtl":
            x_vals = f"{w};0"
            w_vals = f"0;{w}"
            x0 = str(w)
        else:
            x_vals = "0;0"
            w_vals = f"0;{w}"
            x0 = "0"

    x_anim = (
        f'<animate attributeName="x" values="{x_vals}" keyTimes="{kt}" '
        f'calcMode="spline" keySplines="{splines}" dur="{total:.2f}s" fill="freeze"/>'
        if mode != "ltr"
        else ""
    )
    return f"""
  <defs>
    <clipPath id="{clip_id}">
      <rect x="{x0}" y="0" width="0" height="{h}">
        {x_anim}
        <animate attributeName="width" values="{w_vals}" keyTimes="{kt}" calcMode="spline" keySplines="{splines}" dur="{total:.2f}s" fill="freeze"/>
      </rect>
    </clipPath>
  </defs>"""


def shutter_beams(prefix: str, w: int, h: int, mode: str = "center", delay: float = 0.0, dur: float = 0.85) -> str:
    """Glowing vertical TVA TemPad laser edges that ride the sideways opening seam and fade out."""
    total = delay + dur + 0.14
    t0 = delay / total
    t1 = (delay + dur) / total
    if delay > 0:
        kt_pos = f"0;{t0:.3f};{t1:.3f};1"
        sp_pos = "0 0 1 1; 0.16 1 0.3 1; 0 0 1 1"
        kt_op = f"0;{max(0.001, t0 - 0.005):.3f};{t0:.3f};{t1:.3f};1"
        op_vals = "0;0;1;0.95;0"
    else:
        kt_pos = f"0;{t1:.3f};1"
        sp_pos = "0.16 1 0.3 1; 0 0 1 1"
        kt_op = f"0;{t1:.3f};1"
        op_vals = "1;0.95;0"

    beams = []
    if mode == "center":
        mid = w / 2 - 2.5
        l_vals = f"{mid:.1f};{mid:.1f};0;0" if delay > 0 else f"{mid:.1f};0;0"
        r_vals = f"{mid:.1f};{mid:.1f};{w - 5};{w - 5}" if delay > 0 else f"{mid:.1f};{w - 5};{w - 5}"
        for start_x, vals in ((mid, l_vals), (mid, r_vals)):
            beams.append(
                f'<rect x="{start_x:.1f}" y="2" width="5" height="{h - 4}" rx="2" fill="url(#{prefix}_beam)" opacity="0">'
                f'<animate attributeName="x" values="{vals}" keyTimes="{kt_pos}" calcMode="spline" keySplines="{sp_pos}" dur="{total:.2f}s" fill="freeze"/>'
                f'<animate attributeName="opacity" values="{op_vals}" keyTimes="{kt_op}" dur="{total:.2f}s" fill="freeze"/>'
                f'</rect>'
            )
    elif mode == "rtl":
        vals = f"{w - 5};{w - 5};0;0" if delay > 0 else f"{w - 5};0;0"
        beams.append(
            f'<rect x="{w - 5}" y="2" width="5" height="{h - 4}" rx="2" fill="url(#{prefix}_beam)" opacity="0">'
            f'<animate attributeName="x" values="{vals}" keyTimes="{kt_pos}" calcMode="spline" keySplines="{sp_pos}" dur="{total:.2f}s" fill="freeze"/>'
            f'<animate attributeName="opacity" values="{op_vals}" keyTimes="{kt_op}" dur="{total:.2f}s" fill="freeze"/>'
            f'</rect>'
        )
    else:  # ltr
        vals = f"0;0;{w - 5};{w - 5}" if delay > 0 else f"0;{w - 5};{w - 5}"
        beams.append(
            f'<rect x="0" y="2" width="5" height="{h - 4}" rx="2" fill="url(#{prefix}_beam)" opacity="0">'
            f'<animate attributeName="x" values="{vals}" keyTimes="{kt_pos}" calcMode="spline" keySplines="{sp_pos}" dur="{total:.2f}s" fill="freeze"/>'
            f'<animate attributeName="opacity" values="{op_vals}" keyTimes="{kt_op}" dur="{total:.2f}s" fill="freeze"/>'
            f'</rect>'
        )

    return f'<g filter="url(#{prefix}_glow)">{"".join(beams)}</g>'


def glitch_css(prefix: str, period: float = 6.8, offset_delay: float = 0.0) -> str:
    """Scoped CSS keyframes for Loki time-slipping chromatic text glitch and horizontal CRT tears."""
    return f"""
    .{prefix}-g1 {{ opacity: 0; animation: {prefix}TearA {period:.1f}s steps(1, end) {offset_delay:.1f}s infinite; }}
    .{prefix}-g2 {{ opacity: 0; animation: {prefix}TearB {period:.1f}s steps(1, end) {offset_delay + 0.06:.1f}s infinite; }}
    .{prefix}-g3 {{ opacity: 0; animation: {prefix}TearC {period + 1.4:.1f}s steps(1, end) {offset_delay + 1.2:.1f}s infinite; }}
    .{prefix}-tg-green {{ opacity: 0; animation: {prefix}TextG {period:.1f}s steps(1, end) {offset_delay:.1f}s infinite; }}
    .{prefix}-tg-red {{ opacity: 0; animation: {prefix}TextR {period:.1f}s steps(1, end) {offset_delay:.1f}s infinite; }}
    .{prefix}-boot {{ opacity: 0; animation: {prefix}BootFlash 0.95s ease-out {offset_delay:.2f}s 1 forwards; }}
    @keyframes {prefix}TearA {{
      0%, 91%, 94.5%, 100% {{ opacity: 0; transform: translateX(0px); }}
      91.4% {{ opacity: 0.72; transform: translateX(-14px); }}
      92.3% {{ opacity: 0.45; transform: translateX(18px); }}
      93.4% {{ opacity: 0.65; transform: translateX(-8px); }}
    }}
    @keyframes {prefix}TearB {{
      0%, 91.5%, 94.8%, 100% {{ opacity: 0; transform: translateX(0px); }}
      92.0% {{ opacity: 0.68; transform: translateX(16px); }}
      93.0% {{ opacity: 0.50; transform: translateX(-12px); }}
    }}
    @keyframes {prefix}TearC {{
      0%, 93%, 95.8%, 100% {{ opacity: 0; transform: translateX(0px); }}
      93.6% {{ opacity: 0.55; transform: translateX(-18px); }}
      94.5% {{ opacity: 0.35; transform: translateX(10px); }}
    }}
    @keyframes {prefix}TextG {{
      0%, 91%, 94.2%, 100% {{ opacity: 0; transform: translate(0px, 0px); }}
      91.5% {{ opacity: 0.78; transform: translate(-4px, -1px); }}
      92.6% {{ opacity: 0.55; transform: translate(5px, 1px); }}
      93.5% {{ opacity: 0.72; transform: translate(-2px, 0px); }}
    }}
    @keyframes {prefix}TextR {{
      0%, 91%, 94.2%, 100% {{ opacity: 0; transform: translate(0px, 0px); }}
      91.5% {{ opacity: 0.68; transform: translate(4px, 1px); }}
      92.6% {{ opacity: 0.48; transform: translate(-5px, -1px); }}
      93.5% {{ opacity: 0.62; transform: translate(2px, 0px); }}
    }}
    @keyframes {prefix}BootFlash {{
      0%, 72% {{ opacity: 0; }}
      82% {{ opacity: 0.22; }}
      100% {{ opacity: 0; }}
    }}"""


def glitch_slices(prefix: str, w: int, h: int) -> str:
    """Thin horizontal TVA orange/emerald/gold glitch tear bars + subtle boot flash."""
    y1 = int(h * 0.28)
    y2 = int(h * 0.61)
    y3 = int(h * 0.78)
    return f"""
  <g pointer-events="none">
    <rect class="{prefix}-boot" x="2" y="2" width="{w - 4}" height="{h - 4}" rx="12" fill="{TVA_ORANGE}"/>
    <rect class="{prefix}-g1" x="18" y="{y1}" width="{int(w * 0.44)}" height="2.6" fill="{LOKI_GLOW}"/>
    <rect class="{prefix}-g1" x="{int(w * 0.58)}" y="{y1 + 5}" width="{int(w * 0.28)}" height="1.8" fill="{TVA_ORANGE}"/>
    <rect class="{prefix}-g2" x="{int(w * 0.22)}" y="{y2}" width="{int(w * 0.52)}" height="2.4" fill="{TVA_GOLD}"/>
    <rect class="{prefix}-g2" x="28" y="{y2 + 6}" width="{int(w * 0.24)}" height="1.8" fill="{REDLINE}"/>
    <rect class="{prefix}-g3" x="{int(w * 0.34)}" y="{y3}" width="{int(w * 0.48)}" height="2.2" fill="{LOKI_GLOW}"/>
  </g>"""


def panel_backdrop(prefix: str, w: int, h: int, rx: int = 12, stroke: str = BORDER) -> str:
    return f"""
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}" fill="url(#{prefix}_bg)" stroke="{stroke}" stroke-opacity="0.85" stroke-width="1.8"/>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}" fill="url(#{prefix}_grid)"/>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}" fill="url(#{prefix}_scan)"/>"""


def corner_brackets(w: int, h: int, pad: int = 9, length: int = 16) -> str:
    return f"""
  <g stroke="{TVA_ORANGE}" stroke-width="2" fill="none" opacity="0.92">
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
        col = LOKI_GLOW if i in (3, 6) else TVA_ORANGE
        bars.append(
            f'<rect x="{bx}" y="{by}" width="6" height="{bh}" rx="1.5" fill="{col}" opacity="0.9"/>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {common_defs("bnr")}
  {reveal_clip("bnr_reveal", w, h, mode="center", delay=0.0, dur=0.80)}
  <style>
    .pulse {{ stroke-dasharray: 14 8; animation: flow 10s linear infinite; }}
    .blink {{ animation: blinkAnim 2.2s steps(2, start) infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -220; }} }}
    @keyframes blinkAnim {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
    {glitch_css("bnr", period=6.4, offset_delay=0.0)}
  </style>

  <g clip-path="url(#bnr_reveal)">
    {panel_backdrop("bnr", w, h, rx=12)}
    <rect x="2" y="2" width="{w - 4}" height="5" rx="2.5" fill="url(#bnr_stripe)"/>
    {corner_brackets(w, h, pad=10)}

    <text x="36" y="38" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="13" font-weight="700" letter-spacing="2">TIME VARIANCE AUTHORITY  //  EMPLOYEE &amp; VARIANT REGISTRY</text>
    <rect x="915" y="21" width="248" height="23" rx="4" fill="{PANEL_INSET}" fill-opacity="0.78" stroke="{LOKI_GREEN}" stroke-width="1"/>
    <circle cx="933" cy="32.5" r="4.5" fill="{LOKI_GLOW}" class="blink"/>
    <text x="946" y="36.5" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="1.2">VARIANT L1130: AUTHORIZED</text>
    <line x1="36" y1="52" x2="{w - 36}" y2="52" stroke="{BORDER_DIM}" stroke-width="1"/>

    <rect x="812" y="64" width="351" height="74" rx="6" fill="{PANEL_INSET}" fill-opacity="0.78" stroke="{BORDER_DIM}" stroke-width="1.2"/>
    <line x1="1028" y1="72" x2="1028" y2="130" stroke="{BORDER_DIM}" stroke-width="1"/>
    <text x="826" y="83" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10">BRANCH STABILITY</text>
    <text x="1014" y="83" text-anchor="end" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="11" font-weight="700">99.98%</text>
    <text x="826" y="104" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10">NEXUS EVENTS</text>
    <text x="1014" y="104" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11" font-weight="700">0 DETECTED</text>
    <text x="826" y="125" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10">TEMPAD UNIT</text>
    <text x="1014" y="125" text-anchor="end" fill="{CREAM}" font-family="{FONT_MONO}" font-size="11" font-weight="700">MK-IV // 616</text>
    <text x="1044" y="83" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">AURA SIGNAL</text>
    {''.join(bars)}

    <line x1="36" y1="188" x2="{w - 36}" y2="188" stroke="{REDLINE}" stroke-width="1" stroke-dasharray="4 6" opacity="0.5"/>
    <text x="1042" y="181" fill="{REDLINE}" font-family="{FONT_MONO}" font-size="10" opacity="0.88">REDLINE THRESHOLD</text>
    <path d="M 36 158 Q 250 158, 380 158 T 720 158 T 1164 158" fill="none" stroke="url(#bnr_stripe)" stroke-width="3.2" filter="url(#bnr_glow)"/>
    <path d="M 36 158 Q 250 158, 380 158 T 720 158 T 1164 158" fill="none" stroke="{TVA_GOLD}" stroke-width="1.4" class="pulse"/>
    <path d="M 480 158 C 555 158, 605 124, 710 112" fill="none" stroke="{LOKI_GLOW}" stroke-width="2" opacity="0.92" class="pulse"/>
    <circle cx="710" cy="112" r="3.5" fill="{LOKI_GLOW}"/>
    <path d="M 760 158 C 830 158, 875 202, 975 210" fill="none" stroke="{REDLINE}" stroke-width="1.8" opacity="0.85" class="pulse"/>

    <!-- Main Identity with Loki Chromatic Time-Slipping Glitch Echo -->
    <text class="bnr-tg-green" x="38" y="106" fill="{LOKI_GLOW}" font-family="{FONT_SANS}" font-size="44" font-weight="800" letter-spacing="4">AYUSH CHATTERJEE</text>
    <text class="bnr-tg-red" x="38" y="106" fill="{REDLINE}" font-family="{FONT_SANS}" font-size="44" font-weight="800" letter-spacing="4">AYUSH CHATTERJEE</text>
    <text x="38" y="106" fill="{CREAM}" font-family="{FONT_SANS}" font-size="44" font-weight="800" letter-spacing="4">AYUSH CHATTERJEE</text>
    <text x="40" y="136" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="15.5" font-weight="700" letter-spacing="1.4">TEMPORAL SYSTEMS ENGINEER  ·  AI/ML  ·  FULL-STACK</text>

    <text x="38" y="222" fill="{MUTED}" font-family="{FONT_MONO}" font-size="12" letter-spacing="1.5">DIVISION: SACRED TIMELINE R&amp;D  //  KOLKATA-616</text>
    <text x="{w - 38}" y="222" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="2.2">FOR ALL TIME. ALWAYS.</text>

    {glitch_slices("bnr", w, h)}
  </g>
  {shutter_beams("bnr", w, h, mode="center", delay=0.0, dur=0.80)}
</svg>"""


def build_id_and_stack() -> str:
    """Combines TVA Employee ID Card (388px) + TemPad Loadout (796px), unfolding outward from their seam."""
    total_w, h = 1200, 360
    lw, rw, gap = 388, 796, 16

    id_rows = [
        ("EMPLOYEE NO.", "TVA-0007-IND"),
        ("DIVISION", "AI/ML &amp; BACKEND"),
        ("TIMELINE", "EARTH-616 // KOLKATA"),
        ("HANDLE", "@chatterjeeayush0007"),
    ]
    row_svg = []
    y = 198
    for label, val in id_rows:
        row_svg.append(
            f'<text x="26" y="{y}" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1">{label}</text>'
            f'<text x="{lw - 26}" y="{y}" text-anchor="end" fill="{CREAM}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">{val}</text>'
            f'<line x1="26" y1="{y + 8}" x2="{lw - 26}" y2="{y + 8}" stroke="{BORDER_DIM}" stroke-width="1" opacity="0.65"/>'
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

    blocks = []
    sy = 90
    for category, items in STACK_ROWS:
        blocks.append(
            f'<rect x="28" y="{sy - 16}" width="146" height="32" rx="4" fill="{PANEL_INSET}" fill-opacity="0.78" stroke="{BORDER_DIM}"/>'
            f'<rect x="34" y="{sy - 7}" width="6" height="14" rx="1" fill="{TVA_ORANGE}"/>'
            f'<text x="48" y="{sy + 4}" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">{esc(category)}</text>'
        )
        sx = 188
        for item in items:
            pill_w = max(84, len(item) * 8.4 + 24)
            blocks.append(
                f'<rect x="{sx}" y="{sy - 16}" width="{pill_w:.0f}" height="32" rx="5" fill="{PANEL_INSET}" fill-opacity="0.74" stroke="{TVA_ORANGE}" stroke-opacity="0.75" stroke-width="1.1"/>'
                f'<text x="{sx + pill_w / 2:.1f}" y="{sy + 4}" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="12">{esc(item)}</text>'
            )
            sx += pill_w + 10
        sy += 61

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {h}" width="{total_w}" height="{h}">
  {common_defs("ids")}
  {reveal_clip("ids_l_reveal", lw, h, mode="rtl", delay=0.14, dur=0.78)}
  {reveal_clip("ids_r_reveal", rw, h, mode="ltr", delay=0.14, dur=0.84)}
  <style>
    {glitch_css("ids", period=7.6, offset_delay=0.14)}
  </style>

  <!-- LEFT PANEL: OFFICIAL TVA EMPLOYEE ID CARD (Unfolds Right-to-Left from Seam) -->
  <g transform="translate(0, 0)">
    <g clip-path="url(#ids_l_reveal)">
      {panel_backdrop("ids", lw, h, rx=14, stroke=TVA_ORANGE)}

      <rect x="152" y="12" width="84" height="12" rx="6" fill="#050505" stroke="{BORDER}" stroke-width="1.5"/>

      <rect x="20" y="34" width="{lw - 40}" height="28" rx="4" fill="{PANEL_INSET}" fill-opacity="0.82" stroke="{TVA_ORANGE}" stroke-width="1.2"/>
      <text x="{lw / 2:.0f}" y="52" text-anchor="middle" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="12" font-weight="900" letter-spacing="1.8">TIME VARIANCE AUTHORITY · ID</text>

      <rect x="24" y="72" width="86" height="98" rx="6" fill="{PANEL_INSET}" fill-opacity="0.78" stroke="{LOKI_GREEN}" stroke-width="1.5"/>
      <path d="M 48 112 C 40 94, 43 79, 54 78 C 49 88, 52 100, 59 108 Z" fill="{TVA_GOLD}"/>
      <path d="M 86 112 C 94 94, 91 79, 80 78 C 85 88, 82 100, 75 108 Z" fill="{TVA_GOLD}"/>
      <circle cx="67" cy="116" r="12" fill="{LOKI_GREEN}" fill-opacity="0.28" stroke="{LOKI_GLOW}" stroke-width="1.3"/>
      <text x="67" y="120" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="10" font-weight="700">L1130</text>
      <rect x="31" y="142" width="72" height="20" rx="3" fill="{TVA_RUST}" fill-opacity="0.45" stroke="{TVA_ORANGE}" stroke-width="1"/>
      <text x="67" y="155" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_SANS}" font-size="11" font-weight="900" letter-spacing="1.5">TVA</text>

      <text class="ids-tg-green" x="124" y="90" fill="{LOKI_GLOW}" font-family="{FONT_SANS}" font-size="16.5" font-weight="800" letter-spacing="0.5">AYUSH CHATTERJEE</text>
      <text x="124" y="90" fill="{CREAM}" font-family="{FONT_SANS}" font-size="16.5" font-weight="800" letter-spacing="0.5">AYUSH CHATTERJEE</text>
      <text x="124" y="109" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="11" font-weight="700">TEMPORAL SYSTEMS ENG.</text>
      <rect x="124" y="119" width="166" height="21" rx="3" fill="{LOKI_GREEN}" fill-opacity="0.18" stroke="{LOKI_GLOW}" stroke-width="1"/>
      <text x="207" y="133" text-anchor="middle" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">VARIANT // L1130-AC</text>
      <text x="124" y="161" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11" font-weight="700">CLEARANCE: LEVEL 05</text>

      <line x1="24" y1="179" x2="{lw - 24}" y2="179" stroke="{BORDER_DIM}" stroke-width="1.2"/>

      {''.join(row_svg)}
      {''.join(barcode_svg)}

      <g transform="translate(332, 314) rotate(-8)">
        <circle cx="0" cy="0" r="23" fill="{PANEL_INSET}" fill-opacity="0.78" stroke="{TVA_ORANGE}" stroke-width="1.6" stroke-dasharray="3 2"/>
        <circle cx="0" cy="0" r="18" fill="none" stroke="{TVA_GOLD}" stroke-width="1"/>
        <text x="0" y="-2" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="8.5" font-weight="900">TVA</text>
        <text x="0" y="8" text-anchor="middle" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="6.5" font-weight="700">VERIFIED</text>
      </g>

      <text x="{lw / 2:.0f}" y="348" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="2">FOR ALL TIME. ALWAYS.</text>
      {glitch_slices("ids", lw, h)}
    </g>
    {shutter_beams("ids", lw, h, mode="rtl", delay=0.14, dur=0.78)}
  </g>

  <!-- RIGHT PANEL: TEMPAD EQUIPMENT & CLEARANCE LOADOUT (Unfolds Left-to-Right from Seam) -->
  <g transform="translate({lw + gap}, 0)">
    <g clip-path="url(#ids_r_reveal)">
      {panel_backdrop("ids", rw, h, rx=14)}
      {corner_brackets(rw, h)}

      <text x="28" y="40" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="2">TEMPAD EQUIPMENT &amp; CLEARANCE LOADOUT</text>
      <text x="{rw - 28}" y="40" text-anchor="end" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="11">FILE // L1130-TECH</text>
      <line x1="28" y1="54" x2="{rw - 28}" y2="54" stroke="{BORDER_DIM}" stroke-width="1"/>

      {''.join(blocks)}

      <rect x="672" y="74" width="96" height="154" rx="6" fill="{PANEL_INSET}" fill-opacity="0.78" stroke="{BORDER_DIM}" stroke-width="1.2"/>
      <text x="720" y="93" text-anchor="middle" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1">SYS.CORE</text>
      <line x1="682" y1="101" x2="758" y2="101" stroke="{BORDER_DIM}" stroke-width="1"/>
      <text x="720" y="122" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5">RUNTIME</text>
      <text x="720" y="138" text-anchor="middle" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="12" font-weight="700">100%</text>
      <text x="720" y="162" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5">CLEARANCE</text>
      <text x="720" y="178" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="12" font-weight="700">LVL-05</text>
      <text x="720" y="202" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5">UPLINK</text>
      <text x="720" y="218" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">ACTIVE</text>

      <line x1="28" y1="316" x2="{rw - 28}" y2="316" stroke="{BORDER_DIM}" stroke-width="1"/>
      <text x="28" y="338" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">TERMINAL: WINDOWS · VS CODE · POWERSHELL · GIT/GITHUB</text>
      <text x="{rw - 28}" y="338" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11">TEMPORAL AURA: NOMINAL</text>
      {glitch_slices("ids", rw, h)}
    </g>
    {shutter_beams("ids", rw, h, mode="ltr", delay=0.14, dur=0.84)}
  </g>
</svg>"""


def build_miss_minutes() -> str:
    """Renders an animated Miss Minutes TVA retro clock mascot with sideways CRT unfold & glitch."""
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
            f'<rect x="{bx}" y="{y1}" width="8" height="{h1}" rx="2" fill="{TVA_ORANGE}" opacity="0.9">'
            f'<animate attributeName="height" values="{h1};{h2};{h1}" dur="{dur}" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{y1};{y2};{y1}" dur="{dur}" repeatCount="indefinite"/>'
            f'</rect>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {common_defs("mm")}
  {reveal_clip("mm_reveal", w, h, mode="center", delay=0.22, dur=0.78)}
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
    {glitch_css("mm", period=8.2, offset_delay=0.22)}
  </style>

  <g clip-path="url(#mm_reveal)">
    {panel_backdrop("mm", w, h, rx=12)}
    {corner_brackets(w, h, pad=8, length=14)}

    <g>
      <animateTransform attributeName="transform" type="translate" values="0 1; 0 -3; 0 1" dur="3.2s" repeatCount="indefinite"/>

      <line x1="92" y1="116" x2="88" y2="132" stroke="{TVA_ORANGE}" stroke-width="4" stroke-linecap="round"/>
      <line x1="118" y1="116" x2="122" y2="132" stroke="{TVA_ORANGE}" stroke-width="4" stroke-linecap="round"/>
      <ellipse cx="83" cy="134" rx="10" ry="5" fill="{TVA_RUST}" stroke="{TVA_GOLD}" stroke-width="1.2"/>
      <ellipse cx="127" cy="134" rx="10" ry="5" fill="{TVA_RUST}" stroke="{TVA_GOLD}" stroke-width="1.2"/>

      <path d="M 63 82 Q 44 90 57 104" fill="none" stroke="{TVA_ORANGE}" stroke-width="4.5" stroke-linecap="round"/>
      <circle cx="59" cy="105" r="7.5" fill="{CREAM}" stroke="#0E0B08" stroke-width="1.5"/>

      <g>
        <animateTransform attributeName="transform" type="rotate" values="-12 146 78; 16 146 78; -12 146 78" dur="1.6s" repeatCount="indefinite"/>
        <path d="M 146 78 Q 165 66 167 48" fill="none" stroke="{TVA_ORANGE}" stroke-width="4.5" stroke-linecap="round"/>
        <ellipse cx="168" cy="43" rx="8.5" ry="9.5" fill="{CREAM}" stroke="#0E0B08" stroke-width="1.5"/>
        <line x1="165" y1="40" x2="165" y2="45" stroke="#0E0B08" stroke-width="1.1" stroke-linecap="round"/>
        <line x1="168" y1="39" x2="168" y2="45" stroke="#0E0B08" stroke-width="1.1" stroke-linecap="round"/>
        <line x1="171" y1="40" x2="171" y2="45" stroke="#0E0B08" stroke-width="1.1" stroke-linecap="round"/>
      </g>

      <circle cx="105" cy="76" r="44" fill="{TVA_RUST}" stroke="{TVA_GOLD}" stroke-width="2.2"/>
      <circle cx="105" cy="76" r="39" fill="url(#mm_face)"/>
      <circle cx="105" cy="76" r="34" fill="none" stroke="{CREAM}" stroke-width="1" stroke-dasharray="2 3" opacity="0.75"/>

      <text x="105" y="49" text-anchor="middle" fill="#0E0B08" font-family="{FONT_SANS}" font-size="10" font-weight="900">12</text>
      <text x="135" y="80" text-anchor="middle" fill="#0E0B08" font-family="{FONT_SANS}" font-size="10" font-weight="900">3</text>
      <text x="105" y="110" text-anchor="middle" fill="#0E0B08" font-family="{FONT_SANS}" font-size="10" font-weight="900">6</text>
      <text x="75" y="80" text-anchor="middle" fill="#0E0B08" font-family="{FONT_SANS}" font-size="10" font-weight="900">9</text>

      <ellipse cx="93" cy="65" rx="6" ry="8" fill="{CREAM}" stroke="#0E0B08" stroke-width="1.4"/>
      <ellipse cx="117" cy="65" rx="6" ry="8" fill="{CREAM}" stroke="#0E0B08" stroke-width="1.4"/>
      <circle cx="94.5" cy="65.5" r="3.2" fill="#0E0B08"/>
      <circle cx="118.5" cy="65.5" r="3.2" fill="#0E0B08"/>
      <circle cx="95.5" cy="64" r="1.1" fill="{CREAM}"/>
      <circle cx="119.5" cy="64" r="1.1" fill="{CREAM}"/>
      <path d="M 86 56 Q 93 52 99 56" fill="none" stroke="#0E0B08" stroke-width="1.5" stroke-linecap="round"/>
      <path d="M 111 56 Q 117 52 124 56" fill="none" stroke="#0E0B08" stroke-width="1.5" stroke-linecap="round"/>

      <ellipse cx="93" cy="65" rx="6.2" ry="0" fill="{TVA_ORANGE}">
        <animate attributeName="ry" values="0;0;8;0;0" keyTimes="0;0.47;0.5;0.53;1" dur="4.2s" repeatCount="indefinite"/>
      </ellipse>
      <ellipse cx="117" cy="65" rx="6.2" ry="0" fill="{TVA_ORANGE}">
        <animate attributeName="ry" values="0;0;8;0;0" keyTimes="0;0.47;0.5;0.53;1" dur="4.2s" repeatCount="indefinite"/>
      </ellipse>

      <path d="M 90 85 Q 105 100 120 85 Z" fill="#2A1205" stroke="#0E0B08" stroke-width="1.4"/>
      <path d="M 97 91 Q 105 97 113 91" fill="{REDLINE}"/>

      <line x1="105" y1="76" x2="105" y2="55" stroke="#0E0B08" stroke-width="2.4" stroke-linecap="round">
        <animateTransform attributeName="transform" type="rotate" from="35 105 76" to="395 105 76" dur="90s" repeatCount="indefinite"/>
      </line>
      <line x1="105" y1="76" x2="124" y2="76" stroke="#0E0B08" stroke-width="2" stroke-linecap="round">
        <animateTransform attributeName="transform" type="rotate" from="0 105 76" to="360 105 76" dur="15s" repeatCount="indefinite"/>
      </line>
      <circle cx="105" cy="76" r="3.4" fill="{TVA_GOLD}" stroke="#0E0B08" stroke-width="1.4"/>
    </g>

    <polygon points="184,78 202,66 202,90" fill="{PANEL_INSET}" fill-opacity="0.78" stroke="{TVA_ORANGE}" stroke-width="1.5"/>
    <rect x="200" y="20" width="972" height="116" rx="8" fill="{PANEL_INSET}" fill-opacity="0.76" stroke="{TVA_ORANGE}" stroke-width="1.5"/>

    <text x="222" y="45" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.8">MISS MINUTES  //  TVA TEMPORAL ADVISORY AI</text>
    <rect x="938" y="29" width="214" height="22" rx="4" fill="#090706" fill-opacity="0.82" stroke="{LOKI_GREEN}" stroke-width="1"/>
    <circle cx="954" cy="40" r="4" fill="{LOKI_GLOW}" class="mm-blink"/>
    <text x="966" y="44" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1">ADVISORY FEED: ONLINE</text>
    <line x1="222" y1="56" x2="1152" y2="56" stroke="{BORDER_DIM}" stroke-width="1"/>

    <text x="222" y="88" fill="{CREAM}" font-family="{FONT_SANS}" font-size="19.5" font-weight="800" letter-spacing="0.5">&quot;HEY Y&#39;ALL! WELCOME TO VARIANT L1130-AC&#39;S TEMPAD TERMINAL.&quot;</text>
    <text x="222" y="116" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="12.5" letter-spacing="1">ALL ASSIGNED CASE FILES VERIFIED  ·  KEEP YOUR EYES ON THE SACRED TIMELINE!</text>

    <line x1="986" y1="68" x2="986" y2="124" stroke="{BORDER_DIM}" stroke-width="1"/>
    <text x="1071" y="75" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9" letter-spacing="1">VOICE CADENCE</text>
    {''.join(eq_bars)}

    {glitch_slices("mm", w, h)}
  </g>
  {shutter_beams("mm", w, h, mode="center", delay=0.22, dur=0.78)}
</svg>"""


def build_project_card(proj: dict, idx: int) -> str:
    """Renders a 600px half-width project card unfolding outward from the 2x2 center spine with glitch."""
    svg_w = 600
    card_w, card_h = 592, 220
    is_left = idx in (1, 3)
    x_off = 0 if is_left else 8
    svg_h = 228 if idx in (1, 2) else 220
    mode = "rtl" if is_left else "ltr"
    delay = 0.28 if idx in (1, 2) else 0.42
    period = 6.6 + idx * 0.7
    prefix = f"p{idx}"

    tags_svg = []
    tx = 26
    for tag in proj["tags"]:
        tw = max(72, len(tag) * 7.8 + 22)
        tags_svg.append(
            f'<rect x="{tx}" y="166" width="{tw:.0f}" height="26" rx="4" fill="{PANEL_INSET}" fill-opacity="0.78" stroke="{BORDER_DIM}"/>'
            f'<text x="{tx + tw / 2:.1f}" y="183" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11">{esc(tag)}</text>'
        )
        tx += tw + 9

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {svg_w} {svg_h}" width="{svg_w}" height="{svg_h}">
  {common_defs(prefix)}
  {reveal_clip(f"{prefix}_reveal", card_w, card_h, mode=mode, delay=delay, dur=0.76)}
  <style>
    {glitch_css(prefix, period=period, offset_delay=delay)}
  </style>

  <g transform="translate({x_off}, 0)">
    <g clip-path="url(#{prefix}_reveal)">
      {panel_backdrop(prefix, card_w, card_h, rx=12)}
      {corner_brackets(card_w, card_h)}

      <text x="26" y="34" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="1.4">{esc(proj["case"])}</text>
      <rect x="{card_w - 158}" y="18" width="132" height="22" rx="3" fill="{PANEL_INSET}" fill-opacity="0.8" stroke="{proj['status_color']}" stroke-width="1"/>
      <text x="{card_w - 92}" y="33" text-anchor="middle" fill="{proj['status_color']}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">{esc(proj["status"])}</text>
      <line x1="26" y1="48" x2="{card_w - 26}" y2="48" stroke="{BORDER_DIM}" stroke-width="1"/>

      <rect x="448" y="60" width="118" height="92" rx="6" fill="{PANEL_INSET}" fill-opacity="0.78" stroke="{BORDER_DIM}" stroke-width="1.1"/>
      <text x="507" y="77" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9">{esc(proj["spec_k1"])}</text>
      <text x="507" y="93" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{esc(proj["spec_v1"])}</text>
      <line x1="458" y1="104" x2="556" y2="104" stroke="{BORDER_DIM}" stroke-width="1"/>
      <text x="507" y="121" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9">{esc(proj["spec_k2"])}</text>
      <text x="507" y="137" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{esc(proj["spec_v2"])}</text>

      <!-- Project Title with Chromatic Temporal Glitch -->
      <text class="{prefix}-tg-green" x="26" y="88" fill="{LOKI_GLOW}" font-family="{FONT_SANS}" font-size="26" font-weight="800" letter-spacing="1.2">{esc(proj["title"])}</text>
      <text class="{prefix}-tg-red" x="26" y="88" fill="{REDLINE}" font-family="{FONT_SANS}" font-size="26" font-weight="800" letter-spacing="1.2">{esc(proj["title"])}</text>
      <text x="26" y="88" fill="{CREAM}" font-family="{FONT_SANS}" font-size="26" font-weight="800" letter-spacing="1.2">{esc(proj["title"])}</text>
      <text x="26" y="118" fill="{MUTED}" font-family="{FONT_SANS}" font-size="14">{esc(proj["line1"])}</text>
      <text x="26" y="140" fill="{MUTED}" font-family="{FONT_SANS}" font-size="14">{esc(proj["line2"])}</text>

      {''.join(tags_svg)}
      {glitch_slices(prefix, card_w, card_h)}
    </g>
    {shutter_beams(prefix, card_w, card_h, mode=mode, delay=delay, dur=0.76)}
  </g>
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


def build_telemetry_row(stats: dict) -> str:
    """Combines Performance Log (592px) + Languages (592px), unfolding outward from center seam."""
    total_w, h = 1200, 230
    cw, gap = 592, 16
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d UTC")

    metrics = [
        ("COMMITS (1Y)", stats["commits"]),
        ("OWN REPOS", stats["repos"]),
        ("TOTAL STARS", stats["stars"]),
        ("PULL REQUESTS", stats["prs"]),
    ]
    stat_cards = []
    coords = [(24, 68), (304, 68), (24, 136), (304, 136)]
    for (label, val), (x, y) in zip(metrics, coords):
        stat_cards.append(
            f'<rect x="{x}" y="{y}" width="264" height="54" rx="6" fill="{PANEL_INSET}" fill-opacity="0.78" stroke="{BORDER_DIM}"/>'
            f'<rect x="{x}" y="{y}" width="4" height="54" rx="2" fill="{TVA_ORANGE}"/>'
            f'<text x="{x + 16}" y="{y + 22}" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">{label}</text>'
            f'<text x="{x + 248}" y="{y + 38}" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="22" font-weight="700">{esc(val)}</text>'
        )

    sorted_langs = sorted(stats["languages"].items(), key=lambda kv: kv[1], reverse=True)[:5]
    total_lang = sum(v for _, v in sorted_langs) or 1
    bar_colors = [TVA_ORANGE, TVA_GOLD, LOKI_GREEN, TVA_RUST, "#D97706"]
    lang_rows = []
    ly = 74
    for idx, (name, val) in enumerate(sorted_langs):
        pct = (val / total_lang) * 100
        bar_w = max(8, (pct / 100) * 330)
        color = bar_colors[idx % len(bar_colors)]
        lang_rows.append(
            f'<text x="26" y="{ly + 12}" fill="{CREAM}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700">{esc(name[:14])}</text>'
            f'<rect x="160" y="{ly}" width="330" height="14" rx="3" fill="{PANEL_INSET}" fill-opacity="0.78" stroke="{BORDER_DIM}"/>'
            f'<rect x="160" y="{ly}" width="{bar_w:.1f}" height="14" rx="3" fill="{color}"/>'
            f'<text x="{cw - 24}" y="{ly + 12}" text-anchor="end" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="12">{pct:.1f}%</text>'
        )
        ly += 28

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {h}" width="{total_w}" height="{h}">
  {common_defs("tel")}
  {reveal_clip("tel_l_reveal", cw, h, mode="rtl", delay=0.35, dur=0.78)}
  {reveal_clip("tel_r_reveal", cw, h, mode="ltr", delay=0.35, dur=0.78)}
  <style>
    {glitch_css("tel", period=7.8, offset_delay=0.35)}
  </style>

  <!-- LEFT PANEL: EMPLOYEE PERFORMANCE LOG -->
  <g transform="translate(0, 0)">
    <g clip-path="url(#tel_l_reveal)">
      {panel_backdrop("tel", cw, h, rx=12)}
      {corner_brackets(cw, h)}

      <text x="24" y="36" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="1.8">EMPLOYEE PERFORMANCE LOG</text>
      <text x="{cw - 24}" y="36" text-anchor="end" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">SYNC: {updated}</text>
      <line x1="24" y1="48" x2="{cw - 24}" y2="48" stroke="{BORDER_DIM}" stroke-width="1"/>

      {''.join(stat_cards)}

      <text x="24" y="212" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">TIMELINE VARIANCE: 0.02%  //  AUTO-SYNCED VIA TVA ACTIONS</text>
      {glitch_slices("tel", cw, h)}
    </g>
    {shutter_beams("tel", cw, h, mode="rtl", delay=0.35, dur=0.78)}
  </g>

  <!-- RIGHT PANEL: AUTHORIZED LANGUAGES -->
  <g transform="translate({cw + gap}, 0)">
    <g clip-path="url(#tel_r_reveal)">
      {panel_backdrop("tel", cw, h, rx=12)}
      {corner_brackets(cw, h)}

      <text x="26" y="36" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="1.8">AUTHORIZED LANGUAGES</text>
      <text x="{cw - 24}" y="36" text-anchor="end" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">TOP 5 SIGNATURES</text>
      <line x1="26" y1="48" x2="{cw - 24}" y2="48" stroke="{BORDER_DIM}" stroke-width="1"/>

      {''.join(lang_rows)}
      {glitch_slices("tel", cw, h)}
    </g>
    {shutter_beams("tel", cw, h, mode="ltr", delay=0.35, dur=0.78)}
  </g>
</svg>"""


def build_chrono_pruner_snake() -> str:
    """Renders a TVA Chrono-Pruner snake pruning the board to spell AYUSH, with sideways boot & glitch."""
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

    unpruned_palette = ["#261B12", "#17291E", "#332215", "#1D3326", "#3D2714"]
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
                    f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{base_col}" fill-opacity="0.82" stroke="{BORDER_DIM}" stroke-width="0.8">'
                    f'<animate attributeName="fill" values="{base_col};{base_col};#FFFBEB;{TVA_GOLD};{TVA_GOLD};{base_col}" '
                    f'keyTimes="0;{t_before:.4f};{t_hit:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'<animate attributeName="fill-opacity" values="0.82;0.82;0.96;0.96;0.82" '
                    f'keyTimes="0;{t_before:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'<animate attributeName="stroke" values="{BORDER_DIM};{BORDER_DIM};{TVA_ORANGE};{TVA_ORANGE};{BORDER_DIM}" '
                    f'keyTimes="0;{t_before:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'</rect>'
                )
            else:
                cells_svg.append(
                    f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{base_col}" fill-opacity="0.76" stroke="#1C140D" stroke-width="0.6">'
                    f'<animate attributeName="fill" values="{base_col};{base_col};{PANEL_INSET};{PANEL_INSET};{base_col}" '
                    f'keyTimes="0;{t_before:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'<animate attributeName="fill-opacity" values="0.76;0.76;0.34;0.34;0.76" '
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
        (0.015, 4.5, TVA_RUST, BORDER_DIM, 0.8),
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

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {common_defs("snk")}
  {reveal_clip("snk_reveal", w, h, mode="center", delay=0.40, dur=0.80)}
  <style>
    {glitch_css("snk", period=8.8, offset_delay=0.40)}
  </style>

  <g clip-path="url(#snk_reveal)">
    {panel_backdrop("snk", w, h, rx=12)}
    {corner_brackets(w, h, pad=8, length=14)}

    <text x="30" y="30" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.8">CHRONO-PRUNER UNIT // VARIANT SIGNATURE: AYUSH</text>
    <text x="{w - 30}" y="30" text-anchor="end" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="11">PRUNING BRANCHED CELLS...</text>

    <rect x="28" y="48" width="108" height="156" rx="6" fill="{PANEL_INSET}" fill-opacity="0.78" stroke="{BORDER_DIM}"/>
    <text x="82" y="69" text-anchor="middle" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">PRUNE CHARGE</text>
    <line x1="38" y1="77" x2="126" y2="77" stroke="{BORDER_DIM}"/>
    <text x="82" y="102" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="18" font-weight="700">100%</text>
    <text x="82" y="128" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9">MATRIX CELLS</text>
    <text x="82" y="145" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="13" font-weight="700">39 × 7</text>
    <rect x="42" y="164" width="80" height="22" rx="3" fill="{LOKI_GREEN}" fill-opacity="0.2" stroke="{LOKI_GLOW}"/>
    <text x="82" y="179" text-anchor="middle" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">ACTIVE</text>

    <rect x="1064" y="48" width="108" height="156" rx="6" fill="{PANEL_INSET}" fill-opacity="0.78" stroke="{BORDER_DIM}"/>
    <text x="1118" y="69" text-anchor="middle" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">TARGET SIG</text>
    <line x1="1074" y1="77" x2="1162" y2="77" stroke="{BORDER_DIM}"/>
    <text x="1118" y="104" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="16" font-weight="700">AYUSH</text>
    <text x="1118" y="128" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9">ACTIVE NODES</text>
    <text x="1118" y="145" text-anchor="middle" fill="{CREAM}" font-family="{FONT_MONO}" font-size="13" font-weight="700">79 / 273</text>
    <rect x="1078" y="164" width="80" height="22" rx="3" fill="{TVA_RUST}" fill-opacity="0.35" stroke="{TVA_ORANGE}"/>
    <text x="1118" y="179" text-anchor="middle" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">LOCKED</text>

    {''.join(cells_svg)}

    <g filter="url(#snk_glow)">
      {''.join(snake_svg)}
    </g>

    <text x="30" y="224" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">PRUNED BRANCH</text>
    <rect x="130" y="214" width="12" height="12" rx="2" fill="{PANEL_INSET}" fill-opacity="0.7" stroke="{BORDER_DIM}"/>
    <rect x="148" y="214" width="12" height="12" rx="2" fill="#17291E" stroke="{BORDER_DIM}"/>
    <rect x="166" y="214" width="12" height="12" rx="2" fill="{TVA_ORANGE}"/>
    <rect x="184" y="214" width="12" height="12" rx="2" fill="{TVA_GOLD}"/>
    <text x="204" y="224" fill="{TVA_GOLD}" font-family="{FONT_MONO}" font-size="10.5">SACRED IDENTITY LOCKED</text>
    <text x="{w - 30}" y="224" text-anchor="end" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">AYUSH.EXE // TVA TEMPORAL GRAPH</text>

    {glitch_slices("snk", w, h)}
  </g>
  {shutter_beams("snk", w, h, mode="center", delay=0.40, dur=0.80)}
</svg>"""


def build_footer() -> str:
    w, h = 1200, 96
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {common_defs("ftr")}
  {reveal_clip("ftr_reveal", w, h, mode="center", delay=0.46, dur=0.72)}
  <style>
    {glitch_css("ftr", period=9.0, offset_delay=0.46)}
  </style>

  <g clip-path="url(#ftr_reveal)">
    {panel_backdrop("ftr", w, h, rx=10)}
    {corner_brackets(w, h, pad=6, length=12)}
    <line x1="48" y1="48" x2="360" y2="48" stroke="{BORDER_DIM}" stroke-width="1" stroke-dasharray="6 4"/>
    <line x1="840" y1="48" x2="1152" y2="48" stroke="{BORDER_DIM}" stroke-width="1" stroke-dasharray="6 4"/>
    <text class="ftr-tg-green" x="600" y="44" text-anchor="middle" fill="{LOKI_GLOW}" font-family="{FONT_MONO}" font-size="18" font-weight="700" letter-spacing="4">FOR ALL TIME. ALWAYS.</text>
    <text x="600" y="44" text-anchor="middle" fill="{TVA_ORANGE}" font-family="{FONT_MONO}" font-size="18" font-weight="700" letter-spacing="4">FOR ALL TIME. ALWAYS.</text>
    <text x="600" y="70" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="12" letter-spacing="2">TIME VARIANCE AUTHORITY  ·  EMPLOYEE FILE #L1130-AC  ·  AYUSH CHATTERJEE</text>
    {glitch_slices("ftr", w, h)}
  </g>
  {shutter_beams("ftr", w, h, mode="center", delay=0.46, dur=0.72)}
</svg>"""


def write_svg(filename: str, content: str) -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated {path}")


def main() -> None:
    for obsolete in ("project-aethershift.svg", "tva-dossier.svg", "tempad-stack.svg", "tva-stats.svg", "tva-langs.svg"):
        old_path = os.path.join(OUT_DIR, obsolete)
        if os.path.exists(old_path):
            os.remove(old_path)

    write_svg("tva-banner.svg", build_banner())
    write_svg("tva-id-stack.svg", build_id_and_stack())
    write_svg("miss-minutes.svg", build_miss_minutes())
    write_svg("tva-snake.svg", build_chrono_pruner_snake())
    for idx, proj in enumerate(PROJECTS, start=1):
        write_svg(proj["file"], build_project_card(proj, idx))

    stats = fetch_github_telemetry()
    write_svg("tva-telemetry.svg", build_telemetry_row(stats))
    write_svg("tva-footer.svg", build_footer())


if __name__ == "__main__":
    main()
