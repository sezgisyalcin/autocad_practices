"""Autocad & AutoLISP Practices - Görsel Sahne ve Diyagram Modülü."""


def svg_header(width=1440, height=820, title=""):
    return (
        f'<svg viewBox="0 0 {width} {height}" width="100%" '
        f'xmlns="http://www.w3.org/2000/svg" '
        f'style="background:#f8fafc;border:2px solid #cbd5e1;border-radius:14px;'
        f'font-family:Inter,Arial,sans-serif;max-width:100%;height:auto;display:block;">'
        f"<defs>"
        f'<pattern id="cadGrid" width="28" height="28" patternUnits="userSpaceOnUse">'
        f'<path d="M 28 0 L 0 0 0 28" fill="none" stroke="#e2e8f0" stroke-width="1"/>'
        f"</pattern>"
        f'<marker id="arrowBlue" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="#1d4ed8"/>'
        f"</marker>"
        f'<marker id="arrowRose" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="#be123c"/>'
        f"</marker>"
        f"</defs>"
        f'<rect width="{width}" height="{height}" fill="url(#cadGrid)"/>'
        f'<rect x="20" y="18" width="{width - 40}" height="64" rx="12" fill="#0f172a"/>'
        f'<text x="40" y="58" font-size="28" font-weight="700" fill="#f8fafc">{title}</text>'
    )


def svg_footer():
    return "</svg>"


