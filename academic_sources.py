"""Akademik Kaynaklar Modülü — Rölöve, AutoCAD ve AutoLISP (İki Sütunlu & Türkçe Çeviri)."""


def _svg_wrap(width, height, title, badge, body_svg, caption):
    return (
        f'<svg viewBox="0 0 {width} {height}" width="100%" '
        f'xmlns="http://www.w3.org/2000/svg" '
        f'style="background:#f8fafc;border:1.5px solid #cbd5e1;border-radius:14px;'
        f'font-family:Inter,Arial,sans-serif;max-width:100%;height:auto;display:block;">'
        f"<defs>"
        f'<pattern id="acadGrid_{width}" width="32" height="32" patternUnits="userSpaceOnUse">'
        f'<path d="M 32 0 L 0 0 0 32" fill="none" stroke="#e2e8f0" stroke-width="1"/>'
        f"</pattern>"
        f'<marker id="acadArrow_{width}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="#1d4ed8"/>'
        f"</marker>"
        f"</defs>"
        f'<rect width="{width}" height="{height}" fill="url(#acadGrid_{width})"/>'
        f'<rect x="24" y="20" width="{width - 48}" height="56" rx="10" fill="#0f172a"/>'
        f'<text x="42" y="55" font-size="22" font-weight="700" fill="#f8fafc">{title}</text>'
        f'<rect x="{width - 330}" y="30" width="286" height="36" rx="8" fill="#1e3a8a"/>'
        f'<text x="{width - 187}" y="53" text-anchor="middle" font-size="14" font-weight="600" fill="#dbeafe">{badge}</text>'
        f"{body_svg}"
        f'<line x1="24" y1="{height - 56}" x2="{width - 24}" y2="{height - 56}" stroke="#cbd5e1" stroke-width="1.5"/>'
        f'<text x="36" y="{height - 23}" font-size="16" font-weight="600" fill="#334155">{caption}</text>'
        f"</svg>"
    )


