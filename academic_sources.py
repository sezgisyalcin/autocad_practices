"""Akademik Kaynaklar Modülü — Rölöve, Koruma, AutoCAD ve AutoLISP."""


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
    """Her akademik kaynak için 1560x900 boyutunda (3x+ ölçekli) özgün SVG şema üretir."""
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
            w, h,
            "TUM — MEASURED BUILDING SURVEY (YAPI RÖLÖVESİ MANTIĞI)",
            "Kendi Şemamız • Açık Erişim", body,
            "Kaynak: Technical University of Munich (TUM) — Measured Building Survey açık erişim yayını.",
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
            w, h,
            "MIT & EDINBURGH — CAD STANDARTLARI VE AS-BUILT DÜZENİ",
            "Kendi Şemamız • Açık Erişim", body,
            "Kaynaklar: MIT Design Standards ve University of Edinburgh Estates CAD Standards.",
        )

    if source_id == "sorbonne_releve":
        body = (
            '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
            '<text x="85" y="156" font-size="24" font-weight="700" fill="#0f172a">Sorbonne — Rölöve (Relevé), Temsil ve Haritalama Süreci</text>'
            '<rect x="85" y="200" width="315" height="540" rx="12" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2.2"/>'
            '<text x="110" y="246" font-size="21" font-weight="700" fill="#1e3a8a">1. Arazi &amp; Yapı Rölövesi</text>'
            '<text x="110" y="292" font-size="18" fill="#334155">Mevcut mekân, iz ve yapısal</text>'
            '<text x="110" y="326" font-size="18" fill="#334155">bileşenlerin sistematik</text>'
            '<text x="110" y="360" font-size="18" fill="#334155">tespiti ve ölçülendirilmesi.</text>'
            '<line x1="400" y1="470" x2="442" y2="470" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="452" y="200" width="315" height="540" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2.2"/>'
            '<text x="477" y="246" font-size="21" font-weight="700" fill="#166534">2. Temsil &amp; Sayısal CAD</text>'
            '<text x="477" y="292" font-size="18" fill="#334155">Eskiz ve ölçülerden 2B/3B</text>'
            '<text x="477" y="326" font-size="18" fill="#334155">sayısal çizim ve AutoCAD</text>'
            '<text x="477" y="360" font-size="18" fill="#334155">katman/plan düzene aktarım.</text>'
            '<line x1="767" y1="470" x2="809" y2="470" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="819" y="200" width="315" height="540" rx="12" fill="#fefce8" stroke="#ca8a04" stroke-width="2.2"/>'
            '<text x="844" y="246" font-size="21" font-weight="700" fill="#854d0e">3. Mekânsal Veri &amp; Analiz</text>'
            '<text x="844" y="292" font-size="18" fill="#334155">Konum, yönelim, faz ve</text>'
            '<text x="844" y="326" font-size="18" fill="#334155">tarihsel katmanların harita</text>'
            '<text x="844" y="360" font-size="18" fill="#334155">ve plan üzerinde analizi.</text>'
            '<line x1="1134" y1="470" x2="1176" y2="470" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="1186" y="200" width="295" height="540" rx="12" fill="#fff1f2" stroke="#be123c" stroke-width="2.2"/>'
            '<text x="1210" y="246" font-size="21" font-weight="700" fill="#9f1239">4. Belgeleme &amp; Arşiv</text>'
            '<text x="1210" y="292" font-size="18" fill="#334155">Araştırma, koruma ve</text>'
            '<text x="1210" y="326" font-size="18" fill="#334155">eğitim amaçlı kalıcı kayıt</text>'
            '<text x="1210" y="360" font-size="18" fill="#334155">oluşturulması.</text>'
        )
        return _svg_wrap(
            w, h,
            "SORBONNE UNIVERSITÉ — RELEVÉ, REPRÉSENTATION ET CAD",
            "Kendi Şemamız • Açık Erişim", body,
            "Kaynak: Sorbonne Université açık erişim rölöve (relevé) ve temsil kayıtları.",
        )

    if source_id == "cipa_photogrammetry":
        body = (
            '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
            '<text x="85" y="156" font-size="24" font-weight="700" fill="#0f172a">Fotogrametri, Yer Kontrol Noktaları ve Vektörel CAD Rölövesi</text>'
            '<circle cx="280" cy="340" r="95" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2.5"/>'
            '<text x="280" y="335" text-anchor="middle" font-size="20" font-weight="700" fill="#1e3a8a">Kamera /</text>'
            '<text x="280" y="363" text-anchor="middle" font-size="20" font-weight="700" fill="#1e3a8a">Ağ</text>'
            '<circle cx="280" cy="600" r="95" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>'
            '<text x="280" y="595" text-anchor="middle" font-size="20" font-weight="700" fill="#166534">Sabit GCP</text>'
            '<text x="280" y="623" text-anchor="middle" font-size="18" fill="#166534">(Kontrol Noktası)</text>'
            '<line x1="375" y1="340" x2="545" y2="455" stroke="#1d4ed8" stroke-width="3.5" marker-end="url(#acadArrow_1560)"/>'
            '<line x1="375" y1="600" x2="545" y2="485" stroke="#1d4ed8" stroke-width="3.5" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="555" y="220" width="440" height="500" rx="12" fill="#fefce8" stroke="#ca8a04" stroke-width="2.5"/>'
            '<text x="582" y="268" font-size="21" font-weight="700" fill="#854d0e">Ortofoto &amp; Nokta Bulutu</text>'
            '<text x="582" y="316" font-size="18" fill="#334155">• Ölçekli cephe/kesit orto görüntüsü</text>'
            '<text x="582" y="352" font-size="18" fill="#334155">• Kök-ortalama-kare (RMSE) hata kontrolü</text>'
            '<text x="582" y="388" font-size="18" fill="#334155">• Taş, tuğla ve çatlak izlerinin görünürlüğü</text>'
            '<line x1="995" y1="470" x2="1055" y2="470" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="1065" y="220" width="415" height="500" rx="12" fill="#fff1f2" stroke="#be123c" stroke-width="2.5"/>'
            '<text x="1092" y="268" font-size="21" font-weight="700" fill="#9f1239">Vektörel CAD Rölövesi</text>'
            '<text x="1092" y="316" font-size="18" fill="#334155">• Katmanlara ayrılmış çizgi/yay üretimi</text>'
            '<text x="1092" y="352" font-size="18" fill="#334155">• Deformasyonların abartılmadan temsili</text>'
            '<text x="1092" y="388" font-size="18" fill="#334155">• Arşivlenebilir meta-veri ve ölçek çubuğu</text>'
        )
        return _svg_wrap(
            w, h,
            "CIPA / ISPRS — FOTOGRAMETRİ VE VEKTÖREL BELGELEME",
            "Kendi Şemamız • Açık Erişim", body,
            "Kaynak: CIPA / ISPRS açık erişim miras belgeleme ve fotogrametri rehberleri.",
        )

    if source_id == "cipa_accuracy_control":
        body = (
            '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
            '<text x="85" y="156" font-size="24" font-weight="700" fill="#0f172a">Metrik Belgelemede Ölçek, Hata Kontrolü ve Çizim Doğruluğu</text>'
            '<rect x="90" y="215" width="430" height="505" rx="12" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2.2"/>'
            '<text x="118" y="262" font-size="20" font-weight="700" fill="#1e3a8a">1. Kontrol Noktaları ve Ağ</text>'
            '<text x="118" y="308" font-size="18" fill="#334155">• Sabit kontrol noktalarıyla</text>'
            '<text x="118" y="344" font-size="18" fill="#334155">  ölçek ve yönelim doğrulama</text>'
            '<text x="118" y="380" font-size="18" fill="#334155">• Kök-ortalama-kare (RMSE) sapma</text>'
            '<text x="118" y="416" font-size="18" fill="#334155">  değerlerinin izlenmesi</text>'
            '<line x1="520" y1="467" x2="570" y2="467" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="580" y="215" width="430" height="505" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2.2"/>'
            '<text x="608" y="262" font-size="20" font-weight="700" fill="#166534">2. Ölçeğe Uygun Genelleme</text>'
            '<text x="608" y="308" font-size="18" fill="#334155">• Pafta ölçeğine göre çizgi</text>'
            '<text x="608" y="344" font-size="18" fill="#334155">  kalınlığı ve ayrıntı seçimi</text>'
            '<text x="608" y="380" font-size="18" fill="#334155">• Gerçek deformasyonları</text>'
            '<text x="608" y="416" font-size="18" fill="#334155">  gizlemeden veya uydurmadan sunma</text>'
            '<line x1="1010" y1="467" x2="1060" y2="467" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="1070" y="215" width="400" height="505" rx="12" fill="#fff1f2" stroke="#be123c" stroke-width="2.2"/>'
            '<text x="1098" y="262" font-size="20" font-weight="700" fill="#9f1239">3. İzlenebilir Arşiv Çıktısı</text>'
            '<text x="1098" y="308" font-size="18" fill="#334155">• Ölçüm yöntemi ve tarih notu</text>'
            '<text x="1098" y="344" font-size="18" fill="#334155">• Katmanlı vektör çizim ve</text>'
            '<text x="1098" y="380" font-size="18" fill="#334155">  ortogörüntü eşleştirmesi</text>'
        )
        return _svg_wrap(
            w, h,
            "CIPA / ISPRS — METRİK DOĞRULUK VE ÖLÇEK YÖNETİMİ",
            "Kendi Şemamız • Açık Erişim", body,
            "Kaynak: CIPA / ISPRS açık erişim miras belgeleme ve metrik doğruluk rehberleri.",
        )

    if source_id == "cad_layer_discipline":
        body = (
            '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
            '<text x="85" y="156" font-size="24" font-weight="700" fill="#0f172a">Katman Hiyerarşisi, BYLAYER Standardı ve As-Built Okunabilirliği</text>'
            '<rect x="90" y="215" width="675" height="505" rx="12" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2.2"/>'
            '<text x="118" y="262" font-size="21" font-weight="700" fill="#1e3a8a">BYLAYER Özellik Disiplini</text>'
            '<text x="118" y="312" font-size="18" fill="#334155">• Renk, çizgi tipi ve çizgi kalınlığını tekil nesne</text>'
            '<text x="118" y="346" font-size="18" fill="#334155">  üzerinde elle ezmek yerine katman üzerinden yönetin.</text>'
            '<text x="118" y="402" font-size="18" fill="#334155">• Mevcut durum (existing / as-built) ve yeni/öneri</text>'
            '<text x="118" y="436" font-size="18" fill="#334155">  öğeleri ayrı katman veya renk kodlarıyla netleştirin.</text>'
            '<rect x="805" y="215" width="665" height="505" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2.2"/>'
            '<text x="833" y="262" font-size="21" font-weight="700" fill="#166534">Pafta ve Teslim Kontrolü</text>'
            '<text x="833" y="312" font-size="18" fill="#334155">• Yazı ve ölçü yüksekliklerini pafta ölçeğine</text>'
            '<text x="833" y="346" font-size="18" fill="#334155">  uygun tutarak çakışmaları önleyin.</text>'
            '<text x="833" y="402" font-size="18" fill="#334155">• Kullanılmayan blok, katman ve stilleri temizleyip</text>'
            '<text x="833" y="436" font-size="18" fill="#334155">  harici referans (Xref) yollarını kontrol edin.</text>'
        )
        return _svg_wrap(
            w, h,
            "CAD STANDARTLARI — BYLAYER DİSİPLİNİ VE PAFTA DÜZENİ",
            "Kendi Şemamız • Açık Erişim", body,
            "Kaynak: Kurumsal açık erişim CAD standart dokümanları temel alınarak hazırlanmıştır.",
        )

    if source_id == "icomos_conservation":
        body = (
            '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
            '<text x="85" y="156" font-size="24" font-weight="700" fill="#0f172a">Miras Korumada Belgeleme, Hasar Haritalama ve Müdahale Zinciri</text>'
            '<rect x="85" y="210" width="320" height="515" rx="12" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2.2"/>'
            '<text x="110" y="255" font-size="20" font-weight="700" fill="#1e3a8a">Mevcut Durum Rölövesi</text>'
            '<text x="110" y="300" font-size="18" fill="#334155">Plan, kesit, görünüş ve</text>'
            '<text x="110" y="334" font-size="18" fill="#334155">yapısal hareket kayıtları</text>'
            '<line x1="405" y1="467" x2="447" y2="467" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="457" y="210" width="320" height="515" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2.2"/>'
            '<text x="482" y="255" font-size="20" font-weight="700" fill="#92400e">Bozulma &amp; Malzeme Analizi</text>'
            '<text x="482" y="300" font-size="18" fill="#334155">Nem, tuz, çatlak ve malzeme</text>'
            '<text x="482" y="334" font-size="18" fill="#334155">kayıplarının katmanlı haritası</text>'
            '<line x1="777" y1="467" x2="819" y2="467" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="829" y="210" width="320" height="515" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2.2"/>'
            '<text x="854" y="255" font-size="20" font-weight="700" fill="#166534">Restorasyon Kararları</text>'
            '<text x="854" y="300" font-size="18" fill="#334155">Minimum müdahale, okunabilirlik</text>'
            '<text x="854" y="334" font-size="18" fill="#334155">ve geri dönüşümlülük ilkesi</text>'
            '<line x1="1149" y1="467" x2="1191" y2="467" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="1201" y="210" width="280" height="515" rx="12" fill="#fff1f2" stroke="#be123c" stroke-width="2.2"/>'
            '<text x="1225" y="255" font-size="20" font-weight="700" fill="#9f1239">Uygulama Sonrası Kayıt</text>'
            '<text x="1225" y="300" font-size="18" fill="#334155">Yapılan işlerin CAD/arşiv</text>'
            '<text x="1225" y="334" font-size="18" fill="#334155">olarak kalıcı saklanması</text>'
        )
        return _svg_wrap(
            w, h,
            "ICOMOS — KORUMA BELGELEMESİ VE RESTORASYON SÜRECİ",
            "Kendi Şemamız • Açık Erişim", body,
            "Kaynak: ICOMOS açık erişim kültürel miras belgeleme ve koruma ilkeleri.",
        )

    if source_id == "icomos_decay_mapping":
        body = (
            '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
            '<text x="85" y="156" font-size="24" font-weight="700" fill="#0f172a">Bozulma Haritalama ve Geri Dönüşümlü Müdahale Kaydı</text>'
            '<rect x="90" y="215" width="430" height="505" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2.2"/>'
            '<text x="118" y="262" font-size="20" font-weight="700" fill="#92400e">Bozulma Tipolojisi</text>'
            '<text x="118" y="308" font-size="18" fill="#334155">• Yüzey kabuklaşması, çatlak,</text>'
            '<text x="118" y="344" font-size="18" fill="#334155">  nem/tuz birikimi ve derz kaybı</text>'
            '<text x="118" y="380" font-size="18" fill="#334155">• Konum ve şiddet ayrımıyla</text>'
            '<text x="118" y="416" font-size="18" fill="#334155">  sembol/tarama tanımlama</text>'
            '<line x1="520" y1="467" x2="570" y2="467" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="580" y="215" width="430" height="505" rx="12" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2.2"/>'
            '<text x="608" y="262" font-size="20" font-weight="700" fill="#1e3a8a">Koruma Kararları</text>'
            '<text x="608" y="308" font-size="18" fill="#334155">• Özgün malzemeyi azami</text>'
            '<text x="608" y="344" font-size="18" fill="#334155">  ölçüde koruma yaklaşımı</text>'
            '<text x="608" y="380" font-size="18" fill="#334155">• Malzeme uyumu ve</text>'
            '<text x="608" y="416" font-size="18" fill="#334155">  izlenebilir/ayırt edilebilir ekler</text>'
            '<line x1="1010" y1="467" x2="1060" y2="467" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="1070" y="215" width="400" height="505" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2.2"/>'
            '<text x="1098" y="262" font-size="20" font-weight="700" fill="#166534">Uygulama Sonrası Arşiv</text>'
            '<text x="1098" y="308" font-size="18" fill="#334155">• Yapılan müdahalelerin</text>'
            '<text x="1098" y="344" font-size="18" fill="#334155">  plan/kesit üzerinde işlenmesi</text>'
            '<text x="1098" y="380" font-size="18" fill="#334155">• İlerideki bakım için temel</text>'
        )
        return _svg_wrap(
            w, h,
            "ICOMOS — BOZULMA HARİTALAMA VE MÜDAHALE KAYDI",
            "Kendi Şemamız • Açık Erişim", body,
            "Kaynak: ICOMOS açık erişim miras koruma ve bozulma belgeleme ilkeleri.",
        )

    if source_id == "krawczyk_autolisp":
        body = (
            '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
            '<text x="85" y="156" font-size="24" font-weight="700" fill="#0f172a">Robert J. Krawczyk — AutoLISP ile Hesaplamalı Geometri ve Form Üretimi</text>'
            '<rect x="85" y="200" width="440" height="540" rx="12" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2.2"/>'
            '<text x="112" y="246" font-size="21" font-weight="700" fill="#1e3a8a">1. Parametrik Kural ve Döngüler</text>'
            '<text x="112" y="292" font-size="18" fill="#334155">• Adım, açı ve tekrar kuralını</text>'
            '<text x="112" y="328" font-size="18" fill="#334155">  değişken/fonksiyonlarla</text>'
            '<text x="112" y="364" font-size="18" fill="#334155">  tanımlama (spirolateral / form)</text>'
            '<text x="112" y="432" font-size="19" font-weight="700" fill="#1e3a8a">Örnek İfade:</text>'
            '<text x="112" y="472" font-size="18" fill="#0f172a">(polar nokta aci uzunluk)</text>'
            '<line x1="525" y1="470" x2="572" y2="470" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="582" y="200" width="440" height="540" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2.2"/>'
            '<text x="609" y="246" font-size="21" font-weight="700" fill="#166534">2. AutoCAD İçinde Üretim</text>'
            '<text x="609" y="292" font-size="18" fill="#334155">• 2B desenler, Möbius esinli</text>'
            '<text x="609" y="328" font-size="18" fill="#334155">  yüzeyler ve 3B parametrik</text>'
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
            w, h,
            "ROBERT J. KRAWCZYK — AUTOLISP İLE HESAPLAMALI MİMARİ",
            "Kendi Şemamız • Açık Erişim", body,
            "Kaynaklar: Robert J. Krawczyk açık erişim bildirileri (CumInCAD / Bridges).",
        )

    if source_id == "autolisp_automation":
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
            w, h,
            "AUTOLISP OTOMASYONU — AS-BUILT MODELLEME VE ÖLÇÜM",
            "Kendi Şemamız • Açık Erişim", body,
            "Kaynaklar: MIT CSAIL Stata Center As-Built AutoLISP çalışması ve açık erişimli AutoLISP yayınları.",
        )

    if source_id == "autolisp_dx_selection":
        body = (
            '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
            '<text x="85" y="156" font-size="24" font-weight="700" fill="#0f172a">AutoLISP Seçim Kümeleri (ssget), DXF Kodları ve Nesne Sorgulama</text>'
            '<rect x="85" y="210" width="440" height="515" rx="12" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2.2"/>'
            '<text x="112" y="256" font-size="20" font-weight="700" fill="#1e3a8a">1. Filtreli Seçim (ssget)</text>'
            '<text x="112" y="302" font-size="18" fill="#334155">Belirli nesne tipi veya katmana</text>'
            '<text x="112" y="336" font-size="18" fill="#334155">göre seçim kümesi oluşturma:</text>'
            '<text x="112" y="392" font-size="18" font-weight="700" fill="#0f172a">(ssget \'((0 . "LINE") (8 . "AKS")))</text>'
            '<line x1="525" y1="467" x2="572" y2="467" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="582" y="210" width="440" height="515" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2.2"/>'
            '<text x="609" y="256" font-size="20" font-weight="700" fill="#166534">2. DXF Veri Okuma (entget)</text>'
            '<text x="609" y="302" font-size="18" fill="#334155">Nesnenin ilişkilendirilmiş</text>'
            '<text x="609" y="336" font-size="18" fill="#334155">özellik listesini çekme:</text>'
            '<text x="609" y="392" font-size="18" font-weight="700" fill="#0f172a">(cdr (assoc 8 (entget ent)))</text>'
            '<line x1="1022" y1="467" x2="1069" y2="467" stroke="#1d4ed8" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="1079" y="210" width="402" height="515" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="2.2"/>'
            '<text x="1106" y="256" font-size="20" font-weight="700" fill="#92400e">3. Toplu Kontrol &amp; Rapor</text>'
            '<text x="1106" y="302" font-size="18" fill="#334155">• Yanlış katmandaki çizgileri bulma</text>'
            '<text x="1106" y="336" font-size="18" fill="#334155">• Uzunluk/alan toplamı çıkarma</text>'
            '<text x="1106" y="370" font-size="18" fill="#334155">• Tekrarlayan düzenlemeyi hızlandırma</text>'
        )
        return _svg_wrap(
            w, h,
            "AUTOLISP — SSGET, DXF KODLARI VE NESNE ANALİZİ",
            "Kendi Şemamız • Açık Erişim", body,
            "Kaynak: Açık erişimli AutoLISP programlama ve CAD veri işleme dokümantasyonları.",
        )

    if source_id == "autolisp_error_handling":
        body = (
            '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#0f172a" stroke="#334155" stroke-width="3"/>'
            '<text x="85" y="158" font-size="24" font-weight="700" fill="#93c5fd">AUTOLISP — SİSTEM DEĞİŞKENLERİ, YEREL DEĞİŞKENLER VE GÜVENLİ ÇIKIŞ</text>'
            '<rect x="90" y="215" width="430" height="505" rx="12" fill="#1e293b" stroke="#3b82f6" stroke-width="2.2"/>'
            '<text x="118" y="262" font-size="20" font-weight="700" fill="#60a5fa">1. Yerel Değişken Kapsamı</text>'
            '<text x="118" y="308" font-size="18" fill="#e2e8f0">• (defun c:KOMUT ( / p1 p2 i ))</text>'
            '<text x="118" y="344" font-size="18" fill="#e2e8f0">  ile geçici değişkenleri yerelde tut</text>'
            '<text x="118" y="380" font-size="18" fill="#e2e8f0">• Global çakışmaları ve sürpriz</text>'
            '<text x="118" y="416" font-size="18" fill="#e2e8f0">  değer kalıntılarını önle</text>'
            '<line x1="520" y1="467" x2="570" y2="467" stroke="#3b82f6" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="580" y="215" width="430" height="505" rx="12" fill="#1e293b" stroke="#10b981" stroke-width="2.2"/>'
            '<text x="608" y="262" font-size="20" font-weight="700" fill="#34d399">2. Sistem Ayarlarını Koruma</text>'
            '<text x="608" y="308" font-size="18" fill="#e2e8f0">• OSMODE, CLAYER veya FILLETRAD</text>'
            '<text x="608" y="344" font-size="18" fill="#e2e8f0">  değerini baştan (getvar) ile oku</text>'
            '<text x="608" y="380" font-size="18" fill="#e2e8f0">• Komut bitiminde (setvar) ile</text>'
            '<text x="608" y="416" font-size="18" fill="#e2e8f0">  kullanıcının eski ayarına döndür</text>'
            '<line x1="1010" y1="467" x2="1060" y2="467" stroke="#3b82f6" stroke-width="4" marker-end="url(#acadArrow_1560)"/>'
            '<rect x="1070" y="215" width="400" height="505" rx="12" fill="#1e293b" stroke="#f43f5e" stroke-width="2.2"/>'
            '<text x="1098" y="262" font-size="20" font-weight="700" fill="#fb7185">3. Girdi ve Seçim Kontrolü</text>'
            '<text x="1098" y="308" font-size="18" fill="#e2e8f0">• Kullanıcı Esc bastığında veya</text>'
            '<text x="1098" y="344" font-size="18" fill="#e2e8f0">  boş seçim döndüğünde nil kontrolü</text>'
            '<text x="1098" y="380" font-size="18" fill="#e2e8f0">• Radyan dönüşümü: (* aci (/ pi 180.0))</text>'
        )
        return _svg_wrap(
            w, h,
            "AUTOLISP — GÜVENLİ KODLAMA VE SİSTEM AYARI YÖNETİMİ",
            "Kendi Şemamız • Açık Erişim", body,
            "Kaynak: Açık erişimli AutoLISP geliştirme ve sistem değişkeni yönetimi dokümantasyonları.",
        )

    if source_id == "authors_open_access_note":
        body = (
            '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
            '<text x="85" y="156" font-size="24" font-weight="700" fill="#0f172a">Kaynak Türü ve Açık Erişim Şeffaflık Notu</text>'
            '<rect x="85" y="205" width="690" height="530" rx="12" fill="#f8fafc" stroke="#475569" stroke-width="2.2"/>'
            '<text x="115" y="252" font-size="21" font-weight="700" fill="#0f172a">Yazar ve Kitap Kayıtları</text>'
            '<rect x="115" y="285" width="630" height="125" rx="10" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2"/>'
            '<text x="140" y="328" font-size="20" font-weight="700" fill="#1e3a8a">Rod Rawls &amp; Mark Hagen</text>'
            '<text x="140" y="366" font-size="18" fill="#334155">AutoLISP Programming: Principles and Techniques</text>'
            '<rect x="115" y="435" width="630" height="125" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="2"/>'
            '<text x="140" y="478" font-size="20" font-weight="700" fill="#166534">Paul Richard</text>'
            '<text x="140" y="516" font-size="18" fill="#334155">Introduction to AutoCAD ders kitapları</text>'
            '<rect x="815" y="205" width="665" height="530" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="2.2"/>'
            '<text x="845" y="252" font-size="21" font-weight="700" fill="#92400e">Uygulanan Akademik Kaynak Kuralı</text>'
            '<text x="845" y="302" font-size="19" fill="#334155">• Telifli ders/başvuru kitaplarından tam metin</text>'
            '<text x="845" y="336" font-size="19" fill="#334155">  veya diyagram kopyası alınmaz.</text>'
            '<text x="845" y="392" font-size="19" fill="#334155">• Açık erişim tam metin doğrulanamadığında</text>'
            '<text x="845" y="426" font-size="19" fill="#334155">  bu durum açıkça not edilir.</text>'
            '<text x="845" y="482" font-size="19" fill="#334155">• Şemalar kendi çizimimizle ve kavram</text>'
            '<text x="845" y="516" font-size="19" fill="#334155">  düzeyinde üretilir.</text>'
        )
        return _svg_wrap(
            w, h,
            "AÇIK ERİŞİM DURUMU VE KAYNAK ŞEFFAFLIĞI",
            "Kaynak Notu • 2026", body,
            "Not: Telifli kaynaklar için açık erişim durumu ve şeffaflık amacıyla eklenmiştir.",
        )

    # Bilinmeyen bir source_id gelirse de kimliğe özel bilgi kartı üretir
    body = (
        '<rect x="50" y="110" width="1460" height="680" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
        f'<text x="85" y="160" font-size="24" font-weight="700" fill="#0f172a">Kaynak Kimliği: {source_id}</text>'
        '<text x="85" y="210" font-size="19" fill="#334155">Bu kaynağa ait özel şema tanımı henüz eklenmemiş; kimliğe özgü özet kartı gösteriliyor.</text>'
    )
    return _svg_wrap(
        w, h,
        f"AKADEMİK KAYNAK ŞEMASI — {source_id.upper()}",
        "Özel Kimlik Şeması", body,
        f"Kaynak kimliği: {source_id}",
    )


