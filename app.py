from __future__ import annotations

import math
import re
from flask import Flask, Response, render_template_string, request

app = Flask(__name__)

# "DARK" etiketi kaldırılmış, sade ve okunaklı Sanzo Wada esinli renk paletleri
WADA_THEMES = [
    {
        "id": "wada-014",
        "code": "104",
        "name": "Black, Soft Ivory & Ice Cyan",
        "count": 3,
        "colors": ["#090A0C", "#F5F3EE", "#A8DADC"],
        "bg": "#F5F3EE",
        "surface": "#FFFFFF",
        "ink": "#14181F",
        "muted": "#525B68",
        "accent": "#1D4E5F",
        "accent_soft": "#E3F1F4",
        "border": "#D7DEE3",
    },
    {
        "id": "wada-028",
        "code": "208",
        "name": "Midnight Navy, Warm Linen & Terracotta",
        "count": 3,
        "colors": ["#122136", "#F7F3EA", "#C96A4B"],
        "bg": "#F7F3EA",
        "surface": "#FFFDF9",
        "ink": "#15202E",
        "muted": "#5A6573",
        "accent": "#B45335",
        "accent_soft": "#FAEDE8",
        "border": "#DFD7C8",
    },
    {
        "id": "wada-042",
        "code": "312",
        "name": "Deep Spruce, Pale Mist & Ochre Sand",
        "count": 3,
        "colors": ["#17332C", "#F2F5F3", "#C89B54"],
        "bg": "#F2F5F3",
        "surface": "#FFFFFF",
        "ink": "#152924",
        "muted": "#4F635D",
        "accent": "#1E5648",
        "accent_soft": "#E5F0EC",
        "border": "#CFDAD5",
    },
]

LAYER_TEMPLATE = [
    {
        "name": "AKS",
        "linetype": "CENTER",
        "color": "Açık Gri / Kırmızı",
        "color_hex": "#C85A4B",
        "usage": "Eksen çizgileri, simetri hatları ve referans aksları",
    },
    {
        "name": "DUVAR",
        "linetype": "Continuous",
        "color": "Koyu / Kalın Kalem",
        "color_hex": "#182026",
        "usage": "Ana duvar konturları ve taşıyıcı kütle sınırları",
    },
    {
        "name": "KAPI_PENCERE",
        "linetype": "Continuous",
        "color": "Koyu Mavi-Gri",
        "color_hex": "#2B5B6C",
        "usage": "Kapı kasaları, açılım yayları ve pencere doğramaları",
    },
    {
        "name": "ROLOVE_NOT",
        "linetype": "Continuous",
        "color": "Turkuaz / Mavi",
        "color_hex": "#1B7A8C",
        "usage": "Üçgenleme/köşegen ölçü hatları, kotlar ve rölöve notları",
    },
    {
        "name": "OLCU",
        "linetype": "Continuous",
        "color": "Koyu Kömür",
        "color_hex": "#333A42",
        "usage": "Doğrusal, hizalı, zincir ve taban ölçü çizgileri",
    },
    {
        "name": "TARAMA",
        "linetype": "Continuous",
        "color": "Yumuşak Toprak Tonu",
        "color_hex": "#B6894C",
        "usage": "Malzeme ve kesit taramaları (genellikle alt katman düzeni)",
    },
    {
        "name": "YARDIMCI",
        "linetype": "DASHED",
        "color": "Soluk Gri",
        "color_hex": "#8B95A1",
        "usage": "Geçici kurulum çemberleri, eksen uzantıları ve çalışma hatları",
    },
]

COMMAND_SHORTCUTS = [
    ("L", "LINE", "Çizgi"),
    ("C", "CIRCLE", "Çember"),
    ("PL", "PLINE", "Birleşik Çizgi"),
    ("REC", "RECTANGLE", "Dikdörtgen"),
    ("POL", "POLYGON", "Çokgen"),
    ("M", "MOVE", "Taşı"),
    ("CO", "COPY", "Kopyala"),
    ("RO", "ROTATE", "Döndür"),
    ("MI", "MIRROR", "Aynala"),
    ("SC", "SCALE", "Ölçekle"),
    ("S", "STRETCH", "Esnet"),
    ("TR", "TRIM", "Budama"),
    ("EX", "EXTEND", "Uzatma"),
    ("F", "FILLET", "Yuvarlatma"),
    ("CHA", "CHAMFER", "Pah Kırma"),
    ("O", "OFFSET", "Ofset / Paralel"),
    ("J", "JOIN", "Birleştir"),
    ("X", "EXPLODE", "Parçala"),
    ("MA", "MATCHPROP", "Özellik Kopyala"),
    ("BO", "BOUNDARY", "Sınır Oluştur"),
    ("AL", "ALIGN", "Hizala"),
    ("BR", "BREAK", "Böl"),
    ("LEN", "LENGTHEN", "Boy Ayarla"),
    ("XL", "XLINE", "Sonsuz Eksen"),
    ("MT", "MTEXT", "Çok Satırlı Yazı"),
    ("MLD", "MLEADER", "Etiket Ok"),
    ("DCO", "DIMCONTINUE", "Zincir Ölçü"),
    ("DBA", "DIMBASELINE", "Taban Ölçü"),
    ("AA", "AREA", "Alan Ölç"),
    ("DI", "DIST", "Mesafe Ölç"),
    ("LI", "LIST", "Nesne Bilgisi"),
    ("PU", "PURGE", "Gereksizleri Temizle"),
    ("RE", "REGEN", "Yeniden Çiz"),
    ("Z", "ZOOM", "Yakınlaştır"),
]

CONFUSING_PAIRS = [
    "TRIM ↔ EXTEND: Fazla ucu kesmek için TRIM, eksik ucu hedefe ulaştırmak için EXTEND kullanılır.",
    "FILLET ↔ CHAMFER: Köşeyi yayla yumuşatmak için FILLET (R=0 keskin köşe birleştirir), düz pah kırmak için CHAMFER kullanılır.",
    "JOIN ↔ PEDIT: Ayrık parçaları tek nesnede toplamak için JOIN; Polyline genişlik/tepe noktası düzenlemek için PEDIT seçilir.",
    "Yarıçap (R) ↔ Çap (Ø): Çemberde merkezden kenara mesafe yarıçaptır (R); tam karşılıklı iki kenar arası mesafe çap (Ø = 2R) olur.",
    "BLOCK ↔ WBLOCK: Yalnızca geçerli çizimde blok tanımlamak için BLOCK; ayrı bir .dwg dosyası olarak dışa aktarmak için WBLOCK kullanılır.",
]

CLEANUP_STEPS = [
    "1. Önce geometriyi temizle: Çakışan çizgileri OVERKILL ile ayıkla, açık/eksik uçları TRIM, EXTEND veya JOIN ile toparla.",
    "2. Katman, açı ve hizalamayı doğrula: Nesneleri doğru katmana (LAYISO / MATCHPROP) al, rölövede diyagonal ve açı kontrolü yap.",
    "3. Ölçü, tarama ve dosyayı sonlandır: Ölçü ve taramaları kontrol et, kullanılmayan öğeleri PURGE ile temizle ve REGEN / ZOOM Extents ile bak.",
]

LISP_FUNCTIONS = [
    {
        "group": "Nokta ve Geometri Hesapları",
        "items": [
            ("(polar pt ang dist)", "Belirli bir noktadan, radyan cinsinden açı ve mesafede yeni nokta üretir."),
            ("(distance pt1 pt2)", "İki nokta arasındaki düz mesafeyi döndürür; rölöve kenar/köşegen kontrolünde temeldir."),
            ("(angle pt1 pt2)", "İlk noktadan ikinci noktaya giden doğrunun X ekseniyle yaptığı açıyı (radyan) verir."),
            ("(inters p1 p2 p3 p4 onseg)", "İki doğrunun kesişim noktasını bulur; aksların ve doğrultuların kesişiminde kullanılır."),
        ],
    },
    {
        "group": "Kullanıcı Girdisi ve Ortam Değişkenleri",
        "items": [
            ("(defun c:KOMUT () ...)", "Komut satırından doğrudan çalıştırılabilen yeni bir AutoCAD komutu tanımlar."),
            ("(setq ad deger)", "Değişkene sayı, nokta, metin veya seçim kümesi atar."),
            ('(getvar "SYSvar") / (setvar ...)', "OSMODE, CLAYER veya FILLETRAD gibi sistem değişkenlerini okur ve günceller."),
            ("(getpoint) / (getreal) / (getstring)", "Kullanıcıdan nokta, ondalık ölçü veya metin girdisi alır; (princ) ile temiz çıkış verir."),
        ],
    },
    {
        "group": "Seçim ve Nesne Döngüleri",
        "items": [
            ("(ssget filter)", "Çizimdeki nesnelerden (örneğin belirli katman veya tiptekilerden) seçim kümesi oluşturur."),
            ("(sslength) / (ssname ss i)", "Seçim kümesindeki nesne sayısını ve sıradaki nesnenin adını verir."),
            ("(entlast) / (entget ename)", "Son oluşturulan nesneye erişir ve DXF veri listesini okur."),
            ("(tblsearch) / (while) / (foreach)", "Katman/blok varlığını sorgular ve listedeki veya seçimdeki öğeleri döngüyle işler."),
        ],
    },
]

