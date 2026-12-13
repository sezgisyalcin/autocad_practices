from __future__ import annotations

import math
from typing import Any


def _palette(theme: dict[str, Any] | None = None) -> tuple[str, str, str, str]:
    """Tema sözlüğünden ana vurgu, mürekkep, ikincil ve yumuşak zemin renklerini alır."""
    t = theme or {}
    accent = t.get("accent", "#1D4E5F")
    ink = t.get("ink", "#14181F")
    muted = t.get("muted", "#525B68")
    soft = t.get("accent_soft", "#E3F1F4")
    return accent, ink, muted, soft


def build_command_svg(mode: str, theme: dict[str, Any] | None = None) -> str:
    """AutoCAD komutları için sade ve okunaklı Önce / Sonra SVG diyagramı üretir."""
    accent, ink, muted, soft = _palette(theme)
    safe_mode = (mode or "generic").strip().lower()

    header = (
        f'<svg viewBox="0 0 360 112" width="100%" height="112" role="img" '
        f'aria-label="{safe_mode} önce ve sonra görseli" '
        f'style="display:block;border-radius:10px;background:{soft};border:1px solid {muted}33;">'
    )
    divider = (
        f'<line x1="180" y1="14" x2="180" y2="98" '
        f'stroke="{muted}" stroke-dasharray="4 4" stroke-width="1.2"/>'
    )
    label_before = f'<text x="14" y="20" font-size="10" font-weight="700" fill="{muted}">ÖNCE</text>'
    label_after = f'<text x="194" y="20" font-size="10" font-weight="700" fill="{accent}">SONRA</text>'

    if safe_mode in {"line", "xline", "ray"}:
        body = (
            f'<line x1="28" y1="76" x2="148" y2="42" stroke="{ink}" stroke-width="2" stroke-dasharray="4 3"/>'
            f'<circle cx="28" cy="76" r="3.5" fill="{accent}"/>'
            f'<circle cx="148" cy="42" r="3.5" fill="{accent}"/>'
            f'<line x1="204" y1="78" x2="338" y2="34" stroke="{accent}" stroke-width="2.6"/>'
            f'<circle cx="204" cy="78" r="3.5" fill="{ink}"/>'
            f'<circle cx="338" cy="34" r="3.5" fill="{ink}"/>'
        )
    elif safe_mode in {"circle", "ellipse"}:
        rx_val = "40" if safe_mode == "circle" else "48"
        ry_val = "40" if safe_mode == "circle" else "23"
        body = (
            f'<line x1="56" y1="60" x2="124" y2="60" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.2"/>'
            f'<line x1="90" y1="26" x2="90" y2="94" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.2"/>'
            f'<circle cx="90" cy="60" r="3" fill="{accent}"/>'
            f'<ellipse cx="270" cy="60" rx="{rx_val}" ry="{ry_val}" fill="none" stroke="{accent}" stroke-width="2.5"/>'
            f'<circle cx="270" cy="60" r="3" fill="{ink}"/>'
        )
    elif safe_mode in {"arc", "spline"}:
        body = (
            f'<polyline points="28,82 78,34 146,78" fill="none" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.4"/>'
            f'<path d="M 206,82 Q 262,24 334,76" fill="none" stroke="{accent}" stroke-width="2.6"/>'
        )
    elif safe_mode in {"rect", "polygon", "pline", "boundary", "hatch"}:
        fill_after = f"{accent}26" if safe_mode in {"boundary", "hatch"} else "none"
        body = (
            f'<rect x="44" y="34" width="90" height="50" fill="none" stroke="{muted}" stroke-dasharray="4 3" stroke-width="1.6"/>'
            f'<polygon points="224,36 316,36 316,84 224,84" fill="{fill_after}" stroke="{accent}" stroke-width="2.4"/>'
        )
    elif safe_mode in {"move", "copy", "stretch", "align"}:
        body = (
            f'<rect x="34" y="42" width="52" height="36" fill="none" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.5"/>'
            f'<line x1="86" y1="60" x2="250" y2="54" stroke="{accent}" stroke-width="1.6" stroke-dasharray="3 3"/>'
            f'<rect x="252" y="34" width="64" height="46" fill="{accent}20" stroke="{accent}" stroke-width="2.4"/>'
        )
    elif safe_mode in {"rotate", "mirror", "scale", "lengthen", "array"}:
        body = (
            f'<line x1="36" y1="82" x2="132" y2="82" stroke="{ink}" stroke-width="2.2"/>'
            f'<line x1="214" y1="82" x2="296" y2="34" stroke="{accent}" stroke-width="2.5"/>'
            f'<path d="M 254,82 A 40,40 0 0,0 242,46" fill="none" stroke="{accent}" stroke-width="1.5" stroke-dasharray="3 2"/>'
        )
    elif safe_mode in {"trim", "extend", "fillet", "chamfer", "break"}:
        body = (
            f'<line x1="36" y1="84" x2="136" y2="84" stroke="{ink}" stroke-width="2"/>'
            f'<line x1="88" y1="28" x2="88" y2="96" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.5"/>'
            f'<path d="M 214,84 L 268,84 Q 294,84 294,58 L 294,30" fill="none" stroke="{accent}" stroke-width="2.5"/>'
        )
    elif safe_mode in {"join", "pedit", "explode", "overkill", "purge"}:
        body = (
            f'<line x1="28" y1="60" x2="68" y2="60" stroke="{ink}" stroke-width="2.2"/>'
            f'<line x1="76" y1="60" x2="116" y2="60" stroke="{accent}" stroke-width="2.2"/>'
            f'<line x1="124" y1="60" x2="160" y2="60" stroke="{ink}" stroke-width="2.2"/>'
            f'<line x1="204" y1="60" x2="334" y2="60" stroke="{accent}" stroke-width="3.2"/>'
        )
    elif safe_mode in {"dist", "id", "area", "list"}:
        body = (
            f'<polyline points="38,80 78,34 142,76 38,80" fill="none" stroke="{ink}" stroke-width="1.8"/>'
            f'<rect x="206" y="32" width="124" height="54" rx="6" fill="#ffffff" stroke="{accent}" stroke-width="1.6"/>'
            f'<line x1="218" y1="50" x2="314" y2="50" stroke="{accent}" stroke-width="2"/>'
            f'<line x1="218" y1="66" x2="292" y2="66" stroke="{muted}" stroke-width="1.6"/>'
        )
    else:
        body = (
            f'<rect x="36" y="36" width="106" height="48" rx="4" fill="none" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.6"/>'
            f'<rect x="216" y="34" width="108" height="52" rx="4" fill="{accent}1c" stroke="{accent}" stroke-width="2.2"/>'
            f'<line x1="228" y1="48" x2="312" y2="48" stroke="{accent}" stroke-width="2"/>'
            f'<line x1="228" y1="62" x2="290" y2="62" stroke="{ink}" stroke-width="1.6"/>'
        )

    return f"{header}{divider}{label_before}{label_after}{body}</svg>"


