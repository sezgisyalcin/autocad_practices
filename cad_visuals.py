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
    """Her komut için ayırt edici Önce / Sonra SVG diyagramı üretir."""
    accent, ink, muted, soft = _palette(theme)
    m = (mode or "generic").strip().lower()

    open_svg = (
        f'<svg viewBox="0 0 360 112" width="100%" height="112" role="img" '
        f'aria-label="{m} önce ve sonra görseli" '
        f'style="display:block;border-radius:10px;background:{soft};border:1px solid {muted}33;">'
    )
    divider = (
        f'<line x1="180" y1="14" x2="180" y2="98" '
        f'stroke="{muted}" stroke-dasharray="4 4" stroke-width="1.2"/>'
    )
    lbl_b = f'<text x="14" y="20" font-size="10" font-weight="700" fill="{muted}">ÖNCE</text>'
    lbl_a = f'<text x="194" y="20" font-size="10" font-weight="700" fill="{accent}">SONRA</text>'

    if m == "line":
        body = (
            f'<circle cx="44" cy="76" r="3.5" fill="{accent}"/>'
            f'<circle cx="136" cy="40" r="3.5" fill="{accent}"/>'
            f'<line x1="44" y1="76" x2="136" y2="40" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.2"/>'
            f'<line x1="214" y1="78" x2="324" y2="36" stroke="{accent}" stroke-width="2.6"/>'
            f'<circle cx="214" cy="78" r="3.5" fill="{ink}"/><circle cx="324" cy="36" r="3.5" fill="{ink}"/>'
        )
    elif m == "xline":
        body = (
            f'<circle cx="90" cy="60" r="4" fill="{accent}"/>'
            f'<line x1="192" y1="60" x2="348" y2="60" stroke="{accent}" stroke-width="2"/>'
            f'<line x1="270" y1="24" x2="270" y2="96" stroke="{ink}" stroke-dasharray="5 3" stroke-width="1.8"/>'
        )
    elif m == "ray":
        body = (
            f'<circle cx="52" cy="72" r="4" fill="{accent}"/>'
            f'<line x1="52" y1="72" x2="112" y2="50" stroke="{muted}" stroke-dasharray="2 2" stroke-width="1.5"/>'
            f'<circle cx="208" cy="76" r="4" fill="{ink}"/>'
            f'<line x1="208" y1="76" x2="344" y2="30" stroke="{accent}" stroke-width="2.5"/>'
        )
    elif m == "circle":
        body = (
            f'<circle cx="90" cy="60" r="3" fill="{accent}"/>'
            f'<line x1="90" y1="60" x2="126" y2="60" stroke="{ink}" stroke-dasharray="3 2" stroke-width="1.6"/>'
            f'<text x="104" y="54" font-size="10" fill="{ink}">R</text>'
            f'<circle cx="270" cy="60" r="34" fill="none" stroke="{accent}" stroke-width="2.5"/>'
            f'<circle cx="270" cy="60" r="3" fill="{ink}"/>'
        )
    elif m == "ellipse":
        body = (
            f'<line x1="46" y1="60" x2="134" y2="60" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.4"/>'
            f'<line x1="90" y1="36" x2="90" y2="84" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.4"/>'
            f'<ellipse cx="270" cy="60" rx="52" ry="22" fill="none" stroke="{accent}" stroke-width="2.5"/>'
        )
    elif m == "arc":
        body = (
            f'<line x1="42" y1="80" x2="90" y2="34" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.4"/>'
            f'<line x1="90" y1="34" x2="138" y2="80" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.4"/>'
            f'<path d="M 218,80 A 56,56 0 0,1 322,80" fill="none" stroke="{accent}" stroke-width="2.6"/>'
        )
    elif m == "spline":
        body = (
            f'<polyline points="34,82 68,36 106,80 144,38" fill="none" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.4"/>'
            f'<path d="M 212,82 C 238,26 276,92 328,38" fill="none" stroke="{accent}" stroke-width="2.6"/>'
        )
    elif m == "rect":
        body = (
            f'<circle cx="52" cy="78" r="3.5" fill="{accent}"/><circle cx="128" cy="40" r="3.5" fill="{accent}"/>'
            f'<rect x="224" y="38" width="92" height="46" fill="none" stroke="{accent}" stroke-width="2.4"/>'
        )
    elif m == "polygon":
        body = (
            f'<circle cx="90" cy="60" r="32" fill="none" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.4"/>'
            f'<polygon points="270,28 298,44 298,76 270,92 242,76 242,44" fill="none" stroke="{accent}" stroke-width="2.4"/>'
        )
    elif m == "pline":
        body = (
            f'<polyline points="36,78 76,42 114,74 146,44" fill="none" stroke="{muted}" stroke-dasharray="3 2" stroke-width="1.6"/>'
            f'<polyline points="212,78 250,42 288,74 326,44" fill="none" stroke="{accent}" stroke-width="3.2"/>'
        )
    elif m == "boundary":
        body = (
            f'<line x1="42" y1="36" x2="138" y2="36" stroke="{ink}" stroke-width="1.8"/>'
            f'<line x1="42" y1="84" x2="138" y2="84" stroke="{ink}" stroke-width="1.8"/>'
            f'<line x1="56" y1="28" x2="56" y2="92" stroke="{ink}" stroke-width="1.8"/>'
            f'<line x1="124" y1="28" x2="124" y2="92" stroke="{ink}" stroke-width="1.8"/>'
            f'<rect x="234" y="36" width="72" height="48" fill="{accent}26" stroke="{accent}" stroke-width="2.5"/>'
        )
    elif m == "hatch":
        body = (
            f'<rect x="46" y="36" width="88" height="48" fill="none" stroke="{ink}" stroke-width="2"/>'
            f'<rect x="226" y="36" width="88" height="48" fill="{accent}1f" stroke="{accent}" stroke-width="2.2"/>'
            f'<line x1="236" y1="84" x2="284" y2="36" stroke="{accent}" stroke-width="1.6"/>'
            f'<line x1="256" y1="84" x2="304" y2="36" stroke="{accent}" stroke-width="1.6"/>'
            f'<line x1="276" y1="84" x2="314" y2="46" stroke="{accent}" stroke-width="1.6"/>'
        )
    elif m == "move":
        body = (
            f'<rect x="34" y="44" width="44" height="34" fill="none" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.6"/>'
            f'<line x1="82" y1="61" x2="254" y2="61" stroke="{accent}" stroke-width="1.8"/>'
            f'<polygon points="254,56 264,61 254,66" fill="{accent}"/>'
            f'<rect x="268" y="44" width="44" height="34" fill="{accent}24" stroke="{accent}" stroke-width="2.4"/>'
        )
    elif m == "copy":
        body = (
            f'<rect x="42" y="44" width="38" height="34" fill="{accent}20" stroke="{accent}" stroke-width="2"/>'
            f'<rect x="206" y="44" width="32" height="34" fill="none" stroke="{ink}" stroke-width="1.8"/>'
            f'<rect x="248" y="44" width="32" height="34" fill="{accent}1c" stroke="{accent}" stroke-width="2"/>'
            f'<rect x="290" y="44" width="32" height="34" fill="{accent}30" stroke="{accent}" stroke-width="2.2"/>'
        )
    elif m == "stretch":
        body = (
            f'<rect x="44" y="38" width="68" height="46" fill="none" stroke="{ink}" stroke-width="1.8"/>'
            f'<line x1="94" y1="30" x2="132" y2="92" stroke="{accent}" stroke-dasharray="3 2" stroke-width="1.6"/>'
            f'<rect x="218" y="38" width="106" height="46" fill="{accent}1f" stroke="{accent}" stroke-width="2.4"/>'
            f'<line x1="284" y1="61" x2="338" y2="61" stroke="{accent}" stroke-width="2"/>'
        )
    elif m == "align":
        body = (
            f'<polygon points="36,78 96,42 124,72 64,92" fill="none" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.6"/>'
            f'<line x1="216" y1="82" x2="324" y2="82" stroke="{muted}" stroke-dasharray="3 2" stroke-width="1.2"/>'
            f'<rect x="224" y="42" width="84" height="40" fill="{accent}20" stroke="{accent}" stroke-width="2.4"/>'
        )
    elif m == "rotate":
        body = (
            f'<line x1="42" y1="78" x2="134" y2="78" stroke="{ink}" stroke-width="2.2"/>'
            f'<line x1="216" y1="82" x2="306" y2="34" stroke="{accent}" stroke-width="2.5"/>'
            f'<path d="M 254,82 A 38,38 0 0,0 242,48" fill="none" stroke="{accent}" stroke-width="1.6"/>'
        )
    elif m == "mirror":
        body = (
            f'<polygon points="44,42 84,34 84,78 44,68" fill="none" stroke="{ink}" stroke-width="2"/>'
            f'<line x1="270" y1="24" x2="270" y2="96" stroke="{muted}" stroke-dasharray="4 3" stroke-width="1.5"/>'
            f'<polygon points="216,42 254,34 254,78 216,68" fill="none" stroke="{ink}" stroke-width="2"/>'
            f'<polygon points="324,42 286,34 286,78 324,68" fill="{accent}22" stroke="{accent}" stroke-width="2.2"/>'
        )
    elif m == "scale":
        body = (
            f'<rect x="56" y="46" width="44" height="32" fill="none" stroke="{ink}" stroke-width="1.8"/>'
            f'<rect x="224" y="30" width="92" height="62" fill="{accent}1d" stroke="{accent}" stroke-width="2.5"/>'
        )
    elif m == "lengthen":
        body = (
            f'<line x1="42" y1="60" x2="108" y2="60" stroke="{ink}" stroke-width="2.4"/>'
            f'<line x1="212" y1="60" x2="278" y2="60" stroke="{ink}" stroke-width="2.4"/>'
            f'<line x1="278" y1="60" x2="334" y2="60" stroke="{accent}" stroke-dasharray="4 2" stroke-width="2.6"/>'
        )
    elif m == "array":
        body = (
            f'<rect x="66" y="44" width="28" height="28" fill="{accent}24" stroke="{accent}" stroke-width="2"/>'
            f'<rect x="214" y="34" width="24" height="20" fill="{accent}22" stroke="{accent}" stroke-width="1.8"/>'
            f'<rect x="258" y="34" width="24" height="20" fill="{accent}22" stroke="{accent}" stroke-width="1.8"/>'
            f'<rect x="302" y="34" width="24" height="20" fill="{accent}22" stroke="{accent}" stroke-width="1.8"/>'
            f'<rect x="214" y="64" width="24" height="20" fill="{accent}22" stroke="{accent}" stroke-width="1.8"/>'
            f'<rect x="258" y="64" width="24" height="20" fill="{accent}22" stroke="{accent}" stroke-width="1.8"/>'
            f'<rect x="302" y="64" width="24" height="20" fill="{accent}22" stroke="{accent}" stroke-width="1.8"/>'
        )
    elif m == "offset":
        body = (
            f'<line x1="42" y1="74" x2="136" y2="42" stroke="{ink}" stroke-width="2.2"/>'
            f'<line x1="216" y1="82" x2="310" y2="50" stroke="{ink}" stroke-width="2"/>'
            f'<line x1="228" y1="60" x2="322" y2="28" stroke="{accent}" stroke-width="2.4"/>'
        )
    elif m == "trim":
        body = (
            f'<line x1="36" y1="64" x2="148" y2="64" stroke="{ink}" stroke-width="2"/>'
            f'<line x1="106" y1="28" x2="106" y2="94" stroke="{accent}" stroke-width="2"/>'
            f'<line x1="212" y1="64" x2="282" y2="64" stroke="{accent}" stroke-width="2.4"/>'
            f'<line x1="282" y1="28" x2="282" y2="94" stroke="{ink}" stroke-width="2"/>'
        )
    elif m == "extend":
        body = (
            f'<line x1="36" y1="64" x2="86" y2="64" stroke="{ink}" stroke-width="2"/>'
            f'<line x1="126" y1="28" x2="126" y2="94" stroke="{accent}" stroke-dasharray="3 2" stroke-width="1.8"/>'
            f'<line x1="212" y1="64" x2="302" y2="64" stroke="{accent}" stroke-width="2.5"/>'
            f'<line x1="302" y1="28" x2="302" y2="94" stroke="{ink}" stroke-width="2"/>'
        )
    elif m == "fillet":
        body = (
            f'<polyline points="42,84 96,84 96,32" fill="none" stroke="{ink}" stroke-width="2"/>'
            f'<path d="M 216,84 L 266,84 Q 294,84 294,56 L 294,30" fill="none" stroke="{accent}" stroke-width="2.6"/>'
        )
    elif m == "chamfer":
        body = (
            f'<polyline points="42,84 96,84 96,32" fill="none" stroke="{ink}" stroke-width="2"/>'
            f'<polyline points="216,84 268,84 294,58 294,30" fill="none" stroke="{accent}" stroke-width="2.6"/>'
        )
    elif m == "break":
        body = (
            f'<line x1="32" y1="62" x2="148" y2="62" stroke="{ink}" stroke-width="2.2"/>'
            f'<line x1="208" y1="62" x2="256" y2="62" stroke="{accent}" stroke-width="2.4"/>'
            f'<line x1="282" y1="62" x2="332" y2="62" stroke="{accent}" stroke-width="2.4"/>'
        )
    elif m == "join":
        body = (
            f'<line x1="32" y1="62" x2="68" y2="62" stroke="{ink}" stroke-width="2"/>'
            f'<line x1="76" y1="62" x2="112" y2="62" stroke="{accent}" stroke-width="2"/>'
            f'<line x1="120" y1="62" x2="152" y2="62" stroke="{ink}" stroke-width="2"/>'
            f'<line x1="210" y1="62" x2="330" y2="62" stroke="{accent}" stroke-width="3.4"/>'
        )
    elif m == "pedit":
        body = (
            f'<polyline points="36,76 78,42 126,74" fill="none" stroke="{ink}" stroke-width="1.6"/>'
            f'<polyline points="214,76 256,42 304,74" fill="none" stroke="{accent}" stroke-width="4.2" stroke-linejoin="round"/>'
        )
    elif m == "explode":
        body = (
            f'<rect x="52" y="38" width="76" height="46" fill="{accent}20" stroke="{accent}" stroke-width="2.2"/>'
            f'<line x1="216" y1="38" x2="262" y2="38" stroke="{ink}" stroke-width="2"/>'
            f'<line x1="278" y1="44" x2="278" y2="80" stroke="{accent}" stroke-width="2"/>'
            f'<line x1="216" y1="84" x2="266" y2="84" stroke="{ink}" stroke-width="2"/>'
            f'<line x1="216" y1="46" x2="216" y2="76" stroke="{accent}" stroke-width="2"/>'
        )
    elif m == "overkill":
        body = (
            f'<line x1="36" y1="58" x2="144" y2="58" stroke="{ink}" stroke-width="2.2"/>'
            f'<line x1="48" y1="64" x2="132" y2="64" stroke="{accent}" stroke-dasharray="4 2" stroke-width="2"/>'
            f'<line x1="212" y1="60" x2="328" y2="60" stroke="{accent}" stroke-width="2.6"/>'
        )
    elif m == "purge":
        body = (
            f'<circle cx="64" cy="54" r="14" fill="none" stroke="{muted}" stroke-dasharray="3 2" stroke-width="1.4"/>'
            f'<rect x="94" y="42" width="38" height="28" fill="none" stroke="{muted}" stroke-dasharray="3 2" stroke-width="1.4"/>'
            f'<rect x="232" y="38" width="76" height="46" rx="6" fill="{accent}1d" stroke="{accent}" stroke-width="2.2"/>'
        )
    else:
        body = (
            f'<rect x="38" y="38" width="104" height="46" rx="5" fill="none" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.6"/>'
            f'<rect x="218" y="36" width="104" height="50" rx="5" fill="{accent}20" stroke="{accent}" stroke-width="2.3"/>'
            f'<line x1="230" y1="52" x2="308" y2="52" stroke="{accent}" stroke-width="2"/>'
            f'<line x1="230" y1="68" x2="288" y2="68" stroke="{ink}" stroke-width="1.6"/>'
        )

    return f"{open_svg}{divider}{lbl_b}{lbl_a}{body}</svg>"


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
