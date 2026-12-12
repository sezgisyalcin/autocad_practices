"""Autocad & AutoLISP Practices - Görsel Sahne ve Diyagram Modülü."""


def svg_header(width=1560, height=840, title=""):
    return (
        f'<svg viewBox="0 0 {width} {height}" width="100%" '
        f'xmlns="http://www.w3.org/2000/svg" '
        f'style="background:#f8fafc;border:1.5px solid #cbd5e1;border-radius:14px;font-family:Inter,Arial,sans-serif;max-width:100%;height:auto;display:block;">'
        f"<defs>"
        f'<pattern id="cadGrid" width="20" height="20" patternUnits="userSpaceOnUse">'
        f'<path d="M 20 0 L 0 0 0 20" fill="none" stroke="#e2e8f0" stroke-width="0.7"/>'
        f"</pattern>"
        f'<marker id="arrowBlue" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="#1d4ed8"/>'
        f"</marker>"
        f'<marker id="arrowRose" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="#be123c"/>'
        f"</marker>"
        f"</defs>"
        f'<rect width="{width}" height="{height}" fill="url(#cadGrid)"/>'
        f'<text x="14" y="22" font-size="36" font-weight="700" fill="#0f172a">{title}</text>'
    )


def svg_footer():
    return "</svg>"


