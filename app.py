from __future__ import annotations

import os
from typing import Any

from flask import Flask, render_template_string, request

from cad_visuals import (
    build_academic_reference_svg,
    build_command_svg,
    build_triangulation_preview_svg,
)

app = Flask(__name__)

DEFAULT_THEME: dict[str, Any] = {
    "accent": "#9E472A",
    "ink": "#1C2127",
    "muted": "#5C6470",
    "accent_soft": "#F6ECE6",
}

PAGES: list[dict[str, str]] = [
    {"slug": "all", "label": "Tümü"},
    {"slug": "draw", "label": "Çizim & Geometri"},
    {"slug": "modify", "label": "Düzenleme & Dönüştürme"},
    {"slug": "measure", "label": "Seçim, Ölçüm & Rölöve"},
    {"slug": "layers", "label": "Katman, Sunum, Pafta & Temizlik"},
    {"slug": "references", "label": "Rölöve & Kaynaklar"},
]

COMMANDS: list[dict[str, Any]] = [
    {
        "name": "LINE",
        "shortcut": "L",
        "category": "Çizim & Geometri",
        "page": "draw",
        "svg_mode": "line",
        "summary": "İki nokta arasında bağımsız düz çizgi parçaları çizer.",
        "before_note": "Boş veya referanslı düzlem",
        "after_note": "Bağımsız parça çizgiler",
        "errors": [
            {
                "title": "Köşelerin kapanmaması",
                "cause": "Göz kararı bitiş seçimi yapıldığında uçlar arasında mikro boşluk kalır.",
                "fix": "Endpoint yakalama (OSNAP) veya Close/bağlantı noktası kullanın.",
            },
            {
                "title": "Eğik çıkan yatay/düşey çizgiler",
                "cause": "Ortho kapalıyken veya yanlış koordinat girildiğinde açı sapar.",
                "fix": "F8 ile Ortho modunu açın ya da kutupsal/açılı değer girin.",
            },
        ],
        "next_commands": ["JOIN", "TRIM", "OFFSET", "DIM / DIMCONTINUE / DIMBASELINE"],
    },
    {
        "name": "CIRCLE",
        "shortcut": "C",
        "category": "Çizim & Geometri",
        "page": "draw",
        "svg_mode": "circle",
        "summary": "Merkez ve yarıçap/çap ya da iki-üç nokta/teğet ile çember oluşturur.",
        "before_note": "Merkez nokta ve eksen",
        "after_note": "Kapalı çember (R veya Ø)",
        "errors": [
            {
                "title": "Çap yerine yarıçap girmek",
                "cause": "Komut istemi varsayılan olarak Radius ister; çap değeri doğrudan girilirse iki kat büyük çember çıkar.",
                "fix": "Çap girmek için istemde Diameter (D) seçeneğini seçin.",
            },
            {
                "title": "Kesişim noktasının bulunamaması",
                "cause": "İki çemberin yayları birbirini kesmiyorsa rölöve ölçüsü uyuşmuyor demektir.",
                "fix": "Kenar ve köşegen ölçülerini sahada yeniden kontrol edin.",
            },
        ],
        "next_commands": ["TRIM", "OFFSET", "EXTEND", "AREA"],
    },
    {
        "name": "ARC",
        "shortcut": "A",
        "category": "Çizim & Geometri",
        "page": "draw",
        "svg_mode": "arc",
        "summary": "Yay parçaları çizer; kapı kanadı açılımı ve kavisli detaylarda sık kullanılır.",
        "before_note": "Başlangıç ve bitiş sınırları",
        "after_note": "Kapı/kavis yayı",
        "errors": [
            {
                "title": "Yay ters yönde kıvrılması",
                "cause": "Saat yönü ve nokta sırası karıştığında yay dışa değil içe döner.",
                "fix": "Start-Center-End veya Start-End-Radius gibi uygun yöntemi seçin.",
            }
        ],
        "next_commands": ["JOIN", "OFFSET", "LENGTHEN", "BREAK"],
    },
]

