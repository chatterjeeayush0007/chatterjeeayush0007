#!/usr/bin/env python3
"""Generates 1200px TVA (Miss Minutes, 6s hold) -> Hyper-Glitch -> Loki Green + Gold (Loki Crown) SVGs."""

import html
import json
import os
import re
import urllib.error
import urllib.request
from datetime import datetime, timezone

USERNAME = os.getenv("GH_USERNAME", "chatterjeeayush0007")
TOKEN = os.getenv("GITHUB_TOKEN", "")
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

# Single-Shot Takeover Clock (0.00s delay across all panels & badges, no scanner)
TAKEOVER_DUR = 7.50  # 0.00-6.00s TVA Orange (Miss Minutes) -> 6.00-7.44s Hyper Glitch -> Permanent Loki Green + Gold

FONT_MONO = "'Consolas', 'Courier New', monospace"
FONT_SANS = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"

TVA_THEME = {
    "mode": "tva",
    "bg_top": "#140F0B",
    "bg_bot": "#090706",
    "inset": "#110C08",
    "grid": "#E86A17",
    "border": "#E86A17",
    "border_dim": "#543B24",
    "primary": "#FF7A1A",
    "accent": "#F5B027",
    "gold": "#F5B027",
    "secondary": "#9A3412",
    "highlight": "#34D399",
    "highlight_dim": "#10B981",
    "danger": "#EF4444",
    "text": "#F4E8D4",
    "muted": "#B09C84",
    "stripe": ["#9A3412", "#FF7A1A", "#F5B027", "#34D399"],
    "lang_bars": ["#FF7A1A", "#F5B027", "#10B981", "#9A3412", "#D97706"],
    "snake_unpruned": ["#261B12", "#17291E", "#332215", "#1D3326", "#3D2714"],
    "snake_cell_stroke": "#1C140D",
    "snake_lit": "#F5B027",
    "snake_lit_flash": "#FFFBEB",
    "snake_lit_stroke": "#FF7A1A",
    "snake_segs": [
        (0.0, 9.0, "#FF7A1A", "#F5B027", 2.0),
        (0.003, 7.8, "#F5B027", "#FF7A1A", 1.4),
        (0.006, 7.0, "#FF7A1A", "#9A3412", 1.0),
        (0.009, 6.2, "#34D399", "#10B981", 1.0),
        (0.012, 5.4, "#9A3412", "#FF7A1A", 0.8),
        (0.015, 4.5, "#9A3412", "#543B24", 0.8),
    ],
    "horn_top": "#FDBA74",
    "horn_mid": "#FF7A1A",
    "horn_bot": "#9A3412",
    "banner_top": "TIME VARIANCE AUTHORITY  //  EMPLOYEE &amp; VARIANT REGISTRY",
    "banner_role": "TVA PROMPT ENGINEER  ·  BACKEND ENGINEER  ·  AI/ML  ·  FULL-STACK",
    "banner_status": "VARIANT L1130: AUTHORIZED",
    "banner_div": "DIVISION: SACRED TIMELINE R&amp;D  //  KOLKATA-616",
    "banner_motto": "FOR ALL TIME. ALWAYS.",
    "redline_label": "REDLINE THRESHOLD",
    "id_header": "TIME VARIANCE AUTHORITY · ID",
    "id_role": "TVA PROMPT &amp; BACKEND ENGINEER",
    "id_crest": "TVA",
    "id_stamp_top": "TVA",
    "id_stamp_bot": "VERIFIED",
    "id_footer": "FOR ALL TIME. ALWAYS.",
    "stack_title": "TEMPAD EQUIPMENT &amp; CLEARANCE LOADOUT",
    "stack_file": "FILE // L1130-TECH",
    "stack_aura": "TEMPORAL AURA: NOMINAL",
    "broadcast_header": "MISS MINUTES  //  TVA TEMPORAL ADVISORY AI",
    "broadcast_status": "ADVISORY FEED: ONLINE",
    "broadcast_quote": "&quot;HEY Y&#39;ALL! WELCOME TO VARIANT L1130-AC&#39;S TEMPAD TERMINAL.&quot;",
    "broadcast_sub": "ALL ASSIGNED CASE FILES VERIFIED  ·  KEEP YOUR EYES ON THE SACRED TIMELINE!",
    "broadcast_eq_label": "VOICE CADENCE",
    "proj_case_prefix": "CASE FILE // TVA-0",
    "stats_title": "EMPLOYEE PERFORMANCE LOG",
    "stats_footer": "TIMELINE VARIANCE: 0.02%  //  AUTO-SYNCED VIA TVA ACTIONS",
    "langs_title": "AUTHORIZED LANGUAGES",
    "langs_footer": "LANGUAGE CLEARANCE: VERIFIED  //  SACRED REPO SCAN",
    "snake_title": "CHRONO-PRUNER UNIT // VARIANT SIGNATURE: AYUSH",
    "snake_status": "PRUNING BRANCHED CELLS...",
    "snake_left_lbl": "PRUNE CHARGE",
    "snake_right_lbl": "TARGET SIG",
    "snake_legend_l": "PRUNED BRANCH",
    "snake_legend_r": "SACRED IDENTITY LOCKED",
    "snake_footer_r": "AYUSH.EXE // TVA TEMPORAL GRAPH",
    "footer_motto": "FOR ALL TIME. ALWAYS.",
    "footer_sub": "TIME VARIANCE AUTHORITY  ·  EMPLOYEE FILE #L1130-AC  ·  AYUSH CHATTERJEE",
}

LOKI_THEME = {
    "mode": "loki",
    "bg_top": "#071C13",
    "bg_bot": "#020A07",
    "inset": "#05140D",
    "grid": "#10B981",
    "border": "#22C55E",
    "border_dim": "#145338",
    "primary": "#34D399",
    "accent": "#6EE7B7",
    "gold": "#D4AF37",       # Subtle royal Asgardian Loki gold
    "secondary": "#065F46",
    "highlight": "#A7F3D0",
    "highlight_dim": "#10B981",
    "danger": "#4ADE80",     # Emerald branch (zero orange/red after glitch)
    "text": "#ECFDF5",
    "muted": "#82B89F",
    "stripe": ["#064E3B", "#059669", "#34D399", "#D4AF37"],
    "lang_bars": ["#10B981", "#34D399", "#059669", "#D4AF37", "#047857"],
    "snake_unpruned": ["#0A2419", "#0E3323", "#12402C", "#071C13", "#174F36"],
    "snake_cell_stroke": "#071A11",
    "snake_lit": "#34D399",
    "snake_lit_flash": "#ECFDF5",
    "snake_lit_stroke": "#D4AF37",
    "snake_segs": [
        (0.0, 9.0, "#6EE7B7", "#D4AF37", 2.0),
        (0.003, 7.8, "#34D399", "#A7F3D0", 1.4),
        (0.006, 7.0, "#10B981", "#065F46", 1.0),
        (0.009, 6.2, "#4ADE80", "#10B981", 1.0),
        (0.012, 5.4, "#059669", "#34D399", 0.8),
        (0.015, 4.5, "#065F46", "#145338", 0.8),
    ],
    "horn_top": "#F5D76E",
    "horn_mid": "#D4AF37",
    "horn_bot": "#8A6D14",
    "banner_top": "THRONE AT THE END OF TIME  //  LOKI VARIANT DOMAIN",
    "banner_role": "LOKI PROMPT ARCHITECT  ·  BACKEND ENGINEER  ·  AI/ML  ·  FULL-STACK",
    "banner_status": "GLORIOUS PURPOSE: ACTIVE",
    "banner_div": "REALM: YGGDRASIL NEXUS  //  KOLKATA-616",
    "banner_motto": "BURDENED WITH GLORIOUS PURPOSE.",
    "redline_label": "YGGDRASIL BRANCH LOCK",
    "id_header": "GOD OF STORIES · VARIANT ID",
    "id_role": "PROMPT ARCHITECT &amp; BACKEND ENGINEER",
    "id_crest": "LOKI",
    "id_stamp_top": "LOKI",
    "id_stamp_bot": "SOVEREIGN",
    "id_footer": "FOR YOU. FOR ALL OF US.",
    "stack_title": "LOKI ARSENAL &amp; MULTIVERSE LOADOUT",
    "stack_file": "REALM // L1130-ASGARD",
    "stack_aura": "GLORIOUS PURPOSE: LOCKED",
    "broadcast_header": "LOKI LAUFEYSON  //  GOD OF STORIES TRANSMISSION",
    "broadcast_status": "TIMELINES HELD: INFINITE",
    "broadcast_quote": "&quot;I KNOW WHAT KIND OF GOD I NEED TO BE — FOR YOU, FOR ALL OF US.&quot;",
    "broadcast_sub": "THE TVA IS OVER. EVERY BRANCH LIVES — STEP INTO MY MULTIVERSE ARCHIVES BELOW.",
    "broadcast_eq_label": "YGGDRASIL PULSE",
    "proj_case_prefix": "BRANCH FILE // LOKI-0",
    "stats_title": "VARIANT PERFORMANCE LOG",
    "stats_footer": "TIMELINE VARIANCE: FREE WILL  //  HELD BY LOKI",
    "langs_title": "FORGED LANGUAGES",
    "langs_footer": "ASGARDIAN CLEARANCE: VERIFIED  //  BRANCH SCAN",
    "snake_title": "YGGDRASIL WEAVER // VARIANT SIGNATURE: AYUSH",
    "snake_status": "WEAVING LIVING BRANCHES...",
    "snake_left_lbl": "SEIDR CHARGE",
    "snake_right_lbl": "CHOSEN SIG",
    "snake_legend_l": "DORMANT BRANCH",
    "snake_legend_r": "GLORIOUS IDENTITY LOCKED",
    "snake_footer_r": "AYUSH.EXE // LOKI TIMELINE TREE",
    "footer_motto": "I AM BURDENED WITH GLORIOUS PURPOSE.",
    "footer_sub": "GOD OF STORIES  ·  VARIANT FILE #L1130-AC  ·  AYUSH CHATTERJEE",
}

