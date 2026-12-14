# -*- coding: utf-8 -*-
"""AutoCAD & AutoLISP Practices"""

import math
import os
import sys
from pathlib import Path
from flask import Flask, render_template, request, jsonify

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from data.knowledge_pool import (
    COMMANDS,
    LISP_GUIDE,
    PRACTICE_SCENARIOS,
    DICTIONARY_ENTRIES,
    ALTERNATIVE_PATHS,
    ACADEMIC_SOURCES,
    WADA_THEMES,
)

try:
    from cad_visuals import (
        build_lisp_svg,
        build_practice_step_svg,
        build_academic_svg,
    )
except ImportError:
    def build_lisp_svg(accent="#2B5B6C", accent2="#C86D51", ink="#1C242B", surface="#FFFFFF"):
        return f"""<svg viewBox="0 0 280 96" width="100%" height="96" class="no-theme">
            <rect x="10" y="18" width="80" height="56" rx="8" fill="{surface}" stroke="{accent}" stroke-width="2"/>
            <text x="50" y="50" text-anchor="middle" fill="{ink}" font-size="11">(defun c:...)</text>
            <line x1="90" y1="46" x2="115" y2="46" stroke="{accent2}" stroke-width="2"/>
            <rect x="115" y="18" width="155" height="56" rx="8" fill="{surface}" stroke="{accent2}" stroke-width="2"/>
            <text x="192" y="50" text-anchor="middle" fill="{ink}" font-size="11">(command "_.line" ...)</text>
        </svg>"""

    def build_practice_step_svg(scenario_id, accent="#2B5B6C", accent2="#C86D51", ink="#1C242B", surface="#FFFFFF"):
        return f"""<svg viewBox="0 0 280 96" width="100%" height="96" class="no-theme">
            <rect x="20" y="16" width="240" height="64" rx="8" fill="{surface}" stroke="{accent}" stroke-width="1.5"/>
            <text x="140" y="52" text-anchor="middle" fill="{ink}" font-size="11">{scenario_id}</text>
        </svg>"""

    def build_academic_svg(accent="#2B5B6C", accent2="#C86D51", ink="#1C242B", surface="#FFFFFF"):
        return f"""<svg viewBox="0 0 280 96" width="100%" height="96" class="no-theme">
            <rect x="14" y="20" width="76" height="54" rx="7" fill="{surface}" stroke="{accent}" stroke-width="2"/>
            <text x="52" y="51" text-anchor="middle" fill="{ink}" font-size="10">Autodesk Docs</text>
            <rect x="102" y="20" width="76" height="54" rx="7" fill="{surface}" stroke="{accent2}" stroke-width="2"/>
            <text x="140" y="51" text-anchor="middle" fill="{ink}" font-size="10">ICOMOS</text>
            <rect x="190" y="20" width="76" height="54" rx="7" fill="{surface}" stroke="{accent}" stroke-width="2"/>
            <text x="228" y="51" text-anchor="middle" fill="{ink}" font-size="10">Sanzo Wada</text>
        </svg>"""