ACADEMIC_REFS: list[dict[str, str]] = [
    {
        "title": "Rölövede Üçgenleme ve Kesişim Doğrulama",
        "diagram": "triangulation",
        "note": "Kenar ve köşegen ölçülerinden kapalı üçgen kurarak rölöve sapmalarını tespit etme.",
    },
    {
        "title": "Katman, Çizgi Kalınlığı ve Ölçek Hiyerarşisi",
        "diagram": "layer_scale",
        "note": "Aks, duvar, ölçü ve tarama katmanlarını pafta ölçeğine uygun ayrıştırma.",
    },
    {
        "title": "Hizalama ve Revizyon Bulutu Notları",
        "diagram": "alignment_notes",
        "note": "Değişen veya sahada revize edilen bölgeleri ALIGN ve REVCLOUD ile işaretleme.",
    },
    {
        "title": "Çizim Temizliği ve Z-Kotu Kontrolü",
        "diagram": "cleanup_flow",
        "note": "Çift çizgileri ve kullanılmayan tanımları OVERKILL ile PURGE adımlarıyla temizleme.",
    },
]

BASE_TEMPLATE = """<!doctype html>
<html lang="tr">
<head>
  <meta charset="utf-8">
  <title>AutoCAD Komutları</title>
  <style>
    body { font-family: system-ui, sans-serif; background: #FBF8F5; color: {{ theme.ink }}; margin: 0; padding: 28px; }
    .wrap { max-width: 1220px; margin: 0 auto; }
    .title { border-left: 4px solid {{ theme.accent }}; padding-left: 12px; margin-bottom: 18px; }
    .nav { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 24px; align-items: center; }
    .nav a, .nav button { padding: 7px 14px; border-radius: 6px; border: 1px solid #DDD4CA; background: #FFF; color: inherit; text-decoration: none; font-size: 14px; cursor: pointer; }
    .nav a.active { background: {{ theme.accent }}; color: #FFF; border-color: {{ theme.accent }}; }
    .nav input { padding: 7px 12px; border-radius: 6px; border: 1px solid #DDD4CA; min-width: 240px; }
    .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 18px; }
    .card { background: #FFFDFB; border: 1px solid #E5DDD3; border-radius: 10px; padding: 18px; }
    .card-top { display: flex; justify-content: space-between; align-items: baseline; gap: 8px; }
    .badge { background: {{ theme.accent_soft }}; color: {{ theme.accent }}; padding: 3px 8px; border-radius: 6px; font-size: 12px; font-weight: 600; }
    .sub { color: {{ theme.muted }}; font-size: 13px; margin: 4px 0 10px; }
    .notes { display: flex; justify-content: space-between; font-size: 12px; color: {{ theme.muted }}; margin-top: 6px; }
    .err-box { background: #F7F2EB; border-radius: 8px; padding: 10px 12px; margin-top: 10px; font-size: 13px; }
    .err-fix { color: {{ theme.accent }}; font-weight: 600; margin-top: 4px; }
    .chips { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }
    .chip { border: 1px solid #E2D9CE; border-radius: 999px; padding: 3px 10px; font-size: 12px; background: #FFF; }
  </style>
</head>
<body>
  <div class="wrap">
    <h1 class="title">AutoCAD Komutları</h1>
    <form class="nav" method="get" action="/">
      {% for p in pages %}
        <a href="/?page={{ p.slug }}{% if q %}&q={{ q }}{% endif %}" class="{% if active_page == p.slug %}active{% endif %}">{{ p.label }}</a>
      {% endfor %}
      <input type="hidden" name="page" value="{{ active_page }}">
      <input type="text" name="q" value="{{ q }}" placeholder="Komut veya kısayol ara (örn. LINE, C)...">
      <button type="submit">Ara</button>
    </form>

    {% if active_page == "references" %}
      <div class="grid">
        {% for ref in refs %}
          <div class="card">
            <h3>{{ ref.title }}</h3>
            <p class="sub">{{ ref.note }}</p>
            {{ ref.svg | safe }}
          </div>
        {% endfor %}
      </div>
      <div class="card" style="margin-top: 20px;">
        <h3>Üçgenleme Kesişim Önizlemesi</h3>
        <form method="get" action="/" style="display:flex; gap:10px; flex-wrap:wrap; margin-bottom:12px;">
          <input type="hidden" name="page" value="references">
          <label>Taban (d): <input type="number" step="any" name="d" value="{{ d }}"></label>
          <label>A mesafesi (ra): <input type="number" step="any" name="ra" value="{{ ra }}"></label>
          <label>B mesafesi (rb): <input type="number" step="any" name="rb" value="{{ rb }}"></label>
          <button type="submit">Önizle</button>
        </form>
        {{ tri_svg | safe }}
      </div>
    {% else %}
      <div class="grid">
        {% for cmd in commands %}
          <div class="card">
            <div class="card-top">
              <strong>{{ cmd.name }}</strong>
              <span class="badge">Kısayol: {{ cmd.shortcut }}</span>
            </div>
            <div class="sub">{{ cmd.category }}</div>
            <p>{{ cmd.summary }}</p>
            {{ cmd.svg | safe }}
            <div class="notes">
              <span>{{ cmd.before_note }}</span>
              <span>{{ cmd.after_note }}</span>
            </div>
            <h4>Sık Yapılan Hata — Neden Olur? — Nasıl Düzeltilir?</h4>
            {% for err in cmd.errors %}
              <div class="err-box">
                <div><strong>{{ err.title }}:</strong> {{ err.cause }}</div>
                <div class="err-fix">Çözüm: {{ err.fix }}</div>
              </div>
            {% endfor %}
            <h4>Komuttan Sonra Ne Gelir?</h4>
            <div class="chips">
              {% for nxt in cmd.next_commands %}
                <span class="chip">{{ nxt }}</span>
              {% endfor %}
            </div>
          </div>
        {% endfor %}
      </div>
    {% endif %}
  </div>
</body>
</html>
"""


