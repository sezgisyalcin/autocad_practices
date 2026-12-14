# -*- coding: utf-8 -*-
"""AutoCAD & AutoLISP Practices"""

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
        build_command_svg as _external_command_svg,
        build_lisp_svg,
        build_practice_step_svg,
        build_academic_svg,
    )
except ImportError:
    _external_command_svg = None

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
    """Komuta özgü geometrik şema üretir; harici modül varsa onu çağırır, yoksa komuta özel SVG döner."""
    if _external_command_svg is not None:
        return _external_command_svg(cmd, accent=accent, accent2=accent2, ink=ink, surface=surface)

    key = (cmd.get("key") or "").upper()
    alias = cmd.get("alias") or ""
    category = cmd.get("category") or ""
    idx = int(cmd.get("index") or 1)

    specific = {
        "LINE": f"""
            <line x1="65" y1="90" x2="215" y2="44" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>
            <line x1="140" y1="26" x2="140" y2="106" stroke="{accent2}" stroke-width="1.5" stroke-dasharray="4 4"/>
            <circle cx="65" cy="90" r="4" fill="{accent2}"/>
            <circle cx="215" cy="44" r="4" fill="{accent}"/>
        """,
        "CIRCLE": f"""
            <circle cx="140" cy="66" r="32" fill="none" stroke="{accent}" stroke-width="3"/>
            <line x1="140" y1="66" x2="164" y2="44" stroke="{accent2}" stroke-width="2.2"/>
            <circle cx="140" cy="66" r="3.5" fill="{accent2}"/>
        """,
        "ARC": f"""
            <path d="M 86 92 A 58 58 0 0 1 194 92" fill="none" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>
            <line x1="140" y1="64" x2="86" y2="92" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="3 3"/>
            <line x1="140" y1="64" x2="194" y2="92" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="3 3"/>
        """,
        "ELLIPSE": f"""
            <ellipse cx="140" cy="66" rx="56" ry="25" fill="none" stroke="{accent}" stroke-width="3"/>
            <line x1="84" y1="66" x2="196" y2="66" stroke="{ink}" stroke-width="1.2" stroke-dasharray="4 3"/>
            <line x1="140" y1="41" x2="140" y2="91" stroke="{accent2}" stroke-width="1.8" stroke-dasharray="3 3"/>
        """,
        "RECTANGLE": f"""
            <rect x="84" y="38" width="112" height="56" fill="none" stroke="{accent}" stroke-width="3"/>
            <circle cx="84" cy="38" r="4" fill="{accent2}"/>
            <circle cx="196" cy="94" r="4" fill="{accent}"/>
        """,
        "POLYGON": f"""
            <polygon points="140,28 174,47 174,85 140,104 106,85 106,47" fill="none" stroke="{accent}" stroke-width="3"/>
            <line x1="140" y1="66" x2="174" y2="47" stroke="{accent2}" stroke-width="1.6" stroke-dasharray="3 3"/>
        """,
        "PLINE": f"""
            <polyline points="64,90 112,42 152,82 216,38" fill="none" stroke="{accent}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="112" cy="42" r="3.5" fill="{accent2}"/>
            <circle cx="152" cy="82" r="3.5" fill="{accent2}"/>
        """,
        "TRIM": f"""
            <line x1="66" y1="72" x2="214" y2="72" stroke="{accent}" stroke-width="2.6"/>
            <line x1="154" y1="30" x2="154" y2="104" stroke="{ink}" stroke-width="2"/>
            <line x1="154" y1="72" x2="214" y2="72" stroke="{accent2}" stroke-width="2.6" stroke-dasharray="4 3"/>
        """,
        "EXTEND": f"""
            <line x1="66" y1="72" x2="132" y2="72" stroke="{accent}" stroke-width="2.6"/>
            <line x1="132" y1="72" x2="184" y2="72" stroke="{accent2}" stroke-width="2" stroke-dasharray="4 3"/>
            <line x1="184" y1="30" x2="184" y2="104" stroke="{accent}" stroke-width="2.4"/>
        """,
        "OFFSET": f"""
            <path d="M 68 90 L 136 38 L 210 62" fill="none" stroke="{accent}" stroke-width="2.6"/>
            <path d="M 80 104 L 142 56 L 204 78" fill="none" stroke="{accent2}" stroke-width="2" stroke-dasharray="4 3"/>
        """,
        "FILLET": f"""
            <path d="M 78 96 L 78 68 Q 78 42 104 42 L 202 42" fill="none" stroke="{accent}" stroke-width="3"/>
            <line x1="78" y1="42" x2="104" y2="42" stroke="{accent2}" stroke-width="1.3" stroke-dasharray="3 3"/>
            <line x1="78" y1="42" x2="78" y2="68" stroke="{accent2}" stroke-width="1.3" stroke-dasharray="3 3"/>
        """,
        "CHAMFER": f"""
            <path d="M 78 96 L 78 66 L 108 42 L 202 42" fill="none" stroke="{accent}" stroke-width="3"/>
            <line x1="78" y1="42" x2="108" y2="42" stroke="{accent2}" stroke-width="1.3" stroke-dasharray="3 3"/>
            <line x1="78" y1="42" x2="78" y2="66" stroke="{accent2}" stroke-width="1.3" stroke-dasharray="3 3"/>
        """,
    }

    fallback = f"""
        <rect x="86" y="38" width="108" height="56" rx="6" fill="none" stroke="{accent}" stroke-width="2.2"/>
        <line x1="86" y1="66" x2="194" y2="66" stroke="{accent2}" stroke-width="1.5" stroke-dasharray="4 3"/>
        <circle cx="{102 + (idx * 11) % 76}" cy="66" r="4.5" fill="{accent2}"/>
    """

    shape_svg = specific.get(key, fallback)
    return f"""
    <svg viewBox="0 0 280 120" width="100%" height="120" class="no-theme"
         style="display:block; background:{surface}; border:1px solid rgba(128,128,128,0.22); border-radius:8px;">
      <text x="12" y="18" fill="{ink}" font-size="11" font-weight="700">{key} ({alias})</text>
      <text x="268" y="18" fill="{accent2}" font-size="10" text-anchor="end">{category}</text>
      {shape_svg}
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