LISP_TEMPLATES = [
    {
        "slug": "katman-kur",
        "title": "Mimari Katman Seti Kurucu (c:KATMANKUR)",
        "summary": "DUVAR, AKS, KAPI_PENCERE, ROLOVE_NOT, OLCU, TARAMA ve YARDIMCI katmanlarını kontrol edip oluşturur.",
        "params": [
            {"key": "aktif_katman", "label": "İşlem Sonu Aktif Katman", "type": "select", "default": "DUVAR", "options": ["DUVAR", "AKS", "ROLOVE_NOT", "OLCU"]},
            {"key": "ekle_rolove", "label": "ROLOVE_NOT ve YARDIMCI katmanlarını da ekle", "type": "checkbox", "default": True},
        ],
        "code_template": """; Mimari ve Rolove Katman Kurucu
; Yuklemek icin: APPLOAD -> dosyayi sec -> Load -> komut satirinda KATMANKUR yaz

(defun c:KATMANKUR (/ make-layer active-target)
  (defun make-layer (lname lcol ltype / tbl)
    (if (not (tblsearch "LAYER" lname))
      (command "_.-LAYER" "_M" lname "_C" (itoa lcol) lname "_LT" ltype lname "")
      (command "_.-LAYER" "_C" (itoa lcol) lname "_LT" ltype lname "")
    )
  )

  (make-layer "AKS" 1 "CENTER")
  (make-layer "DUVAR" 7 "Continuous")
  (make-layer "KAPI_PENCERE" 4 "Continuous")
  (make-layer "OLCU" 8 "Continuous")
  (make-layer "TARAMA" 30 "Continuous")
  __ROLOVE_LAYERS__
  (setq active-target "__ACTIVE_LAYER__")
  (if (tblsearch "LAYER" active-target)
    (command "_.-LAYER" "_S" active-target "")
  )
  (princ (strcat "\\nKatman seti hazir. Aktif katman: " active-target))
  (princ)
)
""",
    },
    {
        "slug": "ucgen-kesisim",
        "title": "Rölöve Üçgenleme Kesişim Yardımcıları (c:UCGENKESISIM)",
        "summary": "İki referans noktasından (A ve B) alınan yarıçaplarla (rA, rB) yay/çember kurgusunu çizip kesişim noktasını işaretler.",
        "params": [
            {"key": "taban_boyu", "label": "A - B Baz Kenar Boyu (birim)", "type": "number", "default": 420.0, "step": 10.0},
            {"key": "yaricap_a", "label": "A Noktasından Mesafe rA (birim)", "type": "number", "default": 310.0, "step": 10.0},
            {"key": "yaricap_b", "label": "B Noktasından Mesafe rB (birim)", "type": "number", "default": 295.0, "step": 10.0},
        ],
        "code_template": """; Rolove Ucgenleme ve Kesisim Kontrol Komutu
; A(0,0) ve B(taban,0) noktalarindan rA ve rB uzakliklarindaki kesisimi hesaplar

(defun c:UCGENKESISIM (/ ptA ptB d rA rB x y ptC old-layer)
  (setq d __TABAN_BOYU__)
  (setq rA __YARICAP_A__)
  (setq rB __YARICAP_B__)
  (setq ptA (list 0.0 0.0 0.0))
  (setq ptB (list d 0.0 0.0))

  (if (or (> (+ rA rB) (+ d 1e-6)) (< (abs (- rA rB)) (- d 1e-6)))
    (progn
      (setq x (/ (+ (* d d) (* rA rA) (- (* rB rB))) (* 2.0 d)))
      (setq y (sqrt (max 0.0 (- (* rA rA) (* x x)))))
      (setq ptC (list x y 0.0))
      (setq old-layer (getvar "CLAYER"))
      (if (tblsearch "LAYER" "YARDIMCI")
        (command "_.-LAYER" "_S" "YARDIMCI" "")
      )
      (command "_._LINE" ptA ptB "")
      (command "_._CIRCLE" ptA rA)
      (command "_._CIRCLE" ptB rB)
      (command "_._LINE" ptA ptC ptB "")
      (if (tblsearch "LAYER" old-layer)
        (command "_.-LAYER" "_S" old-layer "")
      )
      (princ (strcat "\\nKesisim noktasi C: (" (rtos x 2 2) ", " (rtos y 2 2) ")"))
    )
    (princ "\\nUyari: Verilen mesafelerle ucgen kapanmiyor (kenar esitsizligini kontrol edin).")
  )
  (princ)
)
""",
    },
    {
        "slug": "sekizgen-yildiz",
        "title": "Parametrik Sekizgen Yıldız Kurgusu (c:SEKIZGENYILDIZ)",
        "summary": "Belirtilen yarıçap ve iç oranla sekizgen çerçeve ve yıldız ışınlarını otomatik üretir.",
        "params": [
            {"key": "dis_yaricap", "label": "Dış Yarıçap (birim)", "type": "number", "default": 150.0, "step": 5.0},
            {"key": "ic_oran", "label": "İç Nokta Oranı (0.25 - 0.85)", "type": "number", "default": 0.55, "step": 0.05},
        ],
        "code_template": """; Parametrik Sekizgen Yildiz Kurgusu
; Komut satirinda SEKIZGENYILDIZ yazarak calistirin

(defun c:SEKIZGENYILDIZ (/ center r-outer r-inner i ang-step pt-out pt-in pts)
  (setq center (getpoint "\\nYildiz merkez noktasini secin: "))
  (if (not center) (setq center (list 0.0 0.0 0.0)))
  (setq r-outer __DIS_YARICAP__)
  (setq r-inner (* r-outer __IC_ORAN__))
  (setq ang-step (/ pi 4.0))
  (setq i 0 pts '())

  (while (< i 8)
    (setq pt-out (polar center (* i ang-step) r-outer))
    (setq pt-in  (polar center (+ (* i ang-step) (/ ang-step 2.0)) r-inner))
    (setq pts (append pts (list pt-out pt-in)))
    (setq i (1+ i))
  )

  (command "_._PLINE")
  (foreach p pts (command p))
  (command "_C")
  (princ "\\nSekizgen yildiz olusturuldu.")
  (princ)
)
""",
    },
]

