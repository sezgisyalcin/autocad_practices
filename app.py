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
            <rect x="28" y="24" width="244" height="72" rx="6" fill="none" stroke="{accent}" stroke-width="1.8"/>
            <line x1="54" y1="78" x2="246" y2="78" stroke="{ink}" stroke-width="1.8"/>
            <line x1="54" y1="72" x2="54" y2="84" stroke="{accent2}" stroke-width="1.8"/>
            <line x1="150" y1="72" x2="150" y2="84" stroke="{accent2}" stroke-width="1.8"/>
            <line x1="246" y1="72" x2="246" y2="84" stroke="{accent2}" stroke-width="1.8"/>
            <text x="150" y="46" text-anchor="middle" fill="{accent}" font-size="10" font-weight="700">UNITS → Decimal (0.00 cm)</text>
            <text x="150" y="64" text-anchor="middle" fill="{ink}" font-size="9">1 Birim = 1 cm · Ölçek 1/50</text>
        """,
        "rotate_pdf": f"""
            <rect x="34" y="34" width="76" height="54" rx="4" fill="none" stroke="{ink}" stroke-width="1.5" stroke-dasharray="4 2"/>
            <text x="72" y="65" text-anchor="middle" fill="{ink}" font-size="9">Yatık PDF</text>
            <path d="M 122 66 Q 150 34 178 66" fill="none" stroke="{accent2}" stroke-width="2.2"/>
            <polygon points="181,69 172,66 178,60" fill="{accent2}"/>
            <text x="150" y="38" text-anchor="middle" fill="{accent2}" font-size="9.5" font-weight="700">ROTATE -90°</text>
            <rect x="192" y="26" width="74" height="68" rx="4" fill="{accent}" fill-opacity="0.1" stroke="{accent}" stroke-width="2"/>
            <text x="229" y="64" text-anchor="middle" fill="{ink}" font-size="9" font-weight="700">Düz Pafta</text>
        """,
        "layers_setup": f"""
            <rect x="32" y="20" width="236" height="80" rx="6" fill="none" stroke="{accent}" stroke-width="1.5"/>
            <line x1="48" y1="36" x2="252" y2="36" stroke="{accent2}" stroke-width="1.5" stroke-dasharray="6 2"/>
            <text x="52" y="32" fill="{ink}" font-size="8.5">01_AKS (CENTER2)</text>
            <line x1="48" y1="54" x2="252" y2="54" stroke="{accent}" stroke-width="3.5"/>
            <text x="52" y="50" fill="{ink}" font-size="8.5">02_DUVAR / 03_KOLON (0.30-0.35 mm)</text>
            <line x1="48" y1="72" x2="252" y2="72" stroke="{ink}" stroke-width="1.5"/>
            <text x="52" y="68" fill="{ink}" font-size="8.5">04_DOGRAMA · 05_MERDIVEN · 06_OLCU</text>
            <text x="150" y="91" text-anchor="middle" fill="{accent2}" font-size="8.5" font-weight="700">LTSCALE Ayarlı</text>
        """,
        "xline_axes": f"""
            <line x1="68" y1="14" x2="68" y2="106" stroke="{accent2}" stroke-width="1.2" stroke-dasharray="6 2"/>
            <line x1="128" y1="14" x2="128" y2="106" stroke="{accent2}" stroke-width="1.2" stroke-dasharray="6 2"/>
            <line x1="188" y1="14" x2="188" y2="106" stroke="{accent2}" stroke-width="1.2" stroke-dasharray="6 2"/>
            <line x1="232" y1="14" x2="232" y2="106" stroke="{accent2}" stroke-width="1.2" stroke-dasharray="6 2"/>
            <line x1="28" y1="34" x2="272" y2="34" stroke="{accent}" stroke-width="1.2" stroke-dasharray="6 2"/>
            <line x1="28" y1="82" x2="272" y2="82" stroke="{accent}" stroke-width="1.2" stroke-dasharray="6 2"/>
            <text x="150" y="116" text-anchor="middle" fill="{accent}" font-size="9" font-weight="700">XLINE + OFFSET ile Aks Örgüsü</text>
        """,
        "trim_bubbles": f"""
            <line x1="82" y1="26" x2="82" y2="88" stroke="{accent}" stroke-width="1.4" stroke-dasharray="5 2"/>
            <line x1="218" y1="26" x2="218" y2="88" stroke="{accent}" stroke-width="1.4" stroke-dasharray="5 2"/>
            <circle cx="82" cy="18" r="9" fill="{surface}" stroke="{accent2}" stroke-width="1.8"/>
            <text x="82" y="21" text-anchor="middle" fill="{ink}" font-size="8.5" font-weight="700">A</text>
            <circle cx="218" cy="18" r="9" fill="{surface}" stroke="{accent2}" stroke-width="1.8"/>
            <text x="218" y="21" text-anchor="middle" fill="{ink}" font-size="8.5" font-weight="700">G</text>
            <text x="150" y="112" text-anchor="middle" fill="{ink}" font-size="9">TRIM ile Budama + Aks Balonları</text>
        """,
        "columns_place": f"""
            <line x1="74" y1="22" x2="74" y2="96" stroke="{accent}" stroke-width="1" stroke-dasharray="4 2"/>
            <line x1="226" y1="22" x2="226" y2="96" stroke="{accent}" stroke-width="1" stroke-dasharray="4 2"/>
            <rect x="66" y="34" width="16" height="14" fill="{accent2}" fill-opacity="0.35" stroke="{accent2}" stroke-width="2"/>
            <rect x="218" y="34" width="16" height="14" fill="{accent2}" fill-opacity="0.35" stroke="{accent2}" stroke-width="2"/>
            <rect x="66" y="70" width="16" height="14" fill="{accent2}" fill-opacity="0.35" stroke="{accent2}" stroke-width="2"/>
            <rect x="218" y="70" width="16" height="14" fill="{accent2}" fill-opacity="0.35" stroke="{accent2}" stroke-width="2"/>
            <text x="150" y="112" text-anchor="middle" fill="{ink}" font-size="9" font-weight="700">RECTANGLE + HATCH ile Kolonlar</text>
        """,
        "walls_offset": f"""
            <rect x="54" y="24" width="192" height="72" fill="none" stroke="{accent}" stroke-width="4.5"/>
            <line x1="150" y1="24" x2="150" y2="96" stroke="{accent}" stroke-width="2.2"/>
            <line x1="54" y1="60" x2="246" y2="60" stroke="{ink}" stroke-width="1.6"/>
            <text x="150" y="114" text-anchor="middle" fill="{ink}" font-size="9">OFFSET (20 cm / 10 cm) + TRIM Köşeler</text>
        """,
        "doors_windows": f"""
            <rect x="44" y="38" width="96" height="12" fill="none" stroke="{accent}" stroke-width="2"/>
            <rect x="74" y="38" width="36" height="12" fill="{surface}" stroke="{accent2}" stroke-width="1.8"/>
            <line x1="74" y1="44" x2="110" y2="44" stroke="{accent2}" stroke-width="1.3"/>
            <line x1="172" y1="84" x2="196" y2="84" stroke="{accent}" stroke-width="3.5"/>
            <line x1="234" y1="84" x2="262" y2="84" stroke="{accent}" stroke-width="3.5"/>
            <line x1="196" y1="84" x2="196" y2="46" stroke="{accent2}" stroke-width="2"/>
            <path d="M 196 46 A 38 38 0 0 1 234 84" fill="none" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="3 2"/>
            <text x="150" y="112" text-anchor="middle" fill="{ink}" font-size="9">TRIM Boşluk + ARC Kapı + BLOCK</text>
        """,
        "stairs_steps": f"""
            <rect x="48" y="22" width="104" height="76" fill="none" stroke="{accent}" stroke-width="2"/>
            <line x1="100" y1="22" x2="100" y2="74" stroke="{accent}" stroke-width="1.8"/>
            <line x1="48" y1="36" x2="100" y2="36" stroke="{ink}" stroke-width="1.2"/>
            <line x1="48" y1="50" x2="100" y2="50" stroke="{ink}" stroke-width="1.2"/>
            <line x1="48" y1="64" x2="100" y2="64" stroke="{ink}" stroke-width="1.2"/>
            <path d="M 126 28 L 126 88 L 74 88 L 74 32" fill="none" stroke="{accent2}" stroke-width="2"/>
            <polygon points="74,27 70,34 78,34" fill="{accent2}"/>
            <rect x="184" y="28" width="76" height="64" fill="{accent}" fill-opacity="0.1" stroke="{accent2}" stroke-width="1.8" stroke-dasharray="3 2"/>
            <text x="222" y="63" text-anchor="middle" fill="{ink}" font-size="9" font-weight="700">BALKON</text>
            <text x="150" y="114" text-anchor="middle" fill="{ink}" font-size="9">Rıht Çizgileri + Çıkış Oku + Kotlar</text>
        """,
        "dims_labels": f"""
            <rect x="64" y="34" width="172" height="54" fill="none" stroke="{accent}" stroke-width="2"/>
            <line x1="64" y1="18" x2="236" y2="18" stroke="{ink}" stroke-width="1.3"/>
            <line x1="64" y1="26" x2="236" y2="26" stroke="{accent}" stroke-width="1.3"/>
            <text x="150" y="14" text-anchor="middle" fill="{ink}" font-size="8.5" font-weight="700">1340 cm</text>
            <line x1="36" y1="62" x2="264" y2="62" stroke="{accent2}" stroke-width="2" stroke-dasharray="7 2 2 2"/>
            <polygon points="40,62 47,57 47,67" fill="{accent2}"/>
            <polygon points="260,62 253,57 253,67" fill="{accent2}"/>
            <text x="150" y="106" text-anchor="middle" fill="{accent}" font-size="9">DIMLINEAR + DIMCONTINUE + Kesit Oku</text>
        """,
        "section_levels": f"""
            <line x1="34" y1="30" x2="266" y2="30" stroke="{accent}" stroke-width="1.8"/>
            <text x="264" y="26" text-anchor="end" fill="{ink}" font-size="8.5">+3.70 (1. Kat)</text>
            <line x1="34" y1="58" x2="266" y2="58" stroke="{accent}" stroke-width="1.8"/>
            <text x="264" y="54" text-anchor="end" fill="{ink}" font-size="8.5">+0.90 (Zemin)</text>
            <line x1="34" y1="92" x2="266" y2="92" stroke="{accent2}" stroke-width="1.8"/>
            <text x="264" y="88" text-anchor="end" fill="{accent2}" font-size="8.5">-1.30 (Temel)</text>
            <text x="150" y="114" text-anchor="middle" fill="{ink}" font-size="9">XLINE Düşey Taşıma + Yatay Kotlar</text>
        """,
        "section_foundation": f"""
            <rect x="98" y="24" width="104" height="9" fill="{accent}" fill-opacity="0.25" stroke="{accent}" stroke-width="1.8"/>
            <rect x="128" y="33" width="44" height="32" fill="none" stroke="{ink}" stroke-width="1.8"/>
            <rect x="112" y="65" width="76" height="14" fill="{accent2}" fill-opacity="0.22" stroke="{accent2}" stroke-width="1.8"/>
            <line x1="78" y1="84" x2="222" y2="84" stroke="{ink}" stroke-width="1.4" stroke-dasharray="4 2"/>
            <line x1="78" y1="91" x2="222" y2="91" stroke="{accent}" stroke-width="1.4" stroke-dasharray="2 2"/>
            <text x="150" y="112" text-anchor="middle" fill="{ink}" font-size="8.5">75×30 Sömel · 50 Duvar · 10 Döşeme · 50 Kiriş</text>
        """,
        "roof_and_facade": f"""
            <polygon points="56,68 150,24 244,68" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-width="2.2"/>
            <rect x="72" y="68" width="156" height="30" fill="none" stroke="{ink}" stroke-width="1.8"/>
            <rect x="96" y="75" width="22" height="14" fill="none" stroke="{accent2}" stroke-width="1.6"/>
            <rect x="182" y="75" width="22" height="14" fill="none" stroke="{accent2}" stroke-width="1.6"/>
            <text x="150" y="114" text-anchor="middle" fill="{accent2}" font-size="9" font-weight="700">%33 Kırma Çatı Eğimi + Cephe Açıklıkları</text>
        """,
    }
    body = scenes.get(sub_type, scenes["units_cm"])
    return f"""
    <svg viewBox="0 0 300 124" width="100%" height="124" class="no-theme"
         style="display:block; background:{surface}; border:1px solid rgba(128,128,128,0.22); border-radius:8px;">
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
