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
from data.homework_pool import HOMEWORK_PROJECTS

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
    """Her komut için ayırt edici geometrik SVG şeması üretir."""
    key = (cmd.get("key") or "").upper()
    alias = cmd.get("alias") or ""
    idx = int(cmd.get("index") or 1)
    cat = cmd.get("category") or ""

    geometries = {
        "SPLINE": f"""
            <path d="M 56 90 C 95 24, 145 106, 224 38" fill="none" stroke="{accent}" stroke-width="3"/>
            <circle cx="56" cy="90" r="3.5" fill="{accent2}"/>
            <circle cx="118" cy="48" r="3.5" fill="{accent2}"/>
            <circle cx="168" cy="84" r="3.5" fill="{accent2}"/>
            <circle cx="224" cy="38" r="3.5" fill="{accent2}"/>
        """,
        "DIVIDE": f"""
            <line x1="56" y1="68" x2="224" y2="68" stroke="{accent}" stroke-width="2.5"/>
            <circle cx="98" cy="68" r="4" fill="{accent2}"/>
            <circle cx="140" cy="68" r="4" fill="{accent2}"/>
            <circle cx="182" cy="68" r="4" fill="{accent2}"/>
        """,
        "MEASURE": f"""
            <line x1="56" y1="68" x2="224" y2="68" stroke="{accent}" stroke-width="2.5"/>
            <line x1="94" y1="58" x2="94" y2="78" stroke="{accent2}" stroke-width="2"/>
            <line x1="132" y1="58" x2="132" y2="78" stroke="{accent2}" stroke-width="2"/>
            <line x1="170" y1="58" x2="170" y2="78" stroke="{accent2}" stroke-width="2"/>
        """,
    }

    if key not in geometries:
        angle = (idx * 41) % 360
        rad = math.radians(angle)
        x2 = round(140 + 42 * math.cos(rad), 1)
        y2 = round(66 + 24 * math.sin(rad), 1)
        geometries[key] = f"""
            <rect x="88" y="38" width="104" height="54" rx="6" fill="none" stroke="{accent}" stroke-width="2.2"/>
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


def build_substep_svg(sub_type: str, accent="#2B5B6C", accent2="#C86D51", ink="#1C242B", surface="#FFFFFF") -> str:
    """Her alt adımda, ilgili komut uygulandığında ortaya çıkan çizim aşamasını gösterir."""
    scenes = {
        "units_cm": f"""
            <rect x="28" y="22" width="284" height="84" rx="6" fill="none" stroke="{accent}" stroke-width="2"/>
            <line x1="56" y1="84" x2="284" y2="84" stroke="{ink}" stroke-width="2"/>
            <line x1="56" y1="76" x2="56" y2="92" stroke="{accent2}" stroke-width="2"/>
            <line x1="170" y1="76" x2="170" y2="92" stroke="{accent2}" stroke-width="2"/>
            <line x1="284" y1="76" x2="284" y2="92" stroke="{accent2}" stroke-width="2"/>
            <text x="170" y="46" text-anchor="middle" fill="{accent}" font-size="11" font-weight="700">UNITS → Decimal (0.00 cm)</text>
            <text x="170" y="66" text-anchor="middle" fill="{ink}" font-size="9.5">1 Birim = 1 cm · Ölçek 1/50</text>
        """,
        "rotate_pdf": f"""
            <rect x="34" y="34" width="84" height="60" rx="4" fill="none" stroke="{ink}" stroke-width="1.6" stroke-dasharray="4 2"/>
            <text x="76" y="68" text-anchor="middle" fill="{ink}" font-size="9.5">Yatık PDF</text>
            <path d="M 134 70 Q 170 32 206 70" fill="none" stroke="{accent2}" stroke-width="2.4"/>
            <polygon points="209,73 199,70 206,63" fill="{accent2}"/>
            <text x="170" y="38" text-anchor="middle" fill="{accent2}" font-size="10" font-weight="700">ROTATE -90°</text>
            <rect x="222" y="24" width="82" height="78" rx="4" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-width="2.2"/>
            <text x="263" y="68" text-anchor="middle" fill="{ink}" font-size="9.5" font-weight="700">Düz Pafta</text>
        """,
        "layers_setup": f"""
            <rect x="30" y="18" width="280" height="90" rx="6" fill="none" stroke="{accent}" stroke-width="1.8"/>
            <line x1="48" y1="36" x2="292" y2="36" stroke="{accent2}" stroke-width="1.8" stroke-dasharray="6 2"/>
            <text x="52" y="31" fill="{ink}" font-size="9">01_AKS (CENTER2)</text>
            <line x1="48" y1="58" x2="292" y2="58" stroke="{accent}" stroke-width="4"/>
            <text x="52" y="52" fill="{ink}" font-size="9">02_DUVAR / 03_KOLON (0.30-0.35 mm)</text>
            <line x1="48" y1="80" x2="292" y2="80" stroke="{ink}" stroke-width="1.8"/>
            <text x="52" y="74" fill="{ink}" font-size="9">04_DOGRAMA · 05_MERDIVEN · 06_OLCU</text>
            <text x="170" y="100" text-anchor="middle" fill="{accent2}" font-size="9" font-weight="700">LTSCALE Ayarlı</text>
        """,
        "xline_axes": f"""
            <line x1="78" y1="14" x2="78" y2="114" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="6 2"/>
            <line x1="144" y1="14" x2="144" y2="114" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="6 2"/>
            <line x1="210" y1="14" x2="210" y2="114" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="6 2"/>
            <line x1="262" y1="14" x2="262" y2="114" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="6 2"/>
            <line x1="34" y1="36" x2="306" y2="36" stroke="{accent}" stroke-width="1.4" stroke-dasharray="6 2"/>
            <line x1="34" y1="88" x2="306" y2="88" stroke="{accent}" stroke-width="1.4" stroke-dasharray="6 2"/>
            <text x="170" y="126" text-anchor="middle" fill="{accent}" font-size="9.5" font-weight="700">XLINE + OFFSET ile Aks Örgüsü</text>
        """,
        "trim_bubbles": f"""
            <line x1="92" y1="28" x2="92" y2="98" stroke="{accent}" stroke-width="1.6" stroke-dasharray="5 2"/>
            <line x1="248" y1="28" x2="248" y2="98" stroke="{accent}" stroke-width="1.6" stroke-dasharray="5 2"/>
            <circle cx="92" cy="18" r="10" fill="{surface}" stroke="{accent2}" stroke-width="2"/>
            <text x="92" y="21.5" text-anchor="middle" fill="{ink}" font-size="9.5" font-weight="700">A</text>
            <circle cx="248" cy="18" r="10" fill="{surface}" stroke="{accent2}" stroke-width="2"/>
            <text x="248" y="21.5" text-anchor="middle" fill="{ink}" font-size="9.5" font-weight="700">G</text>
            <text x="170" y="122" text-anchor="middle" fill="{ink}" font-size="9.5">TRIM ile Budama + Aks Balonları</text>
        """,
        "columns_place": f"""
            <line x1="84" y1="20" x2="84" y2="104" stroke="{accent}" stroke-width="1.2" stroke-dasharray="4 2"/>
            <line x1="256" y1="20" x2="256" y2="104" stroke="{accent}" stroke-width="1.2" stroke-dasharray="4 2"/>
            <rect x="75" y="34" width="18" height="16" fill="{accent2}" fill-opacity="0.35" stroke="{accent2}" stroke-width="2"/>
            <rect x="247" y="34" width="18" height="16" fill="{accent2}" fill-opacity="0.35" stroke="{accent2}" stroke-width="2"/>
            <rect x="75" y="74" width="18" height="16" fill="{accent2}" fill-opacity="0.35" stroke="{accent2}" stroke-width="2"/>
            <rect x="247" y="74" width="18" height="16" fill="{accent2}" fill-opacity="0.35" stroke="{accent2}" stroke-width="2"/>
            <text x="170" y="122" text-anchor="middle" fill="{ink}" font-size="9.5" font-weight="700">RECTANGLE + HATCH ile Kolonlar</text>
        """,
        "walls_offset": f"""
            <rect x="60" y="24" width="220" height="80" fill="none" stroke="{accent}" stroke-width="5"/>
            <line x1="170" y1="24" x2="170" y2="104" stroke="{accent}" stroke-width="2.5"/>
            <line x1="60" y1="64" x2="280" y2="64" stroke="{ink}" stroke-width="1.8"/>
            <text x="170" y="124" text-anchor="middle" fill="{ink}" font-size="9.5">OFFSET (20 cm / 10 cm) + TRIM Köşeler</text>
        """,
        "doors_windows": f"""
            <rect x="48" y="42" width="110" height="14" fill="none" stroke="{accent}" stroke-width="2"/>
            <rect x="82" y="42" width="42" height="14" fill="{surface}" stroke="{accent2}" stroke-width="2"/>
            <line x1="82" y1="49" x2="124" y2="49" stroke="{accent2}" stroke-width="1.5"/>
            <line x1="194" y1="92" x2="222" y2="92" stroke="{accent}" stroke-width="4"/>
            <line x1="264" y1="92" x2="296" y2="92" stroke="{accent}" stroke-width="4"/>
            <line x1="222" y1="92" x2="222" y2="50" stroke="{accent2}" stroke-width="2.2"/>
            <path d="M 222 50 A 42 42 0 0 1 264 92" fill="none" stroke="{accent2}" stroke-width="1.5" stroke-dasharray="3 2"/>
            <text x="170" y="122" text-anchor="middle" fill="{ink}" font-size="9.5">TRIM Boşluk + ARC Kapı + BLOCK</text>
        """,
        "stairs_steps": f"""
            <rect x="52" y="22" width="116" height="84" fill="none" stroke="{accent}" stroke-width="2.2"/>
            <line x1="110" y1="22" x2="110" y2="80" stroke="{accent}" stroke-width="2"/>
            <line x1="52" y1="38" x2="110" y2="38" stroke="{ink}" stroke-width="1.3"/>
            <line x1="52" y1="54" x2="110" y2="54" stroke="{ink}" stroke-width="1.3"/>
            <line x1="52" y1="70" x2="110" y2="70" stroke="{ink}" stroke-width="1.3"/>
            <path d="M 138 28 L 138 96 L 80 96 L 80 33" fill="none" stroke="{accent2}" stroke-width="2.2"/>
            <polygon points="80,27 75,35 85,35" fill="{accent2}"/>
            <rect x="206" y="28" width="88" height="72" fill="{accent}" fill-opacity="0.1" stroke="{accent2}" stroke-width="1.8" stroke-dasharray="3 2"/>
            <text x="250" y="68" text-anchor="middle" fill="{ink}" font-size="9.5" font-weight="700">BALKON</text>
            <text x="170" y="124" text-anchor="middle" fill="{ink}" font-size="9.5">Rıht Çizgileri + Çıkış Oku + Kotlar</text>
        """,
        "dims_labels": f"""
            <rect x="70" y="38" width="200" height="58" fill="none" stroke="{accent}" stroke-width="2.2"/>
            <line x1="70" y1="18" x2="270" y2="18" stroke="{ink}" stroke-width="1.4"/>
            <line x1="70" y1="28" x2="270" y2="28" stroke="{accent}" stroke-width="1.4"/>
            <text x="170" y="14" text-anchor="middle" fill="{ink}" font-size="9" font-weight="700">1340 cm</text>
            <line x1="40" y1="68" x2="300" y2="68" stroke="{accent2}" stroke-width="2.2" stroke-dasharray="7 2 2 2"/>
            <polygon points="44,68 52,62 52,74" fill="{accent2}"/>
            <polygon points="296,68 288,62 288,74" fill="{accent2}"/>
            <text x="170" y="116" text-anchor="middle" fill="{accent}" font-size="9.5">DIMLINEAR + DIMCONTINUE + Kesit Oku</text>
        """,
        "section_levels": f"""
            <line x1="36" y1="30" x2="304" y2="30" stroke="{accent}" stroke-width="2"/>
            <text x="302" y="25" text-anchor="end" fill="{ink}" font-size="9">+3.70 (1. Kat)</text>
            <line x1="36" y1="62" x2="304" y2="62" stroke="{accent}" stroke-width="2"/>
            <text x="302" y="57" text-anchor="end" fill="{ink}" font-size="9">+0.90 (Zemin)</text>
            <line x1="36" y1="98" x2="304" y2="98" stroke="{accent2}" stroke-width="2"/>
            <text x="302" y="93" text-anchor="end" fill="{accent2}" font-size="9">-1.30 (Temel)</text>
            <text x="170" y="122" text-anchor="middle" fill="{ink}" font-size="9.5">XLINE Düşey Taşıma + Yatay Kotlar</text>
        """,
        "section_foundation": f"""
            <rect x="108" y="24" width="124" height="10" fill="{accent}" fill-opacity="0.25" stroke="{accent}" stroke-width="2"/>
            <rect x="144" y="34" width="52" height="36" fill="none" stroke="{ink}" stroke-width="2"/>
            <rect x="124" y="70" width="92" height="16" fill="{accent2}" fill-opacity="0.22" stroke="{accent2}" stroke-width="2"/>
            <line x1="86" y1="92" x2="254" y2="92" stroke="{ink}" stroke-width="1.5" stroke-dasharray="4 2"/>
            <line x1="86" y1="100" x2="254" y2="100" stroke="{accent}" stroke-width="1.5" stroke-dasharray="2 2"/>
            <text x="170" y="122" text-anchor="middle" fill="{ink}" font-size="9">75×30 Sömel · 50 Duvar · 10 Döşeme · 50 Kiriş</text>
        """,
        "roof_and_facade": f"""
            <polygon points="62,74 170,22 278,74" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-width="2.4"/>
            <rect x="80" y="74" width="180" height="34" fill="none" stroke="{ink}" stroke-width="2"/>
            <rect x="108" y="82" width="26" height="16" fill="none" stroke="{accent2}" stroke-width="1.8"/>
            <rect x="206" y="82" width="26" height="16" fill="none" stroke="{accent2}" stroke-width="1.8"/>
            <text x="170" y="124" text-anchor="middle" fill="{accent2}" font-size="9.5" font-weight="700">%33 Kırma Çatı Eğimi + Cephe Açıklıkları</text>
        """,
        "flag_rect_hoist": f"""
            <rect x="52" y="24" width="236" height="84" fill="{accent2}" fill-opacity="0.12" stroke="{accent2}" stroke-width="2.2"/>
            <line x1="68" y1="24" x2="68" y2="108" stroke="{accent}" stroke-width="2"/>
            <line x1="52" y1="16" x2="288" y2="16" stroke="{ink}" stroke-width="1.3"/>
            <text x="170" y="13" text-anchor="middle" fill="{ink}" font-size="9" font-weight="700">L = 225</text>
            <text x="294" y="70" fill="{ink}" font-size="9" font-weight="700">G = 150</text>
            <text x="170" y="123" text-anchor="middle" fill="{accent}" font-size="9.5">225×150 Dikdörtgen + M = 5 Uçkurluk</text>
        """,
        "flag_crescent_star": f"""
            <rect x="52" y="24" width="236" height="84" fill="{accent2}" fill-opacity="0.14" stroke="{accent2}" stroke-width="2.2"/>
            <line x1="68" y1="24" x2="68" y2="108" stroke="{accent}" stroke-width="1.8"/>
            <circle cx="132" cy="66" r="25" fill="none" stroke="{accent}" stroke-width="2.4"/>
            <circle cx="138" cy="66" r="20" fill="{surface}" stroke="{accent2}" stroke-width="1.8"/>
            <circle cx="192" cy="66" r="13" fill="none" stroke="{ink}" stroke-width="1.3" stroke-dasharray="3 2"/>
            <polygon points="192,55 195,62 203,62 197,67 199,74 192,70 185,74 187,67 181,62 189,62" fill="{accent}"/>
            <text x="170" y="123" text-anchor="middle" fill="{ink}" font-size="9.5">Ø75 Dış · Ø60 İç Ay · Ø37,5 Yıldız</text>
        """,
        "star_circles_poly": f"""
            <circle cx="170" cy="64" r="44" fill="none" stroke="{accent}" stroke-width="1.8"/>
            <circle cx="170" cy="64" r="20" fill="none" stroke="{accent2}" stroke-width="1.8"/>
            <polygon points="170,20 201,33 214,64 201,95 170,108 139,95 126,64 139,33" fill="none" stroke="{ink}" stroke-width="1.6"/>
            <polygon points="170,44 184,50 190,64 184,78 170,84 156,78 150,64 156,50" fill="none" stroke="{accent2}" stroke-width="1.6"/>
            <text x="170" y="124" text-anchor="middle" fill="{accent}" font-size="9.5" font-weight="700">CIRCLE (R35/R91) + POLYGON (8/10 Gen)</text>
        """,
        "star_connect_trim": f"""
            <circle cx="170" cy="64" r="44" fill="none" stroke="{ink}" stroke-width="1" stroke-dasharray="4 3"/>
            <polygon points="170,20 183,51 214,64 183,77 170,108 157,77 126,64 157,51" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-width="2.4"/>
            <line x1="126" y1="64" x2="214" y2="64" stroke="{accent2}" stroke-width="1.6"/>
            <line x1="170" y1="20" x2="170" y2="108" stroke="{accent2}" stroke-width="1.6"/>
            <text x="170" y="124" text-anchor="middle" fill="{ink}" font-size="9.5">Köşe Birleştirme + EXTEND + TRIM</text>
        """,
        "star_boundary_offset": f"""
            <polygon points="170,20 183,51 214,64 183,77 170,108 157,77 126,64 157,51" fill="{accent}" fill-opacity="0.18" stroke="{accent}" stroke-width="2.4"/>
            <polygon points="170,28 179,54 205,64 179,74 170,100 161,74 135,64 161,54" fill="{surface}" stroke="{accent2}" stroke-width="2"/>
            <text x="170" y="124" text-anchor="middle" fill="{accent2}" font-size="9.5" font-weight="700">BOUNDARY + 5 mm OFFSET</text>
        """,
        "spline_motif_mirror": f"""
            <path d="M 56 100 C 86 24, 122 106, 152 28" fill="none" stroke="{accent}" stroke-width="2.6"/>
            <line x1="170" y1="16" x2="170" y2="112" stroke="{accent2}" stroke-width="1.6" stroke-dasharray="5 3"/>
            <path d="M 284 100 C 254 24, 218 106, 188 28" fill="none" stroke="{accent}" stroke-width="2.6"/>
            <text x="170" y="124" text-anchor="middle" fill="{accent}" font-size="9.5" font-weight="700">SPLINE Eğrisi + MIRROR / ARRAY</text>
        """,
        "divide_spiral_stair": f"""
            <circle cx="170" cy="64" r="42" fill="none" stroke="{accent}" stroke-width="2"/>
            <circle cx="170" cy="64" r="14" fill="none" stroke="{ink}" stroke-width="1.8"/>
            <line x1="170" y1="64" x2="212" y2="64" stroke="{accent2}" stroke-width="1.6"/>
            <line x1="170" y1="64" x2="199" y2="35" stroke="{accent2}" stroke-width="1.6"/>
            <line x1="170" y1="64" x2="170" y2="22" stroke="{accent2}" stroke-width="1.6"/>
            <line x1="170" y1="64" x2="141" y2="35" stroke="{accent2}" stroke-width="1.6"/>
            <line x1="170" y1="64" x2="128" y2="64" stroke="{accent2}" stroke-width="1.6"/>
            <line x1="170" y1="64" x2="141" y2="93" stroke="{accent2}" stroke-width="1.6"/>
            <line x1="170" y1="64" x2="170" y2="106" stroke="{accent2}" stroke-width="1.6"/>
            <line x1="170" y1="64" x2="199" y2="93" stroke="{accent2}" stroke-width="1.6"/>
            <text x="170" y="124" text-anchor="middle" fill="{ink}" font-size="9.5">DIVIDE / MEASURE ile Eşit Rıht Bölmeleri</text>
        """,
        "foundation_section_detail": f"""
            <rect x="134" y="18" width="44" height="32" fill="none" stroke="{ink}" stroke-width="2"/>
            <rect x="116" y="50" width="80" height="10" fill="{accent}" fill-opacity="0.25" stroke="{accent}" stroke-width="1.8"/>
            <rect x="196" y="50" width="76" height="10" fill="{accent2}" fill-opacity="0.18" stroke="{accent2}" stroke-width="1.5"/>
            <rect x="126" y="60" width="60" height="24" fill="none" stroke="{ink}" stroke-width="1.8"/>
            <rect x="108" y="84" width="96" height="18" fill="{accent2}" fill-opacity="0.22" stroke="{accent2}" stroke-width="2"/>
            <text x="170" y="123" text-anchor="middle" fill="{ink}" font-size="9">+0.50/+0.35/+0.25 ve -0.90/-1.15/-1.40 Kesit</text>
        """,
        "hatch_ray_patterns": f"""
            <rect x="52" y="24" width="104" height="78" fill="none" stroke="{accent}" stroke-width="2"/>
            <line x1="60" y1="102" x2="112" y2="24" stroke="{accent2}" stroke-width="1.5"/>
            <line x1="82" y1="102" x2="134" y2="24" stroke="{accent2}" stroke-width="1.5"/>
            <line x1="104" y1="102" x2="152" y2="24" stroke="{accent2}" stroke-width="1.5"/>
            <polygon points="232,20 286,63 232,106 178,63" fill="none" stroke="{ink}" stroke-width="1.8"/>
            <line x1="232" y1="20" x2="232" y2="106" stroke="{accent}" stroke-width="1.4"/>
            <line x1="232" y1="20" x2="206" y2="106" stroke="{accent2}" stroke-width="1.2"/>
            <line x1="232" y1="20" x2="258" y2="106" stroke="{accent2}" stroke-width="1.2"/>
            <text x="170" y="123" text-anchor="middle" fill="{accent}" font-size="9.5" font-weight="700">HATCH Malzeme Taraması + RAY Işınları</text>
        """,
    }
    body = scenes.get(sub_type, scenes["units_cm"])
    return f"""
    <svg viewBox="0 0 340 132" width="100%" class="no-theme substep-svg"
         style="display:block; background:{surface}; border:1px solid rgba(128,128,128,0.24); border-radius:10px;">
      {body}
    </svg>
    """.strip()


def build_completed_homework_svg(hw_id: str, accent="#2B5B6C", accent2="#C86D51", ink="#1C242B", surface="#FFFFFF") -> str:
    """Her okul uygulaması için AutoCAD'de tamamlanmış temsili çizim görseli üretir."""
    completed_scenes = {
        "hw-bb-kesiti-2-kat-plani": f"""
            <rect x="90" y="34" width="260" height="170" fill="none" stroke="{accent}" stroke-width="4"/>
            <line x1="185" y1="34" x2="185" y2="204" stroke="{accent}" stroke-width="2.2"/>
            <line x1="265" y1="34" x2="265" y2="204" stroke="{accent}" stroke-width="2.2"/>
            <line x1="90" y1="112" x2="350" y2="112" stroke="{accent}" stroke-width="2.2"/>
            <rect x="86" y="30" width="10" height="12" fill="{accent2}"/>
            <rect x="344" y="30" width="10" height="12" fill="{accent2}"/>
            <rect x="86" y="196" width="10" height="12" fill="{accent2}"/>
            <rect x="344" y="196" width="10" height="12" fill="{accent2}"/>
            <rect x="192" y="118" width="66" height="80" fill="none" stroke="{ink}" stroke-width="1.6"/>
            <line x1="192" y1="134" x2="258" y2="134" stroke="{ink}" stroke-width="1.1"/>
            <line x1="192" y1="150" x2="258" y2="150" stroke="{ink}" stroke-width="1.1"/>
            <line x1="192" y1="166" x2="258" y2="166" stroke="{ink}" stroke-width="1.1"/>
            <line x1="56" y1="124" x2="384" y2="124" stroke="{accent2}" stroke-width="2" stroke-dasharray="8 3 2 3"/>
            <text x="138" y="76" text-anchor="middle" fill="{ink}" font-size="10" font-weight="700">SALON</text>
            <text x="308" y="76" text-anchor="middle" fill="{ink}" font-size="10" font-weight="700">YATAK OD.</text>
            <text x="308" y="162" text-anchor="middle" fill="{ink}" font-size="10" font-weight="700">MUTFAK</text>
            <text x="220" y="226" text-anchor="middle" fill="{accent}" font-size="10.5" font-weight="700">TAMAMLANMIŞ 1. KAT PLANI &amp; B–B KESİT HATTI (1/50)</text>
        """,
        "hw-kat-kesit-gorunus": f"""
            <polygon points="88,104 220,36 352,104" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-width="2.4"/>
            <rect x="108" y="104" width="224" height="84" fill="none" stroke="{ink}" stroke-width="2.2"/>
            <line x1="108" y1="146" x2="332" y2="146" stroke="{accent}" stroke-width="2.2"/>
            <rect x="134" y="114" width="28" height="20" fill="none" stroke="{accent2}" stroke-width="1.8"/>
            <rect x="274" y="114" width="28" height="20" fill="none" stroke="{accent2}" stroke-width="1.8"/>
            <rect x="134" y="156" width="28" height="20" fill="none" stroke="{accent2}" stroke-width="1.8"/>
            <rect x="274" y="156" width="28" height="20" fill="none" stroke="{accent2}" stroke-width="1.8"/>
            <rect x="192" y="188" width="56" height="16" fill="{accent2}" fill-opacity="0.22" stroke="{accent2}" stroke-width="2"/>
            <line x1="80" y1="208" x2="360" y2="208" stroke="{ink}" stroke-width="1.5" stroke-dasharray="4 2"/>
            <text x="220" y="228" text-anchor="middle" fill="{accent}" font-size="10.5" font-weight="700">TAMAMLANMIŞ KESİT, TEMEL (-1.30), %33 ÇATI &amp; GÖRÜNÜŞ</text>
        """,
        "hw-betonarme-plan": f"""
            <rect x="96" y="36" width="248" height="168" fill="none" stroke="{accent}" stroke-width="4.5"/>
            <line x1="180" y1="36" x2="180" y2="204" stroke="{accent}" stroke-width="2"/>
            <line x1="260" y1="36" x2="260" y2="204" stroke="{accent}" stroke-width="2"/>
            <line x1="96" y1="120" x2="344" y2="120" stroke="{accent}" stroke-width="2"/>
            <rect x="92" y="32" width="12" height="16" fill="{accent2}"/>
            <rect x="174" y="32" width="12" height="16" fill="{accent2}"/>
            <rect x="254" y="32" width="12" height="16" fill="{accent2}"/>
            <rect x="336" y="32" width="12" height="16" fill="{accent2}"/>
            <text x="138" y="82" text-anchor="middle" fill="{ink}" font-size="10" font-weight="700">ODA 9.35 m²</text>
            <text x="302" y="82" text-anchor="middle" fill="{ink}" font-size="10" font-weight="700">ODA 9.35 m²</text>
            <text x="220" y="166" text-anchor="middle" fill="{accent2}" font-size="10.5" font-weight="700">ANTRE 11.7 m²</text>
            <text x="220" y="228" text-anchor="middle" fill="{accent}" font-size="10.5" font-weight="700">TAMAMLANMIŞ BETONARME KAT PLANI (35×50 KOLON &amp; m²)</text>
        """,
        "hw-uygulama-3-plan": f"""
            <rect x="94" y="38" width="252" height="164" fill="none" stroke="{accent}" stroke-width="5"/>
            <line x1="220" y1="38" x2="220" y2="202" stroke="{accent}" stroke-width="3"/>
            <line x1="94" y1="122" x2="220" y2="122" stroke="{accent}" stroke-width="3"/>
            <rect x="140" y="34" width="38" height="14" fill="{surface}" stroke="{accent2}" stroke-width="1.8"/>
            <rect x="268" y="192" width="38" height="14" fill="{surface}" stroke="{accent2}" stroke-width="1.8"/>
            <text x="157" y="84" text-anchor="middle" fill="{ink}" font-size="10" font-weight="700">MUTFAK</text>
            <text x="283" y="124" text-anchor="middle" fill="{ink}" font-size="10" font-weight="700">YATAK ODASI</text>
            <text x="220" y="228" text-anchor="middle" fill="{accent}" font-size="10.5" font-weight="700">TAMAMLANMIŞ UYGULAMA 3 PLANI (900×610 · 30/20 DUVAR)</text>
        """,
        "hw-turk-bayragi": f"""
            <rect x="86" y="36" width="268" height="176" fill="{accent2}" fill-opacity="0.16" stroke="{accent2}" stroke-width="2.4"/>
            <line x1="104" y1="36" x2="104" y2="212" stroke="{accent}" stroke-width="2.2"/>
            <circle cx="188" cy="124" r="48" fill="none" stroke="{accent}" stroke-width="2.6"/>
            <circle cx="199" cy="124" r="38" fill="{surface}" stroke="{accent2}" stroke-width="2"/>
            <polygon points="274,100 280,115 296,115 283,125 288,140 274,131 260,140 265,125 252,115 268,115" fill="{accent}"/>
            <text x="220" y="232" text-anchor="middle" fill="{accent}" font-size="10.5" font-weight="700">TAMAMLANMIŞ TÜRK BAYRAĞI ÇİZİMİ (G=150, L=225)</text>
        """,
        "hw-yildiz-geometrileri": f"""
            <circle cx="220" cy="116" r="78" fill="none" stroke="{accent}" stroke-width="1.6"/>
            <circle cx="220" cy="116" r="34" fill="none" stroke="{accent2}" stroke-width="1.6"/>
            <polygon points="220,38 242,94 298,116 242,138 220,194 198,138 142,116 198,94" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-width="2.6"/>
            <polygon points="220,52 236,98 282,116 236,134 220,180 204,134 158,116 204,98" fill="none" stroke="{accent2}" stroke-width="1.8"/>
            <text x="220" y="232" text-anchor="middle" fill="{accent}" font-size="10.5" font-weight="700">TAMAMLANMIŞ YILDIZ ÇİZİMİ (TRIM + EXTEND + 5 mm OFFSET)</text>
        """,
        "hw-spline-divide-hatch": f"""
            <path d="M 80 184 C 112 46, 152 192, 184 54" fill="none" stroke="{accent}" stroke-width="2.4"/>
            <circle cx="268" cy="116" r="64" fill="none" stroke="{ink}" stroke-width="1.8"/>
            <circle cx="268" cy="116" r="20" fill="none" stroke="{accent}" stroke-width="1.8"/>
            <line x1="268" y1="116" x2="332" y2="116" stroke="{accent2}" stroke-width="1.5"/>
            <line x1="268" y1="116" x2="313" y2="71" stroke="{accent2}" stroke-width="1.5"/>
            <line x1="268" y1="116" x2="268" y2="52" stroke="{accent2}" stroke-width="1.5"/>
            <line x1="268" y1="116" x2="223" y2="71" stroke="{accent2}" stroke-width="1.5"/>
            <line x1="268" y1="116" x2="204" y2="116" stroke="{accent2}" stroke-width="1.5"/>
            <line x1="268" y1="116" x2="223" y2="161" stroke="{accent2}" stroke-width="1.5"/>
            <line x1="268" y1="116" x2="268" y2="180" stroke="{accent2}" stroke-width="1.5"/>
            <line x1="268" y1="116" x2="313" y2="161" stroke="{accent2}" stroke-width="1.5"/>
            <text x="220" y="232" text-anchor="middle" fill="{accent}" font-size="10.5" font-weight="700">TAMAMLANMIŞ SPLINE, DIVIDE MERDİVEN &amp; HATCH UYGULAMASI</text>
        """,
    }
    body = completed_scenes.get(hw_id, completed_scenes["hw-bb-kesiti-2-kat-plani"])
    return f"""
    <svg viewBox="0 0 440 244" width="100%" class="no-theme completed-svg"
         style="display:block; background:{surface}; border:1.5px solid {accent}; border-radius:12px;">
      {body}
    </svg>
    """.strip()