COMMANDS = [
    {
        "name": "LINE",
        "alias": "L",
        "category": "Çizim & Geometri",
        "summary": "İki nokta arasında bağımsız düz çizgi parçaları çizer.",
        "before_label": "Boş veya referanslı düzlem",
        "after_label": "Bağımsız parça çizgiler",
        "svg_mode": "line",
        "errors": [
            ("Köşelerin kapanmaması", "Göz kararı bitiş seçimi yapıldığında uçlar arasında mikro boşluk kalır.", "Endpoint yakalama (OSNAP) veya Close/bağlantı noktası kullanın."),
            ("Eğik çıkan yatay/düşey çizgiler", "Ortho kapalıyken veya yanlış koordinat girildiğinde açı sapar.", "F8 ile Ortho modunu açın ya da kutupsal/açılı değer girin."),
        ],
        "next_steps": ["JOIN", "TRIM", "OFFSET", "DIM / DIMCONTINUE / DIMBASELINE"],
    },
    {
        "name": "CIRCLE",
        "alias": "C",
        "category": "Çizim & Geometri",
        "summary": "Merkez ve yarıçap/çap ya da iki-üç nokta/teğet ile çember oluşturur.",
        "before_label": "Merkez nokta ve eksen",
        "after_label": "Kapalı çember (R veya Ø)",
        "svg_mode": "circle",
        "errors": [
            ("Çap yerine yarıçap girmek", "Komut istemi varsayılan olarak Radius ister; çap değeri doğrudan girilirse iki kat büyük çember çıkar.", "Çap girmek için istemde Diameter (D) seçeneğini seçin."),
            ("Kesişim noktasının bulunamaması", "İki çemberin yayları birbirini kesmiyorsa rölöve ölçüsü uyuşmuyor demektir.", "Kenar ve köşegen ölçülerini sahada yeniden kontrol edin."),
        ],
        "next_steps": ["TRIM", "OFFSET", "EXTEND", "AREA"],
    },
    {
        "name": "ARC",
        "alias": "A",
        "category": "Çizim & Geometri",
        "summary": "Yay parçaları çizer; kapı kanadı açılımı ve kavisli detaylarda sık kullanılır.",
        "before_label": "Başlangıç ve bitiş sınırları",
        "after_label": "Kapı/kavis yayı",
        "svg_mode": "arc",
        "errors": [
            ("Yayın ters yönde kıvrılması", "Saat yönü ve nokta sırası karıştığında yay dışa değil içe döner.", "Start-Center-End veya Start-End-Radius gibi uygun yöntemi seçin."),
        ],
        "next_steps": ["JOIN", "OFFSET", "LENGTHEN", "BREAK"],
    },
    {
        "name": "ELLIPSE",
        "alias": "EL",
        "category": "Çizim & Geometri",
        "summary": "Eksen uçları veya merkez ve iki yarı-eksen boyu ile elips çizer.",
        "before_label": "Ana ve ikincil eksen",
        "after_label": "Elips geometri",
        "svg_mode": "ellipse",
        "errors": [
            ("Eksen boyunu çap sanmak", "Merkezden tanımlanan elipste girilen değer eksen yarı boyudur.", "Eksen uçlarından tanımlamak için Axis/End yöntemini kullanın."),
        ],
        "next_steps": ["MOVE", "ROTATE", "SCALE", "EXPLODE"],
    },
    {
        "name": "RECTANGLE",
        "alias": "REC",
        "category": "Çizim & Geometri",
        "summary": "Karşılıklı iki köşe veya boyut (@genişlik,yükseklik) ile kapalı dikdörtgen Polyline üretir.",
        "before_label": "İlk köşe noktası",
        "after_label": "Tek parça dikdörtgen",
        "svg_mode": "rect",
        "errors": [
            ("Yanlış yönde boyut girmek", "Eksi işareti verilmediğinde dikdörtgen yalnızca +X, +Y yönünde uzanır.", "Sol/aşağı yönler için (@-genişlik,-yükseklik) işaretlerini kontrol edin."),
        ],
        "next_steps": ["OFFSET", "EXPLODE", "HATCH", "AREA"],
    },
    {
        "name": "POLYGON",
        "alias": "POL",
        "category": "Çizim & Geometri",
        "summary": "Eşkenar çokgenleri çember içi (Inscribed), çember dışı (Circumscribed) veya kenar boyu (Edge) ile çizer.",
        "before_label": "Kenar sayısı ve merkez",
        "after_label": "Düzgün çokgen",
        "svg_mode": "polygon",
        "errors": [
            ("Inscribed ile Circumscribed farkını atlamak", "İçten ve dıştan teğet çember seçenekleri farklı yarıçap/boyut davranışı verir.", "İstediğiniz ölçüye göre I veya C seçeneğini bilinçli seçin."),
        ],
        "next_steps": ["EXPLODE", "OFFSET", "ROTATE", "BOUNDARY"],
    },
    {
        "name": "PLINE",
        "alias": "PL",
        "category": "Çizim & Geometri",
        "summary": "Düz ve yay segmentleri tek bir bağlı nesnede birleştiren Polyline çizer.",
        "before_label": "Sıralı kırık noktalar",
        "after_label": "Tek bağlı Polyline",
        "svg_mode": "pline",
        "errors": [
            ("Önceki çizgi genişliğinin kalması", "Önceki komutta Width ayarlandıysa sonraki çizimler kalın başlar.", "Width seçeneğini 0 yaparak sıfırlayın."),
        ],
        "next_steps": ["PEDIT", "OFFSET", "JOIN", "AREA"],
    },
    {
        "name": "SPLINE",
        "alias": "SPL",
        "category": "Çizim & Geometri",
        "summary": "Kontrol veya fit noktalarından geçen yumuşak, sürekli eğriler oluşturur.",
        "before_label": "Kontrol/geçiş noktaları",
        "after_label": "Yumuşak eğri (Spline)",
        "svg_mode": "spline",
        "errors": [
            ("Aşırı kırılgan veya dalgalı eğri oluşması", "Çok sık veya zıt yönlü noktalar eğride salınım yaratır.", "Daha az ve dengeli referans noktası ile çalışın."),
        ],
        "next_steps": ["OFFSET", "TRIM", "EXTEND", "LIST"],
    },
    {
        "name": "XLINE",
        "alias": "XL",
        "category": "Çizim & Geometri",
        "summary": "İki yöne uzanan sonsuz yardımcı eksen ve hizalama doğruları çizer.",
        "before_label": "Aks / hiza noktası",
        "after_label": "Sonsuz yardımcı eksen",
        "svg_mode": "xline",
        "errors": [
            ("Sonsuz doğruların görünümde kalabalık yapması", "Çizim boyunca uzandıkları için pafta veya yakın planda dikkat dağıtabilir.", "İş bittiğinde silin veya YARDIMCI katmanında tutup gizleyin."),
        ],
        "next_steps": ["OFFSET", "TRIM", "LAYISO / LAYUNISO", "PURGE"],
    },
    {
        "name": "RAY",
        "alias": "RAY",
        "category": "Çizim & Geometri",
        "summary": "Başlangıç noktasından seçilen yöne tek taraflı sonsuz ışın çizgisi üretir.",
        "before_label": "Başlangıç ve yön noktası",
        "after_label": "Tek yönlü ışın hattı",
        "svg_mode": "ray",
        "errors": [
            ("Yönün ters tarafa gitmesi", "İkinci nokta başlangıcın gerisinde seçildiğinde ışın ters yöne uzanır.", "İkinci noktayı hedef yönde net bir referansla seçin."),
        ],
        "next_steps": ["TRIM", "EXTEND", "ERASE", "LAYISO / LAYUNISO"],
    },
    {
        "name": "BOUNDARY",
        "alias": "BO",
        "category": "Çizim & Geometri",
        "summary": "Kapalı bir alanın içinden tıklayarak sınır Polyline veya Region nesnesi oluşturur.",
        "before_label": "Kesişen açık/kapalı çizgiler",
        "after_label": "Kapalı sınır nesnesi",
        "svg_mode": "boundary",
        "errors": [
            ("Sınır algılanmaması", "Alanı çevreleyen çizgilerde açık uç veya boşluk varsa kapalı bölge oluşmaz.", "Köşeleri TRIM/EXTEND/FILLET ile kapatıp yeniden deneyin."),
        ],
        "next_steps": ["OFFSET", "HATCH", "AREA", "LIST"],
    },
    {
        "name": "MOVE",
        "alias": "M",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Seçilen nesneleri belirlenen taban noktasından hedef noktaya veya mesafeye taşır.",
        "before_label": "Eski konum (Taban nokta)",
        "after_label": "Yeni konum",
        "svg_mode": "move",
        "errors": [
            ("Rastgele noktadan tutmak", "Köşe veya orta nokta yerine boşluktan tutulduğunda hizalama şaşar.", "OSNAP ile Endpoint, Midpoint veya Intersection yakalayın."),
        ],
        "next_steps": ["ALIGN", "DIST", "DIM / DIMCONTINUE / DIMBASELINE", "UNDO"],
    },
    {
        "name": "COPY",
        "alias": "CO",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Seçilen nesnelerin bir veya birden fazla kopyasını belirtilen uzaklık/noktalara çoğaltır.",
        "before_label": "Tek nesne",
        "after_label": "Çoğaltılmış kopyalar",
        "svg_mode": "copy",
        "errors": [
            ("Aynı yere kopya düşmesi", "0 mesafe veya aynı nokta seçildiğinde üst üste kopyalar oluşur.", "Mesafe girin veya OVERKILL ile çakışan kopyaları temizleyin."),
        ],
        "next_steps": ["MOVE", "ARRAY*", "OVERKILL", "MATCHPROP"],
    },
    {
        "name": "ROTATE",
        "alias": "RO",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Nesneleri bir merkez etrafında açı girerek veya mevcut açıyı referans göstererek döndürür.",
        "before_label": "Özgün açı konumu",
        "after_label": "Döndürülmüş konum",
        "svg_mode": "rotate",
        "errors": [
            ("Dönüş açısının ters yönde olması", "Pozitif açı saat yönünün tersine (CCW) döner.", "Saat yönü için eksi açı veya Reference (R) seçeneğini kullanın."),
        ],
        "next_steps": ["ALIGN", "DIM / DIMCONTINUE / DIMBASELINE", "MOVE", "UNDO"],
    },
    {
        "name": "MIRROR",
        "alias": "MI",
        "category": "Düzenleme & Dönüştürme",
        "summary": "İki nokta ile tanımlanan simetri eksenine göre nesnelerin aynalı kopyasını çıkarır.",
        "before_label": "Simetri ekseni ve nesne",
        "after_label": "Aynalanmış simetri",
        "svg_mode": "mirror",
        "errors": [
            ("Kaynak nesnenin silinmesi", "İstemde Erase source objects sorusuna Yes denirse asıl çizim silinir.", "Çoğu durumda No (varsayılan) seçili bırakın."),
        ],
        "next_steps": ["OVERKILL", "JOIN", "MATCHPROP", "UNDO"],
    },
    {
        "name": "SCALE",
        "alias": "SC",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Taban noktasına göre ölçek çarpanı veya referans boy ile nesneleri büyütür/küçültür.",
        "before_label": "Mevcut boyut",
        "after_label": "Ölçeklenmiş boyut",
        "svg_mode": "scale",
        "errors": [
            ("Birim farkını çarpan sanmak", "Örneğin cm çizilmiş bir nesneyi m'ye çevirirken 0.01 çarpanını doğru vermek gerekir.", "Bilinen bir kenarı Reference (R) ile hedef boya eşitlemek hatayı azaltır."),
        ],
        "next_steps": ["DIST", "DIM / DIMCONTINUE / DIMBASELINE", "ALIGN", "UNDO"],
    },
    {
        "name": "STRETCH",
        "alias": "S",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Crossing pencere içinde kalan uç/köşeleri taşıyarak duvar, aks ve boşlukları esnetir.",
        "before_label": "Crossing kutusu ve sınır",
        "after_label": "Esnetilmiş geometri",
        "svg_mode": "stretch",
        "errors": [
            ("Nesnenin tamamını pencere içine almak", "Tamamı seçilen nesneler esnemez, olduğu gibi taşınır.", "Yalnızca hareket edecek uç/köşeleri sağdan sola (Crossing) seçin."),
        ],
        "next_steps": ["DIST", "DIM / DIMCONTINUE / DIMBASELINE", "MOVE", "UNDO"],
    },
    {
        "name": "OFFSET",
        "alias": "O",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Çizgi, yay, çember veya Polyline'a paralel/eşmerkezli kopya hatlar oluşturur.",
        "before_label": "Tek hat / sınır",
        "after_label": "Paralel / ofset hat",
        "svg_mode": "offset",
        "errors": [
            ("Ofsetin yanlış tarafa atması", "Mesafe girildikten sonra hangi yöne ofsetleneceği tıklanarak seçilmelidir.", "İstenen tarafta boş bir noktaya tıklayın."),
        ],
        "next_steps": ["TRIM", "EXTEND", "FILLET", "LAYER"],
    },
    {
        "name": "TRIM",
        "alias": "TR",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Kesişen sınır çizgilerine göre fazla kalan parça uçlarını budar.",
        "before_label": "Kesişen fazla uçlar",
        "after_label": "Temiz budanmış kesişim",
        "svg_mode": "trim",
        "errors": [
            ("Parçanın hiç budanmaması", "Nesnenin kesen bir sınırla kesişmediği durumlarda budama gerçekleşmez.", "Sınır çizgisini EXTEND ile uzatın veya doğrudan ERASE kullanın."),
        ],
        "next_steps": ["EXTEND", "JOIN", "OVERKILL", "UNDO"],
    },
    {
        "name": "EXTEND",
        "alias": "EX",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Çizgi veya yay uçlarını sınır çizgisine veya yüzeye kadar uzatır.",
        "before_label": "Eksik kalan uç",
        "after_label": "Sınıra ulaşmış uç",
        "svg_mode": "extend",
        "errors": [
            ("Hedef sınırın çizgide olmaması", "Uzatılacak çizginin doğrultusu hedef nesneye ulaşmıyorsa uzama olmaz.", "Hedef hattı uzatın veya doğru doğrultuda hizalayın."),
        ],
        "next_steps": ["TRIM", "FILLET", "JOIN", "UNDO"],
    },
    {
        "name": "FILLET",
        "alias": "F",
        "category": "Düzenleme & Dönüştürme",
        "summary": "İki çizgi veya segmentin köşesini belirtilen yarıçapta yayla yuvarlatır (R=0 ile birleştirir).",
        "before_label": "Dik kesişen iki hat",
        "after_label": "Yuvarlatılmış köşe",
        "svg_mode": "fillet",
        "errors": [
            ("Yarıçapın kenar boyundan büyük olması", "Girilen Radius değeri kenarlara sığmazsa komut köşeyi oluşturamaz.", "Daha küçük bir Radius değeri girin veya R=0 kullanın."),
        ],
        "next_steps": ["CHAMFER", "JOIN", "OFFSET", "UNDO"],
    },
    {
        "name": "CHAMFER",
        "alias": "CHA",
        "category": "Düzenleme & Dönüştürme",
        "summary": "İki çizginin kesişim köşesine mesafe veya açı ile düz eğimli pah kırar.",
        "before_label": "Keskin köşe",
        "after_label": "Pah kırılmış köşe",
        "svg_mode": "chamfer",
        "errors": [
            ("İlk ve ikinci pah mesafesinin karıştırılması", "Asimetrik pahda hangi çizgiye hangi mesafenin uygulandığı sıraya bağlıdır.", "Distance değerlerini sırayla kontrol ederek seçin."),
        ],
        "next_steps": ["FILLET", "JOIN", "DIM / DIMCONTINUE / DIMBASELINE", "UNDO"],
    },
    {
        "name": "JOIN",
        "alias": "J",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Uç uca veya aynı doğrultudaki uygun çizgi, yay ve Polyline parçalarını birleştirir.",
        "before_label": "Ayrık çizgi parçaları",
        "after_label": "Tek parça birleşik hat",
        "svg_mode": "join",
        "errors": [
            ("Uçlar arasında boşluk veya açı kopukluğu olması", "Ayrık uçlar aralık bırakıyorsa JOIN birleştirmeyebilir.", "Uçları birleştirip (FILLET R=0 / EXTEND) tekrar JOIN uygulayın."),
        ],
        "next_steps": ["PEDIT", "BOUNDARY", "AREA", "EXPLODE"],
    },
    {
        "name": "PEDIT",
        "alias": "PE",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Polyline nesnelerini birleştirme, kapatma, düzleştirme/spline yapma ve kalınlık düzenleme aracıdır.",
        "before_label": "Düzenlenecek Polyline",
        "after_label": "Güncellenmiş Polyline",
        "svg_mode": "pedit",
        "errors": [
            ("Düz LINE seçildiğinde dönüşüm sorulması", "LINE nesnesi seçildiğinde 'It is not a polyline. Do you want to turn it into one?' uyarısı gelir.", "Onaylayıp (Y) Join ile diğer parçaları ekleyin."),
        ],
        "next_steps": ["JOIN", "OFFSET", "EXPLODE", "AREA"],
    },
    {
        "name": "EXPLODE",
        "alias": "X",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Polyline, çokgen, blok veya dizi nesnelerini temel alt bileşenlerine ayırır.",
        "before_label": "Birleşik / blok nesne",
        "after_label": "Ayrı alt parçalar",
        "svg_mode": "explode",
        "errors": [
            ("Blok veya grubun tek tek düzenlenememesi", "Blok içinde değişiklik yapmadan önce patlatılırsa nesne standart çizgiye döner.", "Mümkünse önce BEDIT ile blok tanımını düzenleyin."),
        ],
        "next_steps": ["JOIN", "ERASE", "MATCHPROP", "PURGE"],
    },
    {
        "name": "ALIGN",
        "alias": "AL",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Bir veya iki referans nokta çiftiyle seçilen nesneleri taşır, döndürür ve istenirse ölçekler.",
        "before_label": "Kaynak ve hedef noktalar",
        "after_label": "Hizalanmış nesne",
        "svg_mode": "align",
        "errors": [
            ("Hedef noktaların sırasının karışması", "1. kaynak → 1. hedef ve 2. kaynak → 2. hedef eşleşmesi bozulursa dönüş yanlış olur.", "Noktaları sırayla ve net kesişim/uçlardan seçin."),
        ],
        "next_steps": ["DIST", "ROTATE", "MOVE", "UNDO"],
    },
    {
        "name": "BREAK",
        "alias": "BR",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Bir çizgi, yay veya çemberi iki nokta arasında böler ya da tek noktadan ayırır.",
        "before_label": "Sürekli çizgi / yay",
        "after_label": "Ayrılmış / aralıklı parça",
        "svg_mode": "break",
        "errors": [
            ("Tek noktadan bölerken First point seçmemek", "Varsayılan tıklama ilk kırılma noktasını alır; tek noktada ayırmak için First seçeneği kullanılır.", "Komut içinde F (First) yazıp aynı noktayı iki kez verin."),
        ],
        "next_steps": ["JOIN", "TRIM", "EXTEND", "UNDO"],
    },
    {
        "name": "LENGTHEN",
        "alias": "LEN",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Çizgi veya yayın toplam uzunluğunu, eklenecek/çıkarılacak delta boyunu veya yüzdeyi ayarlar.",
        "before_label": "Mevcut uzunluk",
        "after_label": "Yeni uzunluk / delta",
        "svg_mode": "lengthen",
        "errors": [
            ("Delta ile Total seçeneklerini karıştırmak", "Delta mevcut boya ekler/çıkarır; Total ise nesnenin yeni toplam boyunu belirler.", "İstediğiniz mantığa göre DE veya T seçeneğini kullanın."),
        ],
        "next_steps": ["DIST", "TRIM", "EXTEND", "LIST"],
    },
    {
        "name": "ARRAY*",
        "alias": "AR",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Nesneleri dikdörtgensel (satır-sütun) veya kutupsal (merkez etrafında açısal) düzende çoğaltır.",
        "before_label": "Tekil modül",
        "after_label": "Düzenli dizi (Rectangular/Polar)",
        "svg_mode": "array",
        "errors": [
            ("Aralık ve toplam boy farkı", "Satır/sütun arası mesafe ile toplam dizi boyu farklı kavramlardır.", "Adet, aralık ve gerekirse dönme açısını birlikte kontrol edin."),
        ],
        "next_steps": ["EXPLODE", "MOVE", "OVERKILL", "PURGE"],
    },
    {
        "name": "MATCHPROP",
        "alias": "MA",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Kaynak nesnenin katman, renk, çizgi tipi ve çizgi kalınlığı özelliklerini hedef nesnelere aktarır.",
        "before_label": "Farklı katman/renkte nesneler",
        "after_label": "Eşitlenmiş özellikler",
        "svg_mode": "matchprop",
        "errors": [
            ("Yanlış özelliklerin de aktarılması", "Settings seçeneğiyle hangi özelliklerin kopyalanacağı sınırlandırılabilir.", "MA komutunda S (Settings) ile aktarılacak özellikleri kontrol edin."),
        ],
        "next_steps": ["LAYER", "LAYISO / LAYUNISO", "PURGE", "UNDO"],
    },
    {
        "name": "ERASE",
        "alias": "E",
        "category": "Düzenleme & Dönüştürme",
        "summary": "Seçilen nesneleri çizimden kaldırır.",
        "before_label": "Fazla / hatalı çizgiler",
        "after_label": "Temizlenmiş alan",
        "svg_mode": "erase",
        "errors": [
            ("Yanlışlıkla önemli çizgiyi silmek", "Hızlı seçimde komşu çizgi veya altlık dahil edilebilir.", "OOPS yazarak son silinen nesneyi veya U/UNDO ile işlemi geri alın."),
        ],
        "next_steps": ["UNDO", "OVERKILL", "PURGE", "ZOOM / PAN"],
    },
    {
        "name": "SELECT",
        "alias": "—",
        "category": "Seçim, Ölçüm & Rölöve",
        "summary": "Tek tıklama, pencere (sol→sağ) veya kesişim penceresi (sağ→sol) ile nesne seçim mantığıdır.",
        "before_label": "Dağınık nesneler",
        "after_label": "Seçim kümesi",
        "svg_mode": "select",
        "errors": [
            ("Window ve Crossing yönünü karıştırmak", "Soldan sağa pencere yalnızca tamamen içindekileri, sağdan sola pencere değenleri de seçer.", "İhtiyaca göre sürükleme yönünü değiştirin."),
        ],
        "next_steps": ["MOVE", "COPY", "ERASE", "MATCHPROP"],
    },
    {
        "name": "DIST",
        "alias": "DI",
        "category": "Seçim, Ölçüm & Rölöve",
        "summary": "İki nokta arasındaki gerçek mesafeyi, açı/eğimi ve X, Y, Z farklarını komut satırında gösterir.",
        "before_label": "İki referans nokta",
        "after_label": "Mesafe ve ΔX, ΔY değerleri",
        "svg_mode": "dist",
        "errors": [
            ("Yakalama noktası açmadan ölçmek", "Serbest tıklamada ölçü birkaç birim sapabilir.", "Endpoint, Midpoint veya Intersection açıkken ölçüm alın."),
        ],
        "next_steps": ["DIM / DIMCONTINUE / DIMBASELINE", "MOVE", "SCALE"],
    },
    {
        "name": "ID",
        "alias": "ID",
        "category": "Seçim, Ölçüm & Rölöve",
        "summary": "Seçilen noktanın X, Y ve Z koordinatlarını verir; rölövede kot ve referans takibinde pratiktir.",
        "before_label": "Referans / kot noktası",
        "after_label": "(X, Y, Z) koordinat çıktısı",
        "svg_mode": "id",
        "errors": [
            ("UCS (Kullanıcı Koordinat Sistemi) farkı", "Çizim farklı bir UCS altında açıldıysa koordinatlar beklenenden farklı okunabilir.", "Gerekirse WCS (World) koordinat sistemini kontrol edin."),
        ],
        "next_steps": ["DIST", "MTEXT / TEXT", "MLEADER", "LIST"],
    },
    {
        "name": "AREA",
        "alias": "AA",
        "category": "Seçim, Ölçüm & Rölöve",
        "summary": "Seçilen kapalı nesnenin veya sırayla tıklanan noktaların alanını ve çevresini hesaplar.",
        "before_label": "Kapalı mahal / bölge",
        "after_label": "Alan ve çevre değeri",
        "svg_mode": "area",
        "errors": [
            ("Açık konturda hatalı/eksik alan", "Noktalar sırayla verilmez veya son nokta kapanmazsa sonuç yanıltıcı olabilir.", "Kapalı Polyline için Object seçeneğini kullanın."),
        ],
        "next_steps": ["BOUNDARY", "HATCH", "MTEXT / TEXT", "LIST"],
    },
    {
        "name": "LIST",
        "alias": "LI",
        "category": "Seçim, Ölçüm & Rölöve",
        "summary": "Seçilen nesnenin katman, uzunluk, başlangıç/bitiş noktası, yarıçap ve alan bilgilerini listeler.",
        "before_label": "İncelenecek nesne",
        "after_label": "Detaylı geometrik döküm",
        "svg_mode": "list",
        "errors": [
            ("Birden fazla nesneyi aynı anda seçip okumak", "Çok sayıda nesne seçildiğinde metin penceresinde kaydırma gerekir.", "Önce tek nesneyle başlayıp net bilgi alın."),
        ],
        "next_steps": ["MATCHPROP", "LAYER", "DIST", "PURGE"],
    },
    {
        "name": "LAYER",
        "alias": "LA",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Çizim katmanlarını oluşturma, açma/kapatma, dondurma, kilitleme, renk ve çizgi tipi yönetimidir.",
        "before_label": "Tek katmanda karışık çizim",
        "after_label": "Düzenli katman hiyerarşisi",
        "svg_mode": "layer",
        "errors": [
            ("Her şeyi 0 katmanında çizmek", "Tüm çizim tek katmanda kalırsa kalınlık, renk ve rölöve ayrımı bozulur.", "DUVAR, AKS, OLCU gibi anlamlı katmanlar oluşturun."),
        ],
        "next_steps": ["LAYISO / LAYUNISO", "MATCHPROP", "PURGE", "LAYOUT / PAGESETUP / PLOT"],
    },
    {
        "name": "LAYISO / LAYUNISO",
        "alias": "—",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Seçilen nesnenin katmanını ekranda tek başına görünür bırakır; iş bitince diğer katmanları geri açar.",
        "before_label": "Yoğun çok katmanlı çizim",
        "after_label": "Yalıtılmış tek katman",
        "svg_mode": "layiso",
        "errors": [
            ("Katmanları izole edip açık bırakmak", "Diğer katmanlar kilitli/kapalı kaldığında başka elemanlar seçilemeyebilir.", "İşiniz bittiğinde LAYUNISO ile eski haline döndürün."),
        ],
        "next_steps": ["LAYER", "MATCHPROP", "OVERKILL", "PURGE"],
    },
    {
        "name": "OSNAP",
        "alias": "OS",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Uç (Endpoint), orta (Midpoint), merkez (Center), kesişim (Intersection) gibi hassas yakalama noktalarını açar.",
        "before_label": "Serbest / hizasız tıklama",
        "after_label": "Tam nokta yakalama",
        "svg_mode": "osnap",
        "errors": [
            ("Çok fazla yakalama noktasını aynı anda açmak", "Nearest vb. seçenekler açıkken yanlış noktaya yapışma olabilir.", "Endpoint, Midpoint, Center ve Intersection odaklı kalın."),
        ],
        "next_steps": ["LINE", "DIST", "MOVE", "TRIM"],
    },
    {
        "name": "HATCH",
        "alias": "H",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Kapalı sınırların içine tarama deseni, dolgu veya gradyan uygular.",
        "before_label": "Kapalı kontur",
        "after_label": "Taramalı / dolgulu alan",
        "svg_mode": "hatch",
        "errors": [
            ("Sınırda açık nokta bulunması", "Küçük bir açıklık bile taramanın taşmasına veya oluşmamasına yol açar.", "Sınırı kontrol edin veya BOUNDARY ile kapalı alan üretin."),
        ],
        "next_steps": ["BOUNDARY", "AREA", "LAYER", "PURGE"],
    },
    {
        "name": "BLOCK / WBLOCK",
        "alias": "B / W",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Tekrarlanan elemanları blok (B) olarak tanımlar veya ayrı .dwg dosyasına (WBLOCK) aktarır.",
        "before_label": "Tekrarlanan kapı/detay",
        "after_label": "Blok / dış .dwg bileşeni",
        "svg_mode": "block",
        "errors": [
            ("Taban noktası (Base point) tanımlamamak", "Ekleme noktası verilmezse blok yerleştirirken tutma yeri şaşar.", "Mantıklı bir köşe veya eksen kesişimini taban noktası seçin."),
        ],
        "next_steps": ["EXPLODE", "ALIGN", "XREF", "PURGE"],
    },
    {
        "name": "XREF",
        "alias": "XR",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Dış .dwg çizim veya altlık dosyalarını referans olarak bağlar ve güncellemeleri yansıtır.",
        "before_label": "Bağımsız altlık dosyası",
        "after_label": "Bağlı dış referans (Xref)",
        "svg_mode": "xref",
        "errors": [
            ("Dosya yolunun kırılması", "Referans dosya taşındığında veya adı değiştiğinde bağlantı kopar.", "Relative path kullanın ve dosya konumunu düzenli tutun."),
        ],
        "next_steps": ["ALIGN", "LAYISO / LAYUNISO", "LAYOUT / PAGESETUP / PLOT", "PURGE"],
    },
    {
        "name": "MTEXT / TEXT",
        "alias": "MT / DT",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Mahal adı, kot, malzeme ve rölöve açıklamaları için çok satırlı (MTEXT) veya tek satırlı (TEXT) yazı ekler.",
        "before_label": "Açıklamasız mahal/detay",
        "after_label": "Okunaklı teknik etiket",
        "svg_mode": "mtext",
        "errors": [
            ("Yazı yüksekliğinin ölçeğe uymaması", "Birim ve ölçek farkı nedeniyle yazı dev gibi veya okunamayacak kadar küçük çıkabilir.", "Çizim ölçeğine uygun metin yüksekliği ve stili belirleyin."),
        ],
        "next_steps": ["MLEADER", "MOVE", "MATCHPROP", "LAYOUT / PAGESETUP / PLOT"],
    },
    {
        "name": "MLEADER",
        "alias": "MLD",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Ok işaretli ve metinli lider notları oluşturur; rölöve ve pafta açıklamalarında düzen sağlar.",
        "before_label": "İlgili nokta ve not",
        "after_label": "Ok + açıklama lideri",
        "svg_mode": "mleader",
        "errors": [
            ("Ok yönünün ters veya karışık olması", "Landing ve ok ucu sırası yanlış seçildiğinde çizgi kırılması bozulur.", "Önce ok ucunu, sonra metin tarafını belirleyin."),
        ],
        "next_steps": ["MTEXT / TEXT", "MATCHPROP", "LAYOUT / PAGESETUP / PLOT", "LAYER"],
    },
    {
        "name": "DIM / DIMCONTINUE / DIMBASELINE",
        "alias": "DLI / DCO / DBA",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Doğrusal/hizalı ölçüler (DIM) ile zincirleme (DIMCONTINUE) ve ortak tabanlı (DIMBASELINE) ölçü dizileri üretir.",
        "before_label": "Ölçülendirilmemiş aks/duvar",
        "after_label": "Düzenli ölçü çizgileri",
        "svg_mode": "dim",
        "errors": [
            ("Ölçü çizgilerinin çizimle üst üste binmesi", "Ölçü çizgisi yeterince dışa ötelenmezse duvar ve yazı karışır.", "Ölçüleri OLCU katmanında ve uygun mesafede hizalayın."),
        ],
        "next_steps": ["DIST", "LAYER", "LAYOUT / PAGESETUP / PLOT", "PURGE"],
    },
    {
        "name": "REVCLOUD",
        "alias": "REVCLOUD",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Rölöve notlarını, revizyonları veya dikkat çekilecek alanları bulut eğrisiyle çerçeveler.",
        "before_label": "İşaretlenecek bölge",
        "after_label": "Bulut çerçeveli vurgu",
        "svg_mode": "revcloud",
        "errors": [
            ("Yay boyutunun ölçeğe göre çok büyük/küçük kalması", "Arc length ayarı çizim birimine uymazsa bulut çok kaba veya sık görünür.", "Komut içindeki Arc length seçeneğiyle yay boyunu ayarlayın."),
        ],
        "next_steps": ["MLEADER", "MTEXT / TEXT", "LAYER", "LAYOUT / PAGESETUP / PLOT"],
    },
    {
        "name": "PURGE",
        "alias": "PU",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Çizimde kullanılmayan katman, blok, stil ve tanımları temizleyerek dosyayı sadeleştirir.",
        "before_label": "Atıl katman/blok içeren dosya",
        "after_label": "Temiz ve hafif çizim",
        "svg_mode": "purge",
        "errors": [
            ("Aktif veya kullanılan öğelerin silinmeye çalışılması", "Kullanımda olan katman veya bloklar PURGE listesinde seçilemez.", "Önce silmek istediğiniz öğeyi çizimden kaldırın, sonra PURGE çalıştırın."),
        ],
        "next_steps": ["OVERKILL", "REGEN", "ZOOM / PAN", "LAYOUT / PAGESETUP / PLOT"],
    },
    {
        "name": "OVERKILL",
        "alias": "—",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Üst üste binmiş, çakışan veya gereksiz bölünmüş çizgileri birleştirip temizler.",
        "before_label": "Çakışan / üst üste çizgiler",
        "after_label": "Tek ve temiz geometri",
        "svg_mode": "overkill",
        "errors": [
            ("Farklı katmanlardaki çizgilerin yanlışlıkla birleşmesi", "Ignore seçeneklerinde katman kontrolü açık bırakılırsa farklı katmanlar etkilenebilir.", "Katmanları koruyacak şekilde tolerans ve seçenekleri kontrol edin."),
        ],
        "next_steps": ["PURGE", "JOIN", "REGEN", "UNDO"],
    },
    {
        "name": "REGEN",
        "alias": "RE",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Çizim veritabanını yeniden oluşturarak yay, çember, kalın çizgi ve katman görünümünü tazeler.",
        "before_label": "Kaba / güncel olmayan ekran",
        "after_label": "Yenilenmiş ekran görünümü",
        "svg_mode": "regen",
        "errors": [
            ("Aşırı büyük çizimlerde sık tekrarlamak", "Çok yoğun dosyalarda her adımda REGEN yapmak vakit alabilir.", "Yalnızca görünüm veya ölçek/çizgi tipi sonrası gerektiğinde kullanın."),
        ],
        "next_steps": ["ZOOM / PAN", "LAYOUT / PAGESETUP / PLOT", "PURGE", "LAYER"],
    },
    {
        "name": "ZOOM / PAN",
        "alias": "Z / P",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Çizim görünümünü kaydırır (PAN) ve pencere, önceki görünüm veya tüm çizim (Z → E) düzeyinde yakınlaştırır.",
        "before_label": "Dar veya kayıp görünüm",
        "after_label": "Odaklanmış / tam pafta görünümü",
        "svg_mode": "zoom",
        "errors": [
            ("Çizimin çok uzakta kaybolması", "Uzakta kalmış tek bir nokta yüzünden Zoom Extents çok geniş açılabilir.", "Gereksiz uzak nesneleri silip Z → E ile tekrar kontrol edin."),
        ],
        "next_steps": ["REGEN", "LAYOUT / PAGESETUP / PLOT", "DIST"],
    },
    {
        "name": "LAYOUT / PAGESETUP / PLOT",
        "alias": "CTRL+P",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Kağıt boyutu, ölçek (1/50, 1/100 vb.) ve plotter/PDF ayarlarını yapılandırıp pafta çıktısı alır.",
        "before_label": "1:1 model çalışması",
        "after_label": "Ölçekli pafta / PDF çıktısı",
        "svg_mode": "plot",
        "errors": [
            ("Fit to paper seçilip ölçeğin bozulması", "Mimari ölçekli paftada 'Fit to paper' işaretlenirse çizim ölçeği (örneğin 1:100) değişir.", "Ölçekli çıktı için sabit ölçek oranı ve kalem/CTB ayarını doğrulayın."),
        ],
        "next_steps": ["MTEXT / TEXT", "MLEADER", "DIM / DIMCONTINUE / DIMBASELINE"],
    },
    {
        "name": "UNDO",
        "alias": "U",
        "category": "Katman, Sunum, Pafta & Temizlik",
        "summary": "Son komutu veya adımı geri alır; hızlı düzeltme için temel güvenlik ağıdır.",
        "before_label": "Hatalı son işlem",
        "after_label": "İşlem öncesi durum",
        "svg_mode": "undo",
        "errors": [
            ("Tek adımda çok fazla işlem geri almak", "Peş peşe U basıldığında doğru yapılan adımlar da geri gidebilir.", "İhtiyaç kadar geri alıp doğru komutu doğrudan uygulayın."),
        ],
        "next_steps": ["MOVE", "TRIM", "ERASE", "OVERKILL"],
    },
]

