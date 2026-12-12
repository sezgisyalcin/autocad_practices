"""SVG görsel üretici — cad_visuals.py."""


def svg_header(width: int = 760, height: int = 290) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="100%" height="auto" role="img">'
    )


def svg_footer() -> str:
    return "</svg>"


def build_command_svg(cmd_key: str) -> str:
    """Seçilen AutoCAD komutu için temel görsel anlatım üretir."""
    key = (cmd_key or "LINE").upper()
    return "\n".join([
        svg_header(760, 240),
        '<rect x="0" y="0" width="760" height="240" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>',
        f'<text x="24" y="34" fill="#0f172a" font-family="sans-serif" font-size="16" font-weight="bold">AUTOCAD KOMUT ŞEMASI — {key}</text>',
        '<line x1="60" y1="130" x2="320" y2="130" stroke="#1d4ed8" stroke-width="4"/>',
        '<circle cx="60" cy="130" r="6" fill="#0f172a"/>',
        '<circle cx="320" cy="130" r="6" fill="#1d4ed8"/>',
        '<circle cx="540" cy="130" r="65" fill="none" stroke="#0f766e" stroke-width="3.5" stroke-dasharray="8 5"/>',
        '<circle cx="540" cy="130" r="4" fill="#0f766e"/>',
        f'<text x="24" y="210" fill="#475569" font-family="sans-serif" font-size="13">{key} komutu için nokta, mesafe ve yön mantığı.</text>',
        svg_footer(),
    ])


def build_practice_step_svg(practice_key: str, step_index: int) -> str:
    """Uygulama adımları için görsel üretir."""
    step_no = (step_index or 0) + 1
    return "\n".join([
        svg_header(760, 260),
        '<rect x="0" y="0" width="760" height="260" rx="14" fill="#eff6ff" stroke="#93c5fd" stroke-width="2"/>',
        f'<text x="24" y="36" fill="#1e3a8a" font-family="sans-serif" font-size="16" font-weight="bold">{practice_key.upper()} — ADIM {step_no} / 4</text>',
        '<rect x="80" y="65" width="600" height="150" rx="10" fill="#ffffff" stroke="#1d4ed8" stroke-width="2"/>',
        f'<text x="105" y="145" fill="#0f172a" font-family="sans-serif" font-size="14">Adım {step_no} uygulama görünümü ve referans eksenleri.</text>',
        svg_footer(),
    ])