def build_homework_step_svg(svg_type: str, accent="#2B5B6C", accent2="#C86D51", ink="#1C242B", surface="#FFFFFF") -> str:
    """Okul ödevi adımlarına özel şematik SVG üretir."""
    scenes = {
        "axes_project": f"""
            <line x1="80" y1="22" x2="80" y2="120" stroke="{accent2}" stroke-width="1.3" stroke-dasharray="5 3"/>
            <line x1="150" y1="22" x2="150" y2="120" stroke="{accent2}" stroke-width="1.3" stroke-dasharray="5 3"/>
            <line x1="220" y1="22" x2="220" y2="120" stroke="{accent2}" stroke-width="1.3" stroke-dasharray="5 3"/>
            <line x1="36" y1="42" x2="304" y2="42" stroke="{accent}" stroke-width="2"/>
            <line x1="36" y1="74" x2="304" y2="74" stroke="{accent}" stroke-width="2"/>
            <line x1="36" y1="104" x2="304" y2="104" stroke="{accent2}" stroke-width="1.8"/>
            <text x="296" y="38" text-anchor="end" fill="{ink}" font-size="9">+3.70</text>
            <text x="296" y="70" text-anchor="end" fill="{ink}" font-size="9">+0.90</text>
            <text x="296" y="100" text-anchor="end" fill="{accent2}" font-size="9">-1.30</text>
        """,
        "foundation_beam": f"""
            <rect x="118" y="32" width="104" height="10" fill="{accent}" fill-opacity="0.25" stroke="{accent}" stroke-width="2"/>
            <rect x="148" y="42" width="44" height="36" fill="none" stroke="{ink}" stroke-width="2"/>
            <rect x="132" y="78" width="76" height="16" fill="{accent2}" fill-opacity="0.2" stroke="{accent2}" stroke-width="2"/>
            <line x1="90" y1="98" x2="250" y2="98" stroke="{ink}" stroke-width="1.5" stroke-dasharray="4 2"/>
            <line x1="90" y1="106" x2="250" y2="106" stroke="{accent}" stroke-width="1.5" stroke-dasharray="2 2"/>
            <text x="170" y="124" text-anchor="middle" fill="{ink}" font-size="9">75×30 Sömel · 50 Duvar · Grobeton &amp; Blokaj</text>
        """,
        "roof_elevation": f"""
            <polygon points="62,84 170,34 278,84" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-width="2.4"/>
            <rect x="78" y="84" width="184" height="32" fill="none" stroke="{ink}" stroke-width="2"/>
            <rect x="104" y="92" width="26" height="16" fill="none" stroke="{accent2}" stroke-width="1.8"/>
            <rect x="210" y="92" width="26" height="16" fill="none" stroke="{accent2}" stroke-width="1.8"/>
            <text x="170" y="131" text-anchor="middle" fill="{accent2}" font-size="9" font-weight="700">%33 Eğimli Kırma Çatı &amp; Ön Görünüş</text>
        """,
        "columns_walls": f"""
            <rect x="64" y="30" width="212" height="84" fill="none" stroke="{accent}" stroke-width="4.5"/>
            <line x1="170" y1="30" x2="170" y2="114" stroke="{accent}" stroke-width="2.5"/>
            <rect x="60" y="26" width="10" height="14" fill="{accent2}"/>
            <rect x="270" y="26" width="10" height="14" fill="{accent2}"/>
            <rect x="60" y="104" width="10" height="14" fill="{accent2}"/>
            <rect x="270" y="104" width="10" height="14" fill="{accent2}"/>
            <text x="170" y="131" text-anchor="middle" fill="{ink}" font-size="9">35×50 Kolonlar · 20/10 Duvar · 3 cm Sıva</text>
        """,
        "doors_area": f"""
            <rect x="54" y="32" width="110" height="80" fill="{accent}" fill-opacity="0.08" stroke="{accent}" stroke-width="2"/>
            <line x1="164" y1="54" x2="164" y2="86" stroke="{surface}" stroke-width="4"/>
            <line x1="164" y1="54" x2="192" y2="54" stroke="{accent2}" stroke-width="2"/>
            <path d="M 164 54 A 28 28 0 0 1 192 82" fill="none" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="3 2"/>
            <rect x="176" y="32" width="110" height="80" fill="none" stroke="{accent}" stroke-width="2"/>
            <text x="109" y="76" text-anchor="middle" fill="{ink}" font-size="9.5" font-weight="700">19.25 m²</text>
            <text x="231" y="76" text-anchor="middle" fill="{ink}" font-size="9.5" font-weight="700">10.23 m²</text>
        """,
        "rect_walls_trim": f"""
            <rect x="56" y="34" width="228" height="78" fill="none" stroke="{accent}" stroke-width="5"/>
            <rect x="116" y="31" width="34" height="14" fill="{surface}" stroke="{accent2}" stroke-width="1.8"/>
            <rect x="196" y="101" width="34" height="14" fill="{surface}" stroke="{accent2}" stroke-width="1.8"/>
            <text x="170" y="131" text-anchor="middle" fill="{ink}" font-size="9">900×610 · 30/20 Duvar · TRIM ile Boşluk</text>
        """,
        "detail_blocks_title": f"""
            <rect x="44" y="28" width="116" height="84" rx="6" fill="none" stroke="{accent}" stroke-width="1.8"/>
            <line x1="62" y1="96" x2="62" y2="54" stroke="{accent2}" stroke-width="2.2"/>
            <path d="M 62 54 A 42 42 0 0 1 104 96" fill="none" stroke="{accent2}" stroke-width="1.5" stroke-dasharray="3 2"/>
            <text x="102" y="46" text-anchor="middle" fill="{ink}" font-size="9" font-weight="700">K 90/210</text>
            <rect x="180" y="28" width="116" height="84" rx="6" fill="none" stroke="{accent}" stroke-width="1.8"/>
            <circle cx="238" cy="64" r="14" fill="none" stroke="{accent2}" stroke-width="2"/>
            <text x="238" y="96" text-anchor="middle" fill="{ink}" font-size="9" font-weight="700">+0.90 Kot &amp; Antet</text>
        """,
        "flag_geometry": f"""
            <rect x="56" y="28" width="228" height="90" fill="{accent2}" fill-opacity="0.14" stroke="{accent2}" stroke-width="2"/>
            <line x1="70" y1="28" x2="70" y2="118" stroke="{accent}" stroke-width="1.6"/>
            <circle cx="136" cy="73" r="24" fill="none" stroke="{accent}" stroke-width="2.2"/>
            <circle cx="141" cy="73" r="19" fill="{surface}" stroke="{accent2}" stroke-width="1.6"/>
            <polygon points="186,62 189,70 198,70 191,75 194,83 186,78 178,83 181,75 174,70 183,70" fill="{accent}"/>
        """,
        "star_polygon": f"""
            <circle cx="170" cy="70" r="42" fill="none" stroke="{accent}" stroke-width="1.6"/>
            <circle cx="170" cy="70" r="18" fill="none" stroke="{accent2}" stroke-width="1.6"/>
            <polygon points="170,28 200,40 212,70 200,100 170,112 140,100 128,70 140,40" fill="none" stroke="{ink}" stroke-width="1.6"/>
            <polygon points="170,32 181,59 208,70 181,81 170,108 159,81 132,70 159,59" fill="none" stroke="{accent2}" stroke-width="2"/>
        """,
        "star_trim_offset": f"""
            <polygon points="170,30 182,58 212,70 182,82 170,110 158,82 128,70 158,58" fill="{accent}" fill-opacity="0.15" stroke="{accent}" stroke-width="2.4"/>
            <polygon points="170,40 178,61 199,70 178,79 170,100 162,79 141,70 162,61" fill="none" stroke="{accent2}" stroke-width="1.8" stroke-dasharray="3 2"/>
            <text x="170" y="131" text-anchor="middle" fill="{ink}" font-size="9">EXTEND + TRIM + OFFSET</text>
        """,
        "spline_mirror_array": f"""
            <path d="M 52 96 C 82 28, 114 104, 142 36" fill="none" stroke="{accent}" stroke-width="2.4"/>
            <line x1="154" y1="24" x2="154" y2="114" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="4 3"/>
            <path d="M 256 96 C 226 28, 194 104, 166 36" fill="none" stroke="{accent}" stroke-width="2.4"/>
            <text x="170" y="131" text-anchor="middle" fill="{ink}" font-size="9">SPLINE + MIRROR + DIVIDE</text>
        """,
        "hatch_foundation_compass": f"""
            <rect x="64" y="34" width="212" height="78" fill="none" stroke="{accent}" stroke-width="2"/>
            <line x1="72" y1="112" x2="132" y2="34" stroke="{accent2}" stroke-width="1.4"/>
            <line x1="98" y1="112" x2="158" y2="34" stroke="{accent2}" stroke-width="1.4"/>
            <line x1="124" y1="112" x2="184" y2="34" stroke="{accent2}" stroke-width="1.4"/>
            <line x1="150" y1="112" x2="210" y2="34" stroke="{accent2}" stroke-width="1.4"/>
            <text x="170" y="131" text-anchor="middle" fill="{ink}" font-size="9">HATCH Malzeme Taramaları &amp; Kesit</text>
        """,
    }
    body = scenes.get(svg_type, "")
    return f"""
    <svg viewBox="0 0 340 140" width="100%" height="140" class="no-theme"
         style="display:block; background:{surface}; border:1px solid rgba(128,128,128,0.24); border-radius:10px;">
      {body}
    </svg>
    """.strip()