def build_command_svg(cmd: dict, accent="#2B5B6C", accent2="#C86D51", ink="#1C242B", surface="#FFFFFF") -> str:
    """52 komutun her biri için kendine özgü geometrik SVG şeması üretir."""
    key = (cmd.get("key") or "").upper()
    alias = cmd.get("alias") or ""
    idx = int(cmd.get("index") or 1)
    cat = cmd.get("category") or ""

    geometries = {
        "LINE": f"""
            <line x1="68" y1="92" x2="212" y2="44" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>
            <circle cx="68" cy="92" r="4.5" fill="{accent2}"/>
            <circle cx="212" cy="44" r="4.5" fill="{accent}"/>
            <line x1="68" y1="92" x2="212" y2="92" stroke="{ink}" stroke-width="1" stroke-dasharray="3 3" opacity="0.45"/>
            <text x="62" y="106" fill="{ink}" font-size="9.5">P1</text>
            <text x="206" y="36" fill="{ink}" font-size="9.5">P2</text>
        """,
        "CIRCLE": f"""
            <circle cx="140" cy="66" r="32" fill="none" stroke="{accent}" stroke-width="3"/>
            <line x1="140" y1="66" x2="165" y2="43" stroke="{accent2}" stroke-width="2.2"/>
            <circle cx="140" cy="66" r="3.5" fill="{accent2}"/>
            <text x="169" y="41" fill="{accent2}" font-size="10" font-weight="700">R</text>
        """,
        "ARC": f"""
            <path d="M 88 92 A 56 56 0 0 1 192 92" fill="none" stroke="{accent}" stroke-width="3.2" stroke-linecap="round"/>
            <line x1="140" y1="64" x2="88" y2="92" stroke="{ink}" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.6"/>
            <line x1="140" y1="64" x2="192" y2="92" stroke="{ink}" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.6"/>
            <circle cx="140" cy="64" r="3.5" fill="{accent2}"/>
            <text x="145" y="61" fill="{accent2}" font-size="9.5">C</text>
        """,
        "ELLIPSE": f"""
            <ellipse cx="140" cy="66" rx="56" ry="24" fill="none" stroke="{accent}" stroke-width="3"/>
            <line x1="84" y1="66" x2="196" y2="66" stroke="{ink}" stroke-width="1.2" stroke-dasharray="4 3" opacity="0.65"/>
            <line x1="140" y1="42" x2="140" y2="90" stroke="{accent2}" stroke-width="1.8" stroke-dasharray="3 3"/>
            <text x="199" y="69" fill="{accent}" font-size="9.5">a</text>
            <text x="144" y="39" fill="{accent2}" font-size="9.5">b</text>
        """,
        "RECTANGLE": f"""
            <rect x="86" y="38" width="108" height="56" fill="none" stroke="{accent}" stroke-width="3"/>
            <circle cx="86" cy="38" r="4" fill="{accent2}"/>
            <circle cx="194" cy="94" r="4" fill="{accent2}"/>
            <text x="135" y="32" fill="{ink}" font-size="9.5">W</text>
            <text x="199" y="69" fill="{ink}" font-size="9.5">H</text>
        """,
        "POLYGON": f"""
            <polygon points="140,29 173,48 173,85 140,104 107,85 107,48" fill="none" stroke="{accent}" stroke-width="3"/>
            <circle cx="140" cy="66.5" r="3" fill="{accent2}"/>
            <line x1="140" y1="66.5" x2="173" y2="48" stroke="{accent2}" stroke-width="1.5" stroke-dasharray="3 3"/>
        """,
        "PLINE": f"""
            <polyline points="64,90 110,42 152,82 216,38" fill="none" stroke="{accent}" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="64" cy="90" r="4" fill="{accent2}"/>
            <circle cx="110" cy="42" r="4" fill="{accent2}"/>
            <circle cx="152" cy="82" r="4" fill="{accent2}"/>
            <circle cx="216" cy="38" r="4" fill="{accent2}"/>
        """,
        "JOIN": f"""
            <line x1="66" y1="66" x2="122" y2="66" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>
            <line x1="158" y1="66" x2="214" y2="66" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>
            <line x1="122" y1="66" x2="158" y2="66" stroke="{accent2}" stroke-width="2.2" stroke-dasharray="4 3"/>
            <circle cx="122" cy="66" r="3.5" fill="{accent2}"/>
            <circle cx="158" cy="66" r="3.5" fill="{accent2}"/>
        """,
        "PEDIT": f"""
            <polyline points="72,88 116,42 164,86 208,44" fill="none" stroke="{accent}" stroke-width="2.6"/>
            <rect x="112" y="38" width="8" height="8" fill="none" stroke="{accent2}" stroke-width="2"/>
            <rect x="160" y="82" width="8" height="8" fill="none" stroke="{accent2}" stroke-width="2"/>
            <text x="124" y="44" fill="{accent2}" font-size="9">v</text>
        """,
        "ARRAYRECT": f"""
            <rect x="88" y="36" width="20" height="16" fill="none" stroke="{accent}" stroke-width="2"/>
            <rect x="130" y="36" width="20" height="16" fill="none" stroke="{accent}" stroke-width="2"/>
            <rect x="172" y="36" width="20" height="16" fill="none" stroke="{accent2}" stroke-width="2"/>
            <rect x="88" y="74" width="20" height="16" fill="none" stroke="{accent}" stroke-width="2"/>
            <rect x="130" y="74" width="20" height="16" fill="none" stroke="{accent}" stroke-width="2"/>
            <rect x="172" y="74" width="20" height="16" fill="none" stroke="{accent}" stroke-width="2"/>
        """,
        "ARRAYPOLAR": f"""
            <circle cx="140" cy="66" r="4" fill="{accent2}"/>
            <circle cx="140" cy="34" r="7" fill="none" stroke="{accent}" stroke-width="2"/>
            <circle cx="168" cy="50" r="7" fill="none" stroke="{accent}" stroke-width="2"/>
            <circle cx="168" cy="82" r="7" fill="none" stroke="{accent}" stroke-width="2"/>
            <circle cx="140" cy="98" r="7" fill="none" stroke="{accent}" stroke-width="2"/>
            <circle cx="112" cy="82" r="7" fill="none" stroke="{accent}" stroke-width="2"/>
            <circle cx="112" cy="50" r="7" fill="none" stroke="{accent}" stroke-width="2"/>
        """,
        "ARRAYPATH": f"""
            <path d="M 64 88 Q 140 28 216 84" fill="none" stroke="{ink}" stroke-width="1.6" stroke-dasharray="4 3" opacity="0.65"/>
            <circle cx="82" cy="72" r="5" fill="{accent}"/>
            <circle cx="120" cy="49" r="5" fill="{accent}"/>
            <circle cx="162" cy="49" r="5" fill="{accent2}"/>
            <circle cx="200" cy="70" r="5" fill="{accent}"/>
        """,
        "SELECT": f"""
            <rect x="82" y="38" width="116" height="56" fill="{accent}" fill-opacity="0.12" stroke="{accent2}" stroke-width="2" stroke-dasharray="5 3"/>
            <circle cx="112" cy="58" r="8" fill="none" stroke="{accent}" stroke-width="2.2"/>
            <line x1="138" y1="78" x2="174" y2="54" stroke="{accent}" stroke-width="2.4"/>
        """,
        "ERASE": f"""
            <line x1="84" y1="88" x2="196" y2="44" stroke="{accent}" stroke-width="2.5" stroke-dasharray="4 3" opacity="0.5"/>
            <line x1="122" y1="48" x2="158" y2="84" stroke="{accent2}" stroke-width="2.8" stroke-linecap="round"/>
            <line x1="158" y1="48" x2="122" y2="84" stroke="{accent2}" stroke-width="2.8" stroke-linecap="round"/>
        """,
        "UNDO": f"""
            <path d="M 176 86 A 34 30 0 1 0 104 54" fill="none" stroke="{accent}" stroke-width="2.8" stroke-linecap="round"/>
            <polygon points="96,46 112,50 103,62" fill="{accent2}"/>
        """,
        "OFFSET": f"""
            <path d="M 68 88 L 136 38 L 210 62" fill="none" stroke="{accent}" stroke-width="2.8"/>
            <path d="M 80 102 L 142 56 L 204 78" fill="none" stroke="{accent2}" stroke-width="2.2" stroke-dasharray="4 3"/>
            <line x1="136" y1="38" x2="142" y2="56" stroke="{ink}" stroke-width="1.2"/>
            <text x="145" y="51" fill="{accent2}" font-size="9.5">d</text>
        """,
        "TRIM": f"""
            <line x1="66" y1="72" x2="214" y2="72" stroke="{accent}" stroke-width="2.6"/>
            <line x1="154" y1="30" x2="154" y2="104" stroke="{ink}" stroke-width="2"/>
            <line x1="154" y1="72" x2="214" y2="72" stroke="{accent2}" stroke-width="2.6" stroke-dasharray="4 3"/>
            <line x1="176" y1="63" x2="192" y2="81" stroke="{accent2}" stroke-width="2"/>
            <line x1="192" y1="63" x2="176" y2="81" stroke="{accent2}" stroke-width="2"/>
        """,
        "EXTEND": f"""
            <line x1="66" y1="72" x2="132" y2="72" stroke="{accent}" stroke-width="2.6"/>
            <line x1="132" y1="72" x2="184" y2="72" stroke="{accent2}" stroke-width="2.2" stroke-dasharray="4 3"/>
            <line x1="184" y1="30" x2="184" y2="104" stroke="{accent}" stroke-width="2.5"/>
        """,
        "FILLET": f"""
            <path d="M 78 96 L 78 68 Q 78 42 104 42 L 202 42" fill="none" stroke="{accent}" stroke-width="3"/>
            <line x1="78" y1="42" x2="104" y2="42" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="3 3"/>
            <line x1="78" y1="42" x2="78" y2="68" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="3 3"/>
            <text x="106" y="61" fill="{accent2}" font-size="9.5">R</text>
        """,
        "CHAMFER": f"""
            <path d="M 78 96 L 78 66 L 108 42 L 202 42" fill="none" stroke="{accent}" stroke-width="3"/>
            <line x1="78" y1="42" x2="108" y2="42" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="3 3"/>
            <line x1="78" y1="42" x2="78" y2="66" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="3 3"/>
            <text x="88" y="36" fill="{accent2}" font-size="9.5">d1</text>
        """,
        "HATCH": f"""
            <rect x="88" y="38" width="104" height="56" fill="none" stroke="{accent}" stroke-width="2.4"/>
            <line x1="96" y1="94" x2="144" y2="38" stroke="{accent2}" stroke-width="1.6"/>
            <line x1="118" y1="94" x2="166" y2="38" stroke="{accent2}" stroke-width="1.6"/>
            <line x1="140" y1="94" x2="188" y2="38" stroke="{accent2}" stroke-width="1.6"/>
        """,
        "LAYER": f"""
            <polygon points="90,46 140,32 190,46 140,60" fill="{accent}" fill-opacity="0.25" stroke="{accent}" stroke-width="2"/>
            <polygon points="90,64 140,50 190,64 140,78" fill="{accent2}" fill-opacity="0.22" stroke="{accent2}" stroke-width="2"/>
            <polygon points="90,82 140,68 190,82 140,96" fill="none" stroke="{ink}" stroke-width="1.8"/>
        """,
        "OSNAP": f"""
            <line x1="74" y1="86" x2="206" y2="44" stroke="{accent}" stroke-width="2.2"/>
            <rect x="133" y="58" width="14" height="14" fill="none" stroke="{accent2}" stroke-width="2.2"/>
            <circle cx="140" cy="65" r="2.5" fill="{accent2}"/>
        """,
        "BLOCK": f"""
            <rect x="96" y="40" width="88" height="52" rx="4" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-width="2.4"/>
            <circle cx="140" cy="66" r="11" fill="none" stroke="{accent2}" stroke-width="2"/>
            <circle cx="96" cy="40" r="4" fill="{accent2}"/>
        """,
        "DIM": f"""
            <line x1="88" y1="42" x2="88" y2="96" stroke="{ink}" stroke-width="1.2" opacity="0.6"/>
            <line x1="192" y1="42" x2="192" y2="96" stroke="{ink}" stroke-width="1.2" opacity="0.6"/>
            <line x1="88" y1="54" x2="192" y2="54" stroke="{accent}" stroke-width="2.2"/>
            <polygon points="88,54 96,50 96,58" fill="{accent2}"/>
            <polygon points="192,54 184,50 184,58" fill="{accent2}"/>
            <text x="131" y="48" fill="{accent2}" font-size="10" font-weight="700">150</text>
        """,
        "MOVE": f"""
            <rect x="70" y="46" width="42" height="32" fill="none" stroke="{ink}" stroke-width="1.6" stroke-dasharray="4 3" opacity="0.6"/>
            <rect x="168" y="58" width="42" height="32" fill="none" stroke="{accent}" stroke-width="2.6"/>
            <line x1="112" y1="62" x2="166" y2="74" stroke="{accent2}" stroke-width="2"/>
            <polygon points="166,74 158,69 159,77" fill="{accent2}"/>
        """,
        "COPY": f"""
            <circle cx="82" cy="66" r="18" fill="none" stroke="{accent}" stroke-width="2.4"/>
            <circle cx="140" cy="66" r="18" fill="none" stroke="{accent2}" stroke-width="2" stroke-dasharray="4 3"/>
            <circle cx="198" cy="66" r="18" fill="none" stroke="{accent}" stroke-width="2.4"/>
        """,
        "ROTATE": f"""
            <line x1="88" y1="88" x2="192" y2="88" stroke="{ink}" stroke-width="1.5" stroke-dasharray="4 3" opacity="0.6"/>
            <line x1="88" y1="88" x2="168" y2="34" stroke="{accent}" stroke-width="2.8"/>
            <path d="M 134 88 A 46 46 0 0 0 124 63" fill="none" stroke="{accent2}" stroke-width="2"/>
            <circle cx="88" cy="88" r="4" fill="{accent2}"/>
        """,
        "SCALE": f"""
            <rect x="78" y="64" width="26" height="26" fill="none" stroke="{accent2}" stroke-width="2"/>
            <rect x="78" y="34" width="56" height="56" fill="none" stroke="{accent}" stroke-width="2.6"/>
            <circle cx="78" cy="90" r="4" fill="{accent2}"/>
        """,
        "MIRROR": f"""
            <line x1="140" y1="26" x2="140" y2="106" stroke="{accent2}" stroke-width="1.8" stroke-dasharray="5 4"/>
            <polygon points="78,44 114,66 78,88" fill="none" stroke="{accent}" stroke-width="2.5"/>
            <polygon points="202,44 166,66 202,88" fill="none" stroke="{accent}" stroke-width="2.5" stroke-dasharray="4 2"/>
        """,
        "STRETCH": f"""
            <rect x="84" y="42" width="76" height="48" fill="none" stroke="{accent}" stroke-width="2.4"/>
            <rect x="136" y="34" width="64" height="64" fill="none" stroke="{accent2}" stroke-width="1.8" stroke-dasharray="4 3"/>
            <line x1="160" y1="66" x2="206" y2="66" stroke="{accent2}" stroke-width="2.2"/>
        """,
        "EXPLODE": f"""
            <rect x="122" y="48" width="36" height="36" fill="none" stroke="{ink}" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.5"/>
            <line x1="74" y1="36" x2="106" y2="44" stroke="{accent}" stroke-width="2.4"/>
            <line x1="174" y1="44" x2="206" y2="36" stroke="{accent2}" stroke-width="2.4"/>
            <line x1="74" y1="96" x2="106" y2="88" stroke="{accent2}" stroke-width="2.4"/>
            <line x1="174" y1="88" x2="206" y2="96" stroke="{accent}" stroke-width="2.4"/>
        """,
        "ALIGN": f"""
            <polygon points="74,86 106,46 122,82" fill="none" stroke="{ink}" stroke-width="1.6" stroke-dasharray="3 3" opacity="0.65"/>
            <polygon points="154,88 186,48 202,84" fill="none" stroke="{accent}" stroke-width="2.5"/>
            <line x1="106" y1="46" x2="186" y2="48" stroke="{accent2}" stroke-width="1.8" stroke-dasharray="3 3"/>
        """,
        "BREAK": f"""
            <line x1="68" y1="66" x2="122" y2="66" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>
            <line x1="158" y1="66" x2="212" y2="66" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>
            <line x1="122" y1="58" x2="122" y2="74" stroke="{accent2}" stroke-width="2"/>
            <line x1="158" y1="58" x2="158" y2="74" stroke="{accent2}" stroke-width="2"/>
        """,
        "LENGTHEN": f"""
            <line x1="72" y1="66" x2="154" y2="66" stroke="{accent}" stroke-width="3"/>
            <line x1="154" y1="66" x2="208" y2="66" stroke="{accent2}" stroke-width="2.2" stroke-dasharray="4 3"/>
            <text x="174" y="58" fill="{accent2}" font-size="9.5">+ΔL</text>
        """,
        "XLINE": f"""
            <line x1="36" y1="94" x2="244" y2="38" stroke="{accent}" stroke-width="2" stroke-dasharray="6 3"/>
            <circle cx="140" cy="66" r="4" fill="{accent2}"/>
        """,
        "RAY": f"""
            <line x1="74" y1="84" x2="238" y2="42" stroke="{accent}" stroke-width="2.4"/>
            <circle cx="74" cy="84" r="4.5" fill="{accent2}"/>
            <polygon points="242,41 232,40 235,48" fill="{accent2}"/>
        """,
        "DIVIDE": f"""
            <line x1="72" y1="66" x2="208" y2="66" stroke="{accent}" stroke-width="2.5"/>
            <circle cx="106" cy="66" r="4" fill="{accent2}"/>
            <circle cx="140" cy="66" r="4" fill="{accent2}"/>
            <circle cx="174" cy="66" r="4" fill="{accent2}"/>
        """,
        "MEASURE": f"""
            <line x1="68" y1="66" x2="212" y2="66" stroke="{accent}" stroke-width="2.4"/>
            <line x1="100" y1="56" x2="100" y2="76" stroke="{accent2}" stroke-width="2"/>
            <line x1="132" y1="56" x2="132" y2="76" stroke="{accent2}" stroke-width="2"/>
            <line x1="164" y1="56" x2="164" y2="76" stroke="{accent2}" stroke-width="2"/>
            <text x="108" y="52" fill="{accent2}" font-size="9">s</text>
        """,
        "BOUNDARY": f"""
            <polygon points="94,40 186,40 198,92 82,92" fill="{accent}" fill-opacity="0.2" stroke="{accent2}" stroke-width="2.6"/>
            <circle cx="140" cy="66" r="3.5" fill="{accent}"/>
        """,
        "REGION": f"""
            <polygon points="98,42 182,42 192,90 88,90" fill="{accent}" fill-opacity="0.35" stroke="{accent}" stroke-width="2.5"/>
            <circle cx="182" cy="42" r="3.5" fill="{accent2}"/>
        """,
        "WBLOCK": f"""
            <rect x="86" y="38" width="66" height="54" rx="4" fill="none" stroke="{accent}" stroke-width="2.2"/>
            <path d="M 162 65 L 194 65" stroke="{accent2}" stroke-width="2.2"/>
            <polygon points="198,65 190,60 190,70" fill="{accent2}"/>
            <rect x="198" y="48" width="18" height="34" rx="2" fill="{accent}" fill-opacity="0.25" stroke="{accent}" stroke-width="1.8"/>
        """,
        "XREF": f"""
            <rect x="78" y="42" width="54" height="46" rx="4" fill="none" stroke="{accent}" stroke-width="2.2"/>
            <rect x="148" y="42" width="54" height="46" rx="4" fill="none" stroke="{accent2}" stroke-width="2.2" stroke-dasharray="4 3"/>
            <line x1="132" y1="65" x2="148" y2="65" stroke="{ink}" stroke-width="1.8"/>
        """,
        "PURGE": f"""
            <circle cx="106" cy="66" r="14" fill="none" stroke="{accent}" stroke-width="2.2"/>
            <circle cx="146" cy="54" r="9" fill="none" stroke="{accent2}" stroke-width="1.6" stroke-dasharray="3 2" opacity="0.6"/>
            <rect x="166" y="64" width="22" height="16" fill="none" stroke="{accent2}" stroke-width="1.6" stroke-dasharray="3 2" opacity="0.6"/>
        """,
        "MATCHPROP": f"""
            <rect x="76" y="44" width="44" height="44" rx="6" fill="{accent}" fill-opacity="0.3" stroke="{accent}" stroke-width="2.5"/>
            <path d="M 126 66 L 154 66" stroke="{accent2}" stroke-width="2.2"/>
            <polygon points="158,66 150,61 150,71" fill="{accent2}"/>
            <rect x="162" y="44" width="44" height="44" rx="6" fill="{accent}" fill-opacity="0.3" stroke="{accent2}" stroke-width="2.2"/>
        """,
        "MTEXT": f"""
            <rect x="86" y="38" width="108" height="56" rx="4" fill="none" stroke="{accent2}" stroke-width="1.8" stroke-dasharray="4 3"/>
            <line x1="98" y1="54" x2="180" y2="54" stroke="{accent}" stroke-width="2.4"/>
            <line x1="98" y1="67" x2="172" y2="67" stroke="{accent}" stroke-width="2.4"/>
            <line x1="98" y1="80" x2="150" y2="80" stroke="{accent}" stroke-width="2.4"/>
        """,
        "TEXT": f"""
            <line x1="84" y1="78" x2="196" y2="78" stroke="{accent2}" stroke-width="1.5" stroke-dasharray="3 3"/>
            <text x="92" y="74" fill="{accent}" font-size="22" font-weight="700">Aa</text>
        """,
        "DIMCONTINUE": f"""
            <line x1="64" y1="62" x2="114" y2="62" stroke="{accent}" stroke-width="2.2"/>
            <line x1="114" y1="62" x2="164" y2="62" stroke="{accent2}" stroke-width="2.2"/>
            <line x1="164" y1="62" x2="216" y2="62" stroke="{accent}" stroke-width="2.2"/>
            <circle cx="114" cy="62" r="3" fill="{ink}"/>
            <circle cx="164" cy="62" r="3" fill="{ink}"/>
        """,
        "DIMBASELINE": f"""
            <line x1="76" y1="48" x2="128" y2="48" stroke="{accent}" stroke-width="2"/>
            <line x1="76" y1="64" x2="164" y2="64" stroke="{accent2}" stroke-width="2"/>
            <line x1="76" y1="80" x2="204" y2="80" stroke="{accent}" stroke-width="2"/>
            <line x1="76" y1="36" x2="76" y2="94" stroke="{ink}" stroke-width="1.5"/>
        """,
        "LEADER": f"""
            <polyline points="82,86 116,52 146,52" fill="none" stroke="{accent}" stroke-width="2.4"/>
            <polygon points="82,86 85,77 91,83" fill="{accent2}"/>
            <rect x="148" y="42" width="54" height="20" rx="3" fill="none" stroke="{accent2}" stroke-width="1.8"/>
            <line x1="154" y1="52" x2="194" y2="52" stroke="{ink}" stroke-width="1.8"/>
        """,
        "REGEN": f"""
            <circle cx="140" cy="66" r="24" fill="none" stroke="{accent}" stroke-width="2.5" stroke-dasharray="14 6"/>
            <polygon points="164,66 158,59 170,59" fill="{accent2}"/>
            <circle cx="140" cy="66" r="6" fill="none" stroke="{accent2}" stroke-width="2"/>
        """,
        "ZOOM": f"""
            <circle cx="130" cy="60" r="22" fill="none" stroke="{accent}" stroke-width="2.6"/>
            <line x1="147" y1="77" x2="174" y2="102" stroke="{accent2}" stroke-width="3.5" stroke-linecap="round"/>
            <line x1="120" y1="60" x2="140" y2="60" stroke="{ink}" stroke-width="1.8"/>
            <line x1="130" y1="50" x2="130" y2="70" stroke="{ink}" stroke-width="1.8"/>
        """,
    }

    if key not in geometries:
        angle = (idx * 37) % 360
        rad = math.radians(angle)
        x2 = round(140 + 42 * math.cos(rad), 1)
        y2 = round(66 + 26 * math.sin(rad), 1)
        geometries[key] = f"""
            <rect x="92" y="40" width="96" height="52" rx="6" fill="none" stroke="{accent}" stroke-width="2.2"/>
            <line x1="140" y1="66" x2="{x2}" y2="{y2}" stroke="{accent2}" stroke-width="2.4"/>
            <circle cx="140" cy="66" r="4" fill="{accent2}"/>
        """

    return f"""
    <svg viewBox="0 0 280 116" width="100%" height="116" class="no-theme"
         style="display:block; background:{surface}; border:1px solid rgba(128,128,128,0.22); border-radius:8px;">
      <text x="12" y="17" fill="{ink}" font-size="10.5" font-weight="700">{key} ({alias})</text>
      <text x="268" y="17" fill="{accent2}" font-size="9.5" text-anchor="end">{cat}</text>
      {geometries[key]}
    </svg>
    """.strip()


