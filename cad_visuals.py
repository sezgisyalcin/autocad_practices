# -*- coding: utf-8 -*-
"""Temsili SVG Diyagramlar"""

import html


def build_command_svg(cmd: dict, accent: str = "#2B5B6C", accent2: str = "#C86D51", ink: str = "#1C242B", surface: str = "#FFFFFF") -> str:
    key = html.escape(cmd["key"])
    alias = html.escape(cmd["alias"])
    cat = html.escape(cmd["category"])

    # Geometry motif tailored by command family
    if cmd["key"] in ("CIRCLE", "ARC", "ELLIPSE", "ARRAYPOLAR"):
        geom = f"""
        <circle cx="150" cy="82" r="42" fill="none" stroke="{accent}" stroke-width="2.4"/>
        <circle cx="150" cy="82" r="20" fill="none" stroke="{accent2}" stroke-width="1.6" stroke-dasharray="4 3"/>
        <line x1="150" y1="82" x2="184" y2="62" stroke="{accent2}" stroke-width="2"/>
        <circle cx="150" cy="82" r="3.5" fill="{ink}"/>
        """
    elif cmd["key"] in ("RECTANGLE", "POLYGON", "BOUNDARY", "REGION", "HATCH"):
        geom = f"""
        <rect x="96" y="42" width="108" height="78" fill="{accent}" fill-opacity="0.10" stroke="{accent}" stroke-width="2.2"/>
        <line x1="104" y1="112" x2="196" y2="50" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="5 4"/>
        <circle cx="96" cy="42" r="3.5" fill="{accent2}"/>
        <circle cx="204" cy="120" r="3.5" fill="{accent}"/>
        """
    elif cmd["key"] in ("TRIM", "EXTEND", "FILLET", "CHAMFER", "OFFSET", "BREAK", "LENGTHEN"):
        geom = f"""
        <line x1="65" y1="108" x2="165" y2="108" stroke="{ink}" stroke-width="2.2"/>
        <line x1="145" y1="36" x2="145" y2="124" stroke="{accent2}" stroke-width="2" stroke-dasharray="5 3"/>
        <path d="M 122 108 Q 145 108 145 82" fill="none" stroke="{accent}" stroke-width="2.6"/>
        <circle cx="145" cy="108" r="4" fill="{accent2}"/>
        """
    elif cmd["key"] in ("DIM", "DIMCONTINUE", "DIMBASELINE", "MTEXT", "TEXT", "LEADER"):
        geom = f"""
        <rect x="85" y="54" width="130" height="44" fill="none" stroke="{ink}" stroke-width="1.8"/>
        <line x1="85" y1="114" x2="215" y2="114" stroke="{accent}" stroke-width="1.8"/>
        <line x1="85" y1="108" x2="85" y2="120" stroke="{accent}" stroke-width="1.8"/>
        <line x1="215" y1="108" x2="215" y2="120" stroke="{accent}" stroke-width="1.8"/>
        <text x="150" y="110" text-anchor="middle" font-size="11" font-family="monospace" fill="{accent2}">DIM / NOT</text>
        """
    else:
        geom = f"""
        <line x1="68" y1="106" x2="232" y2="56" stroke="{accent}" stroke-width="2.4"/>
        <line x1="150" y1="32" x2="150" y2="128" stroke="{accent2}" stroke-width="1.4" stroke-dasharray="4 4"/>
        <circle cx="68" cy="106" r="4" fill="{accent2}"/>
        <circle cx="232" cy="56" r="4" fill="{accent}"/>
        """

    return f"""<svg viewBox="0 0 300 156" width="100%" height="156" role="img" aria-label="{key} şematik diyagramı" style="display:block;border-radius:10px;background:{surface};border:1px solid rgba(120,130,145,0.22);">
  <rect x="8" y="8" width="284" height="140" rx="8" fill="none" stroke="rgba(120,130,145,0.16)" stroke-dasharray="3 3"/>
  {geom}
  <text x="16" y="24" font-size="11" font-weight="700" font-family="monospace" fill="{accent}">{key} ({alias})</text>
  <text x="284" y="24" text-anchor="end" font-size="10" font-family="sans-serif" fill="{ink}" opacity="0.72">{cat}</text>
  <text x="16" y="140" font-size="10" font-family="monospace" fill="{ink}" opacity="0.75">Komut Satırı &amp; Geometri Referansı</text>
</svg>"""