app = Flask(__name__)


def get_active_theme():
    selected_theme_id = request.args.get("theme", "wada-01")
    return next((t for t in WADA_THEMES if t["id"] == selected_theme_id), WADA_THEMES[0])


@app.route("/")
def index():
    active_theme = get_active_theme()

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


@app.route("/okul-icin-uygulamalar")
def okul_icin_uygulamalar():
    active_theme = get_active_theme()
    selected_hw_id = request.args.get("hw", HOMEWORK_PROJECTS[0]["id"])
    active_hw = next((h for h in HOMEWORK_PROJECTS if h["id"] == selected_hw_id), HOMEWORK_PROJECTS[0])

    enriched_steps = []
    for st in active_hw["steps"]:
        st_copy = dict(st)
        if "svg_type" in st_copy:
            st_copy["svg"] = build_homework_step_svg(
                st_copy["svg_type"],
                accent=active_theme["accent"],
                accent2=active_theme["accent2"],
                ink=active_theme["ink"],
                surface=active_theme["surface"],
            )
        enriched_substeps = []
        for sub in st.get("substeps", []):
            sub_copy = dict(sub)
            sub_copy["svg"] = build_substep_svg(
                sub["svg_type"],
                accent=active_theme["accent"],
                accent2=active_theme["accent2"],
                ink=active_theme["ink"],
                surface=active_theme["surface"],
            )
            enriched_substeps.append(sub_copy)
        st_copy["substeps"] = enriched_substeps
        enriched_steps.append(st_copy)

    hw_view = dict(active_hw)
    hw_view["steps"] = enriched_steps
    hw_view["completed_svg"] = build_completed_homework_svg(
        active_hw["id"],
        accent=active_theme["accent"],
        accent2=active_theme["accent2"],
        ink=active_theme["ink"],
        surface=active_theme["surface"],
    )

    return render_template(
        "homework.html",
        homeworks=HOMEWORK_PROJECTS,
        active_hw=hw_view,
        wada_themes=WADA_THEMES,
        active_theme=active_theme,
    )


@app.route("/api/knowledge")
def api_knowledge():
    return jsonify({
        "command_count": len(COMMANDS),
        "theme_count": len(WADA_THEMES),
        "homework_count": len(HOMEWORK_PROJECTS),
        "commands": COMMANDS,
        "homeworks": HOMEWORK_PROJECTS,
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
