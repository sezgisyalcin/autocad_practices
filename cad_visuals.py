"""Autocad & AutoLISP Practices - Görsel Sahne ve Diyagram Modülü."""


def svg_header(width=1120, height=640, title=""):
    return (
        f'<svg viewBox="0 0 {width} {height}" width="100%" '
        f'xmlns="http://www.w3.org/2000/svg" '
        f'style="background:#f8fafc;border:2px solid #cbd5e1;border-radius:14px;'
        f'font-family:Inter,Arial,sans-serif;max-width:100%;height:auto;display:block;">'
        f"<defs>"
        f'<pattern id="cadGrid" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<path d="M 24 0 L 0 0 0 24" fill="none" stroke="#e2e8f0" stroke-width="1"/>'
        f"</pattern>"
        f'<marker id="arrowBlue" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="#1d4ed8"/>'
        f"</marker>"
        f'<marker id="arrowRose" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="#be123c"/>'
        f"</marker>"
        f"</defs>"
        f'<rect width="{width}" height="{height}" fill="url(#cadGrid)"/>'
        f'<rect x="18" y="16" width="{width - 36}" height="56" rx="10" fill="#0f172a"/>'
        f'<text x="34" y="52" font-size="25" font-weight="700" fill="#f8fafc">{title}</text>'
    )


def svg_footer():
    return "</svg>"


