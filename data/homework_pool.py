# -*- coding: utf-8 -*-
"""Okul İçin Uygulamalar: PDF Paftalardan Adım Adım AutoCAD ve AutoLISP Rehberi"""

HOMEWORK_PROJECTS = [
    {
        "id": "hw-kat-kesit-gorunus",
        "code": "ÖDEV 01",
        "title": "Zemin & 1. Kat Planından A-A Kesiti ve Ön Cephe Görünüşü (1/50)",
        "source_pdf": "PLAN-KESİT-GÖRÜNÜŞ SORUSU-Model.pdf",
        "scale": "1/50 (Ölçüler cm)",
        "summary": (
            "2 katlı yapıda zemin kata (+0.90) 6 rıhtla, 1. kata (+3.70) 18 rıhtla (280/18 = 15,56 cm) çıkılan "
            "projede A-A kesiti, ön cephe görünüşü, %33 eğimli kırma çatı, 10 cm döşeme + 50 cm kiriş ve "
            "-1.30 kotlu tekil temel (75×30 cm sömel, 50 cm duvar, 10 cm grobeton, 15 cm blokaj) çizilir."
        ),
        "steps": [
            {
                "step_no": 1,
                "svg_type": "axes_project",
                "title": "Plan Akslarını ve Kotları Düşey Taşıma",
                "autocad_steps": [
                    "UNITS komutu ile birimi cm (Decimal) yap ve önce 01_AKS, 02_TEMEL, 03_KIRIŞ_DOSEME, 04_DUVAR, 05_CATI, 06_OLCU katmanlarını aç.",
                    "Zemin ve 1. kat planındaki düşey akslardan ve duvar/kolon kenarlarından XLINE (V) ile aşağı veya yukarı düşey referans çizgileri taşı.",
                    "Kotları yatay çizgilerle (OFFSET) belirle: Temel tabanı -1.30, sömel üstü -1.00 (30 cm yükseklik), zemin kat +0.90, 1. kat +3.70 (280 cm yükseklik)."
                ],
                "commands_used": ["UNITS", "LAYER", "XLINE", "OFFSET"],
                "lisp_title": "AutoLISP ile Kat Kotlarını Tek Komutta Çizme",
                "lisp_explanation": "Zemin (+0.90), 1. kat (+3.70) ve temel (-1.30) gibi yatay kot çizgilerini tek seferde çizer.",
                "lisp_code": """(defun c:KOTCIZ (/ p0 x1 x2 kotlar)
  (setq p0 (getpoint "\\nSol alt referans noktasi (0.00 hizasi): "))
  (setq x1 (- (car p0) 200) x2 (+ (car p0) 1500))
  (setq kotlar '(-130 -100 0 90 370))
  (foreach k kotlar
    (command "_.line" (list x1 (+ (cadr p0) k)) (list x2 (+ (cadr p0) k)) "")
  )
  (princ "\\nKot cizgileri olusturuldu.")
  (princ)
)""",
                "tip": "Düşey taşımada ORTHO (F8) açık olsun; böylece kesit ve görünüş çizgileri kaymaz."
            },
            {
                "step_no": 2,
                "svg_type": "foundation_beam",
                "title": "Tekil Temel, Grobeton, Blokaj, Kiriş ve Döşeme",
                "autocad_steps": [
                    "Her kolon altına -1.30 kotundan başlayarak 75 cm genişlik ve 30 cm yükseklikte sömel çiz; üzerine 50 cm temel duvarı oturt.",
                    "Temel altında döşeme altına hatıl, altına 10 cm grobeton ve en alta 15 cm blokaj katmanlarını OFFSET ile oluştur.",
                    "Kat döşemelerini 10 cm kalınlıkta, altlarındaki kirişleri ise 50 cm yükseklikte çizip TRIM ile birleşimleri temizle."
                ],
                "commands_used": ["RECTANGLE", "OFFSET", "TRIM", "HATCH"],
                "lisp_title": "AutoLISP ile Tekil Temel Sömel Kutusu Çizme",
                "lisp_explanation": "Kolon aks merkezine tıklayınca 75×30 cm sömel dikdörtgenini otomatik çizer.",
                "lisp_code": """(defun c:SOMEL (/ pm p1 p2)
  (setq pm (getpoint "\\nSomel alt orta noktasini sec: "))
  (setq p1 (list (- (car pm) 37.5) (cadr pm)))
  (setq p2 (list (+ (car pm) 37.5) (+ (cadr pm) 30.0)))
  (command "_.rectangle" p1 p2)
  (princ)
)""",
                "tip": "Rıht yüksekliği 280 / 18 = 15,56 cm'dir; merdiven kesitinde rıhtları bu ölçüyle taşı."
            },
            {
                "step_no": 3,
                "svg_type": "roof_elevation",
                "title": "%33 Eğimli Kırma Çatı ve Ön Cephe Görünüşü",
                "autocad_steps": [
                    "Çatı izdüşümünü saçak hizasına taşı; %33 eğim (yaklaşık 1/3 yükseklik/yatay oran) ile kırma çatı mahya ve mahmuz çizgilerini oluştur.",
                    "Ön cephe görünüşünde pencere/kapı denizlik ve lento kotlarını yatay çizgilerle hizala, HATCH ile malzeme taramalarını ekle."
                ],
                "commands_used": ["LINE", "OFFSET", "TRIM", "HATCH"],
                "lisp_title": "AutoLISP ile %33 Eğimli Çatı Eğim Çizgisi Çizme",
                "lisp_explanation": "Saçak başlangıç noktası ve yatay izdüşüm mesafesinden %33 eğimle tepe noktasına çizgi çeker.",
                "lisp_code": """(defun c:CATI33 (/ p0 yatay yuk p1)
  (setq p0 (getpoint "\\nSaçak baslangic noktasi: "))
  (setq yatay (getreal "\\nYatay mesafe (cm): "))
  (setq yuk (* yatay 0.33))
  (setq p1 (list (+ (car p0) yatay) (+ (cadr p0) yuk)))
  (command "_.line" p0 p1 "")
  (princ)
)""",
                "tip": "Görünüşte görünmeyen arka çizgileri kesikli çizgi (HIDDEN) ile göster."
            }
        ]
    },
    {
        "id": "hw-betonarme-plan",
        "code": "ÖDEV 02",
        "title": "Betonarme Kat Planı Çizimi (35×50 Kolonlar & Sıva/Tefriş)",
        "source_pdf": "uygulama _betonarme kat planı_LALE.pdf",
        "scale": "1/50 (Ölçüler cm)",
        "summary": (
            "Önce yatay ve düşey akslar dış ölçülendirmeye göre kurulur; 35×50 cm kolonlar akslara teğet yerleştirilir. "
            "Dış duvarlar 20 cm, iç duvarlar 10 cm, iç-dış sıva 3 cm çizilir; merdiven, doğramalar, ölçüler, tefriş ve oda alanları eklenir."
        ),
        "steps": [
            {
                "step_no": 1,
                "svg_type": "columns_walls",
                "title": "Akslar, 35×50 Kolonlar ve 20/10 cm Duvar + 3 cm Sıva",
                "autocad_steps": [
                    "Dış ölçülendirmeye göre yatay ve düşey aksları çiz.",
                    "Tüm kolonları 35×50 cm ölçüsünde RECTANGLE ile çizip akslara teğet konumlandır.",
                    "Dış duvarları 20 cm, iç duvarları 10 cm kalınlıkta çiz; iç ve dış yüzeylere 3 cm sıva çizgisi ötele."
                ],
                "commands_used": ["XLINE", "OFFSET", "RECTANGLE", "TRIM"],
                "lisp_title": "AutoLISP ile 35×50 Kolon Çizme Komutu",
                "lisp_explanation": "Başlangıç köşesinden 35×50 cm kolon dikdörtgenini tek komutla çizer.",
                "lisp_code": """(defun c:KOL3550 (/ p1 p2)
  (setq p1 (getpoint "\\nKolon kose noktasi: "))
  (setq p2 (list (+ (car p1) 35.0) (+ (cadr p1) 50.0)))
  (command "_.rectangle" p1 p2)
  (princ)
)""",
                "tip": "Merdiven yuvasına basamakları ölçeğine göre çizip rıht numaralarını mutlaka yaz."
            },
            {
                "step_no": 2,
                "svg_type": "doors_area",
                "title": "Kapı/Pencere Blokları, Ölçülendirme, Tefriş ve m² Alanlar",
                "autocad_steps": [
                    "Kapı ve pencereleri çizip BLOCK komutuyla blokla ve plan üzerine yerleştir.",
                    "İç ve dış ölçülendirmeleri yap, tefriş elemanlarını ekle ve her odanın taban alanını (m²) hesaplayıp yaz."
                ],
                "commands_used": ["BLOCK", "INSERT", "DIMLINEAR", "TEXT", "AREA"],
                "lisp_title": "AutoLISP ile Seçili Kapalı Alanı m² Yazdırma",
                "lisp_explanation": "Oda içindeki noktaya tıklayınca alanı cm²'den m²'ye çevirip yazar.",
                "lisp_code": """(defun c:ODAM2 (/ pt m2)
  (setq pt (getpoint "\\nOda icinde bir nokta sec: "))
  (command "_.-boundary" pt "")
  (command "_.area" "_O" (entlast))
  (setq m2 (/ (getvar "AREA") 10000.0))
  (entdel (entlast))
  (command "_.text" pt 12 0 (strcat (rtos m2 2 2) " m2"))
  (princ)
)""",
                "tip": "Alan hesabında duvar kalınlıklarını oda sınırına dahil etmemeye dikkat et."
            }
        ]
    },
    {
        "id": "hw-uygulama-3-plan",
        "code": "ÖDEV 03",
        "title": "Uygulama 3: Zemin Kat Planı ve Detay Ölçüleri (900×610)",
        "source_pdf": "uygulama_3-plan.pdf",
        "scale": "1/50 (Ölçüler cm)",
        "summary": (
            "900×610 genel ölçülü zemin kat planında dış duvarlar 30 cm, iç duvarlar 20 cm'dir. "
            "K 90/210, K 100/210 kapılar, P1 130/150 ve P2 80/80 pencereler detay ölçülerine göre bloklanır; "
            "iç kapılar duvara 10 cm mesafeden başlar, antet doldurulur."
        ),
        "steps": [
            {
                "step_no": 1,
                "svg_type": "rect_walls_trim",
                "title": "ORTHO Açıkken RECTANGLE ile 30/20 cm Duvarlar ve TRIM",
                "autocad_steps": [
                    "UNITS ayarını yap, katmanları (duvar, kapı, pencere, ölçülendirme, tefriş) renk, çizgi tipi ve kalınlığıyla ayarla.",
                    "ORTHO (F8) açıkken RECTANGLE ile 30 cm dış duvarları ve 20 cm iç duvarları bütün gibi çiz; kapı/pencere yerlerini TRIM ile aç."
                ],
                "commands_used": ["UNITS", "LAYER", "RECTANGLE", "TRIM"],
                "lisp_title": "AutoLISP ile Hızlı Duvar Dikdörtgeni Çizme",
                "lisp_explanation": "Köşe noktası ve genişlik/yükseklik vererek dikdörtgen duvar parçası oluşturur.",
                "lisp_code": """(defun c:DUVRECT (/ p1 w h)
  (setq p1 (getpoint "\\nBaslangic kosesi: "))
  (setq w (getreal "\\nGenislik (cm): "))
  (setq h (getreal "\\nYukseklik (cm): "))
  (command "_.rectangle" p1 (list (+ (car p1) w) (+ (cadr p1) h)))
  (princ)
)""",
                "tip": "İç kapıları duvardan 10 cm içeriden başlat; dosya adını OkulNo_Ad_Soyadı_Uyg3.dwg olarak kaydet."
            },
            {
                "step_no": 2,
                "svg_type": "detail_blocks_title",
                "title": "Detay Blokları (K90, K100, P1, P2), Kot/Kuzey ve Antet",
                "autocad_steps": [
                    "Detay sayfasındaki ölçülere göre K 90/210, K 100/210 kapıları ve P1 130/150, P2 80/80 pencereleri çizip BLOCK ile blokla.",
                    "Kuzey işareti, +0.90 kot işareti, 20×40 / 20×20 bacalar, kesit çizgileri ve antet bilgilerini yerleştir."
                ],
                "commands_used": ["BLOCK", "INSERT", "DIMLINEAR", "MTEXT"],
                "lisp_title": "AutoLISP ile +0.90 Kot Metni Yazdırma",
                "lisp_explanation": "Seçilen noktaya kot değerini hızlıca yerleştirir.",
                "lisp_code": """(defun c:KOTYAZ (/ pt deger)
  (setq pt (getpoint "\\nKot noktasi: "))
  (setq deger (getstring T "\\nKot degeri (orn. +0.90): "))
  (command "_.text" pt 10 0 deger)
  (princ)
)""",
                "tip": "Çizimi çerçeve içine alıp antetteki Adı Soyadı, Okul No, Tarih ve UYG No:3 alanlarını doldur."
            }
        ]
    },
    {
        "id": "hw-turk-bayragi",
        "code": "ÖDEV 04",
        "title": "Türk Bayrağı Çizimi (2893 Sayılı Kanun Oranları)",
        "source_pdf": "türk bayrağı çizimi.pdf & RECTANGLE-polygon UYGULAMALARI.pdf",
        "scale": "G = 150, L = 225",
        "summary": (
            "Genişlik G = 150 ve boy L = 225 ölçülerinde; M = 5 uçkurluk, A = 75 dış ay merkezi mesafesi, "
            "B = Ø75 dış ay dairesi, C = 9,375 merkezler arası fark, D = Ø60 iç ay dairesi, E = 50 yıldız mesafesi ve "
            "F = Ø37,5 yıldız dairesi kurallarına göre çizilir."
        ),
        "steps": [
            {
                "step_no": 1,
                "svg_type": "flag_geometry",
                "title": "Bayrak Dikdörtgeni, Ay Daireleri ve Yıldız",
                "autocad_steps": [
                    "225×150 dikdörtgen ve M = 5 uçkurluk şeridini çiz.",
                    "A = 75 mesafede Ø75 dış daire (CIRCLE) ve C = 9,375 sağında Ø60 iç daire çiz; hilali TRIM ile oluştur ve kırmızı HATCH ile tara.",
                    "E = 50 mesafede Ø37,5 daire içine 5 köşeli yıldızı çizip beyaz HATCH yap."
                ],
                "commands_used": ["RECTANGLE", "CIRCLE", "POLYGON", "TRIM", "HATCH"],
                "lisp_title": "AutoLISP ile Bayrak Ay Dairelerini Otomatik Çizme",
                "lisp_explanation": "Sol alt köşeden itibaren G=150 oranına göre dış (Ø75) ve iç (Ø60) ay dairelerini çizer.",
                "lisp_code": """(defun c:AYDAIRE (/ p0 g c_dis c_ic)
  (setq p0 (getpoint "\\nBayrak sol alt kosesi: "))
  (setq g 150.0)
  (setq c_dis (list (+ (car p0) (* 0.5 g)) (+ (cadr p0) (* 0.5 g))))
  (setq c_ic (list (+ (car c_dis) (* 0.0625 g)) (cadr c_dis)))
  (command "_.circle" c_dis "_D" (* 0.5 g))
  (command "_.circle" c_ic "_D" (* 0.4 g))
  (princ)
)""",
                "tip": "Çap (Diameter) girerken CIRCLE komutunda D seçeneğini kullanmayı unutma."
            }
        ]
    },
    {
        "id": "hw-yildiz-geometrileri",
        "code": "ÖDEV 05",
        "title": "Sekizgen Yıldız, Ongen Yıldız ve Çokgen Yıldız Çizimleri",
        "source_pdf": "sekizgen yıldız çizimi-Model.pdf, yıldız.pdf & RECTANGLE-polygon UYGULAMALARI.pdf",
        "scale": "R35/R91, R34/R89 ve 154/50",
        "summary": (
            "Eş merkezli iki daire ve içlerine çizilen POLYGON çokgenlerin köşelerinin birer veya ikişer atlanarak "
            "birleştirilmesiyle yıldızlar oluşturulur; EXTEND ve TRIM ile temizlenir, BOUNDARY + OFFSET ile kalınlık verilir."
        ),
        "steps": [
            {
                "step_no": 1,
                "svg_type": "star_polygon",
                "title": "Eş Merkezli Daireler, Çokgenler ve Köşe Birleştirme",
                "autocad_steps": [
                    "Aynı merkezden R35 ve R91 (sekizgen yıldız) veya R34 ve R89 (ongen yıldız) daireleri CIRCLE ile çiz.",
                    "POLYGON (Inscribed in circle) ile 8 veya 10 kenarlı çokgenleri oluştur.",
                    "İç çokgenin köşelerini 1 atlayarak (sekizgen) veya 2 atlayarak (ongen) LINE ile birleştir."
                ],
                "commands_used": ["CIRCLE", "POLYGON", "LINE"],
                "lisp_title": "AutoLISP ile Eş Merkezli İki Daire Çizme",
                "lisp_explanation": "Merkez seçip iki yarıçapı (ör. 35 ve 91 veya 34 ve 89) tek komutla çizer.",
                "lisp_code": """(defun c:CIFTDAIRE (/ c r1 r2)
  (setq c (getpoint "\\nMerkez noktasi: "))
  (setq r1 (getreal "\\nIc yaricap: "))
  (setq r2 (getreal "\\nDis yaricap: "))
  (command "_.circle" c r1)
  (command "_.circle" c r2)
  (princ)
)""",
                "tip": "Köşe yakalamada OSNAP içinde Endpoint (END) açık olsun."
            },
            {
                "step_no": 2,
                "svg_type": "star_trim_offset",
                "title": "EXTEND, TRIM ve BOUNDARY + 5 mm OFFSET",
                "autocad_steps": [
                    "Yıldız kenarlarını dış çokgene kadar EXTEND ile uzat, fazla çizgileri TRIM ile buda.",
                    "BOUNDARY ile kapalı alan oluşturup OFFSET komutuyla 5 mm (veya istenen kalınlıkta) içeri ötele."
                ],
                "commands_used": ["EXTEND", "TRIM", "BOUNDARY", "OFFSET"],
                "lisp_title": "AutoLISP ile Seçili Nesneyi İçeri/Dışarı Öteleme",
                "lisp_explanation": "Öteleme mesafesini sorup seçilen çizgi/sınırı öteler.",
                "lisp_code": """(defun c:OTELES (/ d ent pt)
  (setq d (getreal "\\nOteleme mesafesi (orn. 5): "))
  (setq ent (car (entsel "\\nOtelenecek nesneyi sec: ")))
  (setq pt (getpoint "\\nHangi tarafa otelensin: "))
  (command "_.offset" d ent pt "")
  (princ)
)""",
                "tip": "BOUNDARY yaparken tıkladığın bölgenin tamamen kapalı olduğundan emin ol."
            }
        ]
    },
    {
        "id": "hw-spline-divide-hatch",
        "code": "ÖDEV 06",
        "title": "SPLINE, DIVIDE, MEASURE, HATCH ve RAY Uygulamaları",
        "source_pdf": "spline-divide-hatch-ray-uygulamalar.pdf & Tarama uygulamas.pdf",
        "scale": "Çeşitli Ölçekler",
        "summary": (
            "SPLINE + MIRROR/ARRAY ile desen çizimi, döner/yarım döner merdivenlerde DIVIDE uygulaması, "
            "Kuzey Yıldızı ve Temel Kesiti'nde HATCH taramaları ile HATCH-RAY uygulaması yapılır."
        ),
        "steps": [
            {
                "step_no": 1,
                "svg_type": "spline_mirror_array",
                "title": "SPLINE Eğrileri, MIRROR Simetri ve ARRAY Dizi",
                "autocad_steps": [
                    "SPLINE komutu ile motif eğrisini çiz; simetrik desenlerde MIRROR, dairesel tekrarlarda ARRAYPOLAR kullan.",
                    "Döner merdiven yayında (R25–R120, +3.50) DIVIDE ile eşit basamak noktaları oluşturup merkezden çizgi çek."
                ],
                "commands_used": ["SPLINE", "MIRROR", "ARRAYPOLAR", "DIVIDE", "LINE"],
                "lisp_title": "AutoLISP ile Nesneyi Eşit Parçalara Bölme (DIVIDE)",
                "lisp_explanation": "Çizgi veya yayı seçip parça sayısını girerek DIVIDE çalıştırır.",
                "lisp_code": """(defun c:BOLPARCA (/ ent n)
  (setq ent (car (entsel "\\nBolunecek cizgi/yay/daireyi sec: ")))
  (setq n (getint "\\nKac esit parcaya bolunsun: "))
  (command "_.divide" ent n)
  (princ)
)""",
                "tip": "DIVIDE noktalarını net görmek için DDPTYPE veya PDMODE komutundan nokta stilini değiştir."
            },
            {
                "step_no": 2,
                "svg_type": "hatch_foundation_compass",
                "title": "Temel Kesiti, Kuzey Yıldızı ve Malzeme Taramaları (HATCH)",
                "autocad_steps": [
                    "Temel kesitinde (+0.00, +0.50, +0.35, +0.25, -0.90, -1.15, -1.40; 50 cm duvar, 70 cm orta kısım, parke/yalıtım/grobeton/blokaj) sınırları kapalı çiz.",
                    "HATCH ile toprak, blokaj, su yalıtımı, betonarme, grobeton, ahşap, tuğla ve taş taramalarını uygun desen ve ölçekle uygula."
                ],
                "commands_used": ["LINE", "OFFSET", "TRIM", "HATCH", "RAY"],
                "lisp_title": "AutoLISP ile Hızlı SOLID/ANSI31 Tarama Yardımı",
                "lisp_explanation": "Kapalı alan içindeki noktaya tıklayıp istenen tarama deseni ve ölçeğini uygular.",
                "lisp_code": """(defun c:TARAHIZ (/ desen olcek pt)
  (setq desen (getstring "\\nTarama deseni (orn. ANSI31 veya SOLID): "))
  (setq olcek (getreal "\\nTarama olcegi (orn. 1.0): "))
  (setq pt (getpoint "\\nKapali alan icinde nokta sec: "))
  (command "_.-bhatch" "_P" desen olcek 0 pt "")
  (princ)
)""",
                "tip": "Tarama taşması veya açılmaması durumunda sınır köşelerinde boşluk kalıp kalmadığını kontrol et."
            }
        ]
    }
]