ACADEMIC_REFERENCES = [
    {
        "topic": "Rölöve, Üçgenleme ve Ölçüm Doğruluğu",
        "original": "In measured architectural surveys, recording diagonals alongside perimeter lengths and checking triangle closure prevents cumulative angular drift before digital drafting begins.",
        "translation": "Mimari rölöve ölçümlerinde çevre uzunluklarının yanında köşegen (diyagonal) ölçülerinin de alınması ve üçgen kapanmasının kontrol edilmesi, sayısal çizime geçmeden önce birikimli açı sapmalarını önler.",
        "note": "Sahada alınan çapraz ölçülerin AutoCAD'de çember kesişimleriyle (CIRCLE + OSNAP) doğrulanması, eğik veya yamuk planlarda hatalı dik açı varsayımını engeller.",
        "diagram": "triangulation",
    },
    {
        "topic": "Mimari Katman Hiyerarşisi, Ölçek ve Pafta Düzeni",
        "original": "Clear layer conventions and disciplined line weights separate structural walls, axes, openings, and annotations so drawings remain legible across scales.",
        "translation": "Net katman kuralları ve tutarlı çizgi kalınlıkları; duvarları, aksları, açıklıkları ve notları birbirinden ayırarak çizimlerin farklı ölçeklerde okunaklı kalmasını sağlar.",
        "note": "DUVAR, AKS, KAPI_PENCERE, ROLOVE_NOT, OLCU ve TARAMA ayrımı, hem çizim düzenini hem de pafta/PDF çıktısındaki görsel hiyerarşiyi korur.",
        "diagram": "layers",
    },
    {
        "topic": "CAD ve AutoLISP ile Parametrik / Tekrarlayan Üretim",
        "original": "Scripting repetitive geometric routines and layer setups in AutoLISP reduces manual repetition and enforces consistent parameters across recurring architectural elements.",
        "translation": "Tekrarlayan geometri kurgularını ve katman ayarlarını AutoLISP ile betiklemek, elle yapılan tekrarı azaltır ve yinelenen mimari elemanlarda tutarlı parametreler sağlar.",
        "note": "Katman kurulumu, üçgenleme kontrolü veya çokgen/yıldız kurguları gibi işlerde AutoLISP, tekrarlanabilir ve hataya daha kapalı bir iş akışı sunar.",
        "diagram": "lisp",
    },
]