def build_command_svg(cmd_key):
    key = (cmd_key or "LINE").upper()
    if key == "LINE":
        return (
            svg_header(1560, 720, "LINE (L) — Doğru ve Koordinat / Dinamik Giriş Mantığı")
            + '<line x1="60" y1="175" x2="220" y2="175" stroke="#0f172a" stroke-width="2.5" marker-end="url(#arrowBlue)"/>'
            + '<line x1="220" y1="175" x2="220" y2="75" stroke="#0f172a" stroke-width="2.5" marker-end="url(#arrowBlue)"/>'
            + '<line x1="220" y1="75" x2="360" y2="75" stroke="#1d4ed8" stroke-width="2" stroke-dasharray="5,4" marker-end="url(#arrowBlue)"/>'
            + '<circle cx="60" cy="175" r="4" fill="#1d4ed8"/>'
            + '<text x="52" y="195" font-size="33" fill="#0f172a">P1 (0,0)</text>'
            + '<text x="120" y="165" font-size="33" fill="#1d4ed8">@100,0 (Ortho Açık)</text>'
            + '<text x="230" y="130" font-size="33" fill="#1d4ed8">@0,60 (Yukarı)</text>'
            + '<text x="235" y="62" font-size="33" fill="#be123c">Dinamik Giriş: @80&lt;0 veya C (Kapat)</text>'
            + svg_footer()
        )
    if key == "CIRCLE":
        return (
            svg_header(1560, 720, "CIRCLE (C) — Merkez, Yarıçap (R), Çap (Ø) ve Teğet (Ttr)")
            + '<circle cx="145" cy="125" r="55" fill="none" stroke="#0f172a" stroke-width="2.2"/>'
            + '<line x1="145" y1="125" x2="200" y2="125" stroke="#1d4ed8" stroke-width="2" marker-end="url(#arrowBlue)"/>'
            + '<circle cx="145" cy="125" r="3" fill="#be123c"/>'
            + '<text x="115" y="196" font-size="33" fill="#0f172a">Merkez + R veya D (Çap)</text>'
            + '<line x1="290" y1="65" x2="465" y2="65" stroke="#334155" stroke-width="1.8"/>'
            + '<line x1="290" y1="175" x2="465" y2="175" stroke="#334155" stroke-width="1.8"/>'
            + '<circle cx="377" cy="120" r="55" fill="#dbeafe" fill-opacity="0.45" stroke="#1d4ed8" stroke-width="2.2"/>'
            + '<text x="315" y="124" font-size="33" font-weight="600" fill="#1e3a8a">Ttr: İki çizgiye teğet</text>'
            + svg_footer()
        )
    if key == "ARC":
        return (
            svg_header(1560, 720, "ARC (A) — Saat Tersi Yön ve Kapı Kanadı Yayı")
            + '<path d="M 90 175 A 95 95 0 0 1 185 80" fill="none" stroke="#be123c" stroke-width="2.5" marker-end="url(#arrowRose)"/>'
            + '<line x1="90" y1="175" x2="90" y2="80" stroke="#0f172a" stroke-width="2.2"/>'
            + '<line x1="90" y1="175" x2="185" y2="175" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,4"/>'
            + '<circle cx="90" cy="175" r="4" fill="#be123c"/>'
            + '<text x="45" y="195" font-size="33" fill="#0f172a">Merkez (Menteşe)</text>'
            + '<text x="200" y="95" font-size="33" fill="#be123c">Başlangıç → Bitiş (Saat Tersi)</text>'
            + '<text x="200" y="115" font-size="33" fill="#334155">Kapı kanadında menteşe noktası</text>'
            + '<text x="200" y="132" font-size="33" fill="#334155">Merkez seçilir; yön tersse sıra</text>'
            + '<text x="200" y="149" font-size="33" fill="#334155">değiştirilir veya Rotate uygulanır.</text>'
            + svg_footer()
        )
    if key == "ELLIPSE":
        return (
            svg_header(1560, 720, "ELLIPSE (EL) — Büyük ve Küçük Eksen / Eliptik Yay")
            + '<ellipse cx="165" cy="125" rx="95" ry="48" fill="none" stroke="#0f172a" stroke-width="2.2"/>'
            + '<line x1="70" y1="125" x2="260" y2="125" stroke="#1d4ed8" stroke-width="1.5" stroke-dasharray="5,3"/>'
            + '<line x1="165" y1="77" x2="165" y2="173" stroke="#be123c" stroke-width="1.5" stroke-dasharray="5,3"/>'
            + '<text x="115" y="196" font-size="33" fill="#0f172a">Merkezden yarım eksenler</text>'
            + '<path d="M 310 125 A 85 45 0 0 1 395 80" fill="none" stroke="#be123c" stroke-width="2.6"/>'
            + '<text x="305" y="196" font-size="33" fill="#be123c">Arc: Başlangıç ve bitiş açısı</text>'
            + svg_footer()
        )
    if key == "RECTANGLE":
        return (
            svg_header(1560, 720, "RECTANGLE (REC) — Ölçü, Pah (Chamfer) ve Köşe Yuvarlatma (Fillet)")
            + '<rect x="55" y="65" width="120" height="80" fill="none" stroke="#0f172a" stroke-width="2.2"/>'
            + '<text x="65" y="168" font-size="33" fill="#0f172a">Düz / Dimensions (D)</text>'
            + '<polygon points="215,80 230,65 305,65 320,80 320,130 305,145 230,145 215,130" fill="none" stroke="#1d4ed8" stroke-width="2.2"/>'
            + '<text x="225" y="168" font-size="33" fill="#1d4ed8">Chamfer (C) Pah</text>'
            + '<rect x="355" y="65" width="120" height="80" rx="16" ry="16" fill="none" stroke="#be123c" stroke-width="2.2"/>'
            + '<text x="365" y="168" font-size="33" fill="#be123c">Fillet (F) Yuvarlatma</text>'
            + '<text x="55" y="212" font-size="33" fill="#475569">Not: Pah/yuvarlatma/kalınlık ayarları kaldığı yerde kalır; iş bitince 0 yapın.</text>'
            + svg_footer()
        )
    if key == "POLYGON":
        return (
            svg_header(1560, 720, "POLYGON (POL) — İç (Inscribed), Dış (Circumscribed) ve Kenar (Edge)")
            + '<circle cx="130" cy="120" r="52" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4,4"/>'
            + '<polygon points="182,120 156,165 104,165 78,120 104,75 156,75" fill="none" stroke="#1d4ed8" stroke-width="2.2"/>'
            + '<text x="85" y="195" font-size="33" fill="#1d4ed8">İç (Inscribed)</text>'
            + '<circle cx="285" cy="120" r="45" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4,4"/>'
            + '<polygon points="337,120 311,165 259,165 233,120 259,75 311,75" fill="none" stroke="#be123c" stroke-width="2.2"/>'
            + '<text x="235" y="195" font-size="33" fill="#be123c">Dış (Anahtar Ağzı)</text>'
            + '<text x="368" y="115" font-size="33" fill="#0f172a">Edge (E):</text>'
            + '<text x="368" y="133" font-size="33" fill="#334155">Kenar sayısı +</text>'
            + '<text x="368" y="149" font-size="33" fill="#334155">kenar boyu verilir.</text>'
            + svg_footer()
        )
    if key in ("PLINE", "JOIN", "PEDIT"):
        return (
            svg_header(1560, 720, "PLINE / JOIN / PEDIT — Tek Parça Birleşik Çizgi ve Kalınlık")
            + '<line x1="55" y1="145" x2="135" y2="145" stroke="#0f172a" stroke-width="2.2"/>'
            + '<line x1="135" y1="145" x2="135" y2="85" stroke="#0f172a" stroke-width="2.2"/>'
            + '<path d="M 135 85 A 35 35 0 0 1 205 85" fill="none" stroke="#0f172a" stroke-width="2.2"/>'
            + '<text x="55" y="182" font-size="33" fill="#334155">Ayrı parçalar → JOIN / PEDIT</text>'
            + '<line x1="275" y1="115" x2="430" y2="115" stroke="#1d4ed8" stroke-width="10" stroke-linecap="butt"/>'
            + '<polygon points="430,102 465,115 430,128" fill="#1d4ed8"/>'
            + '<text x="275" y="182" font-size="33" fill="#1d4ed8">Tek Polyline + Width / FILL</text>'
            + svg_footer()
        )
    if key in ("ARRAYRECT", "ARRAYPOLAR", "ARRAYPATH"):
        return (
            svg_header(1560, 720, "ARRAY — Dikdörtgensel, Dairesel ve Yol Boyunca Çoğaltma")
            + '<rect x="55" y="70" width="24" height="24" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8"/>'
            + '<rect x="92" y="70" width="24" height="24" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8"/>'
            + '<rect x="55" y="106" width="24" height="24" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8"/>'
            + '<rect x="92" y="106" width="24" height="24" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8"/>'
            + '<text x="55" y="162" font-size="33" fill="#1d4ed8">ARRAYRECT</text>'
            + '<circle cx="245" cy="110" r="42" fill="none" stroke="#94a3b8" stroke-dasharray="3,3"/>'
            + '<circle cx="245" cy="68" r="6" fill="#be123c"/><circle cx="287" cy="110" r="6" fill="#be123c"/>'
            + '<circle cx="245" cy="152" r="6" fill="#be123c"/><circle cx="203" cy="110" r="6" fill="#be123c"/>'
            + '<text x="208" y="175" font-size="33" fill="#be123c">ARRAYPOLAR</text>'
            + '<path d="M 335 145 Q 395 55 465 135" fill="none" stroke="#0f172a" stroke-width="1.8"/>'
            + '<circle cx="355" cy="122" r="5" fill="#0f172a"/><circle cx="395" cy="88" r="5" fill="#0f172a"/><circle cx="438" cy="108" r="5" fill="#0f172a"/>'
            + '<text x="355" y="175" font-size="33" fill="#0f172a">ARRAYPATH</text>'
            + svg_footer()
        )
    return (
        svg_header(1560, 720, f"{key} — Hassas ve Kontrollü Çizim / Düzenleme")
        + '<rect x="55" y="60" width="185" height="105" rx="8" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.8"/>'
        + '<text x="70" y="92" font-size="36" font-weight="700" fill="#1e3a8a">1. Hedef veya Seçim</text>'
        + '<text x="70" y="114" font-size="33" fill="#334155">Nesneyi veya kenetlenme</text>'
        + '<text x="70" y="131" font-size="33" fill="#334155">noktasını doğru seçin.</text>'
        + '<line x1="252" y1="112" x2="282" y2="112" stroke="#1d4ed8" stroke-width="2" marker-end="url(#arrowBlue)"/>'
        + '<rect x="290" y="60" width="185" height="105" rx="8" fill="#fff1f2" stroke="#be123c" stroke-width="1.8"/>'
        + '<text x="305" y="92" font-size="36" font-weight="700" fill="#9f1239">2. Ölçü / Yön / Temizlik</text>'
        + '<text x="305" y="114" font-size="33" fill="#334155">Değeri girin, Enter basın</text>'
        + '<text x="305" y="131" font-size="33" fill="#334155">ve fazla çizgiyi kontrol edin.</text>'
        + svg_footer()
    )