def build_academic_svg(source_id: str) -> str:
    """Her akademik kaynak için 1560x900 boyutunda (3x+ ölçekli) açıklayıcı SVG şema üretir."""
    w, h = 1560, 900
    if source_id == "tum_measured_survey":
        body = (
            '<rect x="50" y="110" width="700" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
            '<text x="80" y="152" font-size="23" font-weight="700" fill="#0f172a">Bağımsız Ölçüm Düzlemleri ve Deformasyon Kaydı</text>'
            '<line x1="100" y1="250" x2="700" y2="250" stroke="#1d4ed8" stroke-width="3" stroke-dasharray="10,6"/>'
            '<text x="105" y="233" font-size="18" font-weight="700" fill="#1d4ed8">Referans / Ölçüm Eksen Düzlemi (Datum)</text>'
            '<polygon points="130,610 130,305 410,285 660,330 660,610" fill="#eff6ff" stroke="#0f172a" stroke-width="3"/>'
            '<text x="395" y="455" text-anchor="middle" font-size="23" font-weight="700" fill="#0f172a">Mevcut Yapı Konturu (Deforme Duvar/Kot)</text>'
            '<line x1="130" y1="305" x2="660" y2="610" stroke="#be123c" stroke-width="2.5" stroke-dasharray="7,5"/>'
            '<line x1="660" y1="330" x2="130" y2="610" stroke="#be123c" stroke-width="2.5" stroke-dasharray="7,5"/>'
            '<text x="395" y="655" text-anchor="middle" font-size="18" font-weight="700" fill="#be123c">Çapraz Ölçü Ağları (Triangulation) + Kot Farkları</text>'
            '<rect x="780" y="110" width="730" height="680" rx="14" fill="#ffffff" stroke="#1d4ed8" stroke-width="2.5"/>'
            '<text x="810" y="152" font-size="23" font-weight="700" fill="#1e3a8a">Ölçmeden Rölöve Çizimine Doğruluk Akışı</text>'
            '<rect x="815" y="190" width="660" height="145" rx="10" fill="#f1f5f9" stroke="#64748b" stroke-width="2"/>'
            '<text x="840" y="232" font-size="20" font-weight="700" fill="#0f172a">1. Saha Gözlemi ve Sabit Referanslar</text>'
            '<text x="840" y="268" font-size="18" fill="#334155">Şakül/yatay referanslar, çapraz mesafeler ve yükseklik okumaları</text>'
            '<rect x="815" y="365" width="660" height="150" rx="10" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2"/>'
            '<text x="840" y="407" font-size="20" font-weight="700" fill="#1e3a8a">2. Deformasyon ve Sapma Analizi</text>'
            '<text x="840" y="443" font-size="18" fill="#334155">Dik açılı varsayım yerine gerçek geometrinin ve sapmaların belgelenmesi</text>'
            '<rect x="815" y="545" width="660" height="210" rx="10" fill="#fff1f2" stroke="#be123c" stroke-width="2"/>'
            '<text x="840" y="587" font-size="20" font-weight="700" fill="#9f1239">3. Ölçekli Rölöve Planı ve Kesit/Görünüş</text>'
            '<text x="840" y="623" font-size="18" fill="#334155">Ölçek duyarlılığına uygun genelleme (generalization) ve kot/açıklık notları</text>'
            '<text x="840" y="659" font-size="18" fill="#334155">Restorasyon ve müdahale kararlarına güvenilir altlık üretimi</text>'
        )
        return _svg_wrap(
            w,
            h,
            "TUM — MEASURED BUILDING SURVEY (YAPI RÖLÖVESİ MANTIĞI)",
            "Kendi Şemamız • Açık Erişim",
            body,
            "Kaynak: Technical University of Munich (TUM) — Measured Building Survey açık erişim yayını temel alınarak hazırlanmıştır.",
        )

    if source_id == "mit_edinburgh_cad":
        body = (
            '<rect x="45" y="110" width="470" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
            '<text x="72" y="152" font-size="22" font-weight="700" fill="#0f172a">1:1 Ölçek ve Katman Düzeni</text>'
            '<rect x="75" y="185" width="410" height="100" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>'
            '<text x="95" y="224" font-size="19" font-weight="700" fill="#1e3a8a">A-WALL / DUVAR_MEVCUT</text>'
            '<text x="95" y="256" font-size="17" fill="#334155">Gerçek ölçü biriminde (1:1) kapalı polyline</text>'
            '<rect x="75" y="305" width="410" height="100" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>'
            '<text x="95" y="344" font-size="19" font-weight="700" fill="#166534">A-DOOR-WIN / AÇIKLIKLAR</text>'
            '<text x="95" y="376" font-size="17" fill="#334155">Kapı-pencere kanat ve pervaz katmanları</text>'
            '<rect x="75" y="425" width="410" height="100" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>'
            '<text x="95" y="464" font-size="19" font-weight="700" fill="#92400e">A-ANNO-DIMS / KOT &amp; ÖLÇÜ</text>'
            '<text x="95" y="496" font-size="17" fill="#334155">Yazı ve ölçü stillerinin tutarlı hiyerarşisi</text>'
            '<rect x="75" y="545" width="410" height="215" rx="8" fill="#f8fafc" stroke="#475569" stroke-width="2"/>'
            '<text x="95" y="586" font-size="19" font-weight="700" fill="#0f172a">Alan ve Geometri Kontrolü</text>'
            '<text x="95" y="624" font-size="17" fill="#334155">• Kapalı sınır (closed polyline) kontrolü</text>'
            '<text x="95" y="658" font-size="17" fill="#334155">• Çakışan/kırık çizgi temizliği</text>'
            '<rect x="545" y="110" width="470" height="680" rx="14" fill="#ffffff" stroke="#1d4ed8" stroke-width="2.5"/>'
            '<text x="572" y="152" font-size="22" font-weight="700" fill="#1e3a8a">Model Space vs. Paper Space</text>'
            '<rect x="575" y="190" width="410" height="255" rx="10" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2"/>'
            '<text x="598" y="232" font-size="20" font-weight="700" fill="#1e3a8a">Model Space (1:1)</text>'
            '<text x="598" y="272" font-size="18" fill="#334155">Tüm rölöve ve yapı geometrisi</text>'
            '<text x="598" y="306" font-size="18" fill="#334155">gerçek dünya koordinat/ölçüsünde</text>'
            '<text x="598" y="340" font-size="18" fill="#334155">tek bütünlük içinde çizilir.</text>'
            '<rect x="575" y="475" width="410" height="285" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="2"/>'
            '<text x="598" y="517" font-size="20" font-weight="700" fill="#166534">Paper Space / Layout (Pafta)</text>'
            '<text x="598" y="557" font-size="18" fill="#334155">Viewport ölçekleri (1/50, 1/100),</text>'
            '<text x="598" y="591" font-size="18" fill="#334155">antet, pafta çerçevesi ve çıktı</text>'
            '<text x="598" y="625" font-size="18" fill="#334155">standartları burada düzenlenir.</text>'
            '<rect x="1045" y="110" width="470" height="680" rx="14" fill="#ffffff" stroke="#be123c" stroke-width="2.5"/>'
            '<text x="1072" y="152" font-size="22" font-weight="700" fill="#9f1239">Teslim Öncesi CAD Temizliği</text>'
            '<rect x="1075" y="190" width="410" height="160" rx="10" fill="#fff1f2" stroke="#be123c" stroke-width="2"/>'
            '<text x="1098" y="232" font-size="19" font-weight="700" fill="#9f1239">PURGE &amp; Kullanılmayan Öğeler</text>'
            '<text x="1098" y="268" font-size="17" fill="#334155">Boş katman, blok ve stil artıklarını ayıkla</text>'
            '<rect x="1075" y="375" width="410" height="160" rx="10" fill="#fff1f2" stroke="#be123c" stroke-width="2"/>'
            '<text x="1098" y="417" font-size="19" font-weight="700" fill="#9f1239">Katman Durumu Kontrolü</text>'
            '<text x="1098" y="453" font-size="17" fill="#334155">Kritik katmanların kapalı/donuk kalmadığını doğrula</text>'
            '<rect x="1075" y="560" width="410" height="200" rx="10" fill="#fff1f2" stroke="#be123c" stroke-width="2"/>'
            '<text x="1098" y="602" font-size="19" font-weight="700" fill="#9f1239">As-Built / Mevcut Durum Netliği</text>'
            '<text x="1098" y="638" font-size="17" fill="#334155">Rölöve ile yeni/müdahale çizgilerini</text>'
            '<text x="1098" y="672" font-size="17" fill="#334155">açık isimlendirme ve renklerle ayır</text>'
        )
        return _svg_wrap(
            w,
            h,
            "MIT & EDINBURGH — CAD STANDARTLARI VE AS-BUILT DÜZENİ",
            "Kendi Şemamız • Açık Erişim",
            body,
            "Kaynaklar: MIT CAD Drawing Standards / As-Built CAD Study ve University of Edinburgh Estates CAD Standards.",
        )

    if source_id == "sorbonne_releve":
        body = (
            '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
            '<text x="85" y="156" font-size="24" font-weight="700" fill="#0f172a">Sorbonne — Rölöve (Relevé), Temsil ve Haritalama Süreci</text>'
            '<rect x="85" y="200" width="315" height="540" rx="12" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2.2"/>'
            '<text x="110" y="246" font-size="21" font-weight="700" fill="#1e3a8a">1. Arazi &amp; Yapı Rölövesi</text>'
            '<text x="110" y="292" font-size="18" fill="#334155">Mevcut mekân, iz ve</text>'
            '<text x="110" y="326" font-size="18" fill="#334155">yapısal bileşenlerin</text>'
            '<text x="110" y="360" font-size="18" fill="#334155">sistematik tespiti ve</text>'
            '<text x="110" y="394" font-size="18" fill="#334155">ölçülendirilmesi.</text>'
            '<line x1="400" y1="470" x2="442" y2="470" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="452" y="200" width="315" height="540" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2.2"/>'
            '<text x="477" y="246" font-size="21" font-weight="700" fill="#166534">2. Temsil &amp; Sayısal CAD</text>'
            '<text x="477" y="292" font-size="18" fill="#334155">Eskiz ve ölçülerden</text>'
            '<text x="477" y="326" font-size="18" fill="#334155">2B/3B sayısal çizim ve</text>'
            '<text x="477" y="360" font-size="18" fill="#334155">AutoCAD katman/plan</text>'
            '<text x="477" y="394" font-size="18" fill="#334155">düzene aktarım.</text>'
            '<line x1="767" y1="470" x2="809" y2="470" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="819" y="200" width="315" height="540" rx="12" fill="#fefce8" stroke="#ca8a04" stroke-width="2.2"/>'
            '<text x="844" y="246" font-size="21" font-weight="700" fill="#854d0e">3. Mekânsal Veri &amp; Analiz</text>'
            '<text x="844" y="292" font-size="18" fill="#334155">Konum, yönelim, faz</text>'
            '<text x="844" y="326" font-size="18" fill="#334155">ve tarihsel katmanların</text>'
            '<text x="844" y="360" font-size="18" fill="#334155">harita ve plan üzerinde</text>'
            '<text x="844" y="394" font-size="18" fill="#334155">ilişkilendirilmesi.</text>'
            '<line x1="1134" y1="470" x2="1176" y2="470" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="1186" y="200" width="295" height="540" rx="12" fill="#fff1f2" stroke="#be123c" stroke-width="2.2"/>'
            '<text x="1210" y="246" font-size="21" font-weight="700" fill="#9f1239">4. Belgeleme &amp; Arşiv</text>'
            '<text x="1210" y="292" font-size="18" fill="#334155">Araştırma, koruma ve</text>'
            '<text x="1210" y="326" font-size="18" fill="#334155">eğitim amaçlı kalıcı</text>'
            '<text x="1210" y="360" font-size="18" fill="#334155">grafik/sayısal kayıt</text>'
            '<text x="1210" y="394" font-size="18" fill="#334155">oluşturulması.</text>'
        )
        return _svg_wrap(
            w,
            h,
            "SORBONNE UNIVERSITÉ — RELEVÉ, REPRÉSENTATION ET CAD",
            "Kendi Şemamız • Açık Erişim",
            body,
            "Kaynak: Sorbonne Université açık erişim rölöve (relevé), temsil/haritalama ve AutoCAD eğitim kayıtları.",
        )

    if source_id == "krawczyk_autolisp":
        body = (
            '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
            '<text x="85" y="156" font-size="24" font-weight="700" fill="#0f172a">Robert J. Krawczyk — AutoLISP ile Hesaplamalı Geometri ve Form Üretimi</text>'
            '<rect x="85" y="200" width="440" height="540" rx="12" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2.2"/>'
            '<text x="112" y="246" font-size="21" font-weight="700" fill="#1e3a8a">1. Parametrik Kural ve Döngüler</text>'
            '<text x="112" y="292" font-size="18" fill="#334155">• Adım, açı ve tekrar kuralını</text>'
            '<text x="112" y="328" font-size="18" fill="#334155">  AutoLISP değişken/fonksiyonlarıyla</text>'
            '<text x="112" y="364" font-size="18" fill="#334155">  tanımlama (spirolateral / biçim)</text>'
            '<text x="112" y="432" font-size="19" font-weight="700" fill="#1e3a8a">Örnek Mantık:</text>'
            '<text x="112" y="472" font-size="18" fill="#0f172a">(polar nokta aci uzunluk)</text>'
            '<line x1="525" y1="470" x2="572" y2="470" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="582" y="200" width="440" height="540" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2.2"/>'
            '<text x="609" y="246" font-size="21" font-weight="700" fill="#166534">2. AutoCAD İçinde Üretim</text>'
            '<text x="609" y="292" font-size="18" fill="#334155">• 2B desenler, Möbius esinli</text>'
            '<text x="609" y="328" font-size="18" fill="#334155">  yüzey/formlar ve 3B parametrik</text>'
            '<text x="609" y="364" font-size="18" fill="#334155">  geometriyi doğrudan üretme</text>'
            '<text x="609" y="432" font-size="19" font-weight="700" fill="#166534">Çıktı Türleri:</text>'
            '<text x="609" y="472" font-size="18" fill="#0f172a">Çizgi, polyline, 3B yüzey ve form</text>'
            '<line x1="1022" y1="470" x2="1069" y2="470" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="1079" y="200" width="402" height="540" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="2.2"/>'
            '<text x="1106" y="246" font-size="21" font-weight="700" fill="#92400e">3. İnceleme ve Analiz</text>'
            '<text x="1106" y="292" font-size="18" fill="#334155">• Parametre değişiminin</text>'
            '<text x="1106" y="328" font-size="18" fill="#334155">  biçime etkisini gözlemleme</text>'
            '<text x="1106" y="364" font-size="18" fill="#334155">• Yapısal/mekânsal modellerle</text>'
            '<text x="1106" y="400" font-size="18" fill="#334155">  birlikte değerlendirme</text>'
        )
        return _svg_wrap(
            w,
            h,
            "ROBERT J. KRAWCZYK — AUTOLISP İLE HESAPLAMALI MİMARİ",
            "Kendi Şemamız • Açık Erişim",
            body,
            "Kaynaklar: Robert J. Krawczyk açık erişim bildirileri (The Art of Spirolateral Reversals, Möbius Concepts in Architecture).",
        )

    # autolisp_automation
    body = (
        '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#0f172a" stroke="#334155" stroke-width="3"/>'
        '<text x="85" y="158" font-size="24" font-weight="700" fill="#93c5fd">AUTOLISP İLE ÇİZİM, GEOMETRİ VE ÖLÇÜM OTOMASYONU</text>'
        '<rect x="85" y="200" width="440" height="540" rx="12" fill="#1e293b" stroke="#3b82f6" stroke-width="2.2"/>'
        '<text x="112" y="246" font-size="21" font-weight="700" fill="#60a5fa">1. Girdi ve Seçim Kümeleri</text>'
        '<text x="112" y="292" font-size="18" fill="#e2e8f0">• getpoint / polar ile nokta üretimi</text>'
        '<text x="112" y="328" font-size="18" fill="#e2e8f0">• ssget ile çizgi/poligon seçimi</text>'
        '<text x="112" y="364" font-size="18" fill="#e2e8f0">• getvar / setvar ile sistem ayarı</text>'
        '<text x="112" y="432" font-size="19" font-weight="700" fill="#fbbf24">Örnek İfade:</text>'
        '<text x="112" y="472" font-size="18" fill="#fde68a">(setq p2 (polar p1 aci mesafe))</text>'
        '<text x="112" y="510" font-size="18" fill="#fde68a">(setq ss (ssget))</text>'
        '<rect x="560" y="200" width="440" height="540" rx="12" fill="#1e293b" stroke="#10b981" stroke-width="2.2"/>'
        '<text x="587" y="246" font-size="21" font-weight="700" fill="#34d399">2. Komut Çağrısı ve Geometri</text>'
        '<text x="587" y="292" font-size="18" fill="#e2e8f0">• Tekrarlayan duvar/aks/pencere</text>'
        '<text x="587" y="328" font-size="18" fill="#e2e8f0">  çizimlerini tek komutla kurma</text>'
        '<text x="587" y="364" font-size="18" fill="#e2e8f0">• As-built modelleme adımlarını</text>'
        '<text x="587" y="400" font-size="18" fill="#e2e8f0">  standartlaştırılmış sırayla koşma</text>'
        '<text x="587" y="468" font-size="19" font-weight="700" fill="#fbbf24">Örnek Çağrı:</text>'
        '<text x="587" y="508" font-size="18" fill="#a7f3d0">(command "_.LINE" p1 p2 "")</text>'
        '<rect x="1035" y="200" width="445" height="540" rx="12" fill="#1e293b" stroke="#f43f5e" stroke-width="2.2"/>'
        '<text x="1062" y="246" font-size="21" font-weight="700" fill="#fb7185">3. Ölçüm Hesabı ve Güvenlik</text>'
        '<text x="1062" y="292" font-size="18" fill="#e2e8f0">• Uzunluk, çevre veya alan/mekân</text>'
        '<text x="1062" y="328" font-size="18" fill="#e2e8f0">  analizi çıktısı üretme</text>'
        '<text x="1062" y="364" font-size="18" fill="#e2e8f0">• Parantez dengesi ve hata/OSMODE</text>'
        '<text x="1062" y="400" font-size="18" fill="#e2e8f0">  geri yükleme kontrolü</text>'
        '<text x="1062" y="468" font-size="19" font-weight="700" fill="#fbbf24">Temel Kural:</text>'
        '<text x="1062" y="508" font-size="18" fill="#fecdd3">Önce manuel adım, sonra LISP</text>'
    )
    return _svg_wrap(
        w,
        h,
        "AUTOLISP OTOMASYONU — AS-BUILT MODELLEME VE ÖLÇÜM",
        "Kendi Şemamız • Açık Erişim",
        body,
        "Kaynaklar: MIT CSAIL Stata Center As-Built AutoLISP çalışması ve açık erişimli AutoLISP alan/uzunluk/mekân analizi yayınları.",
    )


