"""Autocad & AutoLISP Practices - Görsel Sahne ve Diyagram Modülü."""


def svg_header(width=1560, height=780, title=""):
    return (
        f'<svg viewBox="0 0 {width} {height}" width="100%" '
        f'xmlns="http://www.w3.org/2000/svg" '
        f'style="background:#f8fafc;border:1.5px solid #cbd5e1;border-radius:14px;'
        f'font-family:Inter,Arial,sans-serif;max-width:100%;height:auto;display:block;">'
        f"<defs>"
        f'<pattern id="cadGrid" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<path d="M 24 0 L 0 0 0 24" fill="none" stroke="#e2e8f0" stroke-width="0.9"/>'
        f"</pattern>"
        f'<marker id="arrowBlue" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="#1d4ed8"/>'
        f"</marker>"
        f'<marker id="arrowRose" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="#be123c"/>'
        f"</marker>"
        f"</defs>"
        f'<rect width="{width}" height="{height}" fill="url(#cadGrid)"/>'
        f'<rect x="18" y="16" width="{width - 36}" height="52" rx="10" fill="#0f172a"/>'
        f'<text x="34" y="49" font-size="22" font-weight="700" fill="#f8fafc">{title}</text>'
    )


def svg_footer():
    return "</svg>"


def build_command_svg(cmd_key):
    key = (cmd_key or "LINE").upper()
    if key == "LINE":
        return (
            svg_header(1560, 780, "LINE (L) — Doğru ve Koordinat / Dinamik Giriş Mantığı")
            + '<rect x="54" y="102" width="1452" height="636" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<line x1="150" y1="540" x2="540" y2="540" stroke="#0f172a" stroke-width="5" marker-end="url(#arrowBlue)"/>'
            + '<line x1="540" y1="540" x2="540" y2="270" stroke="#0f172a" stroke-width="5" marker-end="url(#arrowBlue)"/>'
            + '<line x1="540" y1="270" x2="880" y2="270" stroke="#1d4ed8" stroke-width="4" stroke-dasharray="10,8" marker-end="url(#arrowBlue)"/>'
            + '<circle cx="150" cy="540" r="8" fill="#1d4ed8"/>'
            + '<text x="115" y="582" font-size="24" font-weight="700" fill="#0f172a">P1 (0,0)</text>'
            + '<text x="235" y="512" font-size="24" font-weight="700" fill="#1d4ed8">@100,0 (Ortho Açık)</text>'
            + '<text x="565" y="410" font-size="24" font-weight="700" fill="#1d4ed8">@0,60 (Yukarı)</text>'
            + '<text x="565" y="238" font-size="24" font-weight="700" fill="#be123c">Dinamik Giriş: @80&lt;0 veya C (Kapat)</text>'
            + svg_footer()
        )
    if key == "CIRCLE":
        return (
            svg_header(1560, 780, "CIRCLE (C) — Merkez, Yarıçap (R), Çap (Ø) ve Teğet (Ttr)")
            + '<rect x="54" y="102" width="1452" height="636" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<circle cx="420" cy="390" r="165" fill="none" stroke="#0f172a" stroke-width="5"/>'
            + '<line x1="420" y1="390" x2="585" y2="390" stroke="#1d4ed8" stroke-width="4" marker-end="url(#arrowBlue)"/>'
            + '<circle cx="420" cy="390" r="8" fill="#be123c"/>'
            + '<text x="275" y="605" font-size="24" font-weight="700" fill="#0f172a">Merkez + R veya D (Çap)</text>'
            + '<line x1="840" y1="225" x2="1360" y2="225" stroke="#334155" stroke-width="4"/>'
            + '<line x1="840" y1="555" x2="1360" y2="555" stroke="#334155" stroke-width="4"/>'
            + '<circle cx="1100" cy="390" r="165" fill="#dbeafe" fill-opacity="0.45" stroke="#1d4ed8" stroke-width="5"/>'
            + '<text x="955" y="398" font-size="24" font-weight="700" fill="#1e3a8a">Ttr: İki çizgiye teğet</text>'
            + svg_footer()
        )
    if key == "ARC":
        return (
            svg_header(1560, 780, "ARC (A) — Saat Tersi Yön ve Kapı Kanadı Yayı")
            + '<rect x="54" y="102" width="1452" height="636" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<path d="M 230 560 A 290 290 0 0 1 520 270" fill="none" stroke="#be123c" stroke-width="6" marker-end="url(#arrowRose)"/>'
            + '<line x1="230" y1="560" x2="230" y2="270" stroke="#0f172a" stroke-width="5"/>'
            + '<line x1="230" y1="560" x2="520" y2="560" stroke="#64748b" stroke-width="3.5" stroke-dasharray="9,7"/>'
            + '<circle cx="230" cy="560" r="9" fill="#be123c"/>'
            + '<text x="125" y="605" font-size="24" font-weight="700" fill="#0f172a">Merkez (Menteşe)</text>'
            + '<text x="610" y="295" font-size="25" font-weight="700" fill="#be123c">Başlangıç → Bitiş (Saat Tersi)</text>'
            + '<text x="610" y="345" font-size="22" fill="#334155">Kapı kanadında menteşe noktası Merkez seçilir;</text>'
            + '<text x="610" y="382" font-size="22" fill="#334155">yay ters yöne açılırsa nokta sırası değiştirilir</text>'
            + '<text x="610" y="419" font-size="22" fill="#334155">veya ROTATE ile çevrilir.</text>'
            + svg_footer()
        )
    if key == "ELLIPSE":
        return (
            svg_header(1560, 780, "ELLIPSE (EL) — Büyük ve Küçük Eksen / Eliptik Yay")
            + '<rect x="54" y="102" width="1452" height="636" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<ellipse cx="470" cy="390" rx="285" ry="145" fill="none" stroke="#0f172a" stroke-width="5"/>'
            + '<line x1="185" y1="390" x2="755" y2="390" stroke="#1d4ed8" stroke-width="3.5" stroke-dasharray="10,7"/>'
            + '<line x1="470" y1="245" x2="470" y2="535" stroke="#be123c" stroke-width="3.5" stroke-dasharray="10,7"/>'
            + '<text x="315" y="582" font-size="24" font-weight="700" fill="#0f172a">Merkezden yarım eksenler</text>'
            + '<path d="M 920 490 A 255 135 0 0 1 1175 245" fill="none" stroke="#be123c" stroke-width="6"/>'
            + '<text x="900" y="582" font-size="24" font-weight="700" fill="#be123c">Arc: Başlangıç ve bitiş açısı</text>'
            + svg_footer()
        )
    if key == "RECTANGLE":
        return (
            svg_header(1560, 780, "RECTANGLE (REC) — Ölçü, Pah (Chamfer) ve Köşe Yuvarlatma (Fillet)")
            + '<rect x="54" y="102" width="1452" height="636" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<rect x="130" y="235" width="360" height="240" fill="none" stroke="#0f172a" stroke-width="5"/>'
            + '<text x="165" y="522" font-size="23" font-weight="700" fill="#0f172a">Düz / Dimensions (D)</text>'
            + '<polygon points="580,280 625,235 855,235 900,280 900,430 855,475 625,475 580,430" fill="none" stroke="#1d4ed8" stroke-width="5"/>'
            + '<text x="635" y="522" font-size="23" font-weight="700" fill="#1d4ed8">Chamfer (C) Pah</text>'
            + '<rect x="1000" y="235" width="360" height="240" rx="48" ry="48" fill="none" stroke="#be123c" stroke-width="5"/>'
            + '<text x="1055" y="522" font-size="23" font-weight="700" fill="#be123c">Fillet (F) Yuvarlatma</text>'
            + '<text x="130" y="655" font-size="22" fill="#475569">Not: Pah/yuvarlatma/kalınlık ayarları kaldığı yerde kalır; işiniz bitince değeri 0 yapın.</text>'
            + svg_footer()
        )
    if key == "POLYGON":
        return (
            svg_header(1560, 780, "POLYGON (POL) — İç (Inscribed), Dış (Circumscribed) ve Kenar (Edge)")
            + '<rect x="54" y="102" width="1452" height="636" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<circle cx="320" cy="380" r="155" fill="none" stroke="#94a3b8" stroke-width="3" stroke-dasharray="8,8"/>'
            + '<polygon points="475,380 397,514 242,514 165,380 242,246 397,246" fill="none" stroke="#1d4ed8" stroke-width="5"/>'
            + '<text x="235" y="582" font-size="23" font-weight="700" fill="#1d4ed8">İç (Inscribed)</text>'
            + '<circle cx="740" cy="380" r="135" fill="none" stroke="#94a3b8" stroke-width="3" stroke-dasharray="8,8"/>'
            + '<polygon points="895,380 817,514 662,514 585,380 662,246 817,246" fill="none" stroke="#be123c" stroke-width="5"/>'
            + '<text x="615" y="582" font-size="23" font-weight="700" fill="#be123c">Dış (Anahtar Ağzı)</text>'
            + '<text x="1030" y="340" font-size="25" font-weight="700" fill="#0f172a">Edge (E):</text>'
            + '<text x="1030" y="385" font-size="22" fill="#334155">Kenar sayısı ve tek bir</text>'
            + '<text x="1030" y="422" font-size="22" fill="#334155">kenar boyu verilir.</text>'
            + svg_footer()
        )
    if key in ("PLINE", "JOIN", "PEDIT"):
        return (
            svg_header(1560, 780, "PLINE / JOIN / PEDIT — Tek Parça Birleşik Çizgi ve Kalınlık")
            + '<rect x="54" y="102" width="1452" height="636" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<line x1="150" y1="470" x2="390" y2="470" stroke="#0f172a" stroke-width="5"/>'
            + '<line x1="390" y1="470" x2="390" y2="290" stroke="#0f172a" stroke-width="5"/>'
            + '<path d="M 390 290 A 105 105 0 0 1 600 290" fill="none" stroke="#0f172a" stroke-width="5"/>'
            + '<text x="150" y="555" font-size="23" font-weight="700" fill="#334155">Ayrı parçalar → JOIN / PEDIT</text>'
            + '<line x1="820" y1="380" x2="1285" y2="380" stroke="#1d4ed8" stroke-width="26" stroke-linecap="butt"/>'
            + '<polygon points="1285,342 1390,380 1285,418" fill="#1d4ed8"/>'
            + '<text x="820" y="555" font-size="23" font-weight="700" fill="#1d4ed8">Tek Polyline + Width / FILL</text>'
            + svg_footer()
        )
    if key in ("ARRAYRECT", "ARRAYPOLAR", "ARRAYPATH"):
        return (
            svg_header(1560, 780, "ARRAY — Dikdörtgensel, Dairesel ve Yol Boyunca Çoğaltma")
            + '<rect x="54" y="102" width="1452" height="636" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<rect x="140" y="240" width="72" height="72" fill="#dbeafe" stroke="#1d4ed8" stroke-width="4"/>'
            + '<rect x="252" y="240" width="72" height="72" fill="#dbeafe" stroke="#1d4ed8" stroke-width="4"/>'
            + '<rect x="140" y="348" width="72" height="72" fill="#dbeafe" stroke="#1d4ed8" stroke-width="4"/>'
            + '<rect x="252" y="348" width="72" height="72" fill="#dbeafe" stroke="#1d4ed8" stroke-width="4"/>'
            + '<text x="140" y="510" font-size="23" font-weight="700" fill="#1d4ed8">ARRAYRECT</text>'
            + '<circle cx="735" cy="360" r="126" fill="none" stroke="#94a3b8" stroke-width="3" stroke-dasharray="8,8"/>'
            + '<circle cx="735" cy="234" r="16" fill="#be123c"/><circle cx="861" cy="360" r="16" fill="#be123c"/>'
            + '<circle cx="735" cy="486" r="16" fill="#be123c"/><circle cx="609" cy="360" r="16" fill="#be123c"/>'
            + '<text x="630" y="555" font-size="23" font-weight="700" fill="#be123c">ARRAYPOLAR</text>'
            + '<path d="M 1005 465 Q 1185 195 1395 435" fill="none" stroke="#0f172a" stroke-width="4.5"/>'
            + '<circle cx="1065" cy="396" r="14" fill="#0f172a"/><circle cx="1185" cy="294" r="14" fill="#0f172a"/><circle cx="1314" cy="354" r="14" fill="#0f172a"/>'
            + '<text x="1065" y="555" font-size="23" font-weight="700" fill="#0f172a">ARRAYPATH</text>'
            + svg_footer()
        )
    return (
        svg_header(1560, 780, f"{key} — Hassas ve Kontrollü Çizim / Düzenleme")
        + '<rect x="54" y="102" width="1452" height="636" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
        + '<rect x="130" y="210" width="555" height="340" rx="14" fill="#eff6ff" stroke="#1d4ed8" stroke-width="4"/>'
        + '<text x="175" y="285" font-size="28" font-weight="700" fill="#1e3a8a">1. Hedef veya Seçim</text>'
        + '<text x="175" y="345" font-size="23" fill="#334155">Nesneyi, sınırı veya kenetlenme</text>'
        + '<text x="175" y="388" font-size="23" fill="#334155">noktasını (OSNAP) doğru seçin.</text>'
        + '<line x1="715" y1="380" x2="845" y2="380" stroke="#1d4ed8" stroke-width="6" marker-end="url(#arrowBlue)"/>'
        + '<rect x="875" y="210" width="555" height="340" rx="14" fill="#fff1f2" stroke="#be123c" stroke-width="4"/>'
        + '<text x="920" y="285" font-size="28" font-weight="700" fill="#9f1239">2. Ölçü / Yön / Temizlik</text>'
        + '<text x="920" y="345" font-size="23" fill="#334155">Değeri girin, Enter basın ve</text>'
        + '<text x="920" y="388" font-size="23" fill="#334155">fazla/açık çizgileri kontrol edin.</text>'
        + svg_footer()
    )


