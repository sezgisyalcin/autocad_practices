import html
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from academic_sources import ACADEMIC_SOURCES, build_academic_svg

app = FastAPI(title="AutoCAD & AutoLISP Rehberi — Sanzo Wada 16 Tema")

WADA_THEMES = [
    # Açık Kağıt & Doğal Tonlar (10 Tema)
    {"id": "washi_ai", "name": "1. Washi & Ai (Kâğıt + Çivit)", "mode": "light", "bg": "#f7f4eb", "surface": "#fffdf8", "surface_alt": "#efeae0", "text": "#1b2432", "muted": "#526071", "border": "#d6cfc2", "accent": "#264e70", "accent_soft": "#e3edf5", "badge_text": "#ffffff"},
    {"id": "matcha_kinari", "name": "2. Matcha & Kinari (Çay + Keten)", "mode": "light", "bg": "#f5f6ef", "surface": "#fcfdf9", "surface_alt": "#eaede0", "text": "#1d291f", "muted": "#4f6152", "border": "#cfd8c7", "accent": "#4d7c4a", "accent_soft": "#e5f0e4", "badge_text": "#ffffff"},
    {"id": "sakura_sumi", "name": "3. Sakura & Sumi (Kiraz + Mürekkep)", "mode": "light", "bg": "#fbf5f6", "surface": "#fffdfd", "surface_alt": "#f4e6e9", "text": "#231e24", "muted": "#635661", "border": "#e2cfd4", "accent": "#9e3b5a", "accent_soft": "#fae6ec", "badge_text": "#ffffff"},
    {"id": "kitsune_gofun", "name": "4. Kitsune & Gofun (Kiremit + Kireç)", "mode": "light", "bg": "#faf5ef", "surface": "#fffdfa", "surface_alt": "#f2e7dc", "text": "#291e16", "muted": "#665242", "border": "#e0cebe", "accent": "#b55628", "accent_soft": "#fbeae1", "badge_text": "#ffffff"},
    {"id": "asagi_shironeri", "name": "5. Asagi & Shironeri (Gök + İpek)", "mode": "light", "bg": "#f2f7f9", "surface": "#fcfeff", "surface_alt": "#e3eef2", "text": "#172730", "muted": "#486270", "border": "#c6dae2", "accent": "#2b7a9b", "accent_soft": "#e1f2f8", "badge_text": "#ffffff"},
    {"id": "yamabuki_kogane", "name": "6. Yamabuki & Kogane (Altın + Kahve)", "mode": "light", "bg": "#fbf7ec", "surface": "#fffef9", "surface_alt": "#f3ead4", "text": "#292214", "muted": "#66593d", "border": "#dfd2b4", "accent": "#a67617", "accent_soft": "#fbf1d6", "badge_text": "#ffffff"},
    {"id": "ume_hakuji", "name": "7. Ume & Hakuji (Erik + Porselen)", "mode": "light", "bg": "#faf4f7", "surface": "#fffcfd", "surface_alt": "#f2e4eb", "text": "#271b22", "muted": "#664e5c", "border": "#e1cbd6", "accent": "#8e3a67", "accent_soft": "#f9e5f0", "badge_text": "#ffffff"},
    {"id": "wakatake_suna", "name": "8. Wakatake & Suna (Bambu + Kum)", "mode": "light", "bg": "#f5f7f3", "surface": "#fcfdfb", "surface_alt": "#e8ede3", "text": "#1d271e", "muted": "#506152", "border": "#cdd6c6", "accent": "#4b7b63", "accent_soft": "#e3f0e9", "badge_text": "#ffffff"},
    {"id": "fuji_ginnezu", "name": "9. Fuji & Ginnezu (Salkım + Gümüş)", "mode": "light", "bg": "#f5f4f9", "surface": "#fdfcff", "surface_alt": "#eae7f3", "text": "#201e2b", "muted": "#58536e", "border": "#d2cde3", "accent": "#5d4b8c", "accent_soft": "#ece7f8", "badge_text": "#ffffff"},
    {"id": "benihi_unohana", "name": "10. Benihi & Unohana (Mercan + Bahar)", "mode": "light", "bg": "#fbf4f2", "surface": "#fffdfb", "surface_alt": "#f4e5e0", "text": "#291c19", "muted": "#694e48", "border": "#e3ccc5", "accent": "#b84336", "accent_soft": "#fce7e4", "badge_text": "#ffffff"},

    # Koyu Mürekkep & Gece Tonları (6 Tema)
    {"id": "kachiiro_kinpaku", "name": "11. Kachiiro & Kinpaku (Gece Çivit + Altın)", "mode": "dark", "bg": "#111824", "surface": "#182232", "surface_alt": "#202d42", "text": "#f1f4f8", "muted": "#aeb9ca", "border": "#2d3d56", "accent": "#d4a238", "accent_soft": "#2a281d", "badge_text": "#111824"},
    {"id": "sumie_washi", "name": "12. Sumi-e & Washi (Mürekkep + Kâğıt)", "mode": "dark", "bg": "#141416", "surface": "#1c1c20", "surface_alt": "#26262c", "text": "#f4f2ed", "muted": "#b5b0a6", "border": "#34343c", "accent": "#e3d9c6", "accent_soft": "#2c2924", "badge_text": "#141416"},
    {"id": "aomidori_hotaru", "name": "13. Aomidori & Hotaru (Çam + Ateşböceği)", "mode": "dark", "bg": "#101c18", "surface": "#162620", "surface_alt": "#1e332b", "text": "#edf7f2", "muted": "#a7c2b6", "border": "#294439", "accent": "#76c893", "accent_soft": "#1b3326", "badge_text": "#0f1c16"},
    {"id": "ebizome_sakura", "name": "14. Ebizome & Sakura (Mürdüm + Kiraz)", "mode": "dark", "bg": "#1c131a", "surface": "#261a24", "surface_alt": "#332230", "text": "#f9eef4", "muted": "#c9b0c0", "border": "#463042", "accent": "#e58ba7", "accent_soft": "#36202b", "badge_text": "#1c131a"},
    {"id": "tetsuonando_suna", "name": "15. Tetsuonando & Suna (Demir + Kum)", "mode": "dark", "bg": "#121a21", "surface": "#19242e", "surface_alt": "#22303d", "text": "#eef4f8", "muted": "#a9bcc9", "border": "#2f4254", "accent": "#6fb1c7", "accent_soft": "#1b2e38", "badge_text": "#10181f"},
    {"id": "kurotsurubami_moegi", "name": "16. Kurotsurubami & Moegi (Meşe + Filiz)", "mode": "dark", "bg": "#171512", "surface": "#211e19", "surface_alt": "#2c2822", "text": "#f5f1e8", "muted": "#bfb6a4", "border": "#3d372e", "accent": "#9cb85c", "accent_soft": "#282e1d", "badge_text": "#171512"},
]