app = Flask(__name__)


@app.route("/")
def index():
    selected_theme_id = request.args.get("theme", "wada-01")
    active_theme = next((t for t in WADA_THEMES if t["id"] == selected_theme_id), WADA_THEMES[0])

    enriched_commands = []
    for cmd in COMMANDS:
        item = dict(cmd)
        item["svg"] = build_command_svg(
            cmd,
            accent=active_theme["accent"],
            accent2=active_theme["accent2"],
            ink=active_theme["ink"],
            surface=active_theme["surface"],
        )
        enriched_commands.append(item)

    enriched_scenarios = []
    for sc in PRACTICE_SCENARIOS:
        s_item = dict(sc)
        s_item["svg"] = build_practice_step_svg(
            sc["id"],
            accent=active_theme["accent"],
            accent2=active_theme["accent2"],
            ink=active_theme["ink"],
            surface=active_theme["surface"],
        )
        enriched_scenarios.append(s_item)

    lisp_svg = build_lisp_svg(
        accent=active_theme["accent"],
        accent2=active_theme["accent2"],
        ink=active_theme["ink"],
        surface=active_theme["surface"],
    )
    academic_svg = build_academic_svg(
        accent=active_theme["accent"],
        accent2=active_theme["accent2"],
        ink=active_theme["ink"],
        surface=active_theme["surface"],
    )

    categories = sorted({c["category"] for c in COMMANDS})

    return render_template(
        "index.html",
        commands=enriched_commands,
        categories=categories,
        lisp_guide=LISP_GUIDE,
        lisp_svg=lisp_svg,
        scenarios=enriched_scenarios,
        dictionary=DICTIONARY_ENTRIES,
        alternatives=ALTERNATIVE_PATHS,
        academic_sources=ACADEMIC_SOURCES,
        academic_svg=academic_svg,
        wada_themes=WADA_THEMES,
        active_theme=active_theme,
    )


@app.route("/api/knowledge")
def api_knowledge():
    return jsonify({
        "command_count": len(COMMANDS),
        "theme_count": len(WADA_THEMES),
        "commands": COMMANDS,
        "lisp_guide": LISP_GUIDE,
        "practice_scenarios": PRACTICE_SCENARIOS,
        "dictionary": DICTIONARY_ENTRIES,
        "alternatives": ALTERNATIVE_PATHS,
        "academic_sources": ACADEMIC_SOURCES,
        "wada_themes": WADA_THEMES,
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