ACADEMIC_SOURCES = [
    {
        "id": "tum_measured_survey",
        "topic": "Rölöve (Survey)",
        "slug": "rolove-survey",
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
        "slug": "cad-standartlari",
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
        "slug": "rolove-releve",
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
        "id": "cipa_photogrammetry",
        "topic": "Rölöve (Survey)",
        "slug": "rolove-survey",
        "title": "Fotogrametri, Yer Kontrol Noktaları ve Metrik Vektör Çizim",
        "institution": "CIPA / ISPRS — Açık Erişim Miras Belgeleme Rehberleri",
        "lang": "EN",
        "lang_label": "English (Orijinal) → Türkçe",
        "open_access_note": "Açık erişim CIPA/ISPRS miras belgeleme rehberlerinden derlenmiştir; şema kendi çizimimizdir.",
        "original_text": (
            "Metric documentation combines controlled photographic networks and ground control points so that "
            "orthophotos, point clouds, and vector CAD drawings maintain traceable scale accuracy across "
            "complex historic elevations and vaulted surfaces."
        ),
        "tr_text": (
            "Metrik belgeleme; ortofotoların, nokta bulutlarının ve vektörel CAD çizimlerinin karmaşık tarihi "
            "cepheler ile tonozlu yüzeylerde izlenebilir ölçek doğruluğunu koruması için kontrollü fotoğraf ağlarını "
            "ve yer kontrol noktalarını bir araya getirir."
        ),
        "term_note": "Ground control point (GCP) = arazi/yer kontrol noktası; orthophoto = ölçekli orto görüntü.",
    },
    {
        "id": "cipa_accuracy_control",
        "topic": "Rölöve (Survey)",
        "slug": "rolove-survey",
        "title": "Metrik Belgelemede Kontrol Noktaları, Hata İzleme ve Ölçek Uyumu",
        "institution": "CIPA / ISPRS — Açık Erişim Miras Belgeleme Rehberleri",
        "lang": "EN",
        "lang_label": "English (Orijinal) → Türkçe",
        "open_access_note": "Açık erişim CIPA/ISPRS rehberlerine dayanır; şema kendi SVG çizimimizdir.",
        "original_text": (
            "Metric documentation requires verifiable scale control, documented residual errors at reference "
            "points, and graphic generalization matched to the target drawing scale so survey products "
            "remain reliable for structural and conservation assessment."
        ),
        "tr_text": (
            "Metrik belgeleme; rölöve ürünlerinin yapısal ve koruma değerlendirmeleri için güvenilir kalması "
            "amacıyla doğrulanabilir ölçek kontrolü, referans noktalarındaki artık hataların kaydı ve hedef "
            "çizim ölçeğine uygun grafik genelleme gerektirir."
        ),
        "term_note": "Residual error = artık/kalan sapma hatası; graphic generalization = ölçeğe uygun grafik sadeleştirme/ayrıntı seçimi.",
    },
    {
        "id": "cad_layer_discipline",
        "topic": "CAD Standartları",
        "slug": "cad-standartlari",
        "title": "BYLAYER Özellik Disiplini, Mevcut/Yeni Ayrımı ve Pafta Düzeni",
        "institution": "MIT Design Standards & University of Edinburgh Estates CAD Standards",
        "lang": "EN",
        "lang_label": "English (Orijinal) → Türkçe",
        "open_access_note": "Açık erişim kurumsal CAD standart dokümanlarına dayanır; şema kendi çizimimizdir.",
        "original_text": (
            "Assigning color, linetype, and lineweight by layer keeps drawing control centralized, while "
            "separating existing conditions from proposed interventions prevents ambiguity during review "
            "and site execution."
        ),
        "tr_text": (
            "Renk, çizgi tipi ve çizgi kalınlığını katman üzerinden (by layer) atamak çizim kontrolünü "
            "merkezi tutarken, mevcut durum ile öneri müdahaleleri ayırmak inceleme ve şantiye uygulamasında "
            "belirsizliği önler."
        ),
        "term_note": "ByLayer = nesne özelliklerinin katman tanımından gelmesi; existing vs. proposed = mevcut durum ile öneri müdahale ayrımı.",
    },
    {
        "id": "icomos_conservation",
        "topic": "Koruma & Belgeleme",
        "slug": "koruma-belgeleme",
        "title": "Kültürel Miras Korumada Belgeleme, Bozulma Haritalama ve Müdahale Kaydı",
        "institution": "ICOMOS — Açık Erişim Miras Belgeleme ve Koruma İlkeleri",
        "lang": "EN",
        "lang_label": "English (Orijinal) → Türkçe",
        "open_access_note": "ICOMOS açık erişim belgeleme ilkelerine dayanır; şema kendi SVG çizimimizle üretilmiştir.",
        "original_text": (
            "Heritage documentation should precede, accompany, and follow physical intervention so that "
            "material decay, structural movement, and conservation treatments remain intelligible to "
            "future researchers and custodians."
        ),
        "tr_text": (
            "Miras belgeleme; malzeme bozulmalarının, yapısal hareketlerin ve koruma müdahalelerinin gelecekteki "
            "araştırmacılar ve uygulayıcılar için anlaşılır kalması amacıyla fiziksel müdahaleden önce gelmeli, "
            "sürece eşlik etmeli ve müdahaleyi izlemelidir."
        ),
        "term_note": "Intervention = yapısal/malzeme müdahalesi; intelligible = okunaklı ve anlaşılır kayıt.",
    },
    {
        "id": "icomos_decay_mapping",
        "topic": "Koruma & Belgeleme",
        "slug": "koruma-belgeleme",
        "title": "Bozulma Haritalama, Malzeme Uyumu ve Müdahale İzlenebilirliği",
        "institution": "ICOMOS — Açık Erişim Miras Belgeleme ve Koruma İlkeleri",
        "lang": "EN",
        "lang_label": "English (Orijinal) → Türkçe",
        "open_access_note": "ICOMOS açık erişim ilkelerine dayanır; şema kendi SVG çizimimizle üretilmiştir.",
        "original_text": (
            "Mapping decay patterns and material losses on accurate elevation and plan drawings supports "
            "informed conservation choices and leaves a clear record of treatments for long-term "
            "stewardship."
        ),
        "tr_text": (
            "Bozulma örüntülerini ve malzeme kayıplarını doğru görünüş ve plan çizimleri üzerinde haritalamak, "
            "bilinçli koruma kararlarını destekler ve uzun vadeli bakım için yapılan müdahalelerin açık bir "
            "kaydını bırakır."
        ),
        "term_note": "Decay pattern = bozulma/hasar dağılım örüntüsü; stewardship = uzun vadeli koruma ve bakım sorumluluğu.",
    },
    {
        "id": "krawczyk_autolisp",
        "topic": "AutoLISP",
        "slug": "autolisp",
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
        "slug": "autolisp",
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
        "id": "autolisp_dx_selection",
        "topic": "AutoLISP",
        "slug": "autolisp",
        "title": "AutoLISP Seçim Kümeleri (ssget), DXF Kodları ve Nesne Denetimi",
        "institution": "Açık Erişim AutoLISP Programlama ve CAD Veri Dokümantasyonu",
        "lang": "EN",
        "lang_label": "English (Orijinal) → Türkçe",
        "open_access_note": "Açık erişim teknik dokümantasyon ve uygulama notlarına dayanır; şema kendi çizimimizdir.",
        "original_text": (
            "Filtered selection sets and entity association lists allow AutoLISP routines to inspect object "
            "types, layers, and coordinates programmatically before modifying or reporting drawing elements."
        ),
        "tr_text": (
            "Filtrelenmiş seçim kümeleri ve nesne özellik listeleri; AutoLISP rutinlerinin çizim öğelerini "
            "değiştirmeden veya raporlamadan önce nesne tiplerini, katmanları ve koordinatları programatik "
            "olarak denetlemesini sağlar."
        ),
        "term_note": "Selection set (ssget) = filtreli nesne kümesi; association list (entget) = DXF özellik çiftleri listesi.",
    },
    {
        "id": "autolisp_error_handling",
        "topic": "AutoLISP",
        "slug": "autolisp",
        "title": "AutoLISP'te Yerel Değişkenler, Sistem Ayarları ve Güvenli Çalışma",
        "institution": "Açık Erişim AutoLISP Programlama ve CAD Otomasyon Dokümantasyonu",
        "lang": "EN",
        "lang_label": "English (Orijinal) → Türkçe",
        "open_access_note": "Açık erişim teknik dokümantasyonlara dayanır; şema kendi SVG çizimimizle oluşturulmuştur.",
        "original_text": (
            "Declaring local variables, checking empty selection sets, and restoring modified system "
            "variables such as OSMODE or CLAYER help AutoLISP commands exit cleanly without disrupting "
            "the user's drafting environment."
        ),
        "tr_text": (
            "Yerel değişken tanımlamak, boş seçim kümelerini denetlemek ve OSMODE veya CLAYER gibi değiştirilen "
            "sistem değişkenlerini geri yüklemek, AutoLISP komutlarının kullanıcının çizim ortamını bozmadan "
            "temiz biçimde sonlanmasını sağlar."
        ),
        "term_note": "Local variable = yalnızca ilgili fonksiyon içinde geçerli değişken; system variable = AutoCAD çalışma ortamı ayarı.",
    },
    {
        "id": "authors_open_access_note",
        "topic": "AutoLISP",
        "slug": "autolisp",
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