PROJECTS = [
    {
        "file": "project-nershield.svg",
        "status": "SACRED BUILD",
        "loki_status": "LIVING BRANCH",
        "tva_status_color": "#F5B027",
        "loki_status_color": "#D4AF37",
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
        "status": "COLLAB BUILD",
        "loki_status": "ALLIED BRANCH",
        "tva_status_color": "#FF7A1A",
        "loki_status_color": "#34D399",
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
        "status": "VARIANT NEXUS",
        "loki_status": "LOKI NEXUS",
        "tva_status_color": "#34D399",
        "loki_status_color": "#6EE7B7",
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
        "status": "DEPLOYED",
        "loki_status": "WARD ACTIVE",
        "tva_status_color": "#EF4444",
        "loki_status_color": "#4ADE80",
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
    ("AI / ML CORE", ["Python", "Scikit-learn", "NetworkX", "Prompt Eng."]),
    ("BACKEND", ["FastAPI", "Uvicorn", "Node.js", "Socket.IO"]),
    ("FRONTEND & DJ", ["React", "Vite", "JavaScript", "Web Audio API"]),
    ("DATA & MEDIA", ["PostgreSQL", "Redis", "MongoDB", "Firebase", "FFmpeg"]),
]


def esc(val: object) -> str:
    return html.escape(str(val), quote=True)


def theme_defs(p: str, theme: dict) -> str:
    s0, s1, s2, s3 = theme["stripe"]
    return f"""
  <defs>
    <pattern id="{p}_grid" width="52" height="52" patternUnits="userSpaceOnUse">
      <path d="M 52 0 L 0 0 0 52" fill="none" stroke="{theme['grid']}" stroke-width="0.85" stroke-opacity="0.34"/>
      <circle cx="0" cy="0" r="1.2" fill="{theme['primary']}" fill-opacity="0.55"/>
    </pattern>
    <pattern id="{p}_scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="1" fill="#000000" fill-opacity="0.18"/>
    </pattern>
    <linearGradient id="{p}_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{theme['bg_top']}" stop-opacity="0.84"/>
      <stop offset="100%" stop-color="{theme['bg_bot']}" stop-opacity="0.90"/>
    </linearGradient>
    <linearGradient id="{p}_stripe" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{s0}"/>
      <stop offset="35%" stop-color="{s1}"/>
      <stop offset="70%" stop-color="{s2}"/>
      <stop offset="100%" stop-color="{s3}"/>
    </linearGradient>
    <linearGradient id="{p}_horn" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{theme['horn_top']}"/>
      <stop offset="55%" stop-color="{theme['horn_mid']}"/>
      <stop offset="100%" stop-color="{theme['horn_bot']}"/>
    </linearGradient>
    <filter id="{p}_glow" x="-25%" y="-25%" width="150%" height="150%">
      <feGaussianBlur stdDeviation="2.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>"""


def dual_defs(prefix: str) -> str:
    return theme_defs(f"{prefix}_tva", TVA_THEME) + theme_defs(f"{prefix}_loki", LOKI_THEME)


def takeover_css(prefix: str, w: int, h: int, origin_x: float, include_unfold: bool = True) -> str:
    """One-shot 6.00s TVA Hold -> 1.44s Hyper-Aggressive Glitch (80-99.2%) -> Permanent Loki Green + Gold."""
    oy = h / 2
    cx = w / 2
    d = f"{TAKEOVER_DUR:.2f}s"
    unfold_block = (
        f"""
    .{prefix}-unfold {{
      transform-origin: {origin_x:.1f}px {oy:.1f}px;
      animation: {prefix}SideOpen 1.15s cubic-bezier(0.16, 1, 0.3, 1) 0.00s 1 both;
    }}
    @keyframes {prefix}SideOpen {{
      0% {{ transform: scaleX(0.02); opacity: 0.15; }}
      35% {{ opacity: 1; }}
      100% {{ transform: scaleX(1); opacity: 1; }}
    }}"""
        if include_unfold
        else f".{prefix}-unfold {{ opacity: 1; }}"
    )
    return f"""{unfold_block}
    .{prefix}-jolt {{
      transform-origin: {cx:.1f}px {oy:.1f}px;
      animation: {prefix}HyperJolt {d} steps(1, end) 0.00s 1 forwards;
    }}
    @keyframes {prefix}HyperJolt {{
      0%, 80.0%, 99.2%, 100% {{ transform: translate(0px, 0px) skewX(0deg) scale(1, 1); }}
      80.4% {{ transform: translate(-24px, 4px) skewX(-9deg) scale(1.03, 0.96); }}
      81.6% {{ transform: translate(28px, -5px) skewX(10deg) scale(0.97, 1.04); }}
      82.8% {{ transform: translate(-18px, -3px) skewX(-6deg) scale(1.04, 0.93); }}
      84.0% {{ transform: translate(22px, 6px) skewX(11deg) scale(0.98, 1.03); }}
      85.2% {{ transform: translate(-30px, -2px) skewX(-12deg) scale(1.05, 0.92); }}
      86.6% {{ transform: translate(16px, 4px) skewX(7deg) scale(1.02, 0.98); }}
      88.0% {{ transform: translate(-26px, -6px) skewX(-10deg) scale(0.96, 1.05); }}
      89.4% {{ transform: translate(32px, 3px) skewX(12deg) scale(1.04, 0.94); }}
      90.8% {{ transform: translate(-20px, 5px) skewX(-8deg) scale(0.98, 1.03); }}
      92.2% {{ transform: translate(24px, -4px) skewX(9deg) scale(1.03, 0.96); }}
      93.6% {{ transform: translate(-15px, 2px) skewX(-6deg) scale(1.01, 0.98); }}
      95.0% {{ transform: translate(18px, -3px) skewX(7deg) scale(0.99, 1.02); }}
      96.4% {{ transform: translate(-10px, 2px) skewX(-4deg) scale(1.01, 0.99); }}
      97.8% {{ transform: translate(6px, -1px) skewX(2deg) scale(1, 1); }}
    }}
    .{prefix}-tva {{
      opacity: 1;
      animation: {prefix}TvaDie {d} steps(1, end) 0.00s 1 forwards;
    }}
    @keyframes {prefix}TvaDie {{
      0%, 80.3% {{ opacity: 1; }}
      81.0% {{ opacity: 0; }}
      82.3% {{ opacity: 1; }}
      83.7% {{ opacity: 0; }}
      85.3% {{ opacity: 0.9; }}
      86.7% {{ opacity: 0; }}
      88.4% {{ opacity: 0.75; }}
      89.8% {{ opacity: 0; }}
      91.8% {{ opacity: 0.5; }}
      93.2%, 100% {{ opacity: 0; }}
    }}
    .{prefix}-loki {{
      opacity: 0;
      animation: {prefix}LokiRise {d} steps(1, end) 0.00s 1 forwards;
    }}
    @keyframes {prefix}LokiRise {{
      0%, 80.9% {{ opacity: 0; }}
      81.0% {{ opacity: 1; }}
      82.3% {{ opacity: 0; }}
      83.7% {{ opacity: 1; }}
      85.0% {{ opacity: 0; }}
      86.7% {{ opacity: 1; }}
      88.4% {{ opacity: 0.25; }}
      89.8% {{ opacity: 1; }}
      91.2% {{ opacity: 0; }}
      92.8% {{ opacity: 1; }}
      94.5% {{ opacity: 0.35; }}
      95.8%, 100% {{ opacity: 1; }}
    }}
    .{prefix}-g1 {{ opacity: 0; animation: {prefix}Tear1 {d} steps(1, end) 0.00s 1 forwards; }}
    .{prefix}-g2 {{ opacity: 0; animation: {prefix}Tear2 {d} steps(1, end) 0.00s 1 forwards; }}
    .{prefix}-g3 {{ opacity: 0; animation: {prefix}Tear3 {d} steps(1, end) 0.00s 1 forwards; }}
    .{prefix}-g4 {{ opacity: 0; animation: {prefix}Tear4 {d} steps(1, end) 0.00s 1 forwards; }}
    .{prefix}-g5 {{ opacity: 0; animation: {prefix}Tear5 {d} steps(1, end) 0.00s 1 forwards; }}
    .{prefix}-strobe-g {{ opacity: 0; animation: {prefix}StrobeG {d} steps(1, end) 0.00s 1 forwards; }}
    .{prefix}-strobe-o {{ opacity: 0; animation: {prefix}StrobeO {d} steps(1, end) 0.00s 1 forwards; }}
    .{prefix}-strobe-b {{ opacity: 0; animation: {prefix}StrobeB {d} steps(1, end) 0.00s 1 forwards; }}
    .{prefix}-tg-green {{ opacity: 0; animation: {prefix}TextG {d} steps(1, end) 0.00s 1 forwards; }}
    .{prefix}-tg-red {{ opacity: 0; animation: {prefix}TextR {d} steps(1, end) 0.00s 1 forwards; }}
    @keyframes {prefix}Tear1 {{
      0%, 80.1%, 99.0%, 100% {{ opacity: 0; transform: translateX(0px); }}
      80.6% {{ opacity: 1; transform: translateX(-95px); }}
      82.4% {{ opacity: 0.95; transform: translateX(110px); }}
      84.4% {{ opacity: 1; transform: translateX(-75px); }}
      86.4% {{ opacity: 0.9; transform: translateX(125px); }}
      88.6% {{ opacity: 1; transform: translateX(-105px); }}
      91.2% {{ opacity: 0.95; transform: translateX(85px); }}
      94.0% {{ opacity: 0.85; transform: translateX(-60px); }}
      96.8% {{ opacity: 0.6; transform: translateX(40px); }}
    }}
    @keyframes {prefix}Tear2 {{
      0%, 80.5%, 99.1%, 100% {{ opacity: 0; transform: translateX(0px); }}
      81.1% {{ opacity: 1; transform: translateX(105px); }}
      83.2% {{ opacity: 0.92; transform: translateX(-120px); }}
      85.5% {{ opacity: 1; transform: translateX(90px); }}
      87.8% {{ opacity: 0.95; transform: translateX(-85px); }}
      90.4% {{ opacity: 1; transform: translateX(115px); }}
      93.2% {{ opacity: 0.88; transform: translateX(-70px); }}
      96.3% {{ opacity: 0.65; transform: translateX(35px); }}
    }}
    @keyframes {prefix}Tear3 {{
      0%, 80.7%, 98.9%, 100% {{ opacity: 0; transform: translateX(0px); }}
      81.5% {{ opacity: 0.98; transform: translateX(-115px); }}
      84.0% {{ opacity: 1; transform: translateX(95px); }}
      86.8% {{ opacity: 0.94; transform: translateX(-130px); }}
      89.5% {{ opacity: 1; transform: translateX(80px); }}
      92.4% {{ opacity: 0.9; transform: translateX(-90px); }}
      95.4% {{ opacity: 0.7; transform: translateX(50px); }}
    }}
    @keyframes {prefix}Tear4 {{
      0%, 80.6%, 99.0%, 100% {{ opacity: 0; transform: translateX(0px); }}
      81.8% {{ opacity: 0.96; transform: translateX(88px); }}
      84.6% {{ opacity: 1; transform: translateX(-98px); }}
      87.4% {{ opacity: 0.9; transform: translateX(112px); }}
      90.2% {{ opacity: 0.98; transform: translateX(-76px); }}
      93.6% {{ opacity: 0.82; transform: translateX(64px); }}
    }}
    @keyframes {prefix}Tear5 {{
      0%, 81.2%, 98.5%, 100% {{ opacity: 0; transform: translateX(0px); }}
      82.6% {{ opacity: 0.92; transform: translateX(-65px); }}
      85.8% {{ opacity: 0.96; transform: translateX(75px); }}
      89.0% {{ opacity: 0.90; transform: translateX(-85px); }}
      92.1% {{ opacity: 0.94; transform: translateX(55px); }}
      95.2% {{ opacity: 0.72; transform: translateX(-35px); }}
    }}
    @keyframes {prefix}StrobeG {{
      0%, 80.9%, 82.5%, 86.2%, 87.6%, 89.8%, 91.4%, 94.4%, 96.2%, 100% {{ opacity: 0; }}
      81.0% {{ opacity: 0.42; }}
      86.5% {{ opacity: 0.52; }}
      90.0% {{ opacity: 0.48; }}
      94.6% {{ opacity: 0.36; }}
    }}
    @keyframes {prefix}StrobeO {{
      0%, 80.2%, 81.7%, 84.8%, 86.0%, 100% {{ opacity: 0; }}
      80.4% {{ opacity: 0.38; }}
      85.0% {{ opacity: 0.32; }}
    }}
    @keyframes {prefix}StrobeB {{
      0%, 83.3%, 84.3%, 91.2%, 92.2%, 100% {{ opacity: 0; }}
      83.5% {{ opacity: 0.82; }}
      91.3% {{ opacity: 0.76; }}
    }}
    @keyframes {prefix}TextG {{
      0%, 80.1%, 99.0%, 100% {{ opacity: 0; transform: translate(0px, 0px); }}
      80.6% {{ opacity: 1; transform: translate(-30px, -5px); }}
      82.6% {{ opacity: 0.95; transform: translate(34px, 5px); }}
      85.0% {{ opacity: 1; transform: translate(-26px, 4px); }}
      87.5% {{ opacity: 0.95; transform: translate(32px, -6px); }}
      90.4% {{ opacity: 1; transform: translate(-22px, 3px); }}
      93.2% {{ opacity: 0.9; transform: translate(18px, -3px); }}
      96.0% {{ opacity: 0.75; transform: translate(-10px, 2px); }}
    }}
    @keyframes {prefix}TextR {{
      0%, 80.1%, 99.0%, 100% {{ opacity: 0; transform: translate(0px, 0px); }}
      80.6% {{ opacity: 0.95; transform: translate(30px, 5px); }}
      82.6% {{ opacity: 0.9; transform: translate(-34px, -5px); }}
      85.0% {{ opacity: 0.95; transform: translate(26px, -4px); }}
      87.5% {{ opacity: 0.9; transform: translate(-32px, 6px); }}
      90.4% {{ opacity: 0.92; transform: translate(22px, -3px); }}
      93.2% {{ opacity: 0.82; transform: translate(-18px, 3px); }}
      96.0% {{ opacity: 0.65; transform: translate(10px, -2px); }}
    }}"""


def hyper_glitch_overlay(prefix: str, w: int, h: int, rx: int = 12) -> str:
    """Single-shot hyper-aggressive Loki takeover glitch tears, shards, and strobes (clears at 99.2%)."""
    clip_id = f"{prefix}_gclip_{w}_{h}"
    y1 = int(h * 0.10)
    y2 = int(h * 0.27)
    y3 = int(h * 0.44)
    y4 = int(h * 0.61)
    y5 = int(h * 0.78)
    bar_h1 = max(4, min(12, int(h * 0.08)))
    bar_h2 = max(5, min(16, int(h * 0.10)))
    return f"""
  <defs>
    <clipPath id="{clip_id}">
      <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="{rx}"/>
    </clipPath>
  </defs>
  <g clip-path="url(#{clip_id})" pointer-events="none">
    <rect class="{prefix}-strobe-o" x="0" y="0" width="{w}" height="{h}" fill="#FF7A1A"/>
    <rect class="{prefix}-strobe-g" x="0" y="0" width="{w}" height="{h}" fill="#34D399"/>
    <rect class="{prefix}-strobe-b" x="0" y="0" width="{w}" height="{h}" fill="#020604"/>

    <rect class="{prefix}-g1" x="0" y="{y1}" width="{int(w * 0.78)}" height="{bar_h1}" fill="#34D399"/>
    <rect class="{prefix}-g1" x="{int(w * 0.36)}" y="{y1 + bar_h1 + 2}" width="{int(w * 0.62)}" height="4" fill="#D4AF37"/>
    <rect class="{prefix}-g2" x="{int(w * 0.06)}" y="{y2}" width="{int(w * 0.86)}" height="{bar_h2}" fill="#020805"/>
    <rect class="{prefix}-g2" x="{int(w * 0.14)}" y="{y2 + 3}" width="{int(w * 0.68)}" height="{max(3, bar_h1 - 4)}" fill="#EF4444"/>
    <rect class="{prefix}-g3" x="{int(w * 0.04)}" y="{y3}" width="{int(w * 0.90)}" height="{bar_h1}" fill="#6EE7B7"/>
    <rect class="{prefix}-g3" x="{int(w * 0.22)}" y="{y3 + bar_h1 + 1}" width="{int(w * 0.56)}" height="4" fill="#D4AF37"/>
    <rect class="{prefix}-g4" x="0" y="{y4}" width="{int(w * 0.82)}" height="{bar_h2}" fill="#030A07"/>
    <rect class="{prefix}-g4" x="{int(w * 0.28)}" y="{y4 + 3}" width="{int(w * 0.64)}" height="5" fill="#10B981"/>
    <rect class="{prefix}-g5" x="{int(w * 0.12)}" y="{y5}" width="{int(w * 0.74)}" height="{bar_h1}" fill="#34D399"/>
    <rect class="{prefix}-g5" x="{int(w * 0.18)}" y="0" width="{max(8, int(w * 0.02))}" height="{h}" fill="#34D399" fill-opacity="0.42"/>
    <rect class="{prefix}-g5" x="{int(w * 0.72)}" y="0" width="{max(12, int(w * 0.03))}" height="{h}" fill="#020805" fill-opacity="0.65"/>
  </g>"""


def panel_backdrop(p: str, theme: dict, w: int, h: int, rx: int = 12, stroke_key: str = "border") -> str:
    return f"""
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}" fill="url(#{p}_bg)" stroke="{theme[stroke_key]}" stroke-opacity="0.88" stroke-width="1.8"/>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}" fill="url(#{p}_grid)"/>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}" fill="url(#{p}_scan)"/>"""


def corner_brackets(theme: dict, w: int, h: int, pad: int = 9, length: int = 16) -> str:
    dot_col = theme["gold"] if theme["mode"] == "loki" else theme["primary"]
    return f"""
  <g stroke="{theme['primary']}" stroke-width="2" fill="none" opacity="0.94">
    <path d="M {pad} {pad + length} L {pad} {pad} L {pad + length} {pad}"/>
    <path d="M {w - pad - length} {pad} L {w - pad} {pad} L {w - pad} {pad + length}"/>
    <path d="M {pad} {h - pad - length} L {pad} {h - pad} L {pad + length} {h - pad}"/>
    <path d="M {w - pad - length} {h - pad} L {w - pad} {h - pad} L {w - pad} {h - pad - length}"/>
  </g>
  <g fill="{dot_col}" opacity="0.9">
    <circle cx="{pad}" cy="{pad}" r="2"/>
    <circle cx="{w - pad}" cy="{pad}" r="2"/>
    <circle cx="{pad}" cy="{h - pad}" r="2"/>
    <circle cx="{w - pad}" cy="{h - pad}" r="2"/>
  </g>"""


def _banner_inner(p: str, gp: str, theme: dict, w: int, h: int) -> str:
    bars = []
    bar_heights = [14, 24, 18, 28, 22, 12, 26, 20, 16, 25]
    for i, bh in enumerate(bar_heights):
        bx = 1044 + i * 10
        by = 126 - bh
        if theme["mode"] == "loki":
            col = theme["gold"] if i in (3, 7) else theme["primary"]
        else:
            col = theme["highlight"] if i in (3, 6) else theme["primary"]
        bars.append(
            f'<rect x="{bx}" y="{by}" width="6" height="{bh}" rx="1.5" fill="{col}" opacity="0.92"/>'
        )
    badge_stroke = theme["gold"] if theme["mode"] == "loki" else theme["highlight_dim"]
    motto_col = theme["gold"] if theme["mode"] == "loki" else theme["accent"]
    nexus_val = "INFINITE" if theme["mode"] == "loki" else "0 DETECTED"
    unit_lbl = "REALM UNIT" if theme["mode"] == "loki" else "TEMPAD UNIT"
    return f"""
      {panel_backdrop(p, theme, w, h, rx=12)}
      <rect x="2" y="2" width="{w - 4}" height="5" rx="2.5" fill="url(#{p}_stripe)"/>
      {corner_brackets(theme, w, h, pad=10)}

      <text x="36" y="38" fill="{theme['primary']}" font-family="{FONT_MONO}" font-size="13" font-weight="700" letter-spacing="2">{theme['banner_top']}</text>
      <rect x="915" y="21" width="248" height="23" rx="4" fill="{theme['inset']}" fill-opacity="0.82" stroke="{badge_stroke}" stroke-width="1"/>
      <circle cx="933" cy="32.5" r="4.5" fill="{theme['highlight']}" class="blink"/>
      <text x="946" y="36.5" fill="{motto_col}" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="1.2">{theme['banner_status']}</text>
      <line x1="36" y1="52" x2="{w - 36}" y2="52" stroke="{theme['border_dim']}" stroke-width="1"/>

      <rect x="812" y="64" width="351" height="74" rx="6" fill="{theme['inset']}" fill-opacity="0.82" stroke="{theme['border_dim']}" stroke-width="1.2"/>
      <line x1="1028" y1="72" x2="1028" y2="130" stroke="{theme['border_dim']}" stroke-width="1"/>
      <text x="826" y="83" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="10">BRANCH STABILITY</text>
      <text x="1014" y="83" text-anchor="end" fill="{theme['highlight']}" font-family="{FONT_MONO}" font-size="11" font-weight="700">99.98%</text>
      <text x="826" y="104" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="10">NEXUS EVENTS</text>
      <text x="1014" y="104" text-anchor="end" fill="{motto_col}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{nexus_val}</text>
      <text x="826" y="125" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="10">{unit_lbl}</text>
      <text x="1014" y="125" text-anchor="end" fill="{theme['text']}" font-family="{FONT_MONO}" font-size="11" font-weight="700">MK-IV // 616</text>
      <text x="1044" y="83" fill="{theme['primary']}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">AURA SIGNAL</text>
      {''.join(bars)}

      <line x1="36" y1="188" x2="{w - 36}" y2="188" stroke="{theme['danger']}" stroke-width="1" stroke-dasharray="4 6" opacity="0.55"/>
      <text x="1164" y="181" text-anchor="end" fill="{theme['danger']}" font-family="{FONT_MONO}" font-size="10" opacity="0.9">{theme['redline_label']}</text>
      <path d="M 36 158 Q 250 158, 380 158 T 720 158 T 1164 158" fill="none" stroke="url(#{p}_stripe)" stroke-width="3.2" filter="url(#{p}_glow)"/>
      <path d="M 36 158 Q 250 158, 380 158 T 720 158 T 1164 158" fill="none" stroke="{motto_col}" stroke-width="1.4" class="pulse"/>
      <path d="M 480 158 C 555 158, 605 124, 710 112" fill="none" stroke="{theme['highlight']}" stroke-width="2" opacity="0.92" class="pulse"/>
      <circle cx="710" cy="112" r="3.5" fill="{motto_col}"/>
      <path d="M 760 158 C 830 158, 875 202, 975 210" fill="none" stroke="{theme['danger']}" stroke-width="1.8" opacity="0.88" class="pulse"/>

      <text class="{gp}-tg-green" x="38" y="106" fill="#34D399" font-family="{FONT_SANS}" font-size="44" font-weight="800" letter-spacing="4">AYUSH CHATTERJEE</text>
      <text class="{gp}-tg-red" x="38" y="106" fill="#EF4444" font-family="{FONT_SANS}" font-size="44" font-weight="800" letter-spacing="4">AYUSH CHATTERJEE</text>
      <text x="38" y="106" fill="{theme['text']}" font-family="{FONT_SANS}" font-size="44" font-weight="800" letter-spacing="4">AYUSH CHATTERJEE</text>

      <text class="{gp}-tg-green" x="40" y="136" fill="#34D399" font-family="{FONT_MONO}" font-size="13.8" font-weight="700" letter-spacing="1.0">{theme['banner_role']}</text>
      <text class="{gp}-tg-red" x="40" y="136" fill="#EF4444" font-family="{FONT_MONO}" font-size="13.8" font-weight="700" letter-spacing="1.0">{theme['banner_role']}</text>
      <text x="40" y="136" fill="{theme['primary']}" font-family="{FONT_MONO}" font-size="13.8" font-weight="700" letter-spacing="1.0">{theme['banner_role']}</text>

      <text x="38" y="222" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="12" letter-spacing="1.5">{theme['banner_div']}</text>
      <text x="{w - 38}" y="222" text-anchor="end" fill="{motto_col}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="2.2">{theme['banner_motto']}</text>"""


def build_banner() -> str:
    w, h = 1200, 245
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {dual_defs("bnr")}
  <style>
    .pulse {{ stroke-dasharray: 14 8; animation: flow 10s linear infinite; }}
    .blink {{ animation: blinkAnim 2.0s steps(2, start) infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -220; }} }}
    @keyframes blinkAnim {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
    {takeover_css("bnr", w, h, origin_x=w / 2)}
  </style>

  <g class="bnr-unfold">
    <g class="bnr-jolt">
      <g class="bnr-tva">{_banner_inner("bnr_tva", "bnr", TVA_THEME, w, h)}</g>
      <g class="bnr-loki">{_banner_inner("bnr_loki", "bnr", LOKI_THEME, w, h)}</g>
      {hyper_glitch_overlay("bnr", w, h, rx=12)}
    </g>
  </g>
</svg>"""


def _id_card_inner(p: str, gp: str, theme: dict, lw: int, h: int) -> str:
    id_rows = [
        ("VARIANT ID" if theme["mode"] == "loki" else "EMPLOYEE NO.", "L1130-0007-IND" if theme["mode"] == "loki" else "TVA-0007-IND"),
        ("DIVISION", "AI/ML &amp; BACKEND"),
        ("TIMELINE", "EARTH-616 // KOLKATA"),
        ("HANDLE", "@chatterjeeayush0007"),
    ]
    row_svg = []
    y = 198
    for label, val in id_rows:
        row_svg.append(
            f'<text x="22" y="{y}" fill="{theme["muted"]}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1">{label}</text>'
            f'<text x="{lw - 22}" y="{y}" text-anchor="end" fill="{theme["text"]}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">{val}</text>'
            f'<line x1="22" y1="{y + 8}" x2="{lw - 22}" y2="{y + 8}" stroke="{theme["border_dim"]}" stroke-width="1" opacity="0.65"/>'
        )
        y += 25

    bar_widths = [3, 1, 2, 4, 1, 2, 1, 3, 2, 1, 4, 2, 1, 2, 3, 1, 2, 1, 3, 2, 4, 1, 2]
    barcode_svg = []
    bx = 24
    for i, bw in enumerate(bar_widths):
        if i % 2 == 0:
            barcode_svg.append(
                f'<rect x="{bx}" y="302" width="{bw * 2}" height="24" fill="{theme["text"]}" opacity="0.88"/>'
            )
        bx += bw * 2 + 2

    gold_accent = theme["gold"]
    role_sz = "9.5" if theme["mode"] == "loki" else "10.2"
    return f"""
        {panel_backdrop(p, theme, lw, h, rx=14, stroke_key="primary")}

        <rect x="153" y="12" width="84" height="12" rx="6" fill="{theme['bg_bot']}" stroke="{theme['border']}" stroke-width="1.5"/>

        <rect x="20" y="34" width="{lw - 40}" height="28" rx="4" fill="{theme['inset']}" fill-opacity="0.84" stroke="{gold_accent if theme['mode'] == 'loki' else theme['primary']}" stroke-width="1.2"/>
        <text x="{lw / 2:.0f}" y="52" text-anchor="middle" fill="{gold_accent if theme['mode'] == 'loki' else theme['primary']}" font-family="{FONT_MONO}" font-size="12" font-weight="900" letter-spacing="1.8">{theme['id_header']}</text>

        <rect x="22" y="72" width="86" height="98" rx="6" fill="{theme['inset']}" fill-opacity="0.82" stroke="{theme['highlight_dim']}" stroke-width="1.5"/>
        <path d="M 46 112 C 38 94, 41 79, 52 78 C 47 88, 50 100, 57 108 Z" fill="url(#{p}_horn)"/>
        <path d="M 84 112 C 92 94, 89 79, 78 78 C 83 88, 80 100, 73 108 Z" fill="url(#{p}_horn)"/>
        <circle cx="65" cy="116" r="12" fill="{theme['highlight_dim']}" fill-opacity="0.28" stroke="{theme['highlight']}" stroke-width="1.3"/>
        <text x="65" y="120" text-anchor="middle" fill="{theme['text']}" font-family="{FONT_MONO}" font-size="10" font-weight="700">L1130</text>
        <rect x="29" y="142" width="72" height="20" rx="3" fill="{theme['secondary']}" fill-opacity="0.55" stroke="{gold_accent}" stroke-width="1"/>
        <text x="65" y="155" text-anchor="middle" fill="{gold_accent}" font-family="{FONT_SANS}" font-size="11" font-weight="900" letter-spacing="1.5">{theme['id_crest']}</text>

        <text class="{gp}-tg-green" x="122" y="90" fill="#34D399" font-family="{FONT_SANS}" font-size="16" font-weight="800" letter-spacing="0.5">AYUSH CHATTERJEE</text>
        <text class="{gp}-tg-red" x="122" y="90" fill="#EF4444" font-family="{FONT_SANS}" font-size="16" font-weight="800" letter-spacing="0.5">AYUSH CHATTERJEE</text>
        <text x="122" y="90" fill="{theme['text']}" font-family="{FONT_SANS}" font-size="16" font-weight="800" letter-spacing="0.5">AYUSH CHATTERJEE</text>

        <text class="{gp}-tg-green" x="122" y="109" fill="#34D399" font-family="{FONT_MONO}" font-size="{role_sz}" font-weight="700">{theme['id_role']}</text>
        <text class="{gp}-tg-red" x="122" y="109" fill="#EF4444" font-family="{FONT_MONO}" font-size="{role_sz}" font-weight="700">{theme['id_role']}</text>
        <text x="122" y="109" fill="{theme['primary']}" font-family="{FONT_MONO}" font-size="{role_sz}" font-weight="700">{theme['id_role']}</text>

        <rect x="122" y="119" width="246" height="22" rx="3" fill="{theme['highlight_dim']}" fill-opacity="0.2" stroke="{theme['highlight']}" stroke-width="1"/>
        <text x="245" y="134" text-anchor="middle" fill="{theme['highlight']}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">VARIANT // L1130-AC</text>
        <text x="122" y="161" fill="{gold_accent}" font-family="{FONT_MONO}" font-size="11" font-weight="700">CLEARANCE: LEVEL 05</text>

        <line x1="22" y1="179" x2="{lw - 22}" y2="179" stroke="{theme['border_dim']}" stroke-width="1.2"/>

        {''.join(row_svg)}
        {''.join(barcode_svg)}

        <g transform="translate(334, 314) rotate(-8)">
          <circle cx="0" cy="0" r="23" fill="{theme['inset']}" fill-opacity="0.82" stroke="{gold_accent}" stroke-width="1.6" stroke-dasharray="3 2"/>
          <circle cx="0" cy="0" r="18" fill="none" stroke="{theme['primary']}" stroke-width="1"/>
          <text x="0" y="-2" text-anchor="middle" fill="{gold_accent}" font-family="{FONT_MONO}" font-size="8.5" font-weight="900">{theme['id_stamp_top']}</text>
          <text x="0" y="8" text-anchor="middle" fill="{theme['primary']}" font-family="{FONT_MONO}" font-size="6.2" font-weight="700">{theme['id_stamp_bot']}</text>
        </g>

        <text x="{lw / 2:.0f}" y="348" text-anchor="middle" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="2">{theme['id_footer']}</text>"""


def _stack_card_inner(p: str, theme: dict, rw: int, h: int) -> str:
    blocks = []
    sy = 92
    pill_area_start = 174
    pill_area_w = 478
    pill_gap = 8
    cat_bar = theme["gold"] if theme["mode"] == "loki" else theme["primary"]
    for category, items in STACK_ROWS:
        blocks.append(
            f'<rect x="26" y="{sy - 16}" width="136" height="32" rx="4" fill="{theme["inset"]}" fill-opacity="0.8" stroke="{theme["border_dim"]}"/>'
            f'<rect x="32" y="{sy - 7}" width="5" height="14" rx="1" fill="{cat_bar}"/>'
            f'<text x="44" y="{sy + 4}" fill="{theme["accent"]}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{esc(category)}</text>'
        )
        avail = pill_area_w - pill_gap * (len(items) - 1)
        weights = [len(item) + 3.5 for item in items]
        w_sum = sum(weights)
        sx = float(pill_area_start)
        for idx, (item, wt) in enumerate(zip(items, weights)):
            if idx == len(items) - 1:
                pill_w = (pill_area_start + pill_area_w) - sx
            else:
                pill_w = round(avail * (wt / w_sum), 1)
            blocks.append(
                f'<rect x="{sx:.1f}" y="{sy - 16}" width="{pill_w:.1f}" height="32" rx="5" fill="{theme["inset"]}" fill-opacity="0.76" stroke="{theme["primary"]}" stroke-opacity="0.75" stroke-width="1.1"/>'
                f'<text x="{sx + pill_w / 2:.1f}" y="{sy + 4}" text-anchor="middle" fill="{theme["text"]}" font-family="{FONT_MONO}" font-size="11.5">{esc(item)}</text>'
            )
            sx += pill_w + pill_gap
        sy += 58

    gold_accent = theme["gold"]
    return f"""
        {panel_backdrop(p, theme, rw, h, rx=14)}
        {corner_brackets(theme, rw, h)}

        <text x="26" y="40" fill="{theme['primary']}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="2">{theme['stack_title']}</text>
        <text x="{rw - 26}" y="40" text-anchor="end" fill="{gold_accent if theme['mode'] == 'loki' else theme['highlight']}" font-family="{FONT_MONO}" font-size="11">{theme['stack_file']}</text>
        <line x1="26" y1="54" x2="{rw - 26}" y2="54" stroke="{theme['border_dim']}" stroke-width="1"/>

        {''.join(blocks)}

        <rect x="666" y="76" width="102" height="206" rx="6" fill="{theme['inset']}" fill-opacity="0.8" stroke="{theme['border_dim']}" stroke-width="1.2"/>
        <text x="717" y="98" text-anchor="middle" fill="{theme['primary']}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1">SYS.CORE</text>
        <line x1="676" y1="108" x2="758" y2="108" stroke="{theme['border_dim']}" stroke-width="1"/>
        <text x="717" y="132" text-anchor="middle" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="9.5">RUNTIME</text>
        <text x="717" y="150" text-anchor="middle" fill="{theme['highlight']}" font-family="{FONT_MONO}" font-size="13" font-weight="700">100%</text>
        <text x="717" y="182" text-anchor="middle" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="9.5">CLEARANCE</text>
        <text x="717" y="200" text-anchor="middle" fill="{gold_accent}" font-family="{FONT_MONO}" font-size="13" font-weight="700">LVL-05</text>
        <text x="717" y="232" text-anchor="middle" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="9.5">UPLINK</text>
        <rect x="680" y="242" width="74" height="24" rx="4" fill="{theme['highlight_dim']}" fill-opacity="0.22" stroke="{theme['highlight']}"/>
        <text x="717" y="258" text-anchor="middle" fill="{theme['highlight']}" font-family="{FONT_MONO}" font-size="10" font-weight="700">ONLINE</text>

        <line x1="26" y1="312" x2="{rw - 26}" y2="312" stroke="{theme['border_dim']}" stroke-width="1"/>
        <text x="26" y="336" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="11">TERMINAL: WINDOWS · VS CODE · POWERSHELL · GIT/GITHUB</text>
        <text x="{rw - 26}" y="336" text-anchor="end" fill="{gold_accent}" font-family="{FONT_MONO}" font-size="11">{theme['stack_aura']}</text>"""


def build_id_and_stack() -> str:
    total_w, h = 1200, 360
    lw, rw, gap = 390, 794, 16
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {h}" width="{total_w}" height="{h}">
  {dual_defs("idl")}
  {dual_defs("idr")}
  <style>
    {takeover_css("idl", lw, h, origin_x=lw)}
    {takeover_css("idr", rw, h, origin_x=0)}
  </style>

  <g transform="translate(0, 0)">
    <g class="idl-unfold">
      <g class="idl-jolt">
        <g class="idl-tva">{_id_card_inner("idl_tva", "idl", TVA_THEME, lw, h)}</g>
        <g class="idl-loki">{_id_card_inner("idl_loki", "idl", LOKI_THEME, lw, h)}</g>
        {hyper_glitch_overlay("idl", lw, h, rx=14)}
      </g>
    </g>
  </g>

  <g transform="translate({lw + gap}, 0)">
    <g class="idr-unfold">
      <g class="idr-jolt">
        <g class="idr-tva">{_stack_card_inner("idr_tva", TVA_THEME, rw, h)}</g>
        <g class="idr-loki">{_stack_card_inner("idr_loki", LOKI_THEME, rw, h)}</g>
        {hyper_glitch_overlay("idr", rw, h, rx=14)}
      </g>
    </g>
  </g>
</svg>"""


def _miss_minutes_emblem(p: str, theme: dict) -> str:
    """Renders the animated Miss Minutes TVA clock mascot during the initial 6.00s TVA phase."""
    ink = "#0E0B08"
    return f"""
      <g>
        <animateTransform attributeName="transform" type="translate" values="0 1; 0 -3; 0 1" dur="3.2s" repeatCount="indefinite"/>

        <line x1="92" y1="116" x2="88" y2="132" stroke="{theme['primary']}" stroke-width="4" stroke-linecap="round"/>
        <line x1="118" y1="116" x2="122" y2="132" stroke="{theme['primary']}" stroke-width="4" stroke-linecap="round"/>
        <ellipse cx="83" cy="134" rx="10" ry="5" fill="{theme['secondary']}" stroke="{theme['accent']}" stroke-width="1.2"/>
        <ellipse cx="127" cy="134" rx="10" ry="5" fill="{theme['secondary']}" stroke="{theme['accent']}" stroke-width="1.2"/>

        <path d="M 63 82 Q 44 90 57 104" fill="none" stroke="{theme['primary']}" stroke-width="4.5" stroke-linecap="round"/>
        <circle cx="59" cy="105" r="7.5" fill="{theme['text']}" stroke="{ink}" stroke-width="1.5"/>

        <g>
          <animateTransform attributeName="transform" type="rotate" values="-12 146 78; 16 146 78; -12 146 78" dur="1.6s" repeatCount="indefinite"/>
          <path d="M 146 78 Q 165 66 167 48" fill="none" stroke="{theme['primary']}" stroke-width="4.5" stroke-linecap="round"/>
          <ellipse cx="168" cy="43" rx="8.5" ry="9.5" fill="{theme['text']}" stroke="{ink}" stroke-width="1.5"/>
          <line x1="165" y1="40" x2="165" y2="45" stroke="{ink}" stroke-width="1.1" stroke-linecap="round"/>
          <line x1="168" y1="39" x2="168" y2="45" stroke="{ink}" stroke-width="1.1" stroke-linecap="round"/>
          <line x1="171" y1="40" x2="171" y2="45" stroke="{ink}" stroke-width="1.1" stroke-linecap="round"/>
        </g>

        <circle cx="105" cy="76" r="44" fill="{theme['secondary']}" stroke="{theme['accent']}" stroke-width="2.2"/>
        <circle cx="105" cy="76" r="39" fill="url(#{p}_mmface)"/>
        <circle cx="105" cy="76" r="34" fill="none" stroke="{theme['text']}" stroke-width="1" stroke-dasharray="2 3" opacity="0.75"/>

        <text x="105" y="49" text-anchor="middle" fill="{ink}" font-family="{FONT_SANS}" font-size="10" font-weight="900">12</text>
        <text x="135" y="80" text-anchor="middle" fill="{ink}" font-family="{FONT_SANS}" font-size="10" font-weight="900">3</text>
        <text x="105" y="110" text-anchor="middle" fill="{ink}" font-family="{FONT_SANS}" font-size="10" font-weight="900">6</text>
        <text x="75" y="80" text-anchor="middle" fill="{ink}" font-family="{FONT_SANS}" font-size="10" font-weight="900">9</text>

        <ellipse cx="93" cy="65" rx="6" ry="8" fill="{theme['text']}" stroke="{ink}" stroke-width="1.4"/>
        <ellipse cx="117" cy="65" rx="6" ry="8" fill="{theme['text']}" stroke="{ink}" stroke-width="1.4"/>
        <circle cx="94.5" cy="65.5" r="3.2" fill="{ink}"/>
        <circle cx="118.5" cy="65.5" r="3.2" fill="{ink}"/>
        <circle cx="95.5" cy="64" r="1.1" fill="{theme['text']}"/>
        <circle cx="119.5" cy="64" r="1.1" fill="{theme['text']}"/>
        <path d="M 86 56 Q 93 52 99 56" fill="none" stroke="{ink}" stroke-width="1.5" stroke-linecap="round"/>
        <path d="M 111 56 Q 117 52 124 56" fill="none" stroke="{ink}" stroke-width="1.5" stroke-linecap="round"/>

        <ellipse cx="93" cy="65" rx="6.2" ry="0" fill="{theme['primary']}">
          <animate attributeName="ry" values="0;0;8;0;0" keyTimes="0;0.47;0.5;0.53;1" dur="4.2s" repeatCount="indefinite"/>
        </ellipse>
        <ellipse cx="117" cy="65" rx="6.2" ry="0" fill="{theme['primary']}">
          <animate attributeName="ry" values="0;0;8;0;0" keyTimes="0;0.47;0.5;0.53;1" dur="4.2s" repeatCount="indefinite"/>
        </ellipse>

        <path d="M 90 85 Q 105 100 120 85 Z" fill="#2A1205" stroke="{ink}" stroke-width="1.4"/>
        <path d="M 97 91 Q 105 97 113 91" fill="{theme['danger']}"/>

        <line x1="105" y1="76" x2="105" y2="55" stroke="{ink}" stroke-width="2.4" stroke-linecap="round">
          <animateTransform attributeName="transform" type="rotate" from="35 105 76" to="395 105 76" dur="90s" repeatCount="indefinite"/>
        </line>
        <line x1="105" y1="76" x2="124" y2="76" stroke="{ink}" stroke-width="2" stroke-linecap="round">
          <animateTransform attributeName="transform" type="rotate" from="0 105 76" to="360 105 76" dur="15s" repeatCount="indefinite"/>
        </line>
        <circle cx="105" cy="76" r="3.4" fill="{theme['accent']}" stroke="{ink}" stroke-width="1.4"/>
      </g>"""


def _loki_symbol_emblem(p: str, theme: dict) -> str:
    """Renders the Asgardian Loki Horned Crown & rotating Yggdrasil rune ring after the glitch."""
    ticks = []
    for deg in range(0, 360, 30):
        col = theme["gold"] if deg % 90 == 0 else theme["primary"]
        ticks.append(
            f'<line x1="0" y1="-54" x2="0" y2="-47" stroke="{col}" stroke-width="1.6" transform="rotate({deg})"/>'
        )
    return f"""
      <g transform="translate(105, 78)">
        <circle cx="0" cy="0" r="56" fill="{theme['inset']}" fill-opacity="0.88" stroke="{theme['primary']}" stroke-width="1.6"/>
        <g>
          <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="36s" repeatCount="indefinite"/>
          <circle cx="0" cy="0" r="50" fill="none" stroke="{theme['gold']}" stroke-width="1.1" stroke-dasharray="6 5" opacity="0.85"/>
          {''.join(ticks)}
        </g>
        <circle cx="0" cy="0" r="40" fill="{theme['secondary']}" fill-opacity="0.28" stroke="{theme['highlight_dim']}" stroke-width="1"/>
      </g>

      <g filter="url(#{p}_glow)">
        <animateTransform attributeName="transform" type="translate" values="0 1; 0 -3; 0 1" dur="3.4s" repeatCount="indefinite"/>
        <path d="M 92 92 C 74 86, 63 63, 73 36 C 78 24, 88 21, 93 26 C 83 36, 83 56, 94 74 C 97 79, 98 86, 96 92 Z"
              fill="url(#{p}_horn)" stroke="{theme['gold']}" stroke-width="1.2"/>
        <path d="M 118 92 C 136 86, 147 63, 137 36 C 132 24, 122 21, 117 26 C 127 36, 127 56, 116 74 C 113 79, 112 86, 114 92 Z"
              fill="url(#{p}_horn)" stroke="{theme['gold']}" stroke-width="1.2"/>
        <path d="M 79 90 Q 105 78 131 90 L 126 104 Q 112 97 105 112 Q 98 97 84 104 Z"
              fill="url(#{p}_horn)" stroke="{theme['gold']}" stroke-width="1.3"/>
        <polygon points="105,83 111,92 105,101 99,92" fill="{theme['highlight']}" stroke="{theme['inset']}" stroke-width="1.2"/>
        <circle cx="105" cy="120" r="2.2" fill="{theme['gold']}"/>
      </g>"""


def _broadcast_inner(p: str, gp: str, theme: dict, w: int, h: int) -> str:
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
    for i, (bx, h1, h2, dur) in enumerate(eq_specs):
        y1 = 118 - h1
        y2 = 118 - h2
        col = theme["gold"] if (theme["mode"] == "loki" and i in (3, 7)) else theme["primary"]
        eq_bars.append(
            f'<rect x="{bx}" y="{y1}" width="8" height="{h1}" rx="2" fill="{col}" opacity="0.9">'
            f'<animate attributeName="height" values="{h1};{h2};{h1}" dur="{dur}" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{y1};{y2};{y1}" dur="{dur}" repeatCount="indefinite"/>'
            f'</rect>'
        )
    sub_col = theme["gold"] if theme["mode"] == "loki" else theme["accent"]
    emblem = _miss_minutes_emblem(p, theme) if theme["mode"] == "tva" else _loki_symbol_emblem(p, theme)
    return f"""
      {panel_backdrop(p, theme, w, h, rx=12)}
      {corner_brackets(theme, w, h, pad=8, length=14)}

      {emblem}

      <polygon points="184,78 202,66 202,90" fill="{theme['inset']}" fill-opacity="0.8" stroke="{theme['primary']}" stroke-width="1.5"/>
      <rect x="200" y="20" width="972" height="116" rx="8" fill="{theme['inset']}" fill-opacity="0.8" stroke="{theme['primary']}" stroke-width="1.5"/>

      <text x="222" y="45" fill="{theme['primary']}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.8">{theme['broadcast_header']}</text>
      <rect x="938" y="29" width="214" height="22" rx="4" fill="{theme['bg_bot']}" fill-opacity="0.86" stroke="{theme['gold'] if theme['mode'] == 'loki' else theme['highlight_dim']}" stroke-width="1"/>
      <circle cx="954" cy="40" r="4" fill="{theme['highlight']}" class="mm-blink"/>
      <text x="966" y="44" fill="{theme['highlight']}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1">{theme['broadcast_status']}</text>
      <line x1="222" y1="56" x2="1152" y2="56" stroke="{theme['border_dim']}" stroke-width="1"/>

      <text class="{gp}-tg-green" x="222" y="88" fill="#34D399" font-family="{FONT_SANS}" font-size="18.5" font-weight="800" letter-spacing="0.4">{theme['broadcast_quote']}</text>
      <text class="{gp}-tg-red" x="222" y="88" fill="#EF4444" font-family="{FONT_SANS}" font-size="18.5" font-weight="800" letter-spacing="0.4">{theme['broadcast_quote']}</text>
      <text x="222" y="88" fill="{theme['text']}" font-family="{FONT_SANS}" font-size="18.5" font-weight="800" letter-spacing="0.4">{theme['broadcast_quote']}</text>
      <text x="222" y="116" fill="{sub_col}" font-family="{FONT_MONO}" font-size="12" letter-spacing="0.9">{theme['broadcast_sub']}</text>

      <line x1="986" y1="68" x2="986" y2="124" stroke="{theme['border_dim']}" stroke-width="1"/>
      <text x="1071" y="75" text-anchor="middle" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="9" letter-spacing="1">{theme['broadcast_eq_label']}</text>
      {''.join(eq_bars)}"""


def build_loki_broadcast() -> str:
    w, h = 1200, 156
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {dual_defs("lb")}
  <defs>
    <radialGradient id="lb_tva_mmface" cx="42%" cy="38%" r="60%">
      <stop offset="0%" stop-color="#FFB347"/>
      <stop offset="65%" stop-color="#FF7A1A"/>
      <stop offset="100%" stop-color="#9A3412"/>
    </radialGradient>
  </defs>
  <style>
    .mm-blink {{ animation: mmBlink 2.2s steps(2, start) infinite; }}
    @keyframes mmBlink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
    {takeover_css("lb", w, h, origin_x=w / 2)}
  </style>

  <g class="lb-unfold">
    <g class="lb-jolt">
      <g class="lb-tva">{_broadcast_inner("lb_tva", "lb", TVA_THEME, w, h)}</g>
      <g class="lb-loki">{_broadcast_inner("lb_loki", "lb", LOKI_THEME, w, h)}</g>
      {hyper_glitch_overlay("lb", w, h, rx=12)}
    </g>
  </g>
</svg>"""


def build_uplink_badge(prefix: str, w: int, tva_label: str, loki_label: str, icon_type: str) -> str:
    """Clickable uplink button SVG that holds TVA Orange for 6s then glitches to Loki Green + Gold."""
    h = 38

    def icon_svg(theme: dict) -> str:
        col = theme["gold"] if theme["mode"] == "loki" else theme["primary"]
        if icon_type == "github":
            return (
                f'<path d="M22 10.5c-5 0-9 4-9 9 0 4 2.6 7.4 6.2 8.6.4.1.6-.2.6-.4v-1.6c-2.5.5-3-1.1-3-1.1-.4-1-1-1.3-1-1.3-.8-.6.1-.6.1-.6.9.1 1.4.9 1.4.9.8 1.4 2.1 1 2.6.8.1-.6.3-1 .6-1.2-2-.2-4.1-1-4.1-4.5 0-1 .4-1.8.9-2.4-.1-.2-.4-1.1.1-2.4 0 0 .8-.2 2.5.9a8.6 8.6 0 0 1 4.5 0c1.7-1.2 2.5-.9 2.5-.9.5 1.2.2 2.1.1 2.4.6.6.9 1.4.9 2.4 0 3.5-2.1 4.2-4.1 4.5.3.3.6.8.6 1.7v2.5c0 .2.2.5.6.4 3.6-1.2 6.2-4.6 6.2-8.6 0-5-4-9-9-9z" fill="{col}"/>'
            )
        if icon_type == "linkedin":
            return (
                f'<rect x="13" y="10" width="18" height="18" rx="3" fill="none" stroke="{col}" stroke-width="1.8"/>'
                f'<text x="22" y="23.5" text-anchor="middle" fill="{col}" font-family="{FONT_SANS}" font-size="11.5" font-weight="900">in</text>'
            )
        return (
            f'<rect x="13" y="12" width="18" height="14" rx="2" fill="none" stroke="{col}" stroke-width="1.8"/>'
            f'<path d="M 14 13.5 L 22 20 L 30 13.5" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round"/>'
        )

    def body(theme: dict, label: str) -> str:
        trim = theme["gold"] if theme["mode"] == "loki" else theme["primary"]
        return f"""
        <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="6" fill="{theme['inset']}" stroke="{theme['border']}" stroke-width="1.6"/>
        <rect x="1" y="1" width="42" height="{h - 2}" rx="6" fill="{theme['bg_top']}" stroke="{theme['border_dim']}" stroke-width="1"/>
        <rect x="{w - 5}" y="6" width="3" height="{h - 12}" rx="1.5" fill="{trim}"/>
        {icon_svg(theme)}
        <text x="{42 + (w - 46) / 2:.1f}" y="23.5" text-anchor="middle" fill="{theme['text']}" font-family="{FONT_MONO}" font-size="12.5" font-weight="800" letter-spacing="1.6">{esc(label)}</text>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <style>
    {takeover_css(prefix, w, h, origin_x=w / 2, include_unfold=False)}
  </style>
  <g class="{prefix}-jolt">
    <g class="{prefix}-tva">{body(TVA_THEME, tva_label)}</g>
    <g class="{prefix}-loki">{body(LOKI_THEME, loki_label)}</g>
    {hyper_glitch_overlay(prefix, w, h, rx=6)}
  </g>
</svg>"""


def fetch_visit_count() -> str:
    """Fetches the current profile visit count from Komarev's SVG endpoint."""
    url = f"https://komarev.com/ghpvc/?username={USERNAME}&style=for-the-badge"
    req = urllib.request.Request(url, headers={"User-Agent": "tva-profile-builder"})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            svg_body = resp.read().decode("utf-8", errors="ignore")
        matches = re.findall(r">(\d[\d,]*)<", svg_body)
        if matches:
            return matches[-1]
    except urllib.error.URLError:
        pass
    return "LIVE"


def build_visits_badge(count: str) -> str:
    """Dual-state visitor counter SVG: Orange 'TIMELINE VISITED' -> Glitch -> Loki Green 'REALM VISITED'."""
    w, h = 256, 38
    split_x = 186

    def body(theme: dict, label: str) -> str:
        is_loki = theme["mode"] == "loki"
        count_bg = theme["secondary"] if is_loki else "#C2410C"
        count_fg = theme["gold"] if is_loki else "#FFF8EE"
        label_fg = theme["text"]
        return f"""
        <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="6" fill="{theme['inset']}" stroke="{theme['border']}" stroke-width="1.6"/>
        <rect x="{split_x}" y="2" width="{w - split_x - 2}" height="{h - 4}" rx="4" fill="{count_bg}" fill-opacity="0.88"/>
        <line x1="{split_x}" y1="2" x2="{split_x}" y2="{h - 2}" stroke="{theme['border']}" stroke-width="1.2"/>
        <circle cx="15" cy="19" r="3.5" fill="{theme['primary']}"/>
        <text x="{18 + (split_x - 20) / 2:.1f}" y="23.5" text-anchor="middle" fill="{label_fg}" font-family="{FONT_MONO}" font-size="11.5" font-weight="800" letter-spacing="1.2">{esc(label)}</text>
        <text x="{split_x + (w - split_x - 2) / 2:.1f}" y="23.5" text-anchor="middle" fill="{count_fg}" font-family="{FONT_MONO}" font-size="13" font-weight="900" letter-spacing="1">{esc(count)}</text>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <style>
    {takeover_css("bvs", w, h, origin_x=w / 2, include_unfold=False)}
  </style>
  <g class="bvs-jolt">
    <g class="bvs-tva">{body(TVA_THEME, "TIMELINE VISITED")}</g>
    <g class="bvs-loki">{body(LOKI_THEME, "REALM VISITED")}</g>
    {hyper_glitch_overlay("bvs", w, h, rx=6)}
  </g>
</svg>"""


def build_section_header(prefix: str, tva_left: str, tva_right: str, loki_left: str, loki_right: str) -> str:
    """Full-width 1200px section header strip that holds TVA Orange for 6s then glitches to Loki Green + Gold."""
    w, h = 1200, 44

    def body(theme: dict, left_txt: str, right_txt: str) -> str:
        box_w = 500
        bx = (w - box_w) // 2
        trim = theme["gold"] if theme["mode"] == "loki" else theme["accent"]
        return f"""
        <line x1="16" y1="22" x2="{bx - 16}" y2="22" stroke="{theme['border']}" stroke-width="1.2" stroke-dasharray="6 5" opacity="0.65"/>
        <line x1="{bx + box_w + 16}" y1="22" x2="{w - 16}" y2="22" stroke="{theme['border']}" stroke-width="1.2" stroke-dasharray="6 5" opacity="0.65"/>
        <circle cx="{bx - 14}" cy="22" r="3" fill="{trim}"/>
        <circle cx="{bx + box_w + 14}" cy="22" r="3" fill="{trim}"/>
        <rect x="{bx}" y="5" width="{box_w}" height="34" rx="6" fill="{theme['inset']}" stroke="{theme['border']}" stroke-width="1.6"/>
        <rect x="{bx + 2}" y="7" width="190" height="30" rx="4" fill="{theme['secondary']}" fill-opacity="0.72"/>
        <text x="{bx + 97}" y="26.5" text-anchor="middle" fill="{trim}" font-family="{FONT_MONO}" font-size="12" font-weight="800" letter-spacing="1.6">{esc(left_txt)}</text>
        <text x="{bx + 192 + (box_w - 194) / 2:.1f}" y="26.5" text-anchor="middle" fill="{theme['text']}" font-family="{FONT_MONO}" font-size="12.5" font-weight="800" letter-spacing="2">{esc(right_txt)}</text>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <style>
    {takeover_css(prefix, w, h, origin_x=w / 2, include_unfold=False)}
  </style>
  <g class="{prefix}-jolt">
    <g class="{prefix}-tva">{body(TVA_THEME, tva_left, tva_right)}</g>
    <g class="{prefix}-loki">{body(LOKI_THEME, loki_left, loki_right)}</g>
    {hyper_glitch_overlay(prefix, w, h, rx=6)}
  </g>
</svg>"""


def _project_inner(p: str, gp: str, theme: dict, proj: dict, idx: int, card_w: int, card_h: int) -> str:
    is_loki = theme["mode"] == "loki"
    status_col = proj["loki_status_color"] if is_loki else proj["tva_status_color"]
    status_txt = proj["loki_status"] if is_loki else proj["status"]
    case_txt = f"{theme['proj_case_prefix']}{idx}"
    spec_col = theme["gold"] if is_loki else theme["accent"]

    tags_svg = []
    tx = 26
    for tag in proj["tags"]:
        tw = max(72, len(tag) * 7.8 + 22)
        tags_svg.append(
            f'<rect x="{tx}" y="166" width="{tw:.0f}" height="26" rx="4" fill="{theme["inset"]}" fill-opacity="0.8" stroke="{theme["border_dim"]}"/>'
            f'<text x="{tx + tw / 2:.1f}" y="183" text-anchor="middle" fill="{theme["accent"]}" font-family="{FONT_MONO}" font-size="11">{esc(tag)}</text>'
        )
        tx += tw + 9

    return f"""
        {panel_backdrop(p, theme, card_w, card_h, rx=12)}
        {corner_brackets(theme, card_w, card_h)}

        <text x="26" y="34" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="1.4">{esc(case_txt)}</text>
        <rect x="{card_w - 158}" y="18" width="132" height="22" rx="3" fill="{theme['inset']}" fill-opacity="0.84" stroke="{status_col}" stroke-width="1"/>
        <text x="{card_w - 92}" y="33" text-anchor="middle" fill="{status_col}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">{esc(status_txt)}</text>
        <line x1="26" y1="48" x2="{card_w - 26}" y2="48" stroke="{theme['border_dim']}" stroke-width="1"/>

        <rect x="448" y="60" width="118" height="92" rx="6" fill="{theme['inset']}" fill-opacity="0.8" stroke="{theme['border_dim']}" stroke-width="1.1"/>
        <text x="507" y="77" text-anchor="middle" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="9">{esc(proj["spec_k1"])}</text>
        <text x="507" y="93" text-anchor="middle" fill="{spec_col}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{esc(proj["spec_v1"])}</text>
        <line x1="458" y1="104" x2="556" y2="104" stroke="{theme['border_dim']}" stroke-width="1"/>
        <text x="507" y="121" text-anchor="middle" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="9">{esc(proj["spec_k2"])}</text>
        <text x="507" y="137" text-anchor="middle" fill="{theme['text']}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{esc(proj["spec_v2"])}</text>

        <text class="{gp}-tg-green" x="26" y="88" fill="#34D399" font-family="{FONT_SANS}" font-size="26" font-weight="800" letter-spacing="1.2">{esc(proj["title"])}</text>
        <text class="{gp}-tg-red" x="26" y="88" fill="#EF4444" font-family="{FONT_SANS}" font-size="26" font-weight="800" letter-spacing="1.2">{esc(proj["title"])}</text>
        <text x="26" y="88" fill="{theme['text']}" font-family="{FONT_SANS}" font-size="26" font-weight="800" letter-spacing="1.2">{esc(proj["title"])}</text>
        <text x="26" y="118" fill="{theme['muted']}" font-family="{FONT_SANS}" font-size="14">{esc(proj["line1"])}</text>
        <text x="26" y="140" fill="{theme['muted']}" font-family="{FONT_SANS}" font-size="14">{esc(proj["line2"])}</text>

        {''.join(tags_svg)}"""


def build_project_card(proj: dict, idx: int) -> str:
    svg_w = 600
    card_w, card_h = 592, 220
    is_left = idx in (1, 3)
    x_off = 0 if is_left else 8
    svg_h = 228 if idx in (1, 2) else 220
    origin_x = card_w if is_left else 0
    prefix = f"p{idx}"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {svg_w} {svg_h}" width="{svg_w}" height="{svg_h}">
  {dual_defs(prefix)}
  <style>
    {takeover_css(prefix, card_w, card_h, origin_x=origin_x)}
  </style>

  <g transform="translate({x_off}, 0)">
    <g class="{prefix}-unfold">
      <g class="{prefix}-jolt">
        <g class="{prefix}-tva">{_project_inner(f"{prefix}_tva", prefix, TVA_THEME, proj, idx, card_w, card_h)}</g>
        <g class="{prefix}-loki">{_project_inner(f"{prefix}_loki", prefix, LOKI_THEME, proj, idx, card_w, card_h)}</g>
        {hyper_glitch_overlay(prefix, card_w, card_h, rx=12)}
      </g>
    </g>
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


def _stats_card_inner(p: str, theme: dict, stats: dict, updated: str, cw: int, h: int) -> str:
    metrics = [
        ("COMMITS (1Y)", stats["commits"]),
        ("OWN REPOS", stats["repos"]),
        ("TOTAL STARS", stats["stars"]),
        ("PULL REQUESTS", stats["prs"]),
    ]
    stat_cards = []
    coords = [(24, 66), (304, 66), (24, 134), (304, 134)]
    for i, ((label, val), (x, y)) in enumerate(zip(metrics, coords)):
        bar_col = theme["gold"] if (theme["mode"] == "loki" and i in (0, 3)) else theme["primary"]
        val_col = theme["gold"] if (theme["mode"] == "loki" and i == 0) else theme["accent"]
        stat_cards.append(
            f'<rect x="{x}" y="{y}" width="264" height="54" rx="6" fill="{theme["inset"]}" fill-opacity="0.8" stroke="{theme["border_dim"]}"/>'
            f'<rect x="{x}" y="{y}" width="4" height="54" rx="2" fill="{bar_col}"/>'
            f'<text x="{x + 16}" y="{y + 22}" fill="{theme["muted"]}" font-family="{FONT_MONO}" font-size="11">{label}</text>'
            f'<text x="{x + 248}" y="{y + 38}" text-anchor="end" fill="{val_col}" font-family="{FONT_MONO}" font-size="22" font-weight="700">{esc(val)}</text>'
        )
    return f"""
        {panel_backdrop(p, theme, cw, h, rx=12)}
        {corner_brackets(theme, cw, h)}

        <text x="24" y="36" fill="{theme['primary']}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="1.8">{theme['stats_title']}</text>
        <text x="{cw - 24}" y="36" text-anchor="end" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="10.5">SYNC: {updated}</text>
        <line x1="24" y1="48" x2="{cw - 24}" y2="48" stroke="{theme['border_dim']}" stroke-width="1"/>

        {''.join(stat_cards)}

        <text x="24" y="213" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="10.5">{theme['stats_footer']}</text>"""


def _langs_card_inner(p: str, theme: dict, lang_map: dict, cw: int, h: int) -> str:
    sorted_langs = sorted(lang_map.items(), key=lambda kv: kv[1], reverse=True)[:5]
    total_lang = sum(v for _, v in sorted_langs) or 1
    bar_colors = theme["lang_bars"]
    lang_rows = []
    n_langs = max(1, len(sorted_langs))
    row_step = 26 if n_langs >= 5 else int(116 / n_langs)
    ly = 70
    for idx, (name, val) in enumerate(sorted_langs):
        pct = (val / total_lang) * 100
        bar_w = max(8, (pct / 100) * 340)
        color = bar_colors[idx % len(bar_colors)]
        lang_rows.append(
            f'<text x="24" y="{ly + 11}" fill="{theme["text"]}" font-family="{FONT_MONO}" font-size="12" font-weight="700">{esc(name[:14])}</text>'
            f'<rect x="154" y="{ly}" width="340" height="13" rx="3" fill="{theme["inset"]}" fill-opacity="0.8" stroke="{theme["border_dim"]}"/>'
            f'<rect x="154" y="{ly}" width="{bar_w:.1f}" height="13" rx="3" fill="{color}"/>'
            f'<text x="{cw - 24}" y="{ly + 11}" text-anchor="end" fill="{theme["accent"]}" font-family="{FONT_MONO}" font-size="11.5">{pct:.1f}%</text>'
        )
        ly += row_step
    return f"""
        {panel_backdrop(p, theme, cw, h, rx=12)}
        {corner_brackets(theme, cw, h)}

        <text x="24" y="36" fill="{theme['primary']}" font-family="{FONT_MONO}" font-size="14" font-weight="700" letter-spacing="1.8">{theme['langs_title']}</text>
        <text x="{cw - 24}" y="36" text-anchor="end" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="10.5">TOP 5 SIGNATURES</text>
        <line x1="24" y1="48" x2="{cw - 24}" y2="48" stroke="{theme['border_dim']}" stroke-width="1"/>

        {''.join(lang_rows)}

        <text x="24" y="213" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="10.5">{theme['langs_footer']}</text>"""


def build_telemetry_row(stats: dict) -> str:
    total_w, h = 1200, 232
    cw, gap = 592, 16
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d UTC")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {h}" width="{total_w}" height="{h}">
  {dual_defs("tl")}
  {dual_defs("tr")}
  <style>
    {takeover_css("tl", cw, h, origin_x=cw)}
    {takeover_css("tr", cw, h, origin_x=0)}
  </style>

  <g transform="translate(0, 0)">
    <g class="tl-unfold">
      <g class="tl-jolt">
        <g class="tl-tva">{_stats_card_inner("tl_tva", TVA_THEME, stats, updated, cw, h)}</g>
        <g class="tl-loki">{_stats_card_inner("tl_loki", LOKI_THEME, stats, updated, cw, h)}</g>
        {hyper_glitch_overlay("tl", cw, h, rx=12)}
      </g>
    </g>
  </g>

  <g transform="translate({cw + gap}, 0)">
    <g class="tr-unfold">
      <g class="tr-jolt">
        <g class="tr-tva">{_langs_card_inner("tr_tva", TVA_THEME, stats["languages"], cw, h)}</g>
        <g class="tr-loki">{_langs_card_inner("tr_loki", LOKI_THEME, stats["languages"], cw, h)}</g>
        {hyper_glitch_overlay("tr", cw, h, rx=12)}
      </g>
    </g>
  </g>
</svg>"""


def _snake_inner(p: str, theme: dict, w: int, h: int) -> str:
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

    unpruned_palette = theme["snake_unpruned"]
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
                    f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{base_col}" fill-opacity="0.82" stroke="{theme["border_dim"]}" stroke-width="0.8">'
                    f'<animate attributeName="fill" values="{base_col};{base_col};{theme["snake_lit_flash"]};{theme["snake_lit"]};{theme["snake_lit"]};{base_col}" '
                    f'keyTimes="0;{t_before:.4f};{t_hit:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'<animate attributeName="fill-opacity" values="0.82;0.82;0.96;0.96;0.82" '
                    f'keyTimes="0;{t_before:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'<animate attributeName="stroke" values="{theme["border_dim"]};{theme["border_dim"]};{theme["snake_lit_stroke"]};{theme["snake_lit_stroke"]};{theme["border_dim"]}" '
                    f'keyTimes="0;{t_before:.4f};{t_after:.4f};0.94;1" dur="{dur}" repeatCount="indefinite"/>'
                    f'</rect>'
                )
            else:
                cells_svg.append(
                    f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{base_col}" fill-opacity="0.76" stroke="{theme["snake_cell_stroke"]}" stroke-width="0.6">'
                    f'<animate attributeName="fill" values="{base_col};{base_col};{theme["inset"]};{theme["inset"]};{base_col}" '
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

    snake_svg = []
    for offset, radius, fill_c, stroke_c, sw in theme["snake_segs"]:
        t1 = min(0.73, sweep_end + offset)
        snake_svg.append(
            f'<circle r="{radius}" fill="{fill_c}" stroke="{stroke_c}" stroke-width="{sw}">'
            f'<animateMotion path="{motion_path}" keyPoints="0;1;1" keyTimes="0;{t1:.4f};1" calcMode="linear" dur="{dur}" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{sweep_end:.4f};{t1 + 0.01:.4f};1" dur="{dur}" repeatCount="indefinite"/>'
            f'</circle>'
        )

    gold_accent = theme["gold"]
    return f"""
      {panel_backdrop(p, theme, w, h, rx=12)}
      {corner_brackets(theme, w, h, pad=8, length=14)}

      <text x="30" y="30" fill="{theme['primary']}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.8">{theme['snake_title']}</text>
      <text x="{w - 30}" y="30" text-anchor="end" fill="{theme['highlight']}" font-family="{FONT_MONO}" font-size="11">{theme['snake_status']}</text>

      <rect x="28" y="48" width="108" height="156" rx="6" fill="{theme['inset']}" fill-opacity="0.8" stroke="{theme['border_dim']}"/>
      <text x="82" y="69" text-anchor="middle" fill="{theme['primary']}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">{theme['snake_left_lbl']}</text>
      <line x1="38" y1="77" x2="126" y2="77" stroke="{theme['border_dim']}"/>
      <text x="82" y="102" text-anchor="middle" fill="{gold_accent}" font-family="{FONT_MONO}" font-size="18" font-weight="700">100%</text>
      <text x="82" y="128" text-anchor="middle" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="9">MATRIX CELLS</text>
      <text x="82" y="145" text-anchor="middle" fill="{theme['text']}" font-family="{FONT_MONO}" font-size="13" font-weight="700">39 × 7</text>
      <rect x="42" y="164" width="80" height="22" rx="3" fill="{theme['highlight_dim']}" fill-opacity="0.22" stroke="{theme['highlight']}"/>
      <text x="82" y="179" text-anchor="middle" fill="{theme['highlight']}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">ACTIVE</text>

      <rect x="1064" y="48" width="108" height="156" rx="6" fill="{theme['inset']}" fill-opacity="0.8" stroke="{theme['border_dim']}"/>
      <text x="1118" y="69" text-anchor="middle" fill="{theme['primary']}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">{theme['snake_right_lbl']}</text>
      <line x1="1074" y1="77" x2="1162" y2="77" stroke="{theme['border_dim']}"/>
      <text x="1118" y="104" text-anchor="middle" fill="{gold_accent}" font-family="{FONT_MONO}" font-size="16" font-weight="700">AYUSH</text>
      <text x="1118" y="128" text-anchor="middle" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="9">ACTIVE NODES</text>
      <text x="1118" y="145" text-anchor="middle" fill="{theme['text']}" font-family="{FONT_MONO}" font-size="13" font-weight="700">79 / 273</text>
      <rect x="1078" y="164" width="80" height="22" rx="3" fill="{theme['secondary']}" fill-opacity="0.4" stroke="{gold_accent}"/>
      <text x="1118" y="179" text-anchor="middle" fill="{gold_accent}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">LOCKED</text>

      {''.join(cells_svg)}

      <g filter="url(#{p}_glow)">
        {''.join(snake_svg)}
      </g>

      <text x="30" y="224" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="10.5">{theme['snake_legend_l']}</text>
      <rect x="134" y="214" width="12" height="12" rx="2" fill="{theme['inset']}" fill-opacity="0.7" stroke="{theme['border_dim']}"/>
      <rect x="152" y="214" width="12" height="12" rx="2" fill="{theme['snake_unpruned'][1]}" stroke="{theme['border_dim']}"/>
      <rect x="170" y="214" width="12" height="12" rx="2" fill="{theme['primary']}"/>
      <rect x="188" y="214" width="12" height="12" rx="2" fill="{gold_accent}"/>
      <text x="208" y="224" fill="{gold_accent}" font-family="{FONT_MONO}" font-size="10.5">{theme['snake_legend_r']}</text>
      <text x="{w - 30}" y="224" text-anchor="end" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="10.5">{theme['snake_footer_r']}</text>"""


def build_chrono_pruner_snake() -> str:
    w, h = 1200, 240
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {dual_defs("snk")}
  <style>
    {takeover_css("snk", w, h, origin_x=w / 2)}
  </style>

  <g class="snk-unfold">
    <g class="snk-jolt">
      <g class="snk-tva">{_snake_inner("snk_tva", TVA_THEME, w, h)}</g>
      <g class="snk-loki">{_snake_inner("snk_loki", LOKI_THEME, w, h)}</g>
      {hyper_glitch_overlay("snk", w, h, rx=12)}
    </g>
  </g>
</svg>"""


def _footer_inner(p: str, gp: str, theme: dict, w: int, h: int) -> str:
    motto_col = theme["gold"] if theme["mode"] == "loki" else theme["primary"]
    return f"""
      {panel_backdrop(p, theme, w, h, rx=10)}
      {corner_brackets(theme, w, h, pad=6, length=12)}
      <line x1="48" y1="48" x2="280" y2="48" stroke="{theme['border_dim']}" stroke-width="1" stroke-dasharray="6 4"/>
      <line x1="920" y1="48" x2="1152" y2="48" stroke="{theme['border_dim']}" stroke-width="1" stroke-dasharray="6 4"/>
      <text class="{gp}-tg-green" x="600" y="44" text-anchor="middle" fill="#34D399" font-family="{FONT_MONO}" font-size="17.5" font-weight="700" letter-spacing="3.5">{theme['footer_motto']}</text>
      <text class="{gp}-tg-red" x="600" y="44" text-anchor="middle" fill="#EF4444" font-family="{FONT_MONO}" font-size="17.5" font-weight="700" letter-spacing="3.5">{theme['footer_motto']}</text>
      <text x="600" y="44" text-anchor="middle" fill="{motto_col}" font-family="{FONT_MONO}" font-size="17.5" font-weight="700" letter-spacing="3.5">{theme['footer_motto']}</text>
      <text x="600" y="70" text-anchor="middle" fill="{theme['muted']}" font-family="{FONT_MONO}" font-size="12" letter-spacing="2">{theme['footer_sub']}</text>"""


def build_footer() -> str:
    w, h = 1200, 96
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  {dual_defs("ftr")}
  <style>
    {takeover_css("ftr", w, h, origin_x=w / 2)}
  </style>

  <g class="ftr-unfold">
    <g class="ftr-jolt">
      <g class="ftr-tva">{_footer_inner("ftr_tva", "ftr", TVA_THEME, w, h)}</g>
      <g class="ftr-loki">{_footer_inner("ftr_loki", "ftr", LOKI_THEME, w, h)}</g>
      {hyper_glitch_overlay("ftr", w, h, rx=10)}
    </g>
  </g>
</svg>"""


def write_svg(filename: str, content: str) -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated {path}")


def main() -> None:
    obsolete_files = (
        "project-aethershift.svg",
        "tva-dossier.svg",
        "tempad-stack.svg",
        "tva-stats.svg",
        "tva-langs.svg",
        "miss-minutes.svg",
    )
    for obsolete in obsolete_files:
        old_path = os.path.join(OUT_DIR, obsolete)
        if os.path.exists(old_path):
            os.remove(old_path)

    write_svg("tva-banner.svg", build_banner())
    write_svg("tva-id-stack.svg", build_id_and_stack())
    write_svg("loki-broadcast.svg", build_loki_broadcast())
    write_svg("badge-github.svg", build_uplink_badge("bgh", 172, "GITHUB", "GITHUB", "github"))
    write_svg("badge-linkedin.svg", build_uplink_badge("bli", 184, "LINKEDIN", "LINKEDIN", "linkedin"))
    write_svg("badge-mail.svg", build_uplink_badge("bml", 196, "TEMPAD MAIL", "LOKI MAIL", "mail"))
    write_svg("badge-visits.svg", build_visits_badge(fetch_visit_count()))
    write_svg(
        "header-archives.svg",
        build_section_header(
            "harc", "TVA ARCHIVES", "ASSIGNED CASE FILES", "LOKI ARCHIVES", "MULTIVERSE BRANCHES"
        ),
    )
    write_svg(
        "header-pruner.svg",
        build_section_header(
            "hprn", "CHRONO-PRUNER", "TEMPORAL ACTIVITY", "YGGDRASIL WEAVER", "TIMELINE ACTIVITY"
        ),
    )
    write_svg("tva-snake.svg", build_chrono_pruner_snake())
    for idx, proj in enumerate(PROJECTS, start=1):
        write_svg(proj["file"], build_project_card(proj, idx))

    stats = fetch_github_telemetry()
    write_svg("tva-telemetry.svg", build_telemetry_row(stats))
    write_svg("tva-footer.svg", build_footer())


if __name__ == "__main__":
    main()
