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
from cad_visuals import (
    build_command_svg,
    build_lisp_svg,
    build_practice_step_svg,
    build_academic_svg,
)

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