def build_lisp_svg(accent: str = "#2B5B6C", accent2: str = "#C86D51", ink: str = "#1C242B", surface: str = "#FFFFFF") -> str:
    return f"""<svg viewBox="0 0 320 150" width="100%" height="150" role="img" aria-label="AutoLISP ifade ve komut akışı" style="display:block;border-radius:10px;background:{surface};border:1px solid rgba(120,130,145,0.22);">
  <rect x="14" y="18" width="90" height="44" rx="7" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-width="1.8"/>
  <text x="59" y="37" text-anchor="middle" font-size="11" font-weight="700" font-family="monospace" fill="{accent}">(defun c:CMD)</text>
  <text x="59" y="52" text-anchor="middle" font-size="9.5" font-family="sans-serif" fill="{ink}">Komut Tanımı</text>

  <line x1="104" y1="40" x2="118" y2="40" stroke="{ink}" stroke-width="1.8"/>
  <polygon points="118,36 125,40 118,44" fill="{ink}"/>

  <rect x="125" y="18" width="84" height="44" rx="7" fill="{accent2}" fill-opacity="0.14" stroke="{accent2}" stroke-width="1.8"/>
  <text x="167" y="37" text-anchor="middle" font-size="11" font-weight="700" font-family="monospace" fill="{accent2}">getpoint / setq</text>
  <text x="167" y="52" text-anchor="middle" font-size="9.5" font-family="sans-serif" fill="{ink}">Girdi &amp; Değişken</text>

  <line x1="209" y1="40" x2="223" y2="40" stroke="{ink}" stroke-width="1.8"/>
  <polygon points="223,36 230,40 223,44" fill="{ink}"/>

  <rect x="230" y="18" width="76" height="44" rx="7" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-width="1.8"/>
  <text x="268" y="37" text-anchor="middle" font-size="10.5" font-weight="700" font-family="monospace" fill="{accent}">(command ...)</text>
  <text x="268" y="52" text-anchor="middle" font-size="9.5" font-family="sans-serif" fill="{ink}">Çizim Üretimi</text>

  <rect x="14" y="84" width="292" height="48" rx="8" fill="rgba(120,130,145,0.08)" stroke="rgba(120,130,145,0.25)"/>
  <text x="24" y="103" font-size="10.5" font-family="monospace" fill="{ink}">(command "_.line" '(0.0 0.0) '(150.0 0.0) "")</text>
  <text x="24" y="121" font-size="10" font-family="sans-serif" fill="{ink}" opacity="0.78">Parantez içi ifadeler içten dışa değerlendirilir; "" Enter ile komutu sonlandırır.</text>
</svg>"""