def _slugify_anchor(label: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", label.strip().lower()).strip("-")
    return f"cmd-{cleaned or 'item'}"


def build_svg(mode: str, accent: str, ink: str, muted: str, soft: str) -> str:
    """Her komut için Önce / Sonra mantığını yansıtan yalın ve açıklayıcı SVG üretir."""
    common_open = (
        f'<svg viewBox="0 0 360 112" width="100%" height="112" role="img" '
        f'aria-label="{mode} önce ve sonra şeması" '
        f'style="display:block;border-radius:10px;background:{soft};border:1px solid {muted}33;">'
    )
    divider = f'<line x1="180" y1="14" x2="180" y2="98" stroke="{muted}" stroke-dasharray="4 4" stroke-width="1.2"/>'
    lbl_b = f'<text x="14" y="20" font-size="10" font-weight="700" fill="{muted}">ÖNCE</text>'
    lbl_a = f'<text x="194" y="20" font-size="10" font-weight="700" fill="{accent}">SONRA</text>'

    if mode in ("line", "xline", "ray"):
        body = (
            f'<line x1="28" y1="74" x2="148" y2="42" stroke="{ink}" stroke-width="2.2" stroke-dasharray="4 3"/>'
            f'<circle cx="28" cy="74" r="3.5" fill="{accent}"/><circle cx="148" cy="42" r="3.5" fill="{accent}"/>'
            f'<line x1="202" y1="78" x2="338" y2="32" stroke="{accent}" stroke-width="2.6"/>'
            f'<circle cx="202" cy="78" r="3.5" fill="{ink}"/><circle cx="338" cy="32" r="3.5" fill="{ink}"/>'
        )
    elif mode in ("circle", "ellipse"):
        rx_a = "42" if mode == "circle" else "48"
        ry_a = "42" if mode == "circle" else "24"
        body = (
            f'<line x1="56" y1="60" x2="124" y2="60" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.2"/>'
            f'<line x1="90" y1="26" x2="90" y2="94" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.2"/>'
            f'<circle cx="90" cy="60" r="3" fill="{accent}"/>'
            f'<ellipse cx="270" cy="60" rx="{rx_a}" ry="{ry_a}" fill="none" stroke="{accent}" stroke-width="2.5"/>'
            f'<circle cx="270" cy="60" r="3" fill="{ink}"/>'
        )
    elif mode in ("arc", "spline"):
        body = (
            f'<polyline points="28,82 76,34 146,78" fill="none" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.4"/>'
            f'<path d="M 206,82 Q 258,24 334,76" fill="none" stroke="{accent}" stroke-width="2.6"/>'
        )
    elif mode in ("rect", "polygon", "pline", "boundary", "hatch"):
        fill_a = f"{accent}28" if mode in ("boundary", "hatch") else "none"
        body = (
            f'<rect x="44" y="34" width="92" height="52" fill="none" stroke="{muted}" stroke-dasharray="4 3" stroke-width="1.6"/>'
            f'<polygon points="224,36 316,36 316,86 224,86" fill="{fill_a}" stroke="{accent}" stroke-width="2.4"/>'
        )
    elif mode in ("move", "copy", "stretch", "align"):
        body = (
            f'<rect x="34" y="42" width="54" height="38" fill="none" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.5"/>'
            f'<line x1="88" y1="61" x2="132" y2="52" stroke="{accent}" stroke-width="1.8" stroke-dasharray="2 2"/>'
            f'<rect x="252" y="34" width="64" height="48" fill="{accent}22" stroke="{accent}" stroke-width="2.4"/>'
        )
    elif mode in ("rotate", "mirror", "scale", "lengthen", "array"):
        body = (
            f'<line x1="36" y1="82" x2="128" y2="82" stroke="{ink}" stroke-width="2.2"/>'
            f'<line x1="214" y1="82" x2="294" y2="34" stroke="{accent}" stroke-width="2.5"/>'
            f'<path d="M 254,82 A 40,40 0 0,0 242,46" fill="none" stroke="{accent}" stroke-width="1.5" stroke-dasharray="3 2"/>'
        )
    elif mode in ("trim", "extend", "fillet", "chamfer", "break"):
        body = (
            f'<line x1="36" y1="84" x2="136" y2="84" stroke="{ink}" stroke-width="2"/>'
            f'<line x1="88" y1="28" x2="88" y2="96" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.5"/>'
            f'<path d="M 214,84 L 268,84 Q 294,84 294,58 L 294,30" fill="none" stroke="{accent}" stroke-width="2.5"/>'
        )
    elif mode in ("join", "pedit", "explode", "overkill", "purge"):
        body = (
            f'<line x1="28" y1="60" x2="68" y2="60" stroke="{ink}" stroke-width="2.2"/>'
            f'<line x1="76" y1="60" x2="116" y2="60" stroke="{accent}" stroke-width="2.2"/>'
            f'<line x1="124" y1="60" x2="160" y2="60" stroke="{ink}" stroke-width="2.2"/>'
            f'<line x1="204" y1="60" x2="334" y2="60" stroke="{accent}" stroke-width="3.2"/>'
        )
    else:
        body = (
            f'<rect x="36" y="36" width="108" height="48" rx="4" fill="none" stroke="{muted}" stroke-dasharray="3 3" stroke-width="1.6"/>'
            f'<rect x="216" y="34" width="108" height="52" rx="4" fill="{accent}1f" stroke="{accent}" stroke-width="2.2"/>'
            f'<line x1="228" y1="48" x2="312" y2="48" stroke="{accent}" stroke-width="2"/>'
            f'<line x1="228" y1="62" x2="292" y2="62" stroke="{ink}" stroke-width="1.6"/>'
        )

    return f"{common_open}{divider}{lbl_b}{lbl_a}{body}</svg>"


def build_academic_svg(diagram: str, accent: str, ink: str, muted: str, soft: str) -> str:
    """Akademik kaynak kartları için açıklayıcı mini şema üretir."""
    open_svg = (
        f'<svg viewBox="0 0 320 92" width="100%" height="92" role="img" '
        f'style="display:block;border-radius:8px;background:{soft};border:1px solid {muted}33;margin-top:8px;">'
    )
    if diagram == "triangulation":
        inner = (
            f'<polygon points="48,74 176,74 128,24" fill="{accent}18" stroke="{accent}" stroke-width="2"/>'
            f'<line x1="48" y1="74" x2="128" y2="24" stroke="{ink}" stroke-dasharray="3 2" stroke-width="1.4"/>'
            f'<line x1="176" y1="74" x2="128" y2="24" stroke="{ink}" stroke-dasharray="3 2" stroke-width="1.4"/>'
            f'<text x="192" y="42" font-size="11" font-weight="600" fill="{ink}">Kenar + Köşegen</text>'
            f'<text x="192" y="60" font-size="10" fill="{muted}">Kapanma ve kesişim kontrolü</text>'
        )
    elif diagram == "layers":
        inner = (
            f'<line x1="24" y1="28" x2="148" y2="28" stroke="{accent}" stroke-dasharray="5 3" stroke-width="1.6"/>'
            f'<line x1="24" y1="48" x2="148" y2="48" stroke="{ink}" stroke-width="3.2"/>'
            f'<line x1="24" y1="68" x2="148" y2="68" stroke="{muted}" stroke-width="1.2"/>'
            f'<text x="166" y="32" font-size="10.5" fill="{accent}">AKS (Eksen)</text>'
            f'<text x="166" y="52" font-size="10.5" font-weight="700" fill="{ink}">DUVAR (Kalın)</text>'
            f'<text x="166" y="72" font-size="10.5" fill="{muted}">OLCU / TARAMA</text>'
        )
    else:
        inner = (
            f'<rect x="22" y="22" width="84" height="48" rx="6" fill="#ffffff" stroke="{ink}" stroke-width="1.4"/>'
            f'<text x="34" y="50" font-size="11" font-weight="700" fill="{ink}">Parametre</text>'
            f'<line x1="106" y1="46" x2="134" y2="46" stroke="{accent}" stroke-width="2"/>'
            f'<rect x="134" y="22" width="84" height="48" rx="6" fill="#ffffff" stroke="{accent}" stroke-width="1.6"/>'
            f'<text x="148" y="50" font-size="11" font-weight="700" fill="{accent}">AutoLISP</text>'
            f'<line x1="218" y1="46" x2="242" y2="46" stroke="{accent}" stroke-width="2"/>'
            f'<rect x="242" y="22" width="58" height="48" rx="6" fill="{accent}22" stroke="{accent}" stroke-width="1.4"/>'
            f'<text x="253" y="50" font-size="10.5" font-weight="700" fill="{ink}">.LSP</text>'
        )
    return f"{open_svg}{inner}</svg>"


def render_lisp_code(slug: str, params: dict) -> str:
    """Kullanıcı parametrelerine göre indirilebilir ve kopyalanabilir .lsp kodu üretir."""
    tpl = next((t for t in LISP_TEMPLATES if t["slug"] == slug), LISP_TEMPLATES[0])
    code = tpl["code_template"]

    if slug == "katman-kur":
        active = str(params.get("aktif_katman", "DUVAR")).upper()
        if active not in {"DUVAR", "AKS", "ROLOVE_NOT", "OLCU"}:
            active = "DUVAR"
        include_rolove = bool(params.get("ekle_rolove", True))
        rolove_block = (
            '  (make-layer "ROLOVE_NOT" 5 "Continuous")\n'
            '  (make-layer "YARDIMCI" 252 "DASHED")'
            if include_rolove
            else "  ; ROLOVE_NOT ve YARDIMCI secilmedi"
        )
        code = code.replace("__ROLOVE_LAYERS__", rolove_block).replace("__ACTIVE_LAYER__", active)

    elif slug == "ucgen-kesisim":
        d = max(10.0, float(params.get("taban_boyu", 420.0)))
        ra = max(5.0, float(params.get("yaricap_a", 310.0)))
        rb = max(5.0, float(params.get("yaricap_b", 295.0)))
        code = (
            code.replace("__TABAN_BOYU__", f"{d:.2f}")
            .replace("__YARICAP_A__", f"{ra:.2f}")
            .replace("__YARICAP_B__", f"{rb:.2f}")
        )

    elif slug == "sekizgen-yildiz":
        r_out = max(10.0, float(params.get("dis_yaricap", 150.0)))
        ratio = min(0.85, max(0.25, float(params.get("ic_oran", 0.55))))
        code = code.replace("__DIS_YARICAP__", f"{r_out:.2f}").replace("__IC_ORAN__", f"{ratio:.2f}")

    return code


def compute_triangle_preview(d: float, ra: float, rb: float) -> dict:
    """Rölöve üçgenleme parametreleri için hızlı önizleme bilgisi hesaplar."""
    d = max(10.0, d)
    ra = max(5.0, ra)
    rb = max(5.0, rb)
    valid = (ra + rb > d + 1e-6) and (abs(ra - rb) < d - 1e-6)
    if not valid:
        return {"valid": False, "message": "Verilen kenar ve yarıçaplarla üçgen kapanmıyor."}
    x = (d * d + ra * ra - rb * rb) / (2.0 * d)
    y = math.sqrt(max(0.0, ra * ra - x * x))
    return {
        "valid": True,
        "message": f"Kesişim koordinatı: ({x:.2f}, {y:.2f}) | Yükseklik: {y:.2f}",
    }


HTML_TEMPLATE = """<!doctype html>
<html lang="tr">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>AutoCAD ve AutoLISP Öğrenme Atölyesi</title>
  <style>
    :root {
      --bg: {{ theme.bg }};
      --surface: {{ theme.surface }};
      --ink: {{ theme.ink }};
      --muted: {{ theme.muted }};
      --accent: {{ theme.accent }};
      --accent-soft: {{ theme.accent_soft }};
      --border: {{ theme.border }};
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: Calibri, "Segoe UI", system-ui, -apple-system, sans-serif;
      background: var(--bg);
      color: var(--ink);
      line-height: 1.55;
    }
    header {
      background: var(--surface);
      border-bottom: 1px solid var(--border);
      padding: 20px 24px;
    }
    .container { max-width: 1180px; margin: 0 auto; padding: 24px; }
    h1 { margin: 0 0 6px; font-size: 1.75rem; }
    h2 { margin: 0 0 12px; font-size: 1.3rem; border-left: 4px solid var(--accent); padding-left: 10px; }
    h3 { margin: 0 0 8px; font-size: 1.05rem; }
    .subtitle { color: var(--muted); margin: 0; }
    .top-bar { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px; align-items: flex-start; }

    .theme-grid { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 14px; }
    .theme-card {
      border: 1px solid var(--border);
      background: var(--surface);
      border-radius: 10px;
      padding: 10px 12px;
      min-width: 220px;
      text-decoration: none;
      color: var(--ink);
      transition: transform 0.12s ease, border-color 0.12s ease;
    }
    .theme-card:hover { transform: translateY(-1px); }
    .theme-card.active { border-color: var(--accent); box-shadow: 0 0 0 2px var(--accent-soft); }
    .swatches { display: flex; height: 14px; border-radius: 6px; overflow: hidden; margin-bottom: 6px; border: 1px solid var(--border); }
    .swatches span { flex: 1; }
    .theme-meta { font-size: 0.78rem; color: var(--muted); }
    .theme-title { font-size: 0.92rem; font-weight: 700; }

    section { margin-bottom: 34px; }
    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
    }
    .grid-3 { display: grid; grid-template-columns: repeat(auto-fill, minmax(310px, 1fr)); gap: 14px; }
    .grid-2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 14px; }
    .tip-box {
      background: var(--accent-soft);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px 14px;
      font-size: 0.95rem;
    }
    .badge {
      display: inline-block;
      background: var(--accent-soft);
      color: var(--accent);
      border-radius: 6px;
      padding: 2px 8px;
      font-size: 0.8rem;
      font-weight: 700;
    }
    .filter-row { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; align-items: center; }
    .btn {
      background: var(--accent);
      color: #ffffff;
      border: none;
      border-radius: 8px;
      padding: 8px 14px;
      font-family: inherit;
      font-size: 0.92rem;
      font-weight: 600;
      cursor: pointer;
      text-decoration: none;
      display: inline-block;
    }
    .btn-ghost {
      background: var(--surface);
      color: var(--ink);
      border: 1px solid var(--border);
    }
    .btn-ghost.active { background: var(--accent); color: #ffffff; border-color: var(--accent); }
    input[type="text"], input[type="number"], select {
      font-family: inherit;
      font-size: 0.95rem;
      padding: 7px 10px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--ink);
    }
    .err-item {
      background: var(--bg);
      border-radius: 8px;
      padding: 8px 10px;
      margin-top: 8px;
      font-size: 0.88rem;
    }
    .next-links { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }
    .next-pill {
      font-size: 0.78rem;
      padding: 3px 8px;
      border-radius: 999px;
      background: var(--bg);
      border: 1px solid var(--border);
      color: var(--ink);
      text-decoration: none;
    }
    table { width: 100%; border-collapse: collapse; font-size: 0.92rem; }
    th, td { border-bottom: 1px solid var(--border); padding: 8px 10px; text-align: left; }
    th { background: var(--accent-soft); font-weight: 700; }
    .color-dot { display: inline-block; width: 12px; height: 12px; border-radius: 50%; margin-right: 6px; vertical-align: middle; border: 1px solid #00000022; }
    pre {
      background: #14181f;
      color: #f4f6f8;
      padding: 14px;
      border-radius: 10px;
      overflow-x: auto;
      font-size: 0.86rem;
      line-height: 1.45;
      margin: 10px 0 0;
    }
    .shortcut-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(175px, 1fr)); gap: 8px; }
    .shortcut-item {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 8px 10px;
      font-size: 0.88rem;
      display: flex;
      justify-content: space-between;
      gap: 8px;
    }
    ul.clean-list { margin: 8px 0 0; padding-left: 18px; }
    ul.clean-list li { margin-bottom: 6px; }
    .cmd-card[hidden] { display: none; }
  </style>
</head>
<body>
  <header>
    <div class="container" style="padding-top:0;padding-bottom:0;">
      <div class="top-bar">
        <div>
          <h1>AutoCAD ve AutoLISP Öğrenme Atölyesi</h1>
          <p class="subtitle">Mimari rölöve, teknik çizim, katman düzeni, parametrik AutoLISP ve akademik kaynaklar için uygulamalı rehber.</p>
        </div>
      </div>

      <div class="theme-grid">
        {% for t in themes %}
          <a class="theme-card {% if t.id == theme.id %}active{% endif %}" href="/?theme={{ t.id }}&template={{ active_template.slug }}">
            <div class="swatches">
              {% for c in t.colors %}
                <span style="background:{{ c }};"></span>
              {% endfor %}
            </div>
            <div class="theme-meta">#{{ t.code }} · {{ t.count }} RENK</div>
            <div class="theme-title">{{ t.name }}</div>
          </a>
        {% endfor %}
      </div>
    </div>
  </header>

  <main class="container">
    <section>
      <h2>Ölçek / Birim Dönüştürme ve Koordinat İpuçları</h2>
      <div class="grid-2">
        <div class="tip-box">
          <strong>Ölçek / Birim Dönüştürme:</strong>
          <ul class="clean-list">
            <li><strong>Uzunluk dönüşümü:</strong> <code>1 m = 100 cm = 1000 mm</code>; <code>1 cm = 10 mm</code>. Çizime hangi birimle başladıysan ölçüyü o birimle sürdür.</li>
            <li><strong>Yarıçap (R) ve Çap (Ø):</strong> Çap, yarıçapın iki katıdır (<code>Ø = 2R</code>, <code>R = Ø / 2</code>).</li>
            <li><strong>Pafta ölçeği:</strong> Modelde <code>1:1</code> çiz; <code>1/100</code> ölçekte <code>100 cm</code> (<code>1 m</code>) kağıtta <code>1 cm</code> görünür.</li>
          </ul>
        </div>
        <div class="tip-box">
          <strong>Radyan / Derece ve Koordinat İpucu:</strong>
          <ul class="clean-list">
            <li><strong>Açı birimi:</strong> AutoCAD komut satırı çoğunlukla derece kabul eder; AutoLISP trigonometrik ve <code>polar</code> / <code>angle</code> fonksiyonları <strong>radyan</strong> kullanır (<code>derece × π / 180</code>).</li>
            <li><strong>Kartezyen ve kutupsal:</strong> <code>X,Y</code> mutlak nokta, <code>@dX,dY</code> son noktaya göre göreli uzaklık, <code>@uzunluk&lt;açı</code> ise açı ve boy ile nokta tanımlar.</li>
            <li><strong>Rölöve kontrolü:</strong> Kenar boylarının yanına çapraz köşegen ölçüsü almak üçgenin biçimini kesinleştirir.</li>
          </ul>
        </div>
      </div>
    </section>

    <section>
      <h2>Katman Şablonu</h2>
      <div class="card">
        <table>
          <thead>
            <tr>
              <th>Katman</th>
              <th>Çizgi Tipi</th>
              <th>Önerilen Renk</th>
              <th>Kullanım Amacı</th>
            </tr>
          </thead>
          <tbody>
            {% for row in layers %}
              <tr>
                <td><strong>{{ row.name }}</strong></td>
                <td><code>{{ row.linetype }}</code></td>
                <td><span class="color-dot" style="background:{{ row.color_hex }};"></span>{{ row.color }}</td>
                <td>{{ row.usage }}</td>
              </tr>
            {% endfor %}
          </tbody>
        </table>
      </div>
    </section>

    <section id="komutlar">
      <h2>AutoCAD Komutları</h2>
      <div class="filter-row">
        <button type="button" class="btn btn-ghost active" data-cat="all">Tümü ({{ commands|length }})</button>
        {% for cat in categories %}
          <button type="button" class="btn btn-ghost" data-cat="{{ cat }}">{{ cat }}</button>
        {% endfor %}
        <input id="cmdSearch" type="text" placeholder="Komut veya kısayol ara (örn. STRETCH, REVCLOUD, PU)..." style="min-width:260px;" />
      </div>

      <div class="grid-3" id="commandGrid">
        {% for cmd in commands %}
          <article class="card cmd-card" id="{{ slugify_anchor(cmd.name) }}" data-cat="{{ cmd.category }}" data-search="{{ (cmd.name ~ ' ' ~ cmd.alias ~ ' ' ~ cmd.summary)|lower }}">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px;">
              <h3 style="margin:0;">{{ cmd.name }}</h3>
              <span class="badge">Kısayol: {{ cmd.alias }}</span>
            </div>
            <div style="font-size:0.8rem;color:var(--muted);margin-bottom:8px;">{{ cmd.category }}</div>
            <p style="margin:0 0 10px;font-size:0.93rem;">{{ cmd.summary }}</p>

            {{ build_svg(cmd.svg_mode, theme.accent, theme.ink, theme.muted, theme.accent_soft)|safe }}
            <div style="display:flex;justify-content:space-between;font-size:0.78rem;color:var(--muted);margin:6px 0 10px;">
              <span>{{ cmd.before_label }}</span>
              <span>{{ cmd.after_label }}</span>
            </div>

            <div>
              <strong style="font-size:0.88rem;">Sık Yapılan Hata — Neden Olur? — Nasıl Düzelir?</strong>
              {% for h, n, d in cmd.errors %}
                <div class="err-item">
                  <div><strong>{{ h }}:</strong> {{ n }}</div>
                  <div style="color:var(--accent);margin-top:3px;"><strong>Çözüm:</strong> {{ d }}</div>
                </div>
              {% endfor %}
            </div>

            <div style="margin-top:10px;">
              <strong style="font-size:0.85rem;">Komuttan Sonra Ne Gelir?</strong>
              <div class="next-links">
                {% for nxt in cmd.next_steps %}
                  <a class="next-pill" href="#{{ slugify_anchor(nxt) }}">{{ nxt }}</a>
                {% endfor %}
              </div>
            </div>
          </article>
        {% endfor %}
      </div>
    </section>

    <section>
      <h2>Komut Kısayolları</h2>
      <div class="shortcut-grid">
        {% for alias, cname, desc in shortcuts %}
          <div class="shortcut-item">
            <span><strong>{{ alias }}</strong> → {{ cname }}</span>
            <span style="color:var(--muted);">{{ desc }}</span>
          </div>
        {% endfor %}
      </div>
      <div class="card" style="margin-top:12px;">
        <strong>Sık Karışan İkililer</strong>
        <ul class="clean-list">
          {% for pair in confusing_pairs %}
            <li>{{ pair }}</li>
          {% endfor %}
        </ul>
      </div>
    </section>

    <section>
      <h2>Çizim Temizliği &amp; Hata Ayıklama</h2>
      <div class="card">
        <strong>Hızlı Kontrol Sırası</strong>
        <ul class="clean-list">
          {% for step in cleanup_steps %}
            <li>{{ step }}</li>
          {% endfor %}
        </ul>
      </div>
    </section>

    <section id="autolisp">
      <h2>AutoLISP Fonksiyonları, Parametre Deneme ve .lsp İndirme</h2>

      <div class="grid-2" style="margin-bottom:14px;">
        <div class="card">
          <h3>LISP Yükleme ve Parantez Kontrolü</h3>
          <ul class="clean-list">
            <li><strong>Yükleme adımları:</strong> AutoCAD'de <code>APPLOAD</code> yazın → <code>.lsp</code> dosyasını seçin → <strong>Load</strong>'a basın → komut satırında tanımlı komutu (örneğin <code>KATMANKUR</code>) çalıştırın.</li>
            <li><strong>Parantez ve yorum satırı:</strong> Her açılan <code>(</code> karşılığını kapanan <code>)</code> ile bulmalıdır; satır sonuna veya başına eklenen <code>;</code> işaretinden sonraki kısım yorum sayılır.</li>
          </ul>
        </div>

        <div class="card">
          <h3>Temel AutoLISP Fonksiyonları</h3>
          {% for grp in lisp_functions %}
            <div style="margin-bottom:8px;">
              <strong style="font-size:0.88rem;color:var(--accent);">{{ grp["group"] }}</strong>
              <ul class="clean-list" style="margin-top:4px;">
                {% for fn_name, fn_desc in grp["items"] %}
                  <li style="font-size:0.86rem;"><code>{{ fn_name }}</code> — {{ fn_desc }}</li>
                {% endfor %}
              </ul>
            </div>
          {% endfor %}
        </div>
      </div>

      <div class="card">
        <div class="filter-row">
          {% for tpl in lisp_templates %}
            <a class="btn btn-ghost {% if tpl.slug == active_template.slug %}active{% endif %}" href="/?theme={{ theme.id }}&template={{ tpl.slug }}#autolisp">{{ tpl.title }}</a>
          {% endfor %}
        </div>

        <h3>{{ active_template.title }}</h3>
        <p style="color:var(--muted);margin-top:0;">{{ active_template.summary }}</p>

        <form method="POST" action="/?theme={{ theme.id }}&template={{ active_template.slug }}#autolisp">
          <div class="filter-row">
            {% for p in active_template.params %}
              {% if p["type"] == "select" %}
                <label>
                  {{ p["label"] }}:
                  <select name="{{ p['key'] }}">
                    {% for opt in p["options"] %}
                      <option value="{{ opt }}" {% if form_values.get(p["key"], p["default"]) == opt %}selected{% endif %}>{{ opt }}</option>
                    {% endfor %}
                  </select>
                </label>
              {% elif p["type"] == "checkbox" %}
                <label style="display:flex;align-items:center;gap:6px;">
                  <input type="checkbox" name="{{ p['key'] }}" value="1" {% if form_values.get(p["key"], p["default"]) %}checked{% endif %} />
                  {{ p["label"] }}
                </label>
              {% else %}
                <label>
                  {{ p["label"] }}:
                  <input type="number" step="{{ p['step'] }}" name="{{ p['key'] }}" value="{{ form_values.get(p['key'], p['default']) }}" style="width:120px;" />
                </label>
              {% endif %}
            {% endfor %}
          </div>

          {% if triangle_preview %}
            <div class="tip-box" style="margin-bottom:10px;">
              <strong>Üçgenleme Önizleme:</strong> {{ triangle_preview.message }}
            </div>
          {% endif %}

          <div class="filter-row" style="margin-bottom:0;">
            <button type="submit" class="btn">Kodu Parametrelerle Güncelle</button>
            <a class="btn btn-ghost" href="/download-lsp/{{ active_template.slug }}?{{ download_qs }}">Hazır .lsp Dosyası İndir</a>
          </div>
        </form>

        <pre id="lispCodeBox">{{ generated_lisp }}</pre>
      </div>
    </section>

    <section>
      <h2>Akademik Kaynaklar (Rölöve ve Mimarlık Odaklı)</h2>
      <div class="grid-3">
        {% for ref in academic_refs %}
          <article class="card">
            <h3>{{ ref.topic }}</h3>
            <p style="font-size:0.88rem;color:var(--muted);font-style:italic;">“{{ ref.original }}”</p>
            <p style="font-size:0.93rem;"><strong>Türkçe Çeviri:</strong> {{ ref.translation }}</p>
            <p style="font-size:0.88rem;margin-bottom:0;"><strong>Rölöve / Uygulama Notu:</strong> {{ ref.note }}</p>
            {{ build_academic_svg(ref.diagram, theme.accent, theme.ink, theme.muted, theme.accent_soft)|safe }}
          </article>
        {% endfor %}
      </div>
    </section>
  </main>

  <script>
    (function () {
      const buttons = document.querySelectorAll("[data-cat]");
      const searchInput = document.getElementById("cmdSearch");
      const cards = document.querySelectorAll(".cmd-card");
      let activeCat = "all";

      function applyFilters() {
        const q = (searchInput ? searchInput.value : "").trim().toLowerCase();
        cards.forEach((card) => {
          const catMatch = activeCat === "all" || card.dataset.cat === activeCat;
          const textMatch = !q || card.dataset.search.includes(q);
          card.hidden = !(catMatch && textMatch);
        });
      }

      buttons.forEach((btn) => {
        btn.addEventListener("click", () => {
          activeCat = btn.dataset.cat;
          buttons.forEach((b) => b.classList.remove("active"));
          btn.classList.add("active");
          applyFilters();
        });
      });

      if (searchInput) {
        searchInput.addEventListener("input", applyFilters);
      }
    })();
  </script>
</body>
</html>
"""


def _extract_params(slug: str, source_map) -> dict:
    tpl = next((t for t in LISP_TEMPLATES if t["slug"] == slug), LISP_TEMPLATES[0])
    values = {}
    for p in tpl["params"]:
        key = p["key"]
        default_val = p["default"]
        if p["type"] == "checkbox":
            if hasattr(source_map, "getlist"):
                values[key] = key in source_map
            else:
                raw = str(source_map.get(key, "")).lower()
                values[key] = raw in {"1", "true", "on", "yes"} if raw else bool(default_val)
        elif p["type"] == "number":
            try:
                values[key] = float(source_map.get(key, default_val))
            except (TypeError, ValueError):
                values[key] = float(default_val)
        else:
            values[key] = str(source_map.get(key, default_val))
    return values


@app.route("/", methods=["GET", "POST"])
def index():
    theme_id = request.args.get("theme", WADA_THEMES[0]["id"])
    theme = next((t for t in WADA_THEMES if t["id"] == theme_id), WADA_THEMES[0])

    tpl_slug = request.args.get("template", LISP_TEMPLATES[0]["slug"])
    active_template = next((t for t in LISP_TEMPLATES if t["slug"] == tpl_slug), LISP_TEMPLATES[0])

    if request.method == "POST":
        form_values = _extract_params(active_template["slug"], request.form)
    else:
        form_values = _extract_params(active_template["slug"], request.args)

    generated_lisp = render_lisp_code(active_template["slug"], form_values)

    triangle_preview = None
    if active_template["slug"] == "ucgen-kesisim":
        triangle_preview = compute_triangle_preview(
            form_values.get("taban_boyu", 420.0),
            form_values.get("yaricap_a", 310.0),
            form_values.get("yaricap_b", 295.0),
        )

    qs_parts = []
    for k, v in form_values.items():
        if isinstance(v, bool):
            qs_parts.append(f"{k}={'1' if v else '0'}")
        else:
            qs_parts.append(f"{k}={v}")
    download_qs = "&".join(qs_parts)

    categories = []
    for c in COMMANDS:
        if c["category"] not in categories:
            categories.append(c["category"])

    return render_template_string(
        HTML_TEMPLATE,
        theme=theme,
        themes=WADA_THEMES,
        layers=LAYER_TEMPLATE,
        commands=COMMANDS,
        categories=categories,
        shortcuts=COMMAND_SHORTCUTS,
        confusing_pairs=CONFUSING_PAIRS,
        cleanup_steps=CLEANUP_STEPS,
        lisp_functions=LISP_FUNCTIONS,
        lisp_templates=LISP_TEMPLATES,
        active_template=active_template,
        form_values=form_values,
        generated_lisp=generated_lisp,
        triangle_preview=triangle_preview,
        download_qs=download_qs,
        academic_refs=ACADEMIC_REFERENCES,
        build_svg=build_svg,
        build_academic_svg=build_academic_svg,
        slugify_anchor=_slugify_anchor,
    )


@app.route("/download-lsp/<slug>")
def download_lsp(slug: str):
    tpl = next((t for t in LISP_TEMPLATES if t["slug"] == slug), LISP_TEMPLATES[0])
    params = _extract_params(tpl["slug"], request.args)
    content = render_lisp_code(tpl["slug"], params)
    safe_name = re.sub(r"[^a-z0-9_-]", "", tpl["slug"].lower()) or "autolisp_komut"
    return Response(
        content,
        mimetype="application/octet-stream",
        headers={"Content-Disposition": f'attachment; filename="{safe_name}.lsp"'},
    )


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