def _float_param(name: str, default: float) -> float:
    raw = request.args.get(name, "").strip()
    if not raw:
        return default
    try:
        return float(raw)
    except ValueError:
        return default


@app.route("/")
def index() -> str:
    active_page = request.args.get("page", "all").strip().lower()
    valid_slugs = {p["slug"] for p in PAGES}
    if active_page not in valid_slugs:
        active_page = "all"

    q = request.args.get("q", "").strip().lower()
    filtered: list[dict[str, Any]] = []
    for item in COMMANDS:
        if active_page != "all" and item["page"] != active_page:
            continue
        haystack = f"{item['name']} {item['shortcut']} {item['category']} {item['summary']}".lower()
        if q and q not in haystack:
            continue
        enriched = dict(item)
        enriched["svg"] = build_command_svg(item["svg_mode"], DEFAULT_THEME)
        filtered.append(enriched)

    refs_with_svg = [
        {**r, "svg": build_academic_reference_svg(r["diagram"], DEFAULT_THEME)}
        for r in ACADEMIC_REFS
    ]

    d_val = _float_param("d", 100.0)
    ra_val = _float_param("ra", 75.0)
    rb_val = _float_param("rb", 80.0)
    tri_svg = build_triangulation_preview_svg(d_val, ra_val, rb_val, DEFAULT_THEME)

    return render_template_string(
        BASE_TEMPLATE,
        theme=DEFAULT_THEME,
        pages=PAGES,
        active_page=active_page,
        q=q,
        commands=filtered,
        refs=refs_with_svg,
        d=d_val,
        ra=ra_val,
        rb=rb_val,
        tri_svg=tri_svg,
    )


if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "1") == "1")