def _render_source_cards() -> str:
    cards = []
    for src in ACADEMIC_SOURCES:
        guide_items = "".join(
            f"<li>{html.escape(step)}</li>" for step in src.get("teaching_guide", [])
        )
        code_block = ""
        if src.get("code_snippet"):
            code_block = (
                '<div class="code-box">'
                '<div class="code-label">Uygulamalı AutoLISP Örneği</div>'
                f"<pre><code>{html.escape(src['code_snippet'])}</code></pre>"
                "</div>"
            )
        svg_html = build_academic_svg(src["id"])
        cards.append(
            f'<article class="source-card" data-topic="{html.escape(src["topic"])}">'
            f'<div class="card-top">'
            f'<span class="pill">{html.escape(src["topic"])}</span>'
            f'<span class="lang-tag">{html.escape(src["lang_label"])}</span>'
            f"</div>"
            f'<h3>{html.escape(src["title"])}</h3>'
            f'<p class="inst">{html.escape(src["institution"])}</p>'
            f'<p class="oa-note">{html.escape(src.get("open_access_note", ""))}</p>'
            f'<div class="two-col">'
            f'<div class="col-box"><strong>Orijinal Metin ({html.escape(src["lang"])})</strong>'
            f'<p>{html.escape(src["original_text"])}</p></div>'
            f'<div class="col-box"><strong>Türkçe Çeviri</strong>'
            f'<p>{html.escape(src["tr_text"])}</p></div>'
            f"</div>"
            f'<div class="guide-box"><strong>AutoCAD &amp; AutoLISP Öğrenme Adımları</strong>'
            f"<ul>{guide_items}</ul></div>"
            f"{code_block}"
            f'<p class="term-note"><strong>Kavram Notu:</strong> {html.escape(src.get("term_note", ""))}</p>'
            f'<div class="svg-wrap">{svg_html}</div>'
            f"</article>"
        )
    return "\n".join(cards)