def build_command_svg(cmd_key):
    key = (cmd_key or "LINE").upper()
    if key == "LINE":
        return (
            svg_header(1120, 640, "LINE (L) — Doğru ve Koordinat / Dinamik Giriş")
            + '<rect x="32" y="88" width="1056" height="524" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<line x1="110" y1="445" x2="430" y2="445" stroke="#0f172a" stroke-width="6" marker-end="url(#arrowBlue)"/>'
            + '<line x1="430" y1="445" x2="430" y2="230" stroke="#0f172a" stroke-width="6" marker-end="url(#arrowBlue)"/>'
            + '<line x1="430" y1="230" x2="760" y2="230" stroke="#1d4ed8" stroke-width="5" stroke-dasharray="10,8" marker-end="url(#arrowBlue)"/>'
            + '<circle cx="110" cy="445" r="9" fill="#1d4ed8"/>'
            + '<text x="72" y="488" font-size="28" font-weight="700" fill="#0f172a">P1 (0,0)</text>'
            + '<text x="150" y="415" font-size="28" font-weight="700" fill="#1d4ed8">@100,0 (Ortho Açık)</text>'
            + '<text x="455" y="345" font-size="28" font-weight="700" fill="#1d4ed8">@0,60 (Yukarı)</text>'
            + '<text x="455" y="196" font-size="27" font-weight="700" fill="#be123c">Dinamik Giriş: @80&lt;0 veya C</text>'
            + svg_footer()
        )
    if key == "CIRCLE":
        return (
            svg_header(1120, 640, "CIRCLE (C) — Merkez, R, Çap (Ø) ve Teğet (Ttr)")
            + '<rect x="32" y="88" width="1056" height="524" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<circle cx="295" cy="315" r="140" fill="none" stroke="#0f172a" stroke-width="6"/>'
            + '<line x1="295" y1="315" x2="435" y2="315" stroke="#1d4ed8" stroke-width="5" marker-end="url(#arrowBlue)"/>'
            + '<circle cx="295" cy="315" r="8" fill="#be123c"/>'
            + '<text x="95" y="505" font-size="27" font-weight="700" fill="#0f172a">Merkez + R veya D (Çap)</text>'
            + '<line x1="600" y1="175" x2="1010" y2="175" stroke="#334155" stroke-width="5"/>'
            + '<line x1="600" y1="455" x2="1010" y2="455" stroke="#334155" stroke-width="5"/>'
            + '<circle cx="805" cy="315" r="140" fill="#dbeafe" fill-opacity="0.5" stroke="#1d4ed8" stroke-width="6"/>'
            + '<text x="665" y="324" font-size="26" font-weight="700" fill="#1e3a8a">Ttr: İki çizgiye teğet</text>'
            + svg_footer()
        )
    if key == "ARC":
        return (
            svg_header(1120, 640, "ARC (A) — Saat Tersi Yön ve Kapı Kanadı Yayı")
            + '<rect x="32" y="88" width="1056" height="524" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<path d="M 165 470 A 245 245 0 0 1 410 225" fill="none" stroke="#be123c" stroke-width="6.5" marker-end="url(#arrowRose)"/>'
            + '<line x1="165" y1="470" x2="165" y2="225" stroke="#0f172a" stroke-width="5.5"/>'
            + '<line x1="165" y1="470" x2="410" y2="470" stroke="#64748b" stroke-width="4" stroke-dasharray="8,7"/>'
            + '<circle cx="165" cy="470" r="9" fill="#be123c"/>'
            + '<text x="65" y="512" font-size="26" font-weight="700" fill="#0f172a">Merkez (Menteşe)</text>'
            + '<text x="465" y="235" font-size="29" font-weight="700" fill="#be123c">Başlangıç → Bitiş (Saat Tersi)</text>'
            + '<text x="465" y="285" font-size="25" fill="#334155">Kapı kanadında menteşe Merkez seçilir;</text>'
            + '<text x="465" y="322" font-size="25" fill="#334155">ters yönde açılırsa nokta sırası değişir</text>'
            + '<text x="465" y="359" font-size="25" fill="#334155">veya ROTATE ile döndürülür.</text>'
            + svg_footer()
        )
    if key == "ELLIPSE":
        return (
            svg_header(1120, 640, "ELLIPSE (EL) — Eksenler ve Eliptik Yay")
            + '<rect x="32" y="88" width="1056" height="524" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<ellipse cx="320" cy="315" rx="220" ry="120" fill="none" stroke="#0f172a" stroke-width="6"/>'
            + '<line x1="100" y1="315" x2="540" y2="315" stroke="#1d4ed8" stroke-width="4" stroke-dasharray="9,7"/>'
            + '<line x1="320" y1="195" x2="320" y2="435" stroke="#be123c" stroke-width="4" stroke-dasharray="9,7"/>'
            + '<text x="155" y="485" font-size="26" font-weight="700" fill="#0f172a">Merkezden yarım eksenler</text>'
            + '<path d="M 655 405 A 210 115 0 0 1 865 200" fill="none" stroke="#be123c" stroke-width="6.5"/>'
            + '<text x="635" y="485" font-size="26" font-weight="700" fill="#be123c">Arc: Başlangıç &amp; bitiş açısı</text>'
            + svg_footer()
        )
    if key == "RECTANGLE":
        return (
            svg_header(1120, 640, "RECTANGLE (REC) — Ölçü, Pah ve Yuvarlatma")
            + '<rect x="32" y="88" width="1056" height="524" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<rect x="75" y="195" width="265" height="195" fill="none" stroke="#0f172a" stroke-width="5.5"/>'
            + '<text x="90" y="430" font-size="24" font-weight="700" fill="#0f172a">Düz / Dimensions</text>'
            + '<polygon points="400,230 435,195 625,195 660,230 660,355 625,390 435,390 400,355" fill="none" stroke="#1d4ed8" stroke-width="5.5"/>'
            + '<text x="430" y="430" font-size="24" font-weight="700" fill="#1d4ed8">Chamfer (C) Pah</text>'
            + '<rect x="720" y="195" width="315" height="195" rx="40" ry="40" fill="none" stroke="#be123c" stroke-width="5.5"/>'
            + '<text x="755" y="430" font-size="24" font-weight="700" fill="#be123c">Fillet (F) Yuvarlatma</text>'
            + '<text x="75" y="555" font-size="24" font-weight="600" fill="#334155">Not: Pah/yuvarlatma/kalınlık ayarları kalıcıdır; iş bitince 0 yapın.</text>'
            + svg_footer()
        )
    if key == "POLYGON":
        return (
            svg_header(1120, 640, "POLYGON (POL) — İç, Dış ve Kenar (Edge)")
            + '<rect x="32" y="88" width="1056" height="524" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<circle cx="220" cy="310" r="130" fill="none" stroke="#94a3b8" stroke-width="3.5" stroke-dasharray="8,8"/>'
            + '<polygon points="350,310 285,422 155,422 90,310 155,198 285,198" fill="none" stroke="#1d4ed8" stroke-width="5.5"/>'
            + '<text x="125" y="482" font-size="25" font-weight="700" fill="#1d4ed8">İç (Inscribed)</text>'
            + '<circle cx="535" cy="310" r="115" fill="none" stroke="#94a3b8" stroke-width="3.5" stroke-dasharray="8,8"/>'
            + '<polygon points="665,310 600,422 470,422 405,310 470,198 600,198" fill="none" stroke="#be123c" stroke-width="5.5"/>'
            + '<text x="415" y="482" font-size="25" font-weight="700" fill="#be123c">Dış (Anahtar Ağzı)</text>'
            + '<text x="735" y="265" font-size="28" font-weight="700" fill="#0f172a">Edge (E):</text>'
            + '<text x="735" y="308" font-size="25" fill="#334155">Kenar sayısı ve tek bir</text>'
            + '<text x="735" y="344" font-size="25" fill="#334155">kenar boyu girilir.</text>'
            + svg_footer()
        )
    if key in ("PLINE", "JOIN", "PEDIT"):
        return (
            svg_header(1120, 640, "PLINE / JOIN / PEDIT — Tek Parça Birleşik Çizgi")
            + '<rect x="32" y="88" width="1056" height="524" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<line x1="90" y1="385" x2="280" y2="385" stroke="#0f172a" stroke-width="5.5"/>'
            + '<line x1="280" y1="385" x2="280" y2="235" stroke="#0f172a" stroke-width="5.5"/>'
            + '<path d="M 280 235 A 85 85 0 0 1 450 235" fill="none" stroke="#0f172a" stroke-width="5.5"/>'
            + '<text x="90" y="472" font-size="25" font-weight="700" fill="#334155">Ayrı parçalar → JOIN / PEDIT</text>'
            + '<line x1="585" y1="310" x2="925" y2="310" stroke="#1d4ed8" stroke-width="24" stroke-linecap="butt"/>'
            + '<polygon points="925,275 1015,310 925,345" fill="#1d4ed8"/>'
            + '<text x="585" y="472" font-size="25" font-weight="700" fill="#1d4ed8">Tek Polyline + Width / FILL</text>'
            + svg_footer()
        )
    if key in ("ARRAYRECT", "ARRAYPOLAR", "ARRAYPATH"):
        return (
            svg_header(1120, 640, "ARRAY — Dikdörtgensel, Dairesel ve Yol Çoğaltma")
            + '<rect x="32" y="88" width="1056" height="524" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
            + '<rect x="85" y="195" width="64" height="64" fill="#dbeafe" stroke="#1d4ed8" stroke-width="4.5"/>'
            + '<rect x="185" y="195" width="64" height="64" fill="#dbeafe" stroke="#1d4ed8" stroke-width="4.5"/>'
            + '<rect x="85" y="290" width="64" height="64" fill="#dbeafe" stroke="#1d4ed8" stroke-width="4.5"/>'
            + '<rect x="185" y="290" width="64" height="64" fill="#dbeafe" stroke="#1d4ed8" stroke-width="4.5"/>'
            + '<text x="85" y="438" font-size="25" font-weight="700" fill="#1d4ed8">ARRAYRECT</text>'
            + '<circle cx="520" cy="295" r="108" fill="none" stroke="#94a3b8" stroke-width="3.5" stroke-dasharray="8,8"/>'
            + '<circle cx="520" cy="187" r="14" fill="#be123c"/><circle cx="628" cy="295" r="14" fill="#be123c"/>'
            + '<circle cx="520" cy="403" r="14" fill="#be123c"/><circle cx="412" cy="295" r="14" fill="#be123c"/>'
            + '<text x="430" y="472" font-size="25" font-weight="700" fill="#be123c">ARRAYPOLAR</text>'
            + '<path d="M 730 385 Q 870 160 1025 355" fill="none" stroke="#0f172a" stroke-width="5"/>'
            + '<circle cx="775" cy="326" r="13" fill="#0f172a"/><circle cx="870" cy="242" r="13" fill="#0f172a"/><circle cx="968" cy="294" r="13" fill="#0f172a"/>'
            + '<text x="775" y="472" font-size="25" font-weight="700" fill="#0f172a">ARRAYPATH</text>'
            + svg_footer()
        )
    return (
        svg_header(1120, 640, f"{key} — Kontrollü Çizim / Düzenleme Akışı")
        + '<rect x="32" y="88" width="1056" height="524" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
        + '<rect x="75" y="165" width="420" height="310" rx="14" fill="#eff6ff" stroke="#1d4ed8" stroke-width="4.5"/>'
        + '<text x="105" y="232" font-size="30" font-weight="700" fill="#1e3a8a">1. Hedef veya Seçim</text>'
        + '<text x="105" y="288" font-size="25" fill="#334155">Nesneyi, sınırı veya OSNAP</text>'
        + '<text x="105" y="328" font-size="25" fill="#334155">noktasını doğru seçin.</text>'
        + '<line x1="515" y1="320" x2="605" y2="320" stroke="#1d4ed8" stroke-width="6" marker-end="url(#arrowBlue)"/>'
        + '<rect x="625" y="165" width="420" height="310" rx="14" fill="#fff1f2" stroke="#be123c" stroke-width="4.5"/>'
        + '<text x="655" y="232" font-size="30" font-weight="700" fill="#9f1239">2. Ölçü ve Temizlik</text>'
        + '<text x="655" y="288" font-size="25" fill="#334155">Değeri girip Enter basın;</text>'
        + '<text x="655" y="328" font-size="25" fill="#334155">fazla çizgileri budayın.</text>'
        + svg_footer()
    )