def build_lisp_svg(cmd_key: str) -> str:
    """Her komut için AutoLISP mantığını ve kullanım adımlarını gösteren SVG diyagramı üretir."""
    key = (cmd_key or "LINE").upper()
    lisp_samples = {
        "LINE": ("(command \"_.LINE\" p1 p2 \"\")", "(polar p1 aci mesafe)", "İki nokta arasına doğru çizer; polar ile açı-mesafeden yeni nokta üretir."),
        "CIRCLE": ("(command \"_.CIRCLE\" merkez yaricap)", "(/ cap 2.0)", "Merkez ve yarıçap ile çember açar; çap verildiyse ikiye böler."),
        "ARC": ("(command \"_.ARC\" \"_C\" merkez bas bitis)", "(polar m aci r)", "Yay yönünde saat tersi kuralına ve nokta sırasına dikkat eder."),
        "ELLIPSE": ("(command \"_.ELLIPSE\" \"_C\" m ucnokta yari2)", "(list x y 0.0)", "Merkezden elips kurarken eksen yarı/tam ölçülerine göre nokta verir."),
        "RECTANGLE": ("(command \"_.RECTANG\" p1 p2)", "(setvar \"FILLETRAD\" 0.0)", "Dikdörtgen öncesi FILLETRAD ve CHAMFERA/B ayarlarının sıfır olduğundan emin olur."),
        "POLYGON": ("(command \"_.POLYGON\" n m \"_I\" r)", "(polar m ang r)", "Çokgen kenar sayısı ve I/C (iç/dış) seçeneğiyle çokgen veya yıldız iskeleti kurar."),
        "PLINE": ("(command \"_.PLINE\" p1 p2 p3 \"_C\")", "(setvar \"FILLMODE\" 1)", "Birleşik çizgiyi (Polyline) noktalarla çizer ve _C ile kapatır."),
        "JOIN": ("(command \"_.JOIN\" ss \"\")", "(ssget)", "Uç uca veya aynı hizadaki parçaları tek bütün nesneye birleştirir."),
        "PEDIT": ("(command \"_.PEDIT\" ent \"_J\" ss \"\" \"_X\")", "(entlast)", "Seçilen nesneyi Polyline'a çevirir, birleştirir veya kalınlık verir."),
        "ARRAYRECT": ("(command \"_.ARRAYRECT\" ss \"\" \"_C\" col \"_R\" row dist)", "(list x y 0.0)", "Satır ve sütun düzeninde ızgara çoğaltması yapar."),
        "ARRAYPOLAR": ("(command \"_.ARRAYPOLAR\" ss \"\" m \"_I\" adet \"_F\" aci)", "(* pi 0.5)", "Merkez etrafında adet ve dolgu açısına göre dairesel dizi oluşturur."),
        "ARRAYPATH": ("(command \"_.ARRAYPATH\" ss \"\" yol)", "(polar p ang d)", "Yol çizgisi boyunca sıralı ve teğet yönlü çoğaltma mantığını gösterir."),
        "SELECT": ("(ssget \"_X\")", "(ssget)", "Seçim kümelerini filtreli veya etkileşimli olarak toplar."),
        "ERASE": ("(command \"_.ERASE\" ss \"\")", "(ssadd)", "Geçici yardımcı çizgileri veya hatalı nesneleri seçim kümesinden siler."),
        "UNDO": ("(command \"_.UNDO\" \"_Group\")", "(command \"_.UNDO\" \"_End\")", "Komut adımlarını tek blokta toplayıp güvenli geri alma sağlar."),
        "OFFSET": ("(command \"_.OFFSET\" mesafe nesne nokta \"\")", "(polar p ang off)", "Duvar kalınlığı veya sınır için paralel öteleme kopyası üretir."),
        "TRIM": ("(command \"_.TRIM\" kesiciler \"\" budanacak \"\")", "(inters p1 p2 p3 p4)", "Kesişen fazla çizgileri temizler; kesişim noktalarını hesaplar."),
        "EXTEND": ("(command \"_.EXTEND\" sinir \"\" uzatilacak \"\")", "(inters p1 p2 p3 p4)", "Eksik çizgileri hedef sınıra veya kesişim noktasına uzatır."),
        "FILLET": ("(setvar \"FILLETRAD\" r)", "(command \"_.FILLET\" e1 e2)", "Köşeleri verilen yarıçapta yuvarlatır veya 0 ile keskin birleştirir."),
        "CHAMFER": ("(setvar \"CHAMFERA\" d1)", "(command \"_.CHAMFER\" e1 e2)", "Köşelere pah kırar; işlem sonrası mesafeleri kontrol eder."),
        "HATCH": ("(command \"_.HATCH\" \"_P\" \"SOLID\" \"\" \"\" sinir \"\")", "(entlast)", "Kapalı sınırı düz renk veya desen taramayla doldurur."),
        "LAYER": ("(command \"_.LAYER\" \"_M\" \"DUVAR\" \"_C\" \"7\" \"\" \"\")", "(tblsearch \"LAYER\" \"DUVAR\")", "Katmanı oluşturur, aktif yapar ve renk/çizgi düzenini kurar."),
        "OSNAP": ("(setq old_os (getvar \"OSMODE\"))", "(setvar \"OSMODE\" old_os)", "Mevcut OSNAP modunu saklayıp işlem sonunda geri yükler."),
        "BLOCK": ("(command \"_.INSERT\" blok p1 sx sy rot)", "(tblsearch \"BLOCK\" blok)", "Tanımlı bloğu taban noktası, ölçek ve açıyla çizime ekler."),
        "DIM": ("(command \"_.DIMLINEAR\" p1 p2 konum)", "(list x y 0.0)", "İki nokta arasındaki yatay/düşey ölçüyü çizime yerleştirir."),
    }
    line1, line2, desc = lisp_samples.get(
        key,
        (f"(command \"_.{key}\" ...)", "(polar p1 aci mesafe)", f"{key} komutunun AutoLISP ile çağrılması ve nokta üretimi."),
    )
    parts = [
        svg_header(760, 290),
        '<rect x="0" y="0" width="760" height="290" rx="14" fill="#0