def build_practice_step_svg(scenario_id: str, accent: str = "#2B5B6C", accent2: str = "#C86D51", ink: str = "#1C242B", surface: str = "#FFFFFF") -> str:
    sid = html.escape(scenario_id)
    if scenario_id == "turk-bayragi":
        inner = f"""
        <rect x="46" y="26" width="168" height="108" fill="none" stroke="{ink}" stroke-width="2"/>
        <line x1="102" y1="26" x2="102" y2="134" stroke="{accent2}" stroke-width="1.2" stroke-dasharray="4 3"/>
        <line x1="46" y1="80" x2="214" y2="80" stroke="{accent2}" stroke-width="1.2" stroke-dasharray="4 3"/>
        <circle cx="96" cy="80" r="28" fill="none" stroke="{accent}" stroke-width="2"/>
        <circle cx="103" cy="80" r="22" fill="{surface}" stroke="{accent2}" stroke-width="1.6"/>
        <polygon points="154,66 158,76 169,76 160,82 163,93 154,87 145,93 148,82 139,76 150,76" fill="{accent}"/>
        <text x="130" y="148" text-anchor="middle" font-size="10" font-family="monospace" fill="{ink}">G = 150 | L = 225 Oran Şeması</text>
        """
    elif scenario_id in ("sekizgen-yildiz", "ongen-yildiz"):
        pts = 8 if scenario_id == "sekizgen-yildiz" else 10
        label = "R_ic=35, R_dis=91 (8 Kol)" if pts == 8 else "R_ic=34, R_dis=89 (10 Kol)"
        inner = f"""
        <circle cx="130" cy="76" r="46" fill="none" stroke="{accent}" stroke-width="1.5" stroke-dasharray="4 3"/>
        <circle cx="130" cy="76" r="20" fill="none" stroke="{accent2}" stroke-width="1.5" stroke-dasharray="3 3"/>
        <circle cx="130" cy="76" r="3" fill="{ink}"/>
        <line x1="130" y1="30" x2="130" y2="122" stroke="{ink}" stroke-width="1" opacity="0.4"/>
        <line x1="84" y1="76" x2="176" y2="76" stroke="{ink}" stroke-width="1" opacity="0.4"/>
        <text x="130" y="148" text-anchor="middle" font-size="10" font-family="monospace" fill="{ink}">{label}</text>
        """
    else:
        inner = f"""
        <line x1="56" y1="112" x2="204" y2="112" stroke="{ink}" stroke-width="2.4"/>
        <rect x="74" y="54" width="14" height="58" fill="{accent}" fill-opacity="0.2" stroke="{accent}" stroke-width="1.8"/>
        <path d="M 88 112 A 58 58 0 0 1 146 54" fill="none" stroke="{accent2}" stroke-width="2" stroke-dasharray="4 3"/>
        <text x="130" y="148" text-anchor="middle" font-size="10" font-family="monospace" fill="{ink}">Kapı / Blok / Ölçü Uygulaması</text>
        """
    return f"""<svg viewBox="0 0 260 156" width="100%" height="156" role="img" aria-label="{sid} uygulama şeması" style="display:block;border-radius:10px;background:{surface};border:1px solid rgba(120,130,145,0.22);">
  {inner}
</svg>"""


def build_academic_svg(accent: str = "#2B5B6C", accent2: str = "#C86D51", ink: str = "#1C242B", surface: str = "#FFFFFF") -> str:
    return f"""<svg viewBox="0 0 300 120" width="100%" height="120" role="img" aria-label="Kaynak ve belgeleme zinciri" style="display:block;border-radius:10px;background:{surface};border:1px solid rgba(120,130,145,0.22);">
  <rect x="16" y="24" width="80" height="72" rx="7" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-width="1.6"/>
  <text x="56" y="52" text-anchor="middle" font-size="10.5" font-weight="700" font-family="sans-serif" fill="{accent}">Resmi CAD &amp;</text>
  <text x="56" y="66" text-anchor="middle" font-size="10.5" font-weight="700" font-family="sans-serif" fill="{accent}">AutoLISP</text>
  <text x="56" y="82" text-anchor="middle" font-size="9" font-family="sans-serif" fill="{ink}">Autodesk Docs</text>

  <rect x="110" y="24" width="80" height="72" rx="7" fill="{accent2}" fill-opacity="0.12" stroke="{accent2}" stroke-width="1.6"/>
  <text x="150" y="52" text-anchor="middle" font-size="10.5" font-weight="700" font-family="sans-serif" fill="{accent2}">ICOMOS</text>
  <text x="150" y="66" text-anchor="middle" font-size="10" font-family="sans-serif" fill="{ink}">Belgeleme &amp;</text>
  <text x="150" y="80" text-anchor="middle" font-size="10" font-family="sans-serif" fill="{ink}">Koruma</text>

  <rect x="204" y="24" width="80" height="72" rx="7" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-width="1.6"/>
  <text x="244" y="52" text-anchor="middle" font-size="10.5" font-weight="700" font-family="sans-serif" fill="{accent}">Sanzo Wada</text>
  <text x="244" y="66" text-anchor="middle" font-size="10" font-family="sans-serif" fill="{ink}">Renk Kuramı</text>
  <text x="244" y="80" text-anchor="middle" font-size="9" font-family="sans-serif" fill="{ink}">(1933 / 2010)</text>
</svg>"""
