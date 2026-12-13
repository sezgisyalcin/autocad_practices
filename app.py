"""AutoCAD & AutoLISP Practices"""

import json
from pathlib import Path
from flask import Flask, Response, render_template, redirect, url_for

from data.commands import COMMANDS, LISP_BASICS, PROMPT_DICTIONARY, ALTERNATIVE_PATHS
from data.applications import PRACTICES
from scripts.lsp_generator import generate_lsp_text

# academic_sources.py dosyanız proje kökünde veya data/ altında varsa uyumlu içe aktarılır
try:
    from academic_sources import ACADEMIC_SOURCES, build_academic_svg
except ImportError:
    try:
        from data.academic_sources import ACADEMIC_SOURCES, build_academic_svg
    except ImportError:
        ACADEMIC_SOURCES = []

        def build_academic_svg(source_id: str) -> str:
            return (
                '<svg viewBox="0 0 800 220" width="100%" xmlns="http://www.w3.org/2000/svg">'
                '<rect width="800" height="220" rx="12" fill="#0f172a"/>'
                f'<text x="32" y="115" fill="#e2e8f0" font-family="sans-serif" font-size="22">'
                f'Akademik şema ({source_id}) için academic_sources.py bağlanabilir.</text></svg>'
            )

try:
    from cad_visuals import build_command_svg, build_lisp_svg, build_practice_step_svg
except ImportError:
    def build_command_svg(cmd_key: str) -> str:
        return (
            '<svg viewBox="0 0 800 220" width="100%" xmlns="http://www.w3.org/2000/svg">'
            '<rect width="800" height="220" rx="12" fill="#0f172a"/>'
            f'<text x="32" y="115" fill="#f8fafc" font-family="monospace" font-size="24">'
            f'Komut Görseli: {cmd_key}</text></svg>'
        )

    def build_lisp_svg(cmd_key: str) -> str:
        return (
            '<svg viewBox="0 0 800 220" width="100%" xmlns="http://www.w3.org/2000/svg">'
            '<rect width="800" height="220" rx="12" fill="#0f172a"/>'
            f'<text x="32" y="115" fill="#93c5fd" font-family="monospace" font-size="24">'
            f'AutoLISP Görseli: {cmd_key}</text></svg>'
        )

    def build_practice_step_svg(practice_key: str, step_index: int) -> str:
        return (
            '<svg viewBox="0 0 800 220" width="100%" xmlns="http://www.w3.org/2000/svg">'
            '<rect width="800" height="220" rx="12" fill="#0f172a"/>'
            f'<text x="32" y="115" fill="#fde047" font-family="sans-serif" font-size="24">'
            f'{practice_key} — Adım {step_index + 1}</text></svg>'
        )


app = Flask(__name__)

WADA_DESCRIPTION = (
    "Temalar Sanzo Wada'nın A Dictionary of Color Combinations "
    "kitabındaki renk kombinasyonlarından esinlenerek hazırlanmıştır."
)