ACADEMIC_SOURCES = [
    {
        "id": "tum_measured_survey",
        "topic": "Rölöve (Survey)",
        "title": "Measured Building Survey — Bağımsız Ölçüm Düzlemleri ve Deformasyon Kaydı",
        "institution": "Technical University of Munich (TUM) — Açık Erişim Yayın",
        "lang": "EN",
        "lang_label": "English (Orijinal) → Türkçe",
        "open_access_note": "Açık erişimli akademik yayın; açıklayıcı diyagram kendi SVG çizimimizle oluşturulmuştur.",
        "original_text": (
            "Measured building survey documents existing structures and their geometric deformations prior to conservation, "
            "alteration, or documentation. Establishing reliable measurement planes, recording deviations from ideal "
            "orthogonality, and adapting level of detail to drawing scale prevent cumulative positional errors."
        ),
        "tr_text": (
            "Yapı rölövesi; koruma, değişiklik veya belgeleme çalışmalarından önce mevcut yapıları ve bunlardaki "
            "geometrik deformasyonları kayıt altına alır. Güvenilir ölçüm düzlemleri oluşturmak, ideal diklikten "
            "sapmaları not etmek ve ayrıntı düzeyini çizim ölçeğine göre uyarlamak, biriken konum hatalarını önler."
        ),
        "term_note": "Measurement plane = ölçüm düzlemi; deformation = yapısal/geometrik sapma veya deformasyon.",
    },
    {
        "id": "mit_edinburgh_cad",
        "topic": "CAD Standartları",
        "title": "CAD Çizim Standartları: 1:1 Ölçek, Katman Düzeni ve Çizim Temizliği",
        "institution": "MIT Design Standards & University of Edinburgh Estates CAD Standards",
        "lang": "EN",
        "lang_label": "English (Orijinal) → Türkçe",
        "open_access_note": "Kurumsal açık erişim CAD standart dokümanları; şema kendi SVG çizimimizle hazırlanmıştır.",
        "original_text": (
            "Draw geometry at full 1:1 scale in model space using consistent units and standardized layer naming, "
            "while managing sheet scale and title blocks in layout space. Before issuing drawings, purge unused "
            "definitions and verify that required layers remain visible and unlocked."
        ),
        "tr_text": (
            "Geometriyi model uzayında (model space) tutarlı birimler ve standart katman adlarıyla birebir (1:1) "
            "ölçekte çizin; pafta ölçeğini ve antet düzenini ise layout uzayında yönetin. Çizimleri teslim etmeden "
            "önce kullanılmayan tanımları temizleyin (purge) ve gerekli katmanların görünür ve açık olduğunu doğrulayın."
        ),
        "term_note": "Model space = çizim/model uzayı; layout/paper space = pafta düzeni; purge = kullanılmayan öğeleri ayıklama.",
    },
    {
        "id": "sorbonne_releve",
        "topic": "Rölöve (Relevé)",
        "title": "Rölöve (Relevé), Temsil ve Haritalama Süreci",
        "institution": "Sorbonne Université — Açık Erişim Eğitim ve Araştırma Kayıtları",
        "lang": "FR",
        "lang_label": "Français (Orijinal) → Türkçe",
        "open_access_note": "Sorbonne açık erişim rölöve/temsil ve CAD eğitim kayıtlarına dayanır; diyagram kendi SVG çizimimizdir.",
        "original_text": (
            "Le relevé et la représentation graphique articulent l'observation de terrain, la mesure rigoureuse "
            "et la transcription numérique sur des outils de CAO afin de produire une documentation fiable, "
            "lisible et exploitable pour l'analyse spatiale et la conservation."
        ),
        "tr_text": (
            "Rölöve ve grafik temsil; mekânsal analiz ve koruma çalışmaları için güvenilir, okunaklı ve "
            "kullanılabilir bir belge üretmek amacıyla arazi gözlemini, titiz ölçümü ve CAD araçlarına sayısal "
            "aktarımı bir araya getirir."
        ),
        "term_note": "Relevé = rölöve / ölçerek belgeleme; CAO = bilgisayar destekli tasarım (CAD).",
    },
    {
        "id": "krawczyk_autolisp",
        "topic": "AutoLISP",
        "title": "AutoLISP ile Hesaplamalı Geometri ve Form Üretimi",
        "institution": "Robert J. Krawczyk (IIT) — Açık Erişim Konferans Bildirileri (CumInCAD / Bridges)",
        "lang": "EN",
        "lang_label": "English (Orijinal) → Türkçe",
        "open_access_note": "Açık erişimli konferans bildirileri temel alınmıştır; şema kendi SVG çizimimizle oluşturulmuştur.",
        "original_text": (
            "Writing custom AutoLISP routines inside AutoCAD enables architects to generate algorithmic patterns, "
            "explore topological and spatial forms, and build parametric three-dimensional geometry from "
            "repeatable geometric rules."
        ),
        "tr_text": (
            "AutoCAD içinde özel AutoLISP rutinleri yazmak; mimarların tekrarlanabilir geometrik kurallardan "
            "algoritmik desenler üretmesini, topolojik ve mekânsal biçimleri incelemesini ve üç boyutlu "
            "parametrik geometri kurmasını sağlar."
        ),
        "term_note": "Parametric geometry = parametrik geometri; routine = tekrar kullanılabilir AutoLISP kodu/komutu.",
    },
    {
        "id": "autolisp_automation",
        "topic": "AutoLISP",
        "title": "AutoLISP ile Mevcut Yapı (As-Built) Modelleme ve Ölçüm Otomasyonu",
        "institution": "MIT CSAIL (Stata Center As-Built Study) & Açık Erişim AutoLISP Yayınlar",
        "lang": "EN",
        "lang_label": "English (Orijinal) → Türkçe",
        "open_access_note": "Açık erişimli akademik AutoLISP çalışmaları temel alınmıştır; diyagram kendi SVG çizimimizle üretilmiştir.",
        "original_text": (
            "Automating repetitive construction and measurement routines in AutoLISP reduces manual drafting effort "
            "when generating as-built architectural elements, querying geometric lengths or areas, and performing "
            "spatial visibility analyses directly inside the CAD environment."
        ),
        "tr_text": (
            "Tekrarlayan çizim ve ölçüm adımlarını AutoLISP ile otomatikleştirmek; mevcut yapı (as-built) mimari "
            "elemanlarını oluştururken, geometrik uzunluk veya alan sorgularken ve CAD ortamında doğrudan mekânsal "
            "görünürlük analizleri yaparken manuel çizim yükünü azaltır."
        ),
        "term_note": "As-built = mevcut/yerinde gerçekleşmiş durum; spatial visibility analysis = mekânsal görünürlük analizi.",
    },
    {
        "id": "authors_open_access_note",
        "topic": "AutoLISP",
        "title": "Rod Rawls, Mark Hagen ve Paul Richard İçin Açık Erişim Durumu Notu",
        "institution": "Akademik ve Yayıncılık Kaynak Taraması (2026)",
        "lang": "EN",
        "lang_label": "English (Orijinal) → Türkçe",
        "open_access_note": "Doğrudan tam metin açık erişim materyal tespit edilmemiştir; telif ve açık erişim şeffaflığı amacıyla eklenmiştir.",
        "original_text": (
            "Rod Rawls and Mark Hagen are co-authors of the AutoLISP programming book AutoLISP Programming: "
            "Principles and Techniques, and Paul Richard is the author of Introduction to AutoCAD textbooks; "
            "no full-text open-access materials by these authors were confirmed in this search."
        ),
        "tr_text": (
            "Rod Rawls ve Mark Hagen, AutoLISP Programming: Principles and Techniques adlı kitabın ortak yazarlarıdır; "
            "Paul Richard ise Introduction to AutoCAD ders kitaplarının yazarıdır. Bu taramada adı geçen yazarlara "
            "ait tam metin herkese açık bir kaynak doğrulanamamıştır."
        ),
        "term_note": "Telifli ders/başvuru kitapları için tam metin kopya eklenmez; yalnızca doğrulanmış açık erişim bulgusu not edilir.",
    },
]