def build_command_svg(cmd_key):
    key = (cmd_key or "LINE").upper()
    if key == "LINE":
        return (
            svg_header(1440, 820, "LINE (L) — Doğru ve Koordinat / Dinamik Giriş Mantığı")
            + '<rect x="44" y="106" width="1352" height="682" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5"/>'
            + '<line x1="140" y1="560" x2="540" y2="560" stroke="#0f172a" stroke-width="7" marker-end="url(#arrowBlue)"/>'
            + '<line x1="540" y1="560" x2="540" y2="275" stroke="#0f172a" stroke-width="7" marker-end="url(#arrowBlue)"/>'
            + '<line x1="540" y1="275" x2="940" y2="275" stroke="#1d4ed8" stroke-width="5.5" stroke-dasharray="12,9" marker-end="url(#arrowBlue)"/>'
            + '<circle cx="140" cy="560" r="11" fill="#1d4ed8"/>'
            + '<text x="95" y="612" font-size="32" font-weight="700" fill="#0f172a">P1 (0,0)</text>'
            + '<text x="195" y="524" font-size="32" font-weight="700" fill="#1d4ed8">@100,0 (Ortho Açık)</text>'
            + '<text x="572" y="425" font-size="32" font-weight="700" fill="#1d4ed8">@0,60 (Yukarı)</text>'
            + '<text x="572" y="232" font-size="32" font-weight="700" fill="#be123c">Dinamik Giriş: @80&lt;0 veya C (Kapat)</text>'
            + svg_footer()
        )
    if key == "CIRCLE":
        return (
            svg_header(1440, 820, "CIRCLE (C) — Merkez, Yarıçap (R), Çap (Ø) ve Teğet (Ttr)")
            + '<rect x="44" y="106" width="1352" height="682" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5"/>'
            + '<circle cx="380" cy="405" r="180" fill="none" stroke="#0f172a" stroke-width="7"/>'
            + '<line x1="380" y1="405" x2="560" y2="405" stroke="#1d4ed8" stroke-width="5.5" marker-end="url(#arrowBlue)"/>'
            + '<circle cx="380" cy="405" r="10" fill="#be123c"/>'
            + '<text x="155" y="645" font-size="31" font-weight="700" fill="#0f172a">Merkez + R veya D (Çap)</text>'
            + '<line x1="780" y1="225" x2="1310" y2="225" stroke="#334155" stroke-width="6"/>'
            + '<line x1="780" y1="585" x2="1310" y2="585" stroke="#334155" stroke-width="6"/>'
            + '<circle cx="1045" cy="405" r="180" fill="#dbeafe" fill-opacity="0.5" stroke="#1d4ed8" stroke-width="7"/>'
            + '<text x="875" y="416" font-size="30" font-weight="700" fill="#1e3a8a">Ttr: İki çizgiye teğet</text>'
            + svg_footer()
        )
    if key == "ARC":
        return (
            svg_header(1440, 820, "ARC (A) — Saat Tersi Yön ve Kapı Kanadı Yayı")
            + '<rect x="44" y="106" width="1352" height="682" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5"/>'
            + '<path d="M 210 595 A 320 320 0 0 1 530 275" fill="none" stroke="#be123c" stroke-width="7.5" marker-end="url(#arrowRose)"/>'
            + '<line x1="210" y1="595" x2="210" y2="275" stroke="#0f172a" stroke-width="6.5"/>'
            + '<line x1="210" y1="595" x2="530" y2="595" stroke="#64748b" stroke-width="4.5" stroke-dasharray="10,8"/>'
            + '<circle cx="210" cy="595" r="11" fill="#be123c"/>'
            + '<text x="95" y="648" font-size="30" font-weight="700" fill="#0f172a">Merkez (Menteşe)</text>'
            + '<text x="595" y="295" font-size="33" font-weight="700" fill="#be123c">Başlangıç → Bitiş (Saat Tersi)</text>'
            + '<text x="595" y="355" font-size="28" fill="#334155">Kapı kanadında menteşe noktası Merkez seçilir;</text>'
            + '<text x="595" y="400" font-size="28" fill="#334155">yay ters yöne açılırsa nokta sırası değiştirilir</text>'
            + '<text x="595" y="445" font-size="28" fill="#334155">veya ROTATE ile çevrilir.</text>'
            + svg_footer()
        )
    if key == "ELLIPSE":
        return (
            svg_header(1440, 820, "ELLIPSE (EL) — Büyük ve Küçük Eksen / Eliptik Yay")
            + '<rect x="44" y="106" width="1352" height="682" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5"/>'
            + '<ellipse cx="420" cy="405" rx="285" ry="155" fill="none" stroke="#0f172a" stroke-width="7"/>'
            + '<line x1="135" y1="405" x2="705" y2="405" stroke="#1d4ed8" stroke-width="4.5" stroke-dasharray="11,8"/>'
            + '<line x1="420" y1="250" x2="420" y2="560" stroke="#be123c" stroke-width="4.5" stroke-dasharray="11,8"/>'
            + '<text x="225" y="620" font-size="30" font-weight="700" fill="#0f172a">Merkezden yarım eksenler</text>'
            + '<path d="M 850 515 A 265 145 0 0 1 1115 260" fill="none" stroke="#be123c" stroke-width="7.5"/>'
            + '<text x="825" y="620" font-size="30" font-weight="700" fill="#be123c">Arc: Başlangıç ve bitiş açısı</text>'
            + svg_footer()
        )
    if key == "RECTANGLE":
        return (
            svg_header(1440, 820, "RECTANGLE (REC) — Ölçü, Pah (Chamfer) ve Köşe Yuvarlatma (Fillet)")
            + '<rect x="44" y="106" width="1352" height="682" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5"/>'
            + '<rect x="105" y="235" width="340" height="250" fill="none" stroke="#0f172a" stroke-width="6.5"/>'
            + '<text x="125" y="540" font-size="28" font-weight="700" fill="#0f172a">Düz / Dimensions (D)</text>'
            + '<polygon points="525,280 570,235 815,235 860,280 860,440 815,485 570,485 525,440" fill="none" stroke="#1d4ed8" stroke-width="6.5"/>'
            + '<text x="565" y="540" font-size="28" font-weight="700" fill="#1d4ed8">Chamfer (C) Pah</text>'
            + '<rect x="940" y="235" width="380" height="250" rx="52" ry="52" fill="none" stroke="#be123c" stroke-width="6.5"/>'
            + '<text x="985" y="540" font-size="28" font-weight="700" fill="#be123c">Fillet (F) Yuvarlatma</text>'
            + '<text x="105" y="695" font-size="27" font-weight="600" fill="#334155">Not: Pah/yuvarlatma/kalınlık ayarları kaldığı yerde kalır; işiniz bitince değeri 0 yapın.</text>'
            + svg_footer()
        )
    if key == "POLYGON":
        return (
            svg_header(1440, 820, "POLYGON (POL) — İç (Inscribed), Dış (Circumscribed) ve Kenar (Edge)")
            + '<rect x="44" y="106" width="1352" height="682" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5"/>'
            + '<circle cx="290" cy="395" r="165" fill="none" stroke="#94a3b8" stroke-width="4" stroke-dasharray="9,9"/>'
            + '<polygon points="455,395 372,538 207,538 125,395 207,252 372,252" fill="none" stroke="#1d4ed8" stroke-width="6.5"/>'
            + '<text x="180" y="615" font-size="29" font-weight="700" fill="#1d4ed8">İç (Inscribed)</text>'
            + '<circle cx="700" cy="395" r="145" fill="none" stroke="#94a3b8" stroke-width="4" stroke-dasharray="9,9"/>'
            + '<polygon points="865,395 782,538 617,538 535,395 617,252 782,252" fill="none" stroke="#be123c" stroke-width="6.5"/>'
            + '<text x="550" y="615" font-size="29" font-weight="700" fill="#be123c">Dış (Anahtar Ağzı)</text>'
            + '<text x="950" y="340" font-size="32" font-weight="700" fill="#0f172a">Edge (E):</text>'
            + '<text x="950" y="392" font-size="28" fill="#334155">Kenar sayısı ve tek bir</text>'
            + '<text x="950" y="436" font-size="28" fill="#334155">kenar boyu verilir.</text>'
            + svg_footer()
        )
    if key in ("PLINE", "JOIN", "PEDIT"):
        return (
            svg_header(1440, 820, "PLINE / JOIN / PEDIT — Tek Parça Birleşik Çizgi ve Kalınlık")
            + '<rect x="44" y="106" width="1352" height="682" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5"/>'
            + '<line x1="120" y1="490" x2="360" y2="490" stroke="#0f172a" stroke-width="6.5"/>'
            + '<line x1="360" y1="490" x2="360" y2="300" stroke="#0f172a" stroke-width="6.5"/>'
            + '<path d="M 360 300 A 110 110 0 0 1 580 300" fill="none" stroke="#0f172a" stroke-width="6.5"/>'
            + '<text x="120" y="595" font-size="29" font-weight="700" fill="#334155">Ayrı parçalar → JOIN / PEDIT</text>'
            + '<line x1="760" y1="395" x2="1195" y2="395" stroke="#1d4ed8" stroke-width="30" stroke-linecap="butt"/>'
            + '<polygon points="1195,353 1305,395 1195,437" fill="#1d4ed8"/>'
            + '<text x="760" y="595" font-size="29" font-weight="700" fill="#1d4ed8">Tek Polyline + Width / FILL</text>'
            + svg_footer()
        )
    if key in ("ARRAYRECT", "ARRAYPOLAR", "ARRAYPATH"):
        return (
            svg_header(1440, 820, "ARRAY — Dikdörtgensel, Dairesel ve Yol Boyunca Çoğaltma")
            + '<rect x="44" y="106" width="1352" height="682" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5"/>'
            + '<rect x="120" y="250" width="80" height="80" fill="#dbeafe" stroke="#1d4ed8" stroke-width="5"/>'
            + '<rect x="245" y="250" width="80" height="80" fill="#dbeafe" stroke="#1d4ed8" stroke-width="5"/>'
            + '<rect x="120" y="370" width="80" height="80" fill="#dbeafe" stroke="#1d4ed8" stroke-width="5"/>'
            + '<rect x="245" y="370" width="80" height="80" fill="#dbeafe" stroke="#1d4ed8" stroke-width="5"/>'
            + '<text x="120" y="555" font-size="28" font-weight="700" fill="#1d4ed8">ARRAYRECT</text>'
            + '<circle cx="670" cy="375" r="135" fill="none" stroke="#94a3b8" stroke-width="4" stroke-dasharray="9,9"/>'
            + '<circle cx="670" cy="240" r="18" fill="#be123c"/><circle cx="805" cy="375" r="18" fill="#be123c"/>'
            + '<circle cx="670" cy="510" r="18" fill="#be123c"/><circle cx="535" cy="375" r="18" fill="#be123c"/>'
            + '<text x="560" y="595" font-size="28" font-weight="700" fill="#be123c">ARRAYPOLAR</text>'
            + '<path d="M 940 490 Q 1120 205 1320 455" fill="none" stroke="#0f172a" stroke-width="5.5"/>'
            + '<circle cx="998" cy="415" r="16" fill="#0f172a"/><circle cx="1120" cy="308" r="16" fill="#0f172a"/><circle cx="1246" cy="374" r="16" fill="#0f172a"/>'
            + '<text x="1005" y="595" font-size="28" font-weight="700" fill="#0f172a">ARRAYPATH</text>'
            + svg_footer()
        )
    return (
        svg_header(1440, 820, f"{key} — Hassas ve Kontrollü Çizim / Düzenleme")
        + '<rect x="44" y="106" width="1352" height="682" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5"/>'
        + '<rect x="105" y="210" width="535" height="390" rx="16" fill="#eff6ff" stroke="#1d4ed8" stroke-width="5"/>'
        + '<text x="145" y="295" font-size="34" font-weight="700" fill="#1e3a8a">1. Hedef veya Seçim</text>'
        + '<text x="145" y="365" font-size="28" fill="#334155">Nesneyi, sınırı veya kenetlenme</text>'
        + '<text x="145" y="415" font-size="28" fill="#334155">noktasını (OSNAP) doğru seçin.</text>'
        + '<line x1="665" y1="405" x2="785" y2="405" stroke="#1d4ed8" stroke-width="7" marker-end="url(#arrowBlue)"/>'
        + '<rect x="810" y="210" width="535" height="390" rx="16" fill="#fff1f2" stroke="#be123c" stroke-width="5"/>'
        + '<text x="850" y="295" font-size="34" font-weight="700" fill="#9f1239">2. Ölçü / Yön / Temizlik</text>'
        + '<text x="850" y="365" font-size="28" fill="#334155">Değeri girin, Enter basın ve</text>'
        + '<text x="850" y="415" font-size="28" fill="#334155">fazla/açık çizgileri kontrol edin.</text>'
        + svg_footer()
    )


