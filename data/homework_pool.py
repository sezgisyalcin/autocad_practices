# -*- coding: utf-8 -*-
"""Okul İçin Uygulamalar: Detaylı Kat Planı, Kesit, Görünüş ve Geometrik Çizim Rehberi"""

HOMEWORK_PROJECTS = [
    {
        "id": "hw-bb-kesiti-2-kat-plani",
        "code": "ÖDEV 01",
        "title": "1. Kat Planı Uygulama Çizimi ve B-B / A-A Kesit Taşıma (Ö: 1/50)",
        "source_pdf": "b-b kesiti_2.pdf",
        "scale": "1/50 (Ölçüler cm)",
        "summary": (
            "1340 cm × 1050 cm aks ağı (A–G ve 1–5 aksları) üzerinde kurulan 1. kat planının sıfırdan "
            "çizilmesini; 20 cm ve 10 cm duvarların oluşturulmasını, 18 basamaklı merdivenin (18×15.55/27.5) "
            "ve +2.30 / +3.70 kotlarının işlenmesini, mahal alanlarının yazılmasını ve B–B / A–A kesit "
            "hatlarının çıkarılmasını adım adım anlatır."
        ),
        "steps": [
            {
                "step_no": 1,
                "title": "Çalışma Ortamını Hazırlama, PDF Yönünü Düzeltme ve Katman Kurma",
                "commands_used": ["UNITS", "ROTATE", "LAYER", "LTSCALE"],
                "lisp_title": "AutoLISP ile 1/50 Kat Planı Katmanlarını Tek Komutta Açma",
                "lisp_explanation": (
                    "İlk kez çizim yaparken her katmanı menüden tek tek açmak zaman alır. Aşağıdaki LISP kodunu "
                    "APPLOAD ile yükleyip komut satırına KATMAN150 yazarsan tüm temel katmanlar hazır gelir."
                ),
                "lisp_code": """(defun c:KATMAN150 (/ liste)
  (setq liste
    '(("01_AKS" 1 "CENTER2")
      ("02_KOLON" 7 "Continuous")
      ("03_DUVAR" 2 "Continuous")
      ("04_DOGRAMA" 4 "Continuous")
      ("05_MERDIVEN" 3 "Continuous")
      ("06_OLCU_YAZI" 5 "Continuous")))
  (foreach item liste
    (command "_.-layer" "_M" (car item) "_C" (cadr item) "" "_L" (caddr item) "" ""))
  (princ "\\n01_AKS .. 06_OLCU_YAZI katmanlari olusturuldu.")
  (princ)
)""",
                "tip": "Çizime başlamadan önce UNITS penceresinde Type: Decimal ve Precision: 0.00 seçtiğinden emin ol; böylece girdiğin her sayı cm olarak işlenir.",
                "substeps": [
                    {
                        "code": "1.1",
                        "svg_type": "units_cm",
                        "command_label": "UNITS",
                        "caption": "Çizim birimini cm (Decimal) yapma",
                        "detail": (
                            "Komut satırına UNITS yazıp Enter'a bas. Açılan pencerede Length Type kısmını Decimal, "
                            "Precision değerini 0.00 yap ve Insertion scale birimini Centimeters seç. Bu sayede "
                            "80, 320 veya 1340 gibi değerler doğrudan santimetre olarak çizilir."
                        ),
                    },
                    {
                        "code": "1.2",
                        "svg_type": "rotate_pdf",
                        "command_label": "ROTATE (-90)",
                        "caption": "Yatık duran paftayı okunur konuma çevirme",
                        "detail": (
                            "PDF altlığını çizime eklediğinde pafta 90° sola yatık görünür. ROTATE komutuna gir, "
                            "PDF altlığını seç, Enter'a bas, dönüş merkezi olarak bir köşe noktası göster ve -90 "
                            "yazıp Enter'a bas. Yazılar ve aks harfleri düz konuma gelir."
                        ),
                    },
                    {
                        "code": "1.3",
                        "svg_type": "layers_setup",
                        "command_label": "LAYER + LTSCALE",
                        "caption": "Katmanları ve kesik çizgi ölçeğini ayarlama",
                        "detail": (
                            "LA (LAYER) komutunu açıp aks, kolon, duvar, doğrama, merdiven ve ölçü/yazı için "
                            "ayrı katmanlar oluştur. 01_AKS katmanına kesik-noktalı çizgi tipi (CENTER2) ata ve "
                            "LTSCALE değerini 30–40 aralığına getirerek kesik çizgilerin ekranda seçilmesini sağla."
                        ),
                    },
                ],
            },
            {
                "step_no": 2,
                "title": "A–G ve 1–5 Aks Sisteminin Oluşturulması ve Budanması",
                "commands_used": ["XLINE", "OFFSET", "TRIM", "CIRCLE", "TEXT"],
                "lisp_title": "AutoLISP ile A–G ve 1–5 Akslarını Otomatik Çizme",
                "lisp_explanation": (
                    "80, 320, 130, 300, 395, 115 (toplam 1340 cm) ve 470, 120, 110, 350 (toplam 1050 cm) "
                    "ölçülerini tek tek OFFSET yaparken elin yorulmasın diye AKSA150 komutunu kullanabilirsin."
                ),
                "lisp_code": """(defun c:AKSA150 (/ p0 xlist ylist acc x y)
  (setq p0 (getpoint "\\nA-1 aks kesisimini tikla: "))
  (setq xlist '(0 80 320 130 300 395 115))
  (setq ylist '(0 470 120 110 350))
  (setq acc 0)
  (foreach d xlist
    (setq acc (+ acc d))
    (setq x (+ (car p0) acc))
    (command "_.line" (list x (- (cadr p0) 120)) (list x (+ (cadr p0) 1170)) "")
  )
  (setq acc 0)
  (foreach d ylist
    (setq acc (+ acc d))
    (setq y (+ (cadr p0) acc))
    (command "_.line" (list (- (car p0) 120) y) (list (+ (car p0) 1460) y) "")
  )
  (princ "\\nA-G ve 1-5 akslari cizildi.")
  (princ)
)""",
                "tip": "Aks ağını çizdikten sonra DI (DIST) komutuyla A ile G arasındaki mesafenin 1340, 1 ile 5 arasındaki mesafenin 1050 olduğunu mutlaka kontrol et.",
                "substeps": [
                    {
                        "code": "2.1",
                        "svg_type": "xline_axes",
                        "command_label": "XLINE + OFFSET",
                        "caption": "İlk referans çizgileri ve aks aralıklarını öteleme",
                        "detail": (
                            "01_AKS katmanındayken XL (XLINE) ile V (Vertical) bir düşey çizgi (A aksı) ve H "
                            "(Horizontal) bir yatay çizgi (1 aksı) çiz. Ardından O (OFFSET) komutuyla düşey "
                            "çizgiyi sağa 80, 320, 130, 300, 395, 115 cm; yatay çizgiyi yukarı 470, 120, 110, 350 cm ötele."
                        ),
                    },
                    {
                        "code": "2.2",
                        "svg_type": "trim_bubbles",
                        "command_label": "TRIM + CIRCLE + TEXT",
                        "caption": "Aks uçlarını hizalama ve A–G / 1–5 etiketlerini koyma",
                        "detail": (
                            "Aks çizgilerinin dışarı taşan uçlarını düzgün bir dikdörtgen çerçeve içinde TRIM ile "
                            "budayarak aynı boya getir. Her aks ucuna CIRCLE (örneğin yarıçap 20–25 cm) çizip "
                            "içine TEXT ile A, B, C, D, E, F, G ve 1, 2, 3, 4, 5 harf/rakamlarını yaz."
                        ),
                    },
                ],
            },
            {
                "step_no": 3,
                "title": "Kolonlar, 20 cm / 10 cm Duvarlar ve Kapı-Pencere Boşlukları",
                "commands_used": ["RECTANGLE", "OFFSET", "TRIM", "ARC", "BLOCK"],
                "lisp_title": "AutoLISP ile Duvar Üzerinde Hızlı Boşluk Açma",
                "lisp_explanation": (
                    "Kapı veya pencere genişliğini girip duvar çizgisi üzerinde başlangıç ve yön seçtiğinde "
                    "BREAK komutuyla boşluğu hızlıca açar."
                ),
                "lisp_code": """(defun c:KAPIPENC (/ gen p1 p2 ang p3)
  (setq gen (getreal "\\nBosluk genisligi (orn. 90 kapi veya 120 pencere): "))
  (setq p1 (getpoint "\\nDuvar uzerinde baslangic noktasi: "))
  (setq p2 (getpoint p1 "\\nBosluk yonunu goster: "))
  (setq ang (angle p1 p2))
  (setq p3 (polar p1 ang gen))
  (command "_.break" p1 p3)
  (princ)
)""",
                "tip": "Duvar çizgilerini birbirine bağlarken önce duvarları çiz, sonra kapı ve pencere boşluklarını aç; boşluk açtıktan sonra duvar uçlarını TRIM ile temizle.",
                "substeps": [
                    {
                        "code": "3.1",
                        "svg_type": "columns_place",
                        "command_label": "RECTANGLE + HATCH",
                        "caption": "Aks düğümlerine kolonları yerleştirme ve tarama",
                        "detail": (
                            "02_KOLON katmanına geç. Aks kesişimlerindeki taşıyıcı kolonları REC (RECTANGLE) ile "
                            "çiz (paftadaki konum ve kaçıklıklara göre) ve içlerini H (HATCH) komutunda SOLID "
                            "deseni seçerek koyu tarama ile doldur."
                        ),
                    },
                    {
                        "code": "3.2",
                        "svg_type": "walls_offset",
                        "command_label": "OFFSET + TRIM",
                        "caption": "20 cm ana duvarları ve 10 cm iç bölme duvarlarını çizme",
                        "detail": (
                            "03_DUVAR katmanında dış duvarları ve ana akslar üzerindeki duvarları 20 cm kalınlıkta, "
                            "banyo/WC/hol/gece holü gibi iç bölme duvarlarını 10 cm kalınlıkta çiz. Kesişen "
                            "duvar çizgilerinin iç kısmında kalan gereksiz çizgileri TRIM ile temizle."
                        ),
                    },
                    {
                        "code": "3.3",
                        "svg_type": "doors_windows",
                        "command_label": "TRIM + ARC + BLOCK",
                        "caption": "Kapı/pencere boşluklarını açma ve açılım yaylarını çizme",
                        "detail": (
                            "Ölçü çizgilerindeki yerlere göre 120/130 pencereler, 60/60 ıslak hacim pencereleri, "
                            "100/220 giriş kapısı ve 90/220 oda kapıları için duvar üzerinde boşluk aç. 04_DOGRAMA "
                            "katmanında pencere kasalarını ve kapı kanadı + 90° ARC açılım yayını çizip BLOCK yap."
                        ),
                    },
                ],
            },
            {
                "step_no": 4,
                "title": "18 Basamaklı Merdiven, Balkon, Ölçülendirme ve Kesit Çizgileri",
                "commands_used": ["OFFSET", "DIMLINEAR", "DIMCONTINUE", "MTEXT", "LINE"],
                "lisp_title": "AutoLISP ile Ardışık Merdiven Rıht Numarası Yazma",
                "lisp_explanation": (
                    "18×15.55/27.5 merdiveninde rıht numaralarını tek tek yazmak yerine başlangıç numarası, "
                    "basamak adedi ve 27.5 cm basamak genişliğini vererek sırayla yazdırabilirsin."
                ),
                "lisp_code": """(defun c:RIHTNO (/ bas adet gen p0 ang i pt)
  (setq bas (getint "\\nBaslangic riht no (orn. 1): "))
  (setq adet (getint "\\nKac riht yazilacak (orn. 8): "))
  (setq gen (getreal "\\nBasamak genisligi (27.5): "))
  (setq p0 (getpoint "\\nIlk basamak noktasi: "))
  (setq ang (getangle p0 "\\nMerdiven cikis yonunu tikla: "))
  (setq i 0)
  (repeat adet
    (setq pt (polar p0 ang (* i gen)))
    (command "_.text" "_MC" pt 10 0 (itoa (+ bas i)))
    (setq i (1+ i))
  )
  (princ)
)""",
                "tip": "B–B ve A–A kesit çizgilerini çizerken hem kesitin geçtiği hattı hem de kesitin hangi yöne baktığını gösteren okları mutlaka çiz.",
                "substeps": [
                    {
                        "code": "4.1",
                        "svg_type": "stairs_steps",
                        "command_label": "OFFSET + POLYLINE",
                        "caption": "18 rıhtlı merdiven, +2.30 / +3.70 kotları ve balkon",
                        "detail": (
                            "05_MERDIVEN katmanında 27.5 cm basamak genişliğiyle 1–8 ve 10–18 rıht çizgilerini "
                            "oluştur; çıkış yönü çizgisini ve okunu ekle. +2.30 ve +3.70 kot etiketlerini ve "
                            "sağdaki BALKON sınırını çiz."
                        ),
                    },
                    {
                        "code": "4.2",
                        "svg_type": "dims_labels",
                        "command_label": "DIMLINEAR + DIMCONTINUE",
                        "caption": "Dış/iç ölçülendirme, mahal yazıları ve B–B / A–A kesit hatları",
                        "detail": (
                            "06_OLCU_YAZI katmanında DLI (DIMLINEAR) ile ilk ölçüyü al, ardından DCO (DIMCONTINUE) "
                            "ile zincir ölçülendirmeyi sürdür. Mahal adlarını (Salon 29.40 m², Mutfak 14.60 m² vb.) "
                            "ve B–B ile A–A kesit çizgilerini bakış oklarıyla birlikte yerleştir."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "id": "hw-kat-kesit-gorunus",
        "code": "ÖDEV 02",
        "title": "Kat Planlarından Kesit (A–A) ve Ön Cephe Görünüşü Çizimi (1/50)",
        "source_pdf": "PLAN-KESİT-GÖRÜNÜŞ SORUSU-Model.pdf",
        "scale": "1/50 (Ölçüler cm)",
        "summary": (
            "Zemin ve 1. kat planlarından yararlanarak A–A kesiti ve ön cephe görünüşünün nasıl "
            "çıkarılacağını anlatır: zemin kata (+0.90) 6 rıht, 1. kata (+3.70) 18 rıht (280/18 = 15,56 cm), "
            "10 cm döşeme + 50 cm kiriş, -1.30 kotlu tekil temel (75×30 sömel, 50 duvar, 10 grobeton, 15 blokaj) "
            "ve %33 eğimli kırma çatı detaylarını kapsar."
        ),
        "steps": [
            {
                "step_no": 1,
                "title": "Plandan Düşey Taşıma, Temel ve Döşeme/Kiriş Kesiti",
                "commands_used": ["XLINE", "OFFSET", "RECTANGLE", "TRIM", "HATCH"],
                "lisp_title": "AutoLISP ile -1.30, +0.90 ve +3.70 Kot Çizgilerini Çizme",
                "lisp_explanation": (
                    "Kesit ve görünüşe başlamadan önce temel tabanı (-1.30), sömel üstü (-1.00), zemin kat "
                    "(+0.90) ve 1. kat (+3.70) yatay kot çizgilerini tek komutla oluşturur."
                ),
                "lisp_code": """(defun c:KESITKOT (/ p0 sol sag kotlar)
  (setq p0 (getpoint "\\n0.00 referans noktasini tikla: "))
  (setq sol (- (car p0) 200))
  (setq sag (+ (car p0) 1600))
  (setq kotlar '(-130 -100 0 90 370))
  (foreach k kotlar
    (command "_.line" (list sol (+ (cadr p0) k)) (list sag (+ (cadr p0) k)) "")
  )
  (princ "\\nTemel ve kat kotlari cizildi.")
  (princ)
)""",
                "tip": "Kat yüksekliği 280 cm ve rıht sayısı 18 olduğundan her rıht yüksekliği 280 / 18 = 15,56 cm'dir; kesitte basamakları bu yükseklikle çık.",
                "substeps": [
                    {
                        "code": "1.1",
                        "svg_type": "section_levels",
                        "command_label": "XLINE (V) + OFFSET",
                        "caption": "Aks/duvar çizgilerini taşıma ve kat kotlarını çizme",
                        "detail": (
                            "Plandaki A–A kesit hattı boyunca kesilen duvar, kolon ve pencere kenarlarından XLINE "
                            "ile düşey çizgiler indir/çıkar. Yatayda -1.30 temel kotu, +0.90 zemin kat kotu ve "
                            "+3.70 1. kat kotu çizgilerini oluştur."
                        ),
                    },
                    {
                        "code": "1.2",
                        "svg_type": "section_foundation",
                        "command_label": "RECTANGLE + OFFSET + TRIM",
                        "caption": "Tekil temel (-1.30), grobeton, blokaj, 10 cm döşeme ve 50 cm kiriş",
                        "detail": (
                            "Her kolon altında -1.30 kotundan başlayarak 75 cm genişliğinde ve 30 cm yüksekliğinde "
                            "sömel çiz; üstüne 50 cm temel duvarı yerleştir. Altına 10 cm grobeton ve 15 cm "
                            "blokaj ile döşeme altına hatıl ekle; kat döşemelerini 10 cm, alt kirişleri 50 cm çiz."
                        ),
                    },
                ],
            },
            {
                "step_no": 2,
                "title": "%33 Eğimli Kırma Çatı ve Ön Cephe Görünüşü",
                "commands_used": ["LINE", "OFFSET", "TRIM", "HATCH"],
                "lisp_title": "AutoLISP ile %33 Eğimli Çatı Çizgisi Çizme",
                "lisp_explanation": (
                    "Yatay mesafeyi girince %33 eğimle (yükseklik = yatay × 0.33) eğimli çatı çizgisini çizer."
                ),
                "lisp_code": """(defun c:KIRMACATI (/ p0 yatay h p1)
  (setq p0 (getpoint "\\nSacaktan baslangic noktasi: "))
  (setq yatay (getreal "\\nYatay izdüşüm mesafesi (cm): "))
  (setq h (* yatay 0.33))
  (setq p1 (list (+ (car p0) yatay) (+ (cadr p0) h)))
  (command "_.line" p0 p1 "")
  (princ)
)""",
                "tip": "Ön cephe görünüşünde pencere ve kapıların genişliklerini plandan düşey taşı; yüksekliklerini ise kat kotlarına göre hizala.",
                "substeps": [
                    {
                        "code": "2.1",
                        "svg_type": "roof_and_facade",
                        "command_label": "LINE + TRIM + HATCH",
                        "caption": "%33 eğimli kırma çatı ve ön cephe görünüşünün tamamlanması",
                        "detail": (
                            "Çatı izdüşümünü taşıyıp %33 eğimle kırma çatı eğim çizgilerini oluştur. Ön cephe "
                            "görünüşünde cephe sınırını, pencere/kapı açıklıklarını ve merdiven çıkış kotunu "
                            "yerleştirip betonarme, toprak ve duvar taramalarını HATCH ile uygula."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "id": "hw-betonarme-plan",
        "code": "ÖDEV 03",
        "title": "Betonarme Kat Planı Çizimi (35×50 Kolonlar, 3 cm Sıva ve m² Alanlar)",
        "source_pdf": "uygulama _betonarme kat planı_LALE.pdf",
        "scale": "1/50 (Ölçüler cm)",
        "summary": (
            "Dış ölçülendirmeye göre aks yerleşimi, akslara teğet 35×50 cm kolonlar, 20 cm dış ve 10 cm iç "
            "duvarlar, 3 cm iç-dış sıva, merdiven rıhtları, kapı/pencere blokları, tefriş ve oda taban alanlarının "
            "hesaplanıp yazılmasını adım adım açıklar."
        ),
        "steps": [
            {
                "step_no": 1,
                "title": "Akslar, 35×50 Kolonlar, Duvarlar ve 3 cm Sıva",
                "commands_used": ["XLINE", "OFFSET", "RECTANGLE", "TRIM"],
                "lisp_title": "AutoLISP ile 35×50 Kolon Dikdörtgeni Çizme",
                "lisp_explanation": "Köşe noktasını tıklayınca 35×50 cm kolon kutusunu otomatik çizer.",
                "lisp_code": """(defun c:KOL3550 (/ p1 p2)
  (setq p1 (getpoint "\\nKolon kose noktasini sec: "))
  (setq p2 (list (+ (car p1) 35.0) (+ (cadr p1) 50.0)))
  (command "_.rectangle" p1 p2)
  (princ)
)""",
                "tip": "Önce aksları kur, sonra 35×50 kolonları akslara teğet koy; duvarları en son budayarak kolonlarla birleştir.",
                "substeps": [
                    {
                        "code": "1.1",
                        "svg_type": "xline_axes",
                        "command_label": "XLINE + OFFSET",
                        "caption": "Dış ölçülendirmeye göre yatay ve düşey akslar",
                        "detail": (
                            "Paftadaki dış ölçü çizgilerine bakarak yatay ve düşey aksları çiz. Aks kesişimlerinin "
                            "doğru aralıkta olduğundan emin ol."
                        ),
                    },
                    {
                        "code": "1.2",
                        "svg_type": "columns_place",
                        "command_label": "RECTANGLE",
                        "caption": "35×50 cm kolonları akslara teğet yerleştirme",
                        "detail": (
                            "Tüm kolonları 35 cm × 50 cm ölçüsünde RECTANGLE ile çiz ve aks çizgilerine teğet olacak "
                            "şekilde konumlandır."
                        ),
                    },
                    {
                        "code": "1.3",
                        "svg_type": "walls_offset",
                        "command_label": "OFFSET + TRIM",
                        "caption": "20 cm dış duvar, 10 cm iç duvar ve 3 cm iç-dış sıva",
                        "detail": (
                            "Dış duvarları 20 cm, iç bölme duvarlarını 10 cm kalınlıkta çiz; duvarların iç ve dış "
                            "yüzeylerine 3 cm sıva kalınlığı ötele ve gereksiz kesişimleri TRIM ile temizle."
                        ),
                    },
                ],
            },
            {
                "step_no": 2,
                "title": "Merdiven, Doğrama Blokları, Ölçüler, Tefriş ve m² Alanlar",
                "commands_used": ["BLOCK", "INSERT", "DIMLINEAR", "TEXT", "AREA"],
                "lisp_title": "AutoLISP ile Kapalı Odanın m² Alanını Yazdırma",
                "lisp_explanation": "Oda içine tıklayınca BOUNDARY ve AREA ile cm² alanı m²'ye çevirip yazar.",
                "lisp_code": """(defun c:ALANM2 (/ pt m2)
  (setq pt (getpoint "\\nOda icinde bir nokta tikla: "))
  (command "_.-boundary" pt "")
  (command "_.area" "_O" (entlast))
  (setq m2 (/ (getvar "AREA") 10000.0))
  (entdel (entlast))
  (command "_.text" pt 12 0 (strcat (rtos m2 2 2) " m2"))
  (princ)
)""",
                "tip": "Merdiven yuvasına basamakları ölçeğine göre çizip rıht sayılarını mutlaka yaz.",
                "substeps": [
                    {
                        "code": "2.1",
                        "svg_type": "doors_windows",
                        "command_label": "BLOCK + INSERT",
                        "caption": "Kapı ve pencereleri çizip bloklama ve yerleştirme",
                        "detail": (
                            "Kapı ve pencereleri ölçülerine göre çiz, BLOCK komutuyla blok haline getir ve plan "
                            "üzerindeki yerlerine yerleştir."
                        ),
                    },
                    {
                        "code": "2.2",
                        "svg_type": "dims_labels",
                        "command_label": "DIMLINEAR + TEXT",
                        "caption": "İç/dış ölçülendirme, tefriş ve oda alanları (m²)",
                        "detail": (
                            "İç ve dış ölçülendirmeleri yap, tefriş elemanlarını yerleştir ve her odanın taban "
                            "alanını hesaplayıp odanın içine yaz."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "id": "hw-uygulama-3-plan",
        "code": "ÖDEV 04",
        "title": "Uygulama 3: Zemin Kat Planı ve Detay Ölçüleri (900×610)",
        "source_pdf": "uygulama_3-plan.pdf",
        "scale": "1/50 (Ölçüler cm)",
        "summary": (
            "900×610 genel ölçülü zemin kat planında ORTHO açıkken RECTANGLE ile 30 cm dış ve 20 cm iç "
            "duvarların çizilmesini, TRIM ile boşluk açılmasını, K 90/210, K 100/210, P1 130/150 ve P2 80/80 "
            "detaylarının bloklanmasını ve antet doldurulmasını anlatır."
        ),
        "steps": [
            {
                "step_no": 1,
                "title": "ORTHO Açıkken RECTANGLE ile 30/20 cm Duvarlar ve TRIM",
                "commands_used": ["UNITS", "LAYER", "RECTANGLE", "TRIM"],
                "lisp_title": "AutoLISP ile Ölçülü Dikdörtgen Duvar Parçası Çizme",
                "lisp_explanation": "Başlangıç köşesi ile genişlik/yükseklik girerek duvar dikdörtgeni çizer.",
                "lisp_code": """(defun c:DUVKUTU (/ p1 w h)
  (setq p1 (getpoint "\\nBaslangic kosesi: "))
  (setq w (getreal "\\nGenislik (cm): "))
  (setq h (getreal "\\nYukseklik (cm): "))
  (command "_.rectangle" p1 (list (+ (car p1) w) (+ (cadr p1) h)))
  (princ)
)""",
                "tip": "İç kapılar duvara 10 cm mesafeden başlar; dosya adını OkulNo_Ad_Soyadı_Uyg3.dwg olarak kaydet.",
                "substeps": [
                    {
                        "code": "1.1",
                        "svg_type": "layers_setup",
                        "command_label": "UNITS + LAYER",
                        "caption": "Birim (cm) ve eleman katmanlarının hazırlanması",
                        "detail": (
                            "UNITS ayarını cm yap; duvar, kapı, pencere, ölçülendirme ve tefriş için ayrı katmanlar "
                            "açıp renk, çizgi tipi ve kalem kalınlıklarını ayarla."
                        ),
                    },
                    {
                        "code": "1.2",
                        "svg_type": "walls_offset",
                        "command_label": "RECTANGLE + TRIM",
                        "caption": "30 cm dış ve 20 cm iç duvarları bütün çizip TRIM ile kırpma",
                        "detail": (
                            "ORTHO (F8) açıkken RECTANGLE ile 30 cm dış duvarları ve 20 cm iç duvarları bütün "
                            "gibi çiz; kapı ve pencere boşluklarını TRIM ile kırp."
                        ),
                    },
                ],
            },
            {
                "step_no": 2,
                "title": "Detay Blokları, Kot/Kuzey İşareti, Tarama ve Antet",
                "commands_used": ["BLOCK", "HATCH", "DIMLINEAR", "MTEXT"],
                "lisp_title": "AutoLISP ile +0.90 Kot Metni Yazdırma",
                "lisp_explanation": "Seçilen noktaya kot değerini hızlıca yerleştirir.",
                "lisp_code": """(defun c:KOT090 (/ pt)
  (setq pt (getpoint "\\n+0.90 kot noktasini tikla: "))
  (command "_.text" pt 10 0 "+0.90")
  (princ)
)""",
                "tip": "Çizimi çerçeve içine aldıktan sonra antetteki Adı Soyadı, Okul No, Tarih ve UYG No:3 alanlarını eksiksiz doldur.",
                "substeps": [
                    {
                        "code": "2.1",
                        "svg_type": "doors_windows",
                        "command_label": "BLOCK + HATCH",
                        "caption": "K 90/210, K 100/210, P1 130/150, P2 80/80 blokları ve duvar taraması",
                        "detail": (
                            "Detay çizimindeki ölçülere göre kapı ve pencereleri çizip blokla; duvar içlerini "
                            "malzemesine uygun HATCH deseniyle tara."
                        ),
                    },
                    {
                        "code": "2.2",
                        "svg_type": "dims_labels",
                        "command_label": "DIMLINEAR + MTEXT",
                        "caption": "Ölçülendirme, mahal adları, kuzey oku, kesit çizgileri ve antet",
                        "detail": (
                            "İç/dış ölçüleri ve mahal isimlerini yaz; kuzey işareti, +0.90 kot işareti, bacalar "
                            "ve kesit çizgilerini ekleyip çerçeve ve anteti tamamla."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "id": "hw-turk-bayragi",
        "code": "ÖDEV 05",
        "title": "Türk Bayrağı Çizimi (2893 Sayılı Kanun Oranları: G=150, L=225)",
        "source_pdf": "türk bayrağı çizimi.pdf & RECTANGLE-polygon UYGULAMALARI.pdf",
        "scale": "G = 150, L = 225",
        "summary": (
            "Genişlik G = 150 ve boy L = 225 ölçülerinde M = 5 uçkurluk, A = 75 dış ay merkezi mesafesi, "
            "B = Ø75 dış ay dairesi, C = 9,375 merkezler arası fark, D = Ø60 iç ay dairesi, E = 50 yıldız mesafesi "
            "ve F = Ø37,5 yıldız dairesi oranlarıyla Türk Bayrağı'nın çizimini anlatır."
        ),
        "steps": [
            {
                "step_no": 1,
                "title": "Bayrak Dikdörtgeni, Ay Daireleri ve 5 Köşeli Yıldız",
                "commands_used": ["RECTANGLE", "CIRCLE", "POLYGON", "TRIM", "HATCH"],
                "lisp_title": "AutoLISP ile Bayrak Ay Dairelerini Çizme",
                "lisp_explanation": "Bayrağın sol alt köşesine tıklayınca Ø75 dış ve Ø60 iç ay dairelerini çizer.",
                "lisp_code": """(defun c:AYHILAL (/ p0 c1 c2)
  (setq p0 (getpoint "\\nBayrak sol alt kosesini tikla: "))
  (setq c1 (list (+ (car p0) 75.0) (+ (cadr p0) 75.0)))
  (setq c2 (list (+ (car c1) 9.375) (cadr c1)))
  (command "_.circle" c1 "_D" 75.0)
  (command "_.circle" c2 "_D" 60.0)
  (princ)
)""",
                "tip": "CIRCLE komutunda çap girmek için D (Diameter) seçeneğini kullan; yarıçapla karıştırma.",
                "substeps": [
                    {
                        "code": "1.1",
                        "svg_type": "flag_rect_hoist",
                        "command_label": "RECTANGLE + LINE",
                        "caption": "225×150 bayrak dikdörtgeni ve M = 5 uçkurluk şeridi",
                        "detail": (
                            "225 birim genişliğinde ve 150 birim yüksekliğinde dikdörtgen çiz; sol kenardan 5 birim "
                            "içeride dikey uçkurluk çizgisini oluştur."
                        ),
                    },
                    {
                        "code": "1.2",
                        "svg_type": "flag_crescent_star",
                        "command_label": "CIRCLE + POLYGON + HATCH",
                        "caption": "Ø75/Ø60 ay daireleri, Ø37,5 yıldız dairesi ve tarama",
                        "detail": (
                            "A=75 mesafede Ø75 dış daire ve C=9,375 sağında Ø60 iç daire çiz; E=50 mesafede Ø37,5 "
                            "daire içine 5 köşeli yıldızı yerleştirip hilal ve yıldız alanlarını düzenle."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "id": "hw-yildiz-geometrileri",
        "code": "ÖDEV 06",
        "title": "Sekizgen Yıldız, Ongen Yıldız ve Geometrik Yıldız Çizimleri",
        "source_pdf": "sekizgen yıldız çizimi-Model.pdf, yıldız.pdf & RECTANGLE-polygon UYGULAMALARI.pdf",
        "scale": "R35/R91, R34/R89 ve 154/50",
        "summary": (
            "Eş merkezli iki daire ve içlerine çizilen POLYGON çokgenlerin köşelerinin birer veya ikişer "
            "atlanarak birleştirilmesiyle yıldızların oluşturulmasını, EXTEND ve TRIM ile temizlenmesini "
            "ve BOUNDARY + 5 mm OFFSET ile kalınlık verilmesini anlatır."
        ),
        "steps": [
            {
                "step_no": 1,
                "title": "Eş Merkezli Daireler, 8/10 Kenarlı Çokgenler ve Yıldız Kolları",
                "commands_used": ["CIRCLE", "POLYGON", "LINE", "EXTEND", "TRIM"],
                "lisp_title": "AutoLISP ile Eş Merkezli İki Daire Çizme",
                "lisp_explanation": "Merkez seçip iki yarıçapı (ör. 35 ve 91 veya 34 ve 89) tek komutla çizer.",
                "lisp_code": """(defun c:IKIDAIRE (/ c r1 r2)
  (setq c (getpoint "\\nMerkez noktasi: "))
  (setq r1 (getreal "\\nIc yaricap (orn. 35 veya 34): "))
  (setq r2 (getreal "\\nDis yaricap (orn. 91 veya 89): "))
  (command "_.circle" c r1)
  (command "_.circle" c r2)
  (princ)
)""",
                "tip": "Köşeleri birleştirirken OSNAP içinde Endpoint (END) ve Intersection (INT) açık olsun.",
                "substeps": [
                    {
                        "code": "1.1",
                        "svg_type": "star_circles_poly",
                        "command_label": "CIRCLE + POLYGON",
                        "caption": "Eş merkezli daireler ve içlerine 8/10 gen çizimi",
                        "detail": (
                            "Aynı merkezden R35 ve R91 (sekizgen yıldız) veya R34 ve R89 (ongen yıldız) daireleri "
                            "çiz; içlerine POLYGON (Inscribed) komutuyla 8 veya 10 kenarlı çokgenler yerleştir."
                        ),
                    },
                    {
                        "code": "1.2",
                        "svg_type": "star_connect_trim",
                        "command_label": "LINE + EXTEND + TRIM",
                        "caption": "Köşeleri atlayarak birleştirme, uzatma ve budama",
                        "detail": (
                            "İç çokgenin köşelerini 1 atlayarak (sekizgen) veya 2 atlayarak (ongen) LINE ile birleştir; "
                            "kenarları dış çembere EXTEND ile uzat ve fazla çizgileri TRIM ile temizle."
                        ),
                    },
                ],
            },
            {
                "step_no": 2,
                "title": "BOUNDARY ile Kapalı Alan ve 5 mm OFFSET",
                "commands_used": ["BOUNDARY", "OFFSET"],
                "lisp_title": "AutoLISP ile Seçili Nesneyi İçeri Öteleme",
                "lisp_explanation": "Öteleme mesafesini (ör. 5 mm) sorup seçilen sınırı öteler.",
                "lisp_code": """(defun c:OTEL5 (/ d ent pt)
  (setq d (getreal "\\nOteleme mesafesi (orn. 5): "))
  (setq ent (car (entsel "\\nOtelenecek nesneyi sec: ")))
  (setq pt (getpoint "\\nIc/dis yon sec: "))
  (command "_.offset" d ent pt "")
  (princ)
)""",
                "tip": "BOUNDARY komutunda tıkladığın bölgede açık köşe kalmadığından emin ol.",
                "substeps": [
                    {
                        "code": "2.1",
                        "svg_type": "star_boundary_offset",
                        "command_label": "BOUNDARY + OFFSET",
                        "caption": "Kapalı sınır oluşturma ve 5 mm öteleme",
                        "detail": (
                            "BO (BOUNDARY) ile kapalı alanı oluştur; ardından OFFSET komutuyla 5 mm içeriye "
                            "öteleyerek çizgi kalınlığı/şerit etkisini elde et."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "id": "hw-spline-divide-hatch",
        "code": "ÖDEV 07",
        "title": "SPLINE, DIVIDE, MEASURE, HATCH ve RAY Uygulamaları",
        "source_pdf": "spline-divide-hatch-ray-uygulamalar.pdf & Tarama uygulamas.pdf",
        "scale": "Çeşitli Ölçekler",
        "summary": (
            "SPLINE + MIRROR/ARRAY ile desen çizimi, döner/yarım döner merdivenlerde DIVIDE uygulaması, "
            "Kuzey Yıldızı ve Temel Kesiti'nde HATCH taramaları ile HATCH-RAY uygulamasını adım "
            "adım açıklar."
        ),
        "steps": [
            {
                "step_no": 1,
                "title": "SPLINE Eğrileri, MIRROR/ARRAY ve DIVIDE ile Merdiven Bölme",
                "commands_used": ["SPLINE", "MIRROR", "ARRAYPOLAR", "DIVIDE", "LINE"],
                "lisp_title": "AutoLISP ile Nesneyi Eşit Parçalara Bölme (DIVIDE)",
                "lisp_explanation": "Çizgi veya yayı seçip parça sayısını girerek DIVIDE çalıştırır.",
                "lisp_code": """(defun c:ESITBOL (/ ent n)
  (setq ent (car (entsel "\\nBolunecek cizgi veya yayi sec: ")))
  (setq n (getint "\\nKac esit parcaya bolunsun: "))
  (command "_.divide" ent n)
  (princ)
)""",
                "tip": "DIVIDE noktaları görünmüyorsa PTYPE değerini değiştirerek noktaları belirgin hale getir.",
                "substeps": [
                    {
                        "code": "1.1",
                        "svg_type": "spline_motif_mirror",
                        "command_label": "SPLINE + MIRROR + ARRAY",
                        "caption": "Yumuşak eğrilerle desen oluşturma ve simetri/dizi",
                        "detail": (
                            "SPLINE komutuyla motif eğrisini çiz; simetrik parçalarda MIRROR, dairesel tekrarlarda "
                            "ARRAYPOLAR ile deseni çoğalt."
                        ),
                    },
                    {
                        "code": "1.2",
                        "svg_type": "divide_spiral_stair",
                        "command_label": "DIVIDE + LINE",
                        "caption": "Döner/yarım döner merdivende eşit rıht noktaları",
                        "detail": (
                            "Merdiven yayını (örneğin R35, R120 döner merdiven veya yarım döner merdiven) DIVIDE ile "
                            "eşit parçalara böl ve oluşan noktalardan merkez veya kenar doğrultusunda rıht çizgileri çiz."
                        ),
                    },
                ],
            },
            {
                "step_no": 2,
                "title": "Temel Kesiti, Kuzey Yıldızı ve Yapı Elemanı Taramaları (HATCH)",
                "commands_used": ["LINE", "OFFSET", "TRIM", "HATCH", "RAY"],
                "lisp_title": "AutoLISP ile Kapalı Alana Hızlı Tarama Uygulama",
                "lisp_explanation": "Desen adı, ölçek ve iç nokta vererek tarama ekler.",
                "lisp_code": """(defun c:TARAMA (/ desen olcek pt)
  (setq desen (getstring "\\nDesen adi (orn. ANSI31 veya SOLID): "))
  (setq olcek (getreal "\\nOlcek (orn. 1.0): "))
  (setq pt (getpoint "\\nKapali alan icini tikla: "))
  (command "_.-hatch" "_P" desen olcek 0 pt "")
  (princ)
)""",
                "tip": "Temel kesitinde +0.00, +0.50, +0.35, +0.25, -0.90, -1.15 ve -1.40 kotlarını ve malzeme katmanlarını (parke, yalıtım, grobeton, blokaj, toprak dolgu) doğru sırayla çiz.",
                "substeps": [
                    {
                        "code": "2.1",
                        "svg_type": "foundation_section_detail",
                        "command_label": "LINE + OFFSET + TRIM",
                        "caption": "Temel kesiti ve Kuzey Yıldızı geometrisi",
                        "detail": (
                            "Temel kesitinde 50 cm duvar, 70 cm orta kesim, 20 cm kademeler, parke (3 cm), yalıtım (2 cm), "
                            "grobeton (15 cm), blokaj (10 cm) ve toprak dolgu sınırlarını kapalı çiz."
                        ),
                    },
                    {
                        "code": "2.2",
                        "svg_type": "hatch_ray_patterns",
                        "command_label": "HATCH + RAY",
                        "caption": "Malzeme taramaları ve HATCH-RAY uygulaması",
                        "detail": (
                            "Toprak, blokaj, su izolasyonu, betonarme, grobeton, ahşap, tuğla ve taş desenlerini "
                            "ilgili kapalı alanlara HATCH ile uygula; RAY ile ışın çizgileri ve tarama desenini çalıştır."
                        ),
                    },
                ],
            },
        ],
    },
]