@app.get("/", response_class=HTMLResponse)
def index() -> HTMLResponse:
    default_t = WADA_THEMES[0]
    theme_options = "\n".join(
        f'<option value="{html.escape(t["id"])}">{html.escape(t["name"])}</option>'
        for t in WADA_THEMES
    )
    swatch_buttons = "\n".join(
        f'<button type="button" class="swatch-btn" data-theme="{html.escape(t["id"])}" '
        f'title="{html.escape(t["name"])}" '
        f'style="background: linear-gradient(135deg, {t["bg"]} 50%, {t["accent"]} 50%);"></button>'
        for t in WADA_THEMES
    )
    topics = ["Tümü"] + sorted({s["topic"] for s in ACADEMIC_SOURCES})
    topic_buttons = "\n".join(
        f'<button type="button" class="filter-btn{" active" if i == 0 else ""}" data-topic="{html.escape(tp)}">{html.escape(tp)}</button>'
        for i, tp in enumerate(topics)
    )
    cards_html = _render_source_cards()

    themes_js_entries = []
    for t in WADA_THEMES:
        themes_js_entries.append(
            f'"{t["id"]}": {{'
            f'"--bg": "{t["bg"]}", "--surface": "{t["surface"]}", "--surface-alt": "{t["surface_alt"]}", '
            f'"--text": "{t["text"]}", "--muted": "{t["muted"]}", "--border": "{t["border"]}", '
            f'"--accent": "{t["accent"]}", "--accent-soft": "{t["accent_soft"]}", "--badge-text": "{t["badge_text"]}"'
            f"}}"
        )
    themes_js_map = "{\n  " + ",\n  ".join(themes_js_entries) + "\n}"

    page = f"""<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Sanzo Wada 16 Tema — Rölöve, AutoCAD ve AutoLISP Akademik Rehberi</title>
  <style>
    :root {{
      --bg: {default_t["bg"]};
      --surface: {default_t["surface"]};
      --surface-alt: {default_t["surface_alt"]};
      --text: {default_t["text"]};
      --muted: {default_t["muted"]};
      --border: {default_t["border"]};
      --accent: {default_t["accent"]};
      --accent-soft: {default_t["accent_soft"]};
      --badge-text: {default_t["badge_text"]};
      --font-scale: 1;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-size: calc(16px * var(--font-scale));
      font-family: "Inter", "Segoe UI", Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.62;
      transition: background 0.2s ease, color 0.2s ease;
    }}
    .topbar {{
      position: sticky;
      top: 0;
      z-index: 30;
      display: flex;
      flex-direction: column;
      gap: 10px;
      padding: 12px 24px;
      background: var(--surface);
      border-bottom: 1.5px solid var(--border);
    }}
    .topbar-row {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }}
    .brand {{
      font-weight: 700;
      font-size: 1.05em;
      color: var(--accent);
    }}
    .controls {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
    }}
    .swatch-strip {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 7px;
      padding-top: 4px;
      border-top: 1px dashed var(--border);
    }}
    .swatch-btn {{
      width: 24px;
      height: 24px;
      border-radius: 6px;
      border: 2px solid var(--border);
      cursor: pointer;
      padding: 0;
      transition: transform 0.12s ease, border-color 0.12s ease;
    }}
    .swatch-btn:hover {{
      transform: scale(1.14);
    }}
    .swatch-btn.active {{
      border: 2.5px solid var(--text);
      transform: scale(1.18);
    }}
    select.theme-select, button.size-btn, button.filter-btn {{
      border: 1.5px solid var(--border);
      background: var(--surface-alt);
      color: var(--text);
      border-radius: 8px;
      padding: 6px 12px;
      font-size: 0.9em;
      font-weight: 600;
      cursor: pointer;
    }}
    button.filter-btn.active {{
      background: var(--accent);
      color: var(--badge-text);
      border-color: var(--accent);
    }}
    .container {{
      max-width: 1240px;
      margin: 0 auto;
      padding: 28px 24px 64px;
    }}
    .hero {{
      background: var(--surface);
      border: 1.5px solid var(--border);
      border-radius: 16px;
      padding: 24px;
      margin-bottom: 22px;
    }}
    .hero h1 {{
      margin: 0 0 8px;
      font-size: 1.65em;
      color: var(--accent);
    }}
    .filter-bar {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 22px;
    }}
    .source-card {{
      background: var(--surface);
      border: 1.5px solid var(--border);
      border-radius: 16px;
      padding: 24px;
      margin-bottom: 24px;
    }}
    .card-top {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      margin-bottom: 10px;
    }}
    .pill {{
      background: var(--accent-soft);
      color: var(--accent);
      padding: 4px 12px;
      border-radius: 999px;
      font-size: 0.85em;
      font-weight: 700;
    }}
    .lang-tag {{
      font-size: 0.85em;
      color: var(--muted);
      font-weight: 600;
    }}
    .source-card h3 {{
      margin: 4px 0;
      font-size: 1.25em;
    }}
    .inst {{
      margin: 0 0 6px;
      color: var(--accent);
      font-weight: 600;
      font-size: 0.92em;
    }}
    .oa-note {{
      margin: 0 0 16px;
      color: var(--muted);
      font-size: 0.9em;
    }}
    .two-col {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 16px;
      margin-bottom: 16px;
    }}
    .col-box, .guide-box {{
      background: var(--surface-alt);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
    }}
    .guide-box {{
      margin-bottom: 16px;
    }}
    .guide-box ul {{
      margin: 8px 0 0;
      padding-left: 20px;
    }}
    .guide-box li {{
      margin-bottom: 6px;
    }}
    .code-box {{
      background: var(--surface-alt);
      border: 1.5px solid var(--border);
      border-radius: 12px;
      padding: 14px 16px;
      margin-bottom: 14px;
      overflow-x: auto;
    }}
    .code-label {{
      font-size: 0.82em;
      font-weight: 700;
      color: var(--accent);
      margin-bottom: 6px;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }}
    pre {{
      margin: 0;
      font-family: "JetBrains Mono", "Fira Code", Consolas, monospace;
      font-size: 0.88em;
      line-height: 1.5;
    }}
    .term-note {{
      margin: 0 0 16px;
      padding: 10px 14px;
      border-left: 4px solid var(--accent);
      background: var(--accent-soft);
      border-radius: 0 8px 8px 0;
      font-size: 0.92em;
    }}
    .svg-wrap {{
      margin-top: 12px;
      overflow-x: auto;
    }}
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-row">
      <div class="brand">Sanzo Wada Paletleri • Rölöve, AutoCAD &amp; AutoLISP</div>
      <div class="controls">
        <label for="wadaThemeSelect" style="font-size:0.88em;font-weight:600;color:var(--muted);">Tema (16):</label>
        <select id="wadaThemeSelect" class="theme-select" aria-label="Sanzo Wada Renk Teması">
          {theme_options}
        </select>
        <button type="button" class="size-btn" onclick="changeScale(-0.08)">A-</button>
        <button type="button" class="size-btn" onclick="changeScale(0)">A</button>
        <button type="button" class="size-btn" onclick="changeScale(0.08)">A+</button>
      </div>
    </div>
    <div class="swatch-strip" aria-label="Hızlı Tema Kartelası">
      <span style="font-size:0.82em;font-weight:600;color:var(--muted);margin-right:4px;">Hızlı Seçim:</span>
      {swatch_buttons}
    </div>
  </header>

  <main class="container">
    <section class="hero">
      <h1>Rölöve, AutoCAD Komutları ve AutoLISP Öğretici Kaynaklar</h1>
      <p style="margin:0;color:var(--muted);">
        Sanzo Wada'nın geleneksel renk uyumlarından esinlenen 16 tema ile genişletilmiş açık erişim rölöve,
        AutoCAD ve AutoLISP öğrenme notları; her kartta orijinal metin, Türkçe çeviri, adım adım uygulama
        rehberi, LISP kodu ve açıklayıcı şema yer alır.
      </p>
    </section>

    <div class="filter-bar" role="group" aria-label="Konu Filtresi">
      {topic_buttons}
    </div>

    <section id="sourcesList">
      {cards_html}
    </section>
  </main>

  <script>
    const WADA_PALETTES = {themes_js_map};
    const themeSelect = document.getElementById("wadaThemeSelect");
    let fontScale = Number(localStorage.getItem("fontScale") || "1");

    function applyTheme(themeId) {{
      const pal = WADA_PALETTES[themeId] || WADA_PALETTES.washi_ai;
      for (const [k, v] of Object.entries(pal)) {{
        document.documentElement.style.setProperty(k, v);
      }}
      themeSelect.value = themeId;
      document.querySelectorAll(".swatch-btn").forEach((b) => {{
        b.classList.toggle("active", b.dataset.theme === themeId);
      }});
      localStorage.setItem("wadaTheme", themeId);
    }}

    function changeScale(delta) {{
      fontScale = delta === 0 ? 1 : Math.min(1.35, Math.max(0.85, Number((fontScale + delta).toFixed(2))));
      document.documentElement.style.setProperty("--font-scale", String(fontScale));
      localStorage.setItem("fontScale", String(fontScale));
    }}

    themeSelect.addEventListener("change", (e) => applyTheme(e.target.value));
    document.querySelectorAll(".swatch-btn").forEach((btn) => {{
      btn.addEventListener("click", () => applyTheme(btn.dataset.theme));
    }});

    document.querySelectorAll(".filter-btn").forEach((btn) => {{
      btn.addEventListener("click", () => {{
        document.querySelectorAll(".filter-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        const topic = btn.dataset.topic;
        document.querySelectorAll(".source-card").forEach((card) => {{
          card.style.display = (topic === "Tümü" || card.dataset.topic === topic) ? "" : "none";
        }});
      }});
    }});

    document.documentElement.style.setProperty("--font-scale", String(fontScale));
    applyTheme(localStorage.getItem("wadaTheme") || "washi_ai");
  </script>
</body>
</html>
"""
    return HTMLResponse(
        content=page,
        headers={"Cache-Control": "no-store, no-cache, must-revalidate, max-age=0"},
    )