def build_practice_step_svg(practice_key, step_index):
    steps_count = 4
    idx = max(0, min(step_index, steps_count - 1))

    if practice_key == "turk_bayragi":
        parts = [
            svg_header(1440, 860, f"Türk Bayrağı (2893 Kanun, G=150, L=225) — Adım {idx + 1}/4"),
            '<rect x="44" y="106" width="1352" height="700" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5"/>',
            '<rect x="180" y="170" width="1020" height="510" fill="#dc2626" stroke="#0f172a" stroke-width="6"/>',
            '<line x1="214" y1="170" x2="214" y2="680" stroke="#ffffff" stroke-width="4.5" stroke-dasharray="13,9"/>',
            '<line x1="180" y1="425" x2="1200" y2="425" stroke="#ffffff" stroke-width="4" stroke-dasharray="18,12"/>',
        ]
        if idx >= 1:
            parts.append('<circle cx="520" cy="425" r="128" fill="#ffffff"/>')
            parts.append('<circle cx="560" cy="425" r="102" fill="#dc2626"/>')
        if idx >= 2:
            parts.append('<circle cx="885" cy="425" r="64" fill="none" stroke="#fde047" stroke-width="4" stroke-dasharray="9,9"/>')
        if idx >= 3:
            parts.append(
                '<polygon points="946,425 903,439.3 903,483.3 876.2,447.4 833.6,461.7 '
                '859.9,425 833.6,388.3 876.2,402.6 903,366.7 903,410.7" fill="#ffffff"/>'
            )
        parts.append('<text x="180" y="752" font-size="27" font-weight="700" fill="#0f172a">B=0.5G, C=0.0625G, D=0.4G, E=G/3, F=0.25G, L=1.5G, M=G/30</text>')
        parts.append(svg_footer())
        return "".join(parts)

    if practice_key == "sekizgen_yildiz":
        parts = [
            svg_header(1440, 860, f"Sekizgen Yıldız (R35 / R91, Öteleme 5) — Adım {idx + 1}/4"),
            '<rect x="44" y="106" width="1352" height="700" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5"/>',
            '<circle cx="720" cy="415" r="270" fill="none" stroke="#64748b" stroke-width="4.5" stroke-dasharray="12,12"/>',
            '<circle cx="720" cy="415" r="112" fill="none" stroke="#1d4ed8" stroke-width="4.5" stroke-dasharray="12,12"/>',
        ]
        if idx >= 1:
            parts.append('<polygon points="990,415 911,606 720,685 529,606 450,415 529,224 720,145 911,224" fill="none" stroke="#0f172a" stroke-width="6"/>')
            parts.append('<polygon points="832,415 799,494 720,527 641,494 608,415 641,336 720,303 799,336" fill="none" stroke="#1d4ed8" stroke-width="6"/>')
        if idx >= 2:
            parts.append('<polygon points="720,145 779,356 990,415 779,474 720,685 661,474 450,415 661,356" fill="none" stroke="#be123c" stroke-width="7"/>')
        if idx >= 3:
            parts.append('<polygon points="720,186 761,374 949,415 761,456 720,644 679,456 491,415 679,374" fill="#dbeafe" fill-opacity="0.45" stroke="#1e3a8a" stroke-width="6"/>')
        parts.append('<text x="115" y="752" font-size="26" font-weight="700" fill="#0f172a">İç sekizgende 1 köşe atlayarak birleştirme → EXTEND → TRIM → BOUNDARY + OFFSET</text>')
        parts.append(svg_footer())
        return "".join(parts)

    if practice_key == "ongen_yildiz":
        parts = [
            svg_header(1440, 860, f"Ongen Yıldız (R34 / R89) — Adım {idx + 1}/4"),
            '<rect x="44" y="106" width="1352" height="700" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5"/>',
            '<circle cx="720" cy="415" r="265" fill="none" stroke="#64748b" stroke-width="4.5" stroke-dasharray="12,12"/>',
            '<circle cx="720" cy="415" r="106" fill="none" stroke="#be123c" stroke-width="4.5" stroke-dasharray="12,12"/>',
        ]
        if idx >= 1:
            parts.append('<polygon points="985,415 935,571 802,668 638,668 505,571 455,415 505,259 638,162 802,162 935,259" fill="none" stroke="#0f172a" stroke-width="6"/>')
        if idx >= 2:
            parts.append('<polygon points="720,150 770,335 970,332 811,453 873,644 720,532 567,644 629,453 470,332 670,335" fill="none" stroke="#1d4ed8" stroke-width="7"/>')
        if idx >= 3:
            parts.append('<polygon points="720,189 758,356 925,356 790,456 840,615 720,518 600,615 650,456 515,356 682,356" fill="#fef3c7" fill-opacity="0.55" stroke="#be123c" stroke-width="6"/>')
        parts.append('<text x="180" y="752" font-size="27" font-weight="700" fill="#0f172a">İç ongende 2 köşe atlayarak birleştirme → EXTEND → TRIM temizliği</text>')
        parts.append(svg_footer())
        return "".join(parts)

    parts = [
        svg_header(1440, 860, f"Uygulama Sahnesi ({practice_key}) — Adım {idx + 1}/4"),
        '<rect x="44" y="106" width="1352" height="700" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5"/>',
        '<line x1="220" y1="415" x2="1220" y2="415" stroke="#94a3b8" stroke-width="4" stroke-dasharray="18,12"/>',
        '<line x1="720" y1="150" x2="720" y2="680" stroke="#94a3b8" stroke-width="4" stroke-dasharray="18,12"/>',
    ]
    if idx >= 1:
        parts.append('<rect x="340" y="235" width="760" height="360" rx="44" fill="none" stroke="#0f172a" stroke-width="7"/>')
    if idx >= 2:
        parts.append('<circle cx="505" cy="415" r="72" fill="none" stroke="#1d4ed8" stroke-width="7"/>')
        parts.append('<circle cx="935" cy="415" r="72" fill="none" stroke="#1d4ed8" stroke-width="7"/>')
    if idx >= 3:
        parts.append('<ellipse cx="720" cy="415" rx="126" ry="66" fill="#dbeafe" fill-opacity="0.45" stroke="#be123c" stroke-width="7"/>')
    parts.append('<text x="220" y="752" font-size="27" font-weight="700" fill="#0f172a">Eksenler → Ana kontur → Delik/yay/elips → TRIM / HATCH</text>')
    parts.append(svg_footer())
    return "".join(parts)