WADA_THEMES = [
    {"code": "094", "count": 2, "name": "Dusky Green & Ivory Buff", "colors": ["#093C3B", "#CBB691"]},
    {"code": "057", "count": 2, "name": "Taupe Brown & Slate Color", "colors": ["#632845", "#21283A"]},
    {"code": "109", "count": 2, "name": "Pale Lemon Yellow & Blackish Olive", "colors": ["#D9CB9C", "#3F453B"]},
    {"code": "070", "count": 2, "name": "Lincoln Green & Raw Sienna", "colors": ["#44432B", "#B75312"]},
    {"code": "052", "count": 2, "name": "Deep Prussian Blue & Warm Cream", "colors": ["#12263A", "#EAE2D0"]},
    {"code": "088", "count": 2, "name": "Prussian Blue & Buff", "colors": ["#1D3557", "#E6D5B8"]},
    {"code": "097", "count": 2, "name": "Corinthian Pink & Etruscan Red", "colors": ["#CCA4B8", "#B33621"]},
    {"code": "081", "count": 2, "name": "Dark Olive & Warm Sand", "colors": ["#2B3323", "#E3D5BE"]},
    {"code": "096", "count": 2, "name": "Indigo & Pale Parchment", "colors": ["#1B264F", "#EDE6D6"]},
    {"code": "113", "count": 2, "name": "Seashell Pink & Vandyke Brown", "colors": ["#D1BCB4", "#3B281D"]},
    {"code": "120", "count": 2, "name": "Cameo Pink & Pompeian Red", "colors": ["#BEA3AD", "#86101D"]},
    {"code": "069", "count": 2, "name": "Black & Warm Gray", "colors": ["#161518", "#8F9097"]},
    {"code": "104", "count": 2, "name": "Deep Slate Green & Cream", "colors": ["#1F3A34", "#EFE8D8"]},
    {"code": "079", "count": 2, "name": "Green Blue & Madder Brown", "colors": ["#1E6F83", "#5C1E18"]},
    {"code": "DARK", "count": 3, "name": "Black, Soft Ivory & Ice Cyan", "colors": ["#090A0C", "#F5F3EE", "#A8DADC"]},
    {"code": "216", "count": 3, "name": "Jasper Red, Black & Green", "colors": ["#C34018", "#1A181F", "#2C6B4B"]},
    {"code": "155", "count": 3, "name": "Benzol Green, Jasper Red & Deep Indigo", "colors": ["#036A6F", "#C43914", "#1E1A1C"]},
    {"code": "146", "count": 3, "name": "Khaki, Diamine Green & Deep Grayish Olive", "colors": ["#B26D0A", "#115D1D", "#4F4329"]},
    {"code": "245", "count": 3, "name": "Oil Green, Slate Color & Dark Tyrian Blue", "colors": ["#D3D6E2", "#656D0E", "#D4D8E3"]},
    {"code": "150", "count": 3, "name": "Seashell Pink, Citron Yellow & Glaucous Green", "colors": ["#D1BBB5", "#98950E", "#9AB3BB"]},
    {"code": "162", "count": 3, "name": "Dark Teal, Warm Cream & Burnt Sienna", "colors": ["#144552", "#F1ECE1", "#B85028"]},
    {"code": "194", "count": 3, "name": "Charcoal, Pale Sand & Cerulean", "colors ["#222629", "#E8DFC8", "#2B6CB0"]},
    {"code": "211", "count": 3, "name": "Deep Plum, Ivory & Sage Green", "colors": ["#3B1D36", "#F3EFE6", "#6B8E7B"]},
    {"code": "203", "count": 3, "name": "Vinaceous Cinnamon, Lincoln Green & Pale Lemon Yellow", "colors": ["#C08F7A", "#424020", "#D3C89F"]},
    {"code": "038B", "count": 4, "name": "Diamine Green, Deep Lyons Blue, Warm Cream & Soft Sand", "colors": ["#116323", "#0F2B8E", "#F4EFE4", "#DFD3BC"]},
    {"code": "290", "count": 4, "name": "Lincoln Green, Victoris Lake, Pale Lemon Yellow & Cobalt Green", "colors": ["#3E3C23", "#4F2A31", "#D0C797", "#8EB199"]},
    {"code": "260", "count": 4, "name": "Old Rose, Sea Green, Glaucous Green & Vinaceous Cinnamon", "colors": ["#A85266", "#2E9588", "#A6B5B7", "#C59788"]},
    {"code": "280", "count": 4, "name": "Lincoln Green, Taupe Brown, Eugenia Red & Laelia Pink", "colors": ["#404022", "#613244", "#AB393E", "#AD85A3"]},
    {"code": "265", "count": 4, "name": "Olive Yellow, Old Rose, Dull Violet Black & Apricot Yellow", "colors": ["#958322", "#B34458", "#161634", "#E7BA01"]},
    {"code": "310", "count": 4, "name": "Olive, Pinkish Cinnamon, Deep Slate Olive & Sulphur Yellow", "colors": ["#655B13", "#C69569", "#202120", "#CCC9B3"]},
    {"code": "320", "count": 4, "name": "Oil Green, Coral Red, Light Glaucous Blue & Sulphur Yellow", "colors": ["#747312", "#C47672", "#9EB2C1", "#CBC8B4"]},
]


def base_context(**extra):
    ctx = {
        "wada_description": WADA_DESCRIPTION,
        "wada_themes_json": json.dumps(WADA_THEMES, ensure_ascii=False),
    }
    ctx.update(extra)
    return ctx


@app.route("/")
def index():
    return render_template("index.html", active_page="home", **base_context())


@app.route("/commands")
def commands_page():
    return render_template(
        "commands.html",
        active_page="commands",
        commands_json=json.dumps(COMMANDS, ensure_ascii=False),
        prompt_dict=PROMPT_DICTIONARY,
        alt_paths=ALTERNATIVE_PATHS,
        lisp_basics=LISP_BASICS,
        **base_context(),
    )


@app.route("/applications")
def applications_page():
    return render_template(
        "applications.html",
        active_page="applications",
        practices_json=json.dumps(PRACTICES, ensure_ascii=False),
        **base_context(),
    )


@app.route("/academic")
def academic_page():
    return render_template(
        "academic.html",
        active_page="academic",
        academic_sources_json=json.dumps(ACADEMIC_SOURCES, ensure_ascii=False),
        **base_context(),
    )


@app.route("/export/lsp/<practice_key>")
def export_lsp(practice_key: str):
    item = next((p for p in PRACTICES if p["key"] == practice_key), PRACTICES[0])
    lsp_content = generate_lsp_text(item["key"], item["lisp_code"])
    return Response(
        lsp_content,
        mimetype="application/lisp",
        headers={"Content-Disposition": f'attachment; filename="{item["key"]}.lsp"'},
    )


@app.route("/diagram/cmd/<cmd_name>.svg")
def diagram_cmd(cmd_name: str):
    return Response(build_command_svg(cmd_name.upper()), mimetype="image/svg+xml")


@app.route("/diagram/lisp/<cmd_name>.svg")
def diagram_lisp(cmd_name: str):
    return Response(build_lisp_svg(cmd_name.upper()), mimetype="image/svg+xml")


@app.route("/diagram/academic/<source_id>.svg")
def diagram_academic(source_id: str):
    return Response(build_academic_svg(source_id), mimetype="image/svg+xml")


@app.route("/diagram/practice/<practice_key>/step/<int:step_num>.svg")
def diagram_practice(practice_key: str, step_num: int):
    return Response(build_practice_step_svg(practice_key, step_num - 1), mimetype="image/svg+xml")


if __name__ == "__main__":
    Path("output_lsp").mkdir(exist_ok=True)
    app.run(host="0.0.0.0", port=5000, debug=True)