def build_academic_reference_svg(
    diagram_key: str,
    theme: dict[str, Any] | None = None,
    accent: str | None = None,
    ink: str | None = None,
    muted: str | None = None,
    soft: str | None = None,
) -> str:
    """Akademik kaynak kartları için rölöve, katman veya AutoLISP şeması üretir."""
    t_acc, t_ink, t_mut, t_sof = _palette(theme)
    acc = accent or t_acc
    fg = ink or t_ink
    sub = muted or t_mut
    bg_soft = soft or t_sof

    open_svg = (
        f'<svg viewBox="0 0 320 92" width="100%" height="92" role="img" '
        f'style="display:block;border-radius:8px;background:{bg_soft};border:1px solid {sub}33;margin-top:8px;">'
    )

    if diagram_key == "triangulation":
        inner = (
            f'<polygon points="44,74 166,74 120,24" fill="{acc}1a" stroke="{acc}" stroke-width="2"/>'
            f'<line x1="44" y1="74" x2="120" y2="24" stroke="{fg}" stroke-dasharray="3 2" stroke-width="1.4"/>'
            f'<line x1="166" y1="74" x2="120" y2="24" stroke="{fg}" stroke-dasharray="3 2" stroke-width="1.4"/>'
            f'<text x="182" y="42" font-size="11" font-weight="700" fill="{fg}">Kenar + Köşegen</text>'
            f'<text x="182" y="60" font-size="10" fill="{sub}">Kesişimle açı doğrulama</text>'
        )
    elif diagram_key == "layer_scale":
        inner = (
            f'<line x1="24" y1="28" x2="146" y2="28" stroke="{acc}" stroke-dasharray="5 3" stroke-width="1.6"/>'
            f'<line x1="24" y1="48" x2="146" y2="48" stroke="{fg}" stroke-width="3.2"/>'
            f'<line x1="24" y1="68" x2="146" y2="68" stroke="{sub}" stroke-width="1.2"/>'
            f'<text x="162" y="32" font-size="10.5" fill="{acc}">AKS</text>'
            f'<text x="162" y="52" font-size="10.5" font-weight="700" fill="{fg}">DUVAR</text>'
            f'<text x="162" y="72" font-size="10.5" fill="{sub}">OLCU / TARAMA</text>'
        )
    elif diagram_key == "alignment_notes":
        inner = (
            f'<rect x="24" y="24" width="110" height="44" rx="4" fill="none" stroke="{fg}" stroke-width="1.8"/>'
            f'<circle cx="134" cy="34" r="12" fill="none" stroke="{acc}" stroke-dasharray="3 2" stroke-width="1.6"/>'
            f'<line x1="146" y1="34" x2="188" y2="34" stroke="{acc}" stroke-width="1.5"/>'
            f'<text x="192" y="38" font-size="10.5" font-weight="700" fill="{fg}">Rölöve Notu</text>'
            f'<text x="192" y="56" font-size="10" fill="{sub}">ALIGN + REVCLOUD</text>'
        )
    elif diagram_key == "cleanup_flow":
        inner = (
            f'<rect x="20" y="28" width="84" height="36" rx="6" fill="#ffffff" stroke="{fg}" stroke-width="1.4"/>'
            f'<text x="31" y="50" font-size="10.5" font-weight="700" fill="{fg}">OVERKILL</text>'
            f'<rect x="118" y="28" width="82" height="36" rx="6" fill="#ffffff" stroke="{acc}" stroke-width="1.4"/>'
            f'<text x="135" y="50" font-size="10.5" font-weight="700" fill="{acc}">PURGE</text>'
            f'<rect x="214" y="28" width="86" height="36" rx="6" fill="{acc}22" stroke="{acc}" stroke-width="1.4"/>'
            f'<text x="225" y="50" font-size="10.5" font-weight="700" fill="{fg}">REGEN / Z</text>'
        )
    else:
        inner = (
            f'<rect x="20" y="24" width="86" height="44" rx="6" fill="#ffffff" stroke="{fg}" stroke-width="1.4"/>'
            f'<text x="32" y="50" font-size="10.5" font-weight="700" fill="{fg}">Parametre</text>'
            f'<line x1="106" y1="46" x2="128" y2="46" stroke="{acc}" stroke-width="2"/>'
            f'<rect x="128" y="24" width="88" height="44" rx="6" fill="#ffffff" stroke="{acc}" stroke-width="1.6"/>'
            f'<text x="142" y="50" font-size="10.5" font-weight="700" fill="{acc}">AutoLISP</text>'
            f'<line x1="216" y1="46" x2="238" y2="46" stroke="{acc}" stroke-width="2"/>'
            f'<rect x="238" y="24" width="62" height="44" rx="6" fill="{acc}22" stroke="{acc}" stroke-width="1.4"/>'
            f'<text x="252" y="50" font-size="10.5" font-weight="700" fill="{fg}">.LSP</text>'
        )

    return f"{open_svg}{inner}</svg>"