def build_practice_step_svg(practice_key, step_index):
    steps_count = 4
    idx = max(0, min(step_index, steps_count - 1))

    if practice_key == "turk_bayragi":
        parts = [
            svg_header(1560, 840, f"Türk Bayrağı (2893 Kanun, G=150, L=225) — Adım {idx + 1}/4"),
            '<rect x="54" y="102" width="1452" height="670" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>',
            '<rect x="210" y="165" width="1080" height="525" fill="#dc2626" stroke="#0f172a" stroke-width="5"/>',
            '<line x1="246" y1="165" x2="246" y2="690" stroke="#ffffff" stroke-width="4" stroke-dasharray="12,9"/>',
            '<line x1="210" y1="427.5" x2="1290" y2="427.5" stroke="#ffffff" stroke-width="3.5" stroke-dasharray="18,12"/>',
        ]
        if idx >= 1:
            parts.append('<circle cx="570" cy="427.5" r="132" fill="#ffffff"/>')
            parts.append('<circle cx="612" cy="427.5" r="105" fill="#dc2626"/>')
        if idx >= 2:
            parts.append('<circle cx="954" cy="427.5" r="66" fill="none" stroke="#fde047" stroke-width="3.5" stroke-dasharray="9,9"/>')
        if idx >= 3:
            parts.append(
                '<polygon points="1017,427.5 972,442.2 972,487.5 944.4,450.6 900.6,465.3 '
                '927.6,427.5 900.6,389.7 944.4,404.4 972,367.5 972,412.8" fill="#ffffff"/>'
            )
        parts.append('<text x="210" y="742" font-size="22" font-weight="700" fill="#0f172a">B=0.5G, C=0.0625G, D=0.4G, E=G/3, F=0.25G, L=1.5G, M=G/30</text>')
        parts.append(svg_footer())
        return "".join(parts)

    if practice_key == "sekizgen_yildiz":
        parts = [
            svg_header(1560, 840, f"Sekizgen Yıldız (R35 / R91, Öteleme 5) — Adım {idx + 1}/4"),
            '<rect x="54" y="102" width="1452" height="670" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>',
            '<circle cx="780" cy="405" r="276" fill="none" stroke="#64748b" stroke-width="4" stroke-dasharray="12,12"/>',
            '<circle cx="780" cy="405" r="114" fill="none" stroke="#1d4ed8" stroke-width="4" stroke-dasharray="12,12"/>',
        ]
        if idx >= 1:
            parts.append('<polygon points="1056,405 975,600 780,681 585,600 504,405 585,210 780,129 975,210" fill="none" stroke="#0f172a" stroke-width="5"/>')
            parts.append('<polygon points="894,405 861,486 780,519 699,486 666,405 699,324 780,291 861,324" fill="none" stroke="#1d4ed8" stroke-width="5"/>')
        if idx >= 2:
            parts.append('<polygon points="780,129 840,345 1056,405 840,465 780,681 720,465 504,405 720,345" fill="none" stroke="#be123c" stroke-width="6"/>')
        if idx >= 3:
            parts.append('<polygon points="780,171 822,363 1014,405 822,447 780,639 738,447 546,405 738,363" fill="#dbeafe" fill-opacity="0.45" stroke="#1e3a8a" stroke-width="5"/>')
        parts.append('<text x="140" y="742" font-size="22" font-weight="700" fill="#0f172a">İç sekizgende 1 köşe atlayarak birleştirme → EXTEND → TRIM → BOUNDARY + OFFSET</text>')
        parts.append(svg_footer())
        return "".join(parts)

    if practice_key == "ongen_yildiz":
        parts = [
            svg_header(1560, 840, f"Ongen Yıldız (R34 / R89) — Adım {idx + 1}/4"),
            '<rect x="54" y="102" width="1452" height="670" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>',
            '<circle cx="780" cy="405" r="270" fill="none" stroke="#64748b" stroke-width="4" stroke-dasharray="12,12"/>',
            '<circle cx="780" cy="405" r="108" fill="none" stroke="#be123c" stroke-width="4" stroke-dasharray="12,12"/>',
        ]
        if idx >= 1:
            parts.append('<polygon points="1050,405 999,564 864,663 696,663 561,564 510,405 561,246 696,147 864,147 999,246" fill="none" stroke="#0f172a" stroke-width="5"/>')
        if idx >= 2:
            parts.append('<polygon points="780,135 831,324 1035,321 873,444 936,639 780,525 624,639 687,444 525,321 729,324" fill="none" stroke="#1d4ed8" stroke-width="6"/>')
        if idx >= 3:
            parts.append('<polygon points="780,174 819,345 990,345 852,447 903,609 780,510 657,609 708,447 570,345 741,345" fill="#fef3c7" fill-opacity="0.55" stroke="#be123c" stroke-width="5"/>')
        parts.append('<text x="210" y="742" font-size="22" font-weight="700" fill="#0f172a">İç ongende 2 köşe atlayarak birleştirme → EXTEND → TRIM temizliği</text>')
        parts.append(svg_footer())
        return "".join(parts)

    parts = [
        svg_header(1560, 840, f"Uygulama Sahnesi ({practice_key}) — Adım {idx + 1}/4"),
        '<rect x="54" y="102" width="1452" height="670" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>',
        '<line x1="270" y1="405" x2="1290" y2="405" stroke="#94a3b8" stroke-width="3.5" stroke-dasharray="18,12"/>',
        '<line x1="780" y1="135" x2="780" y2="675" stroke="#94a3b8" stroke-width="3.5" stroke-dasharray="18,12"/>',
    ]
    if idx >= 1:
        parts.append('<rect x="390" y="225" width="780" height="360" rx="42" fill="none" stroke="#0f172a" stroke-width="6"/>')
    if idx >= 2:
        parts.append('<circle cx="555" cy="405" r="72" fill="none" stroke="#1d4ed8" stroke-width="6"/>')
        parts.append('<circle cx="1005" cy="405" r="72" fill="none" stroke="#1d4ed8" stroke-width="6"/>')
    if idx >= 3:
        parts.append('<ellipse cx="780" cy="405" rx="126" ry="66" fill="#dbeafe" fill-opacity="0.45" stroke="#be123c" stroke-width="6"/>')
    parts.append('<text x="270" y="742" font-size="22" font-weight="700" fill="#0f172a">Eksenler → Ana kontur → Delik/yay/elips → TRIM / HATCH</text>')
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