def build_practice_step_svg(practice_key, step_index):
    steps_count = 4
    idx = max(0, min(step_index, steps_count - 1))

    if practice_key == "turk_bayragi":
        parts = [
            svg_header(1560, 840, f"Türk Bayrağı (2893 Kanun, G=150, L=225) — Adım {idx + 1}/4"),
            '<rect x="70" y="55" width="360" height="175" fill="#dc2626" stroke="#0f172a" stroke-width="2"/>',
            '<line x1="82" y1="55" x2="82" y2="230" stroke="#ffffff" stroke-width="1.4" stroke-dasharray="4,3"/>',
            '<line x1="70" y1="142.5" x2="430" y2="142.5" stroke="#ffffff" stroke-width="1.1" stroke-dasharray="6,4"/>',
        ]
        if idx >= 1:
            parts.append('<circle cx="190" cy="142.5" r="44" fill="#ffffff"/>')
            parts.append('<circle cx="204" cy="142.5" r="35" fill="#dc2626"/>')
        if idx >= 2:
            parts.append('<circle cx="318" cy="142.5" r="22" fill="none" stroke="#fde047" stroke-width="1.2" stroke-dasharray="3,3"/>')
        if idx >= 3:
            parts.append(
                '<polygon points="339,142.5 324,147.4 324,162.5 314.8,150.2 300.2,155.1 '
                '309.2,142.5 300.2,129.9 314.8,134.8 324,122.5 324,137.6" fill="#ffffff"/>'
            )
        parts.append('<text x="70" y="252" font-size="33" fill="#0f172a">B=0.5G, C=0.0625G, D=0.4G, E=G/3, F=0.25G, L=1.5G, M=G/30</text>')
        parts.append(svg_footer())
        return "".join(parts)

    if practice_key == "sekizgen_yildiz":
        parts = [
            svg_header(1560, 840, f"Sekizgen Yıldız (R35 / R91, Öteleme 5) — Adım {idx + 1}/4"),
            '<circle cx="260" cy="135" r="92" fill="none" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4,4"/>',
            '<circle cx="260" cy="135" r="38" fill="none" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="4,4"/>',
        ]
        if idx >= 1:
            parts.append('<polygon points="352,135 325,200 260,227 195,200 168,135 195,70 260,43 325,70" fill="none" stroke="#0f172a" stroke-width="1.8"/>')
            parts.append('<polygon points="298,135 287,162 260,173 233,162 222,135 233,108 260,97 287,108" fill="none" stroke="#1d4ed8" stroke-width="1.8"/>')
        if idx >= 2:
            parts.append('<polygon points="260,43 280,115 352,135 280,155 260,227 240,155 168,135 240,115" fill="none" stroke="#be123c" stroke-width="2.2"/>')
        if idx >= 3:
            parts.append('<polygon points="260,57 274,121 338,135 274,149 260,213 246,149 182,135 246,121" fill="#dbeafe" fill-opacity="0.45" stroke="#1e3a8a" stroke-width="1.8"/>')
        parts.append('<text x="70" y="252" font-size="33" fill="#0f172a">İç sekizgende 1 köşe atlayarak birleştirme → EXTEND → TRIM → BOUNDARY + OFFSET</text>')
        parts.append(svg_footer())
        return "".join(parts)

    if practice_key == "ongen_yildiz":
        parts = [
            svg_header(1560, 840, f"Ongen Yıldız (R34 / R89) — Adım {idx + 1}/4"),
            '<circle cx="260" cy="135" r="90" fill="none" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4,4"/>',
            '<circle cx="260" cy="135" r="36" fill="none" stroke="#be123c" stroke-width="1.4" stroke-dasharray="4,4"/>',
        ]
        if idx >= 1:
            parts.append('<polygon points="350,135 333,188 288,221 232,221 187,188 170,135 187,82 232,49 288,49 333,82" fill="none" stroke="#0f172a" stroke-width="1.6"/>')
        if idx >= 2:
            parts.append('<polygon points="260,45 277,108 345,107 291,148 312,213 260,175 208,213 229,148 175,107 243,108" fill="none" stroke="#1d4ed8" stroke-width="2.2"/>')
        if idx >= 3:
            parts.append('<polygon points="260,58 273,115 330,115 284,149 301,203 260,170 219,203 236,149 190,115 247,115" fill="#fef3c7" fill-opacity="0.55" stroke="#be123c" stroke-width="1.8"/>')
        parts.append('<text x="70" y="252" font-size="33" fill="#0f172a">İç ongende 2 köşe atlayarak birleştirme → EXTEND → TRIM temizliği</text>')
        parts.append(svg_footer())
        return "".join(parts)

    parts = [
        svg_header(1560, 840, f"Uygulama Sahnesi ({practice_key}) — Adım {idx + 1}/4"),
        '<line x1="90" y1="135" x2="430" y2="135" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="6,4"/>',
        '<line x1="260" y1="45" x2="260" y2="225" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="6,4"/>',
    ]
    if idx >= 1:
        parts.append('<rect x="130" y="75" width="260" height="120" rx="14" fill="none" stroke="#0f172a" stroke-width="2"/>')
    if idx >= 2:
        parts.append('<circle cx="185" cy="135" r="24" fill="none" stroke="#1d4ed8" stroke-width="2"/>')
        parts.append('<circle cx="335" cy="135" r="24" fill="none" stroke="#1d4ed8" stroke-width="2"/>')
    if idx >= 3:
        parts.append('<ellipse cx="260" cy="135" rx="42" ry="22" fill="#dbeafe" fill-opacity="0.45" stroke="#be123c" stroke-width="2"/>')
    parts.append('<text x="70" y="252" font-size="33" fill="#0f172a">Eksenler → Ana kontur → Delik/yay/elips → TRIM / HATCH</text>')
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
        svg_header(2280, 900),
        '<rect x="0" y="0" width="2280" height="900" rx="28" fill="#0f172a" stroke="#334155" stroke-width="6"/>',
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