def build_triangulation_preview_svg(
    d: float,
    ra: float,
    rb: float,
    theme: dict[str, Any] | None = None,
) -> str:
    """Rölöve üçgenleme parametreleri için iki çember kesişimi SVG önizlemesi üretir."""
    accent, ink, muted, soft = _palette(theme)
    d = max(10.0, float(d))
    ra = max(5.0, float(ra))
    rb = max(5.0, float(rb))

    max_span = max(d + ra + rb, 100.0)
    scale = 180.0 / max_span

    ax, ay = 75.0, 125.0
    bx, by = ax + d * scale, ay
    r_a_px = max(12.0, ra * scale)
    r_b_px = max(12.0, rb * scale)

    valid = (ra + rb > d + 1e-6) and (abs(ra - rb) < d - 1e-6)
    cx_svg, cy_svg = None, None
    if valid:
        x_val = (d * d + ra * ra - rb * rb) / (2.0 * d)
        y_val = math.sqrt(max(0.0, ra * ra - x_val * x_val))
        cx_svg = ax + x_val * scale
        cy_svg = ay - y_val * scale

    svg_parts = [
        f'<svg viewBox="0 0 360 150" width="100%" height="150" role="img" '
        f'style="display:block;border-radius:10px;background:{soft};border:1px solid {muted}33;">',
        f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{ink}" stroke-width="2"/>',
        f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="{r_a_px:.1f}" fill="none" stroke="{accent}" stroke-dasharray="4 3" stroke-width="1.4"/>',
        f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{r_b_px:.1f}" fill="none" stroke="{muted}" stroke-dasharray="4 3" stroke-width="1.4"/>',
        f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="3.5" fill="{ink}"/>',
        f'<text x="{ax - 6:.1f}" y="{ay + 15:.1f}" font-size="10.5" font-weight="700" fill="{ink}">A</text>',
        f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="3.5" fill="{ink}"/>',
        f'<text x="{bx - 4:.1f}" y="{by + 15:.1f}" font-size="10.5" font-weight="700" fill="{ink}">B</text>',
    ]

    if cx_svg is not None and cy_svg is not None:
        svg_parts.extend(
            [
                f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{cx_svg:.1f}" y2="{cy_svg:.1f}" stroke="{accent}" stroke-width="1.8"/>',
                f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{cx_svg:.1f}" y2="{cy_svg:.1f}" stroke="{accent}" stroke-width="1.8"/>',
                f'<circle cx="{cx_svg:.1f}" cy="{cy_svg:.1f}" r="4" fill="{accent}"/>',
                f'<text x="{cx_svg + 7:.1f}" y="{cy_svg - 4:.1f}" font-size="10.5" font-weight="700" fill="{accent}">C (Kesişim)</text>',
            ]
        )
    else:
        svg_parts.append(
            f'<text x="196" y="42" font-size="10.5" font-weight="700" fill="{accent}">Üçgen kapanmıyor</text>'
        )

    svg_parts.append("</svg>")
    return "".join(svg_parts)