def build_practice_step_svg(practice_key, step_index):
    steps_count = 4
    idx = max(0, min(step_index, steps_count - 1))

    if practice_key == "turk_bayragi":
        parts = [
            svg_header(1120, 660, f"Türk Bayrağı (G=150, L=225) — Adım {idx + 1}/4"),
            '<rect x="32" y="88" width="1056" height="540" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>',
            '<rect x="135" y="138" width="810" height="405" fill="#dc2626" stroke="#0f172a" stroke-width="5"/>',
            '<line x1="162" y1="138" x2="162" y2="543" stroke="#ffffff" stroke-width="4" stroke-dasharray="11,8"/>',
            '<line x1="135" y1="340.5" x2="945" y2="340.5" stroke="#ffffff" stroke-width="3.5" stroke-dasharray="15,10"/>',
        ]
        if idx >= 1:
            parts.append('<circle cx="405" cy="340.5" r="102" fill="#ffffff"/>')
            parts.append('<circle cx="437" cy="340.5" r="81" fill="#dc2626"/>')
        if idx >= 2:
            parts.append('<circle cx="695" cy="340.5" r="51" fill="none" stroke="#fde047" stroke-width="3.5" stroke-dasharray="8,8"/>')
        if idx >= 3:
            parts.append(
                '<polygon points="743,340.5 709,351.8 709,386.8 687.7,358.2 653.8,369.5 '
                '674.7,340.5 653.8,311.5 687.7,322.8 709,294.2 709,329.2" fill="#ffffff"/>'
            )
        parts.append('<text x="135" y="592" font-size="24" font-weight="700" fill="#0f172a">B=0.5G, C=0.0625G, D=0.4G, E=G/3, F=0.25G, L=1.5G, M=G/30</text>')
        parts.append(svg_footer())
        return "".join(parts)

    if practice_key == "sekizgen_yildiz":
        parts = [
            svg_header(1120, 660, f"Sekizgen Yıldız (R35 / R91) — Adım {idx + 1}/4"),
            '<rect x="32" y="88" width="1056" height="540" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>',
            '<circle cx="560" cy="325" r="210" fill="none" stroke="#64748b" stroke-width="4" stroke-dasharray="10,10"/>',
            '<circle cx="560" cy="325" r="88" fill="none" stroke="#1d4ed8" stroke-width="4" stroke-dasharray="10,10"/>',
        ]
        if idx >= 1:
            parts.append('<polygon points="770,325 708,473 560,535 412,473 350,325 412,177 560,115 708,177" fill="none" stroke="#0f172a" stroke-width="5"/>')
            parts.append('<polygon points="648,325 622,387 560,413 498,387 472,325 498,263 560,237 622,263" fill="none" stroke="#1d4ed8" stroke-width="5"/>')
        if idx >= 2:
            parts.append('<polygon points="560,115 606,279 770,325 606,371 560,535 514,371 350,325 514,279" fill="none" stroke="#be123c" stroke-width="6"/>')
        if idx >= 3:
            parts.append('<polygon points="560,147 592,293 738,325 592,357 560,503 528,357 382,325 528,293" fill="#dbeafe" fill-opacity="0.45" stroke="#1e3a8a" stroke-width="5"/>')
        parts.append('<text x="90" y="592" font-size="23" font-weight="700" fill="#0f172a">İç sekizgende 1 köşe atlayarak birleştirme → EXTEND → TRIM → OFFSET</text>')
        parts.append(svg_footer())
        return "".join(parts)

    if practice_key == "ongen_yildiz":
        parts = [
            svg_header(1120, 660, f"Ongen Yıldız (R34 / R89) — Adım {idx + 1}/4"),
            '<rect x="32" y="88" width="1056" height="540" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>',
            '<circle cx="560" cy="325" r="205" fill="none" stroke="#64748b" stroke-width="4" stroke-dasharray="10,10"/>',
            '<circle cx="560" cy="325" r="82" fill="none" stroke="#be123c" stroke-width="4" stroke-dasharray="10,10"/>',
        ]
        if idx >= 1:
            parts.append('<polygon points="765,325 726,446 623,521 497,521 394,446 355,325 394,204 497,129 623,129 726,204" fill="none" stroke="#0f172a" stroke-width="5"/>')
        if idx >= 2:
            parts.append('<polygon points="560,120 599,263 754,261 631,354 679,502 560,415 441,502 489,354 366,261 521,263" fill="none" stroke="#1d4ed8" stroke-width="6"/>')
        if idx >= 3:
            parts.append('<polygon points="560,150 589,280 719,280 614,357 653,480 560,405 467,480 506,357 401,280 531,280" fill="#fef3c7" fill-opacity="0.55" stroke="#be123c" stroke-width="5"/>')
        parts.append('<text x="135" y="592" font-size="24" font-weight="700" fill="#0f172a">İç ongende 2 köşe atlayarak birleştirme → EXTEND → TRIM temizliği</text>')
        parts.append(svg_footer())
        return "".join(parts)

    parts = [
        svg_header(1120, 660, f"Uygulama Sahnesi ({practice_key}) — Adım {idx + 1}/4"),
        '<rect x="32" y="88" width="1056" height="540" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>',
        '<line x1="170" y1="325" x2="950" y2="325" stroke="#94a3b8" stroke-width="3.5" stroke-dasharray="14,10"/>',
        '<line x1="560" y1="120" x2="560" y2="530" stroke="#94a3b8" stroke-width="3.5" stroke-dasharray="14,10"/>',
    ]
    if idx >= 1:
        parts.append('<rect x="260" y="185" width="600" height="280" rx="34" fill="none" stroke="#0f172a" stroke-width="5.5"/>')
    if idx >= 2:
        parts.append('<circle cx="390" cy="325" r="56" fill="none" stroke="#1d4ed8" stroke-width="5.5"/>')
        parts.append('<circle cx="730" cy="325" r="56" fill="none" stroke="#1d4ed8" stroke-width="5.5"/>')
    if idx >= 3:
        parts.append('<ellipse cx="560" cy="325" rx="98" ry="52" fill="#dbeafe" fill-opacity="0.45" stroke="#be123c" stroke-width="5.5"/>')
    parts.append('<text x="170" y="592" font-size="24" font-weight="700" fill="#0f172a">Eksenler → Ana kontur → Delik/yay/elips → TRIM / HATCH</text>')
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
        '<svg viewBox="0 0 1120 600" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#0f172a;border:2.5px solid #334155;border-radius:16px;font-family:Inter,Arial,sans-serif;max-width:100%;height:auto;display:block;">',
        f'<text x="36" y="64" fill="#93c5fd" font-family="monospace" font-size="34" font-weight="bold">AUTOLISP AKISI — {key}</text>',
        '<rect x="36" y="96" width="510" height="185" rx="16" fill="#1e293b" stroke="#3b82f6" stroke-width="3.5"/>',
        '<text x="58" y="145" fill="#60a5fa" font-family="sans-serif" font-size="25" font-weight="bold">1. Komut / Değişken Çağrısı</text>',
        f'<text x="58" y="212" fill="#f8fafc" font-family="monospace" font-size="25">{line1}</text>',
        '<rect x="574" y="96" width="510" height="185" rx="16" fill="#1e293b" stroke="#10b981" stroke-width="3.5"/>',
        '<text x="596" y="145" fill="#34d399" font-family="sans-serif" font-size="25" font-weight="bold">2. Nokta / Ayar Hesabı</text>',
        f'<text x="596" y="212" fill="#f8fafc" font-family="monospace" font-size="25">{line2}</text>',
        '<rect x="36" y="312" width="1048" height="252" rx="16" fill="#1e293b" stroke="#64748b" stroke-width="3.5"/>',
        '<text x="58" y="366" fill="#fbbf24" font-family="sans-serif" font-size="27" font-weight="bold">Yeni Başlayan İçin Ne Yapar?</text>',
        f'<text x="58" y="424" fill="#e2e8f0" font-family="sans-serif" font-size="26">{desc}</text>',
        '<text x="58" y="516" fill="#94a3b8" font-family="sans-serif" font-size="22">İpucu: Her açılan ( parantezin kapanan ) parantezi olmalı; .lsp dosyasını APPLOAD ile yükleyin.</text>',
        svg_footer(),
    ]
    return "\n".join(parts)