def build_lisp_svg(cmd_key: str) -> str:
    """Her komut için AutoLISP mantığını ve kullanım adımlarını gösteren SVG diyagramı üretir."""
    key = (cmd_key or "LINE").upper()
    lisp_samples = {
        "LINE": ('(command "_.LINE" p1 p2 "")', "(polar p1 aci mesafe)", "İki nokta arasına doğru çizer; polar ile açı-mesafeden yeni nokta üretir."),
        "CIRCLE": ('(command "_.CIRCLE" merkez yaricap)', "(/ cap 2.0)", "Merkez ve yarıçap ile çember açar; çap verildiyse ikiye böler."),
        "ARC": ('(command "_.ARC" "_C" merkez bas bitis)', "(polar m aci r)", "Yay yönünde saat tersi kuralına ve nokta sırasına dikkat eder."),
        "ELLIPSE": ('(command "_.ELLIPSE" "_C" m ucnokta yari2)', "(list x y 0.0)", "Merkezden elips kurarken eksen yarı/tam ölçülerine göre nokta verir."),
        "RECTANGLE": ('(command "_.RECTANG" p1 p2)', '(setvar "FILLETRAD" 0.0)', "Dikdörtgen öncesi FILLETRAD ve CHAMFERA/B ayarlarının sıfır olduğundan emin olur."),
        "POLYGON": ('(command "_.POLYGON" n m "_I" r)', "(polar m ang r)", "Çokgen kenar sayısı ve I/C (iç/dış) seçeneğiyle çokgen veya yıldız iskeleti kurar."),
        "PLINE": ('(command "_.PLINE" p1 p2 p3 "_C")', '(setvar "FILLMODE" 1)', "Birleşik çizgiyi (Polyline) noktalarla çizer ve _C ile kapatır."),
        "JOIN": ('(command "_.JOIN" ss "")', "(ssget)", "Uç uca veya aynı hizadaki parçaları tek bütün nesneye birleştirir."),
        "PEDIT": ('(command "_.PEDIT" ent "_J" ss "" "_X")', "(entlast)", "Seçilen nesneyi Polyline'a çevirir, birleştirir veya kalınlık verir."),
        "ARRAYRECT": ('(command "_.ARRAYRECT" ss "" "_C" col "_R" row dist)', "(list x y 0.0)", "Satır ve sütun düzeninde ızgara çoğaltması yapar."),
        "ARRAYPOLAR": ('(command "_.ARRAYPOLAR" ss "" m "_I" adet "_F" aci)', "(* pi 0.5)", "Merkez etrafında adet ve dolgu açısına göre dairesel dizi oluşturur."),
        "ARRAYPATH": ('(command "_.ARRAYPATH" ss "" yol)', "(polar p ang d)", "Yol çizgisi boyunca sıralı ve teğet yönlü çoğaltma mantığını gösterir."),
        "SELECT": ('(ssget "_X")', "(ssget)", "Seçim kümelerini filtreli veya etkileşimli olarak toplar."),
        "ERASE": ('(command "_.ERASE" ss "")', "(ssadd)", "Geçici yardımcı çizgileri veya hatalı nesneleri seçim kümesinden siler."),
        "UNDO": ('(command "_.UNDO" "_Group")', '(command "_.UNDO" "_End")', "Komut adımlarını tek blokta toplayıp güvenli geri alma sağlar."),
        "OFFSET": ('(command "_.OFFSET" mesafe nesne nokta "")', "(polar p ang off)", "Duvar kalınlığı veya sınır için paralel öteleme kopyası üretir."),
        "TRIM": ('(command "_.TRIM" kesiciler "" budanacak "")', "(inters p1 p2 p3 p4)", "Kesişen fazla çizgileri temizler; kesişim noktalarını hesaplar."),
        "EXTEND": ('(command "_.EXTEND" sinir "" uzatilacak "")', "(inters p1 p2 p3 p4)", "Eksik çizgileri hedef sınıra veya kesişim noktasına uzatır."),
        "FILLET": ('(setvar "FILLETRAD" r)', '(command "_.FILLET" e1 e2)', "Köşeleri verilen yarıçapta yuvarlatır veya 0 ile keskin birleştirir."),
        "CHAMFER": ('(setvar "CHAMFERA" d1)', '(command "_.CHAMFER" e1 e2)', "Köşelere pah kırar; işlem sonrası mesafeleri kontrol eder."),
        "HATCH": ('(command "_.HATCH" "_P" "SOLID" "" "" sinir "")', "(entlast)", "Kapalı sınırı düz renk veya desen taramayla doldurur."),
        "LAYER": ('(command "_.LAYER" "_M" "DUVAR" "_C" "7" "" "")', '(tblsearch "LAYER" "DUVAR")', "Katmanı oluşturur, aktif yapar ve renk/çizgi düzenini kurar."),
        "OSNAP": ('(setq old_os (getvar "OSMODE"))', '(setvar "OSMODE" old_os)', "Mevcut OSNAP modunu saklayıp işlem sonunda geri yükler."),
        "BLOCK": ('(command "_.INSERT" blok p1 sx sy rot)', '(tblsearch "BLOCK" blok)', "Tanımlı bloğu taban noktası, ölçek ve açıyla çizime ekler."),
        "DIM": ('(command "_.DIMLINEAR" p1 p2 konum)', "(list x y 0.0)", "İki nokta arasındaki yatay/düşey ölçüyü çizime yerleştirir."),
    }
    line1, line2, desc = lisp_samples.get(
        key,
        (f'(command "_.{key}" ...)', "(polar p1 aci mesafe)", f"{key} komutunun AutoLISP ile çağrılması ve nokta üretimi."),
    )
    parts = [
        '<svg viewBox="0 0 2280 900" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#0f172a;border:3px solid #334155;border-radius:20px;font-family:Inter,Arial,sans-serif;max-width:100%;height:auto;display:block;">',
        f'<text x="72" y="102" fill="#93c5fd" font-family="monospace" font-size="48" font-weight="bold">AUTOLISP AKISI — {key}</text>',
        '<rect x="72" y="162" width="1020" height="252" rx="24" fill="#1e293b" stroke="#3b82f6" stroke-width="4.5"/>',
        '<text x="114" y="234" fill="#60a5fa" font-family="sans-serif" font-size="34" font-weight="bold">1. Komut / Değişken Çağrısı</text>',
        f'<text x="114" y="318" fill="#f8fafc" font-family="monospace" font-size="36">{line1}</text>',
        '<rect x="1188" y="162" width="1020" height="252" rx="24" fill="#1e293b" stroke="#10b981" stroke-width="4.5"/>',
        '<text x="1230" y="234" fill="#34d399" font-family="sans-serif" font-size="34" font-weight="bold">2. Nokta / Ayar Hesabı</text>',
        f'<text x="1230" y="318" fill="#f8fafc" font-family="monospace" font-size="36">{line2}</text>',
        '<rect x="72" y="474" width="2136" height="330" rx="24" fill="#1e293b" stroke="#64748b" stroke-width="4.5"/>',
        '<text x="114" y="552" fill="#fbbf24" font-family="sans-serif" font-size="36" font-weight="bold">Yeni Başlayan İçin Ne Yapar?</text>',
        f'<text x="114" y="636" fill="#e2e8f0" font-family="sans-serif" font-size="36">{desc}</text>',
        '<text x="114" y="718" fill="#94a3b8" font-family="sans-serif" font-size="32">İpucu: Her açılan ( parantezin kapanan ) parantezi olmalı; .lsp dosyasını APPLOAD ile yükleyip komut adını yazın.</text>',
        svg_footer(),
    ]
    return "\n".join(parts)
