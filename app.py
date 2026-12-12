"""Autocad & AutoLISP Practices — Sezgi Yalçın."""

from flask import Flask, Response, render_template_string
from academic_sources import ACADEMIC_SOURCES, build_academic_svg
from cad_visuals import (
    build_command_svg,
    build_lisp_svg,
    build_practice_step_svg,
    svg_footer,
    svg_header,
)

app = Flask(__name__)

# Her komut için kapsamlı, başlangıç seviyesine uygun, sade Türkçe açıklamalar ve AutoLISP karşılıkları.
COMMANDS = [
    {
        "key": "LINE",
        "alias": "L",
        "category": "Çizim",
        "title": "LINE (L) — Doğru Parçası ve Koordinat Yöntemleri",
        "summary": (
            "AutoCAD'de her doğruyu ayrı bir nesne olarak çizer. İster tek bir çizgiyi sonradan tek başına "
            "değiştirmek isteyin ister kapalı bir şekil kurun, en temel başlangıç komutudur. Yeni başlayan biri için "
            "en önemli fark şudur: LINE ile çizdiğiniz bir dikdörtgen aslında birbirine değen 4 ayrı çizgi "
            "parçasıdır; birine tıkladığınızda yalnızca o kenar seçilir."
        ),
        "how_it_works": [
            "Komutu başlatmak için komut satırına L yazıp Enter'a (veya Space tuşuna) basın ya da Çizim (Draw) panelindeki Line simgesine tıklayın.",
            "İlk noktayı (başlangıç noktası) ekranda tıklayarak seçin veya 0,0 gibi bir koordinat yazıp Enter'a basın.",
            "İkinci noktayı seçerken serbest tıklayabilir, Orthomode (F8) açıksa fareyi sağa, sola, yukarı veya aşağı tutup doğrudan bir uzunluk (örneğin 100) yazıp Enter'a basabilirsiniz.",
            "Mutlak koordinat kullanıyorsanız her noktayı başlangıç noktasına (0,0) göre X,Y biçiminde girersiniz; eklemeli (bağıl) koordinatta ise önceki noktadan gidilecek farkı @X,Y olarak yazarsınız.",
            "Açılı bir doğru çizecekseniz @uzunluk<açı yazımını kullanın (örneğin @80<30); açılar varsayılan olarak sağdaki 0 dereceden başlayıp saat ibresinin ters yönünde artar.",
            "Dynamic Input (F12) açıksa ölçü ve açı kutuları imlecin yanında görünür; kutular arasında geçiş yapmak için Tab tuşuna basabilirsiniz.",
            "Çizim sırasında son noktayı geri almak için U, ilk noktayla şekli kapatmak için C yazıp Enter'a basın; komuttan çıkmak için boş Enter'a veya Esc tuşuna basın.",
        ],
        "lisp_note": (
            'AutoLISP tarafında (command "_.LINE" p1 p2 "") satırı p1 ve p2 noktaları arasına tek bir doğru çizer; '
            'sondaki boş tırnak "" komutu bitirmek için verilen boş Enter karşılığıdır. Birden fazla noktayı '
            "zincirleme çizmek istediğinizde veya bir noktadan belirli açı ve mesafedeki hedefi bulmak istediğinizde "
            "(polar nokta aci mesafe) fonksiyonu büyük kolaylık sağlar; burada açının radyan cinsinden verildiğini "
            "unutmamak gerekir (örneğin (* pi 0.5) 90 dereceye karşılık gelir)."
        ),
    },
    {
        "key": "CIRCLE",
        "alias": "C",
        "category": "Çizim",
        "title": "CIRCLE (C) — Merkez, Yarıçap, Çap ve Teğet Çember",
        "summary": (
            "Merkezi ve yarıçapı (veya çapı) belli çemberler çizmek için kullanılır. Teknik çizimde kolon "
            "aksı, delik merkezi, kavis referansı veya dairesel simetri kurarken sıkça tercih edilir."
        ),
        "how_it_works": [
            "Komut satırına C yazıp Enter'a basın.",
            "Çemberin merkez noktasını tıklayın ya da koordinat girin.",
            "Varsayılan olarak yarıçap (Radius) istenir; sayı yazıp Enter'a basın veya çap girmek için D (Diameter) yazıp Enter'a basın.",
            "İki noktadan (2P), üç noktadan (3P) veya iki çizgiye teğet ve yarıçaplı (TTR) çember kurmak için komut satırındaki seçenekleri kullanabilirsiniz.",
        ],
        "lisp_note": (
            '(command "_.CIRCLE" center radius) satırı verilen merkez ve yarıçap değeriyle doğrudan çember oluşturur. '
            "AutoLISP'te çemberi sonradan (entmod) veya (entmake) ile veritabanına doğrudan eklemek de mümkündür."
        ),
    },
    {
        "key": "ARC",
        "alias": "A",
        "category": "Çizim",
        "title": "ARC (A) — Yay Parçası ve Kapı Açılım Kavisleri",
        "summary": (
            "Tam bir çember yerine belirli bir açı veya noktalarla tanımlanan yay parçaları çizer. Mimari "
            "planlarda kapı kanadı açılımı ve kavisli geçişlerde temel araçlardan biridir."
        ),
        "how_it_works": [
            "Komut satırına A yazıp Enter'a basın.",
            "Varsayılan üç noktalı (3 point) yöntemde başlangıç, yay üzerindeki bir nokta ve bitiş noktasını sırayla seçin.",
            "Merkez, başlangıç ve bitiş/açı/uzunluk tanımlamak için komut satırındaki alt seçenekleri kullanabilirsiniz.",
        ],
        "lisp_note": (
            '(command "_.ARC" p1 p2 p3) üç nokta üzerinden yay çizer. Kapı açılımı gibi parametrik yaylarda '
            "başlangıç ve bitiş noktalarını (polar ...) ile hesaplamak çizimi standartlaştırır."
        ),
    },
    {
        "key": "OFFSET",
        "alias": "O",
        "category": "Düzenleme",
        "title": "OFFSET (O) — Paralel Öteleme, Duvar Kalınlığı ve Eşmerkezli Kopya",
        "summary": (
            "Seçilen çizgi, polyline, çember veya yayı belirli bir mesafede paralel/eşmerkezli olarak çoğaltır. "
            "Mimari rölöve ve planda duvar kalınlığı oluşturmanın en hızlı yollarından biridir."
        ),
        "how_it_works": [
            "Komut satırına O yazıp Enter'a basın.",
            "Öteleme mesafesini sayısal olarak girin (veya ekranda iki nokta göstererek mesafe belirleyin) ve Enter'a basın.",
            "Ötelenecek nesneye tıklayın, ardından hangi tarafa kopya oluşacağını göstermek için o tarafa tıklayın.",
        ],
        "lisp_note": (
            '(command "_.OFFSET" dist ent side_pt "") ifadesi seçili nesneyi belirlenen yöne dist kadar öteler. '
            "Kod içinde (entsel) yerine doğrudan (entlast) ile son çizilen nesneyi ötelemek otomasyonda çok pratiktir."
        ),
    },
    {
        "key": "TRIM",
        "alias": "TR",
        "category": "Düzenleme",
        "title": "TRIM (TR) — Kesişen Fazlalıkları Budama",
        "summary": (
            "Diğer nesnelerle kesişen çizgi, yay veya çoklu çizgi parçalarını sınır noktalarında budar. Duvar "
            "kesişimleri ve aksların temizlenmesinde vazgeçilmezdir."
        ),
        "how_it_works": [
            "Komut satırına TR yazıp Enter'a basın.",
            "Güncel AutoCAD sürümlerinde varsayılan Quick modda budamak istediğiniz parçalara doğrudan tıklayabilir veya pencere/çapraz seçim yapabilirsiniz.",
            "İşiniz bittiğinde Enter veya Esc ile komuttan çıkın.",
        ],
        "lisp_note": (
            '(command "_.TRIM" "" sel_pt "") yaklaşımı modern sürümlerde kesişim noktalarına göre hızlı budama yapar; '
            "ancak otomasyonda kesişim noktalarını geometrik olarak hesaplayıp doğrudan yeni nesne çizmek daha kararlıdır."
        ),
    },
    {
        "key": "FILLET",
        "alias": "F",
        "category": "Düzenleme",
        "title": "FILLET (F) — Köşe Yuvarlatma ve 0 Yarıçapla Köşe Birleştirme",
        "summary": (
            "İki çizgi veya çoklu çizgi kenarını belirli bir yarıçapta yay ile birleştirir. Yarıçap 0 yapıldığında "
            "ise ayrı duran iki doğruyu tam köşe noktasında temizce birleştirir."
        ),
        "how_it_works": [
            "Komut satırına F yazıp Enter'a basın.",
            "Köşe yarıçapını ayarlamak için R yazıp Enter'a basın, yarıçap değerini girin (örneğin 0 veya 15) ve Enter'a basın.",
            "Birleştirmek istediğiniz ilk ve ikinci çizgiye tıklayın.",
        ],
        "lisp_note": (
            '(setvar "FILLETRAD" rad) ile yarıçap ayarlandıktan sonra (command "_.FILLET" e1 e2) çağrısıyla iki '
            "kenar birleştirilir. İşlem sonunda eski FILLETRAD değerini geri yüklemek iyi bir pratiktir."
        ),
    },
]

PRACTICES = [
    {
        "key": "FLAG_TR",
        "title": "Uygulama 1: Türk Bayrağı Geometrik Oranlarla Çizim",
        "source_doc": "Standart Geometrik Oran Rehberi",
        "beginner_summary": (
            "G (genişlik) referans alınarak dikdörtgen gövde, ay (dış ve iç çemberler) ve beş köşeli "
            "yıldızın merkez ve çap oranlarıyla adım adım kurulması."
        ),
        "ratio_table": [
            ["Gövde Boyu / Genişliği", "1 : 1.5", "Boy = 1.5 x G"],
            ["Hilal Dış Çember Çapı", "0.5 x G", "Merkez X = 0.5 x G"],
            ["Hilal İç Çember Çapı", "0.4 x G", "Merkez X = 0.5625 x G"],
            ["Yıldız Dış Çember Çapı", "0.25 x G", "Merkez X = G + (1/3) x G"],
        ],
        "manual_steps": [
            "0,0 noktasından başlayarak 1.5G x G ölçülerinde dikdörtgen (REC) çizin.",
            "Hilal merkezlerini belirleyip dış (0.25G yarıçap) ve iç (0.20G yarıçap) çemberleri (C) çizin; iç çemberi hilal ağzını açacak şekilde budayın (TR).",
            "Yıldız merkezini bulup dış yarıçapı 0.125G olan referans çember üzerinde beş köşeli yıldız noktalarını birleştirin.",
            "Yardımcı eksen/çember çizgilerini temizleyip katmanları düzenleyin.",
        ],
        "lisp_code": """(defun c:bayrak (/ g boy m1 m2 my r1 r2 ry)
  (setq g (getreal "\\nBayrak genisligi (G): "))
  (if (not g) (setq g 100.0))
  (setq boy (* 1.5 g))
  (command "_.RECTANG" (list 0.0 0.0) (list boy g))
  (setq m1 (list (* 0.5 g) (* 0.5 g))
        m2 (list (* 0.5625 g) (* 0.5 g))
        my (list (+ g (/ g 3.0)) (* 0.5 g))
        r1 (* 0.25 g)
        r2 (* 0.20 g)
        ry (* 0.125 g))
  (command "_.CIRCLE" m1 r1)
  (command "_.CIRCLE" m2 r2)
  (command "_.CIRCLE" my ry)
  (princ "\\nBayrak iskeleti olusturuldu.")
  (princ)
)""",
        "lisp_explanation": [
            "(getreal) ile kullanıcıdan G değeri alınır; boş geçilirse varsayılan 100.0 atanır.",
            "m1, m2 ve my noktaları (list ...) ile oran formüllerinden hesaplanır.",
            "İskelet çemberler oluştuktan sonra kesişim/budama ve yıldız köşe birleştirme adımları tamamlanır.",
        ],
    },
    {
        "key": "STAR8",
        "title": "Uygulama 2: Sekizgen Yıldız ve Eksenel Simetri",
        "source_doc": "Temel Geometri ve AutoLISP Uygulamaları",
        "beginner_summary": (
            "Eşmerkezli dış ve iç yarıçap çemberleri üzerinde 45 derecelik adımlarla (toplam 16 köşe) "
            "kapalı çoklu çizgi oluşturma."
        ),
        "ratio_table": [
            ["Köşe Sayısı", "8 uçlu (16 nokta)", "Her adımda pi/8 radyan (22.5°)"],
            ["Dış Köşe Yarıçapı", "R_dis", "Yıldız uç noktaları"],
            ["İç Çukur Yarıçapı", "R_ic", "İç girinti noktaları (< R_dis)"],
        ],
        "manual_steps": [
            "Merkez noktayı belirleyip R_dis ve R_ic yarıçaplı iki yardımcı çember çizin.",
            "0°, 22.5°, 45°... şeklinde açısal ışınlar veya polar noktalar belirleyin.",
            "Çift adımlarda dış çemberi, tek adımlarda iç çemberi yakalayarak PLINE (PL) ile kapatın.",
            "Yardımcı çemberleri silin.",
        ],
        "lisp_code": """(defun c:yildiz8 (/ c r_out r_in i ang rad pt pts)
  (setq c (getpoint "\\nMerkez nokta: "))
  (if (not c) (setq c '(0.0 0.0)))
  (setq r_out (getreal "\\nDis yaricap: "))
  (if (not r_out) (setq r_out 60.0))
  (setq r_in (* 0.45 r_out) i 0 pts '())
  (repeat 16
    (setq ang (* i 22.5)
          rad (* ang (/ pi 180.0))
          pt  (polar c rad (if (= (rem i 2) 0) r_out r_in))
          pts (cons pt pts)
          i   (1+ i))
  )
  (command "_.PLINE")
  (foreach p (reverse pts) (command p))
  (command "_C")
  (princ)
)""",
        "lisp_explanation": [
            "(rem i 2) ile indis çiftse dış yarıçap, tekse iç yarıçap seçilir.",
            "(polar c rad ...) her köşenin koordinatını doğrudan üretir.",
            "(foreach p (reverse pts) (command p)) ve \"_C\" ile kapalı polyline çizilir.",
        ],
    },
    {
        "key": "PANEL_DOOR",
        "title": "Uygulama 3: Panelli Kapı Kesit/Görünüş İskeleti",
        "source_doc": "Mimari Detay ve Doğrama Çizim Notları",
        "beginner_summary": (
            "Kapı kasası, kanat çerçevesi ve iç panellerin OFFSET ve dikdörtgen mantığıyla kurgulanması."
        ),
        "ratio_table": [
            ["Kapı Genişliği / Yüksekliği", "Örn. 900 x 2100 mm", "Mimari standart ölçekte birim"],
            ["Kasa / Seren Kalınlığı", "OFFSET mesafesi", "Örn. 45–60 mm"],
            ["İç Panel Payı", "Kenar boşlukları", "Simetrik iç çerçeve"],
        ],
        "manual_steps": [
            "Dış kapı ölçüsünde dikdörtgen (REC) çizin.",
            "OFFSET (O) komutuyla kasa ve seren kalınlıklarını içe doğru öteleyin.",
            "İç panel dikdörtgenlerini yerleştirip gereksiz kesişimleri TRIM (TR) ile temizleyin.",
        ],
        "lisp_code": """(defun c:kapi_panel (/ p0 w h k p1 p2)
  (setq p0 (getpoint "\\nSol alt kose: "))
  (if (not p0) (setq p0 '(0.0 0.0)))
  (setq w 900.0 h 2100.0 k 50.0)
  (setq p1 (list (+ (car p0) w) (+ (cadr p0) h)))
  (command "_.RECTANG" p0 p1)
  (setq p2 (list (+ (car p0) k) (+ (cadr p0) k)))
  (command "_.RECTANG" p2 (list (- (car p1) k) (- (cadr p1) k)))
  (princ "\\nKapi dis ve ic cercevesi cizildi.")
  (princ)
)""",
        "lisp_explanation": [
            "(car p0) ve (cadr p0) ile başlangıç noktasının X ve Y bileşenleri okunur.",
            "İç çerçeve köşeleri k kalınlığı kadar içeri kaydırılarak oluşturulur.",
        ],
    },
]

ALTERNATIVE_PATHS = [
    "Koordinat girişi yerine F8 (Ortho) açıkken fare yönünü gösterip doğrudan uzunluk yazmak.",
    "TRIM ve EXTEND komutlarında tek tek sınır seçmek yerine Enter ile tüm nesneleri sınır kabul etmek.",
    "FILLET yarıçapını 0 yaparak iki ayrı çizgiyi tek hamlede keskin köşede birleştirmek.",
]

LISP_BASICS = [
    ("(defun c:komutadi () ...)", "Komut satırından doğrudan çağrılabilen yeni bir AutoCAD komutu tanımlar."),
    ("(polar nokta aci mesafe)", "Verilen noktadan radyan cinsinden açı ve mesafedeki yeni noktayı döndürür."),
    ('(command "_.LINE" p1 p2 "")', "AutoCAD komutunu program içinden çalıştırır; \"\" boş Enter anlamına gelir."),
    ("(setq degisken deger)", "Değişkene sayı, nokta listesi veya metin atar."),
]

PROMPT_DICTIONARY = [
    ("Specify first point:", "İlk başlangıç noktasını tıklayın veya X,Y koordinatı girin."),
    ("Specify second point or [Undo]:", "İkinci noktayı girin veya son noktayı geri almak için U yazın."),
    ("Specify offset distance or [Through/Erase/Layer]:", "Öteleme mesafesini girin (örneğin 15 veya 100)."),
    ("Select object to trim or shift-select to extend:", "Budanacak çizgiye tıklayın; Extend için Shift basılı tutun."),
]

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>AutoCAD &amp; AutoLISP Practices</title>
  <style>
    :root { --font-scale: 1rem; }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: Inter, system-ui, -apple-system, Arial, sans-serif;
      font-size: var(--font-scale);
      line-height: 1.55;
      color: #0f172a;
      background: #f1f5f9;
    }
    .container { max-width: 1140px; margin: 0 auto; padding: 0 18px; }
    .top-bar { background: #0f172a; color: #ffffff; padding: 18px 0; }
    .top-bar h1 { margin: 0; font-size: 1.5rem; }
    .sticky-nav {
      position: sticky; top: 0; z-index: 20;
      background: rgba(255,255,255,0.96); backdrop-filter: blur(6px);
      border-bottom: 1px solid #cbd5e1; padding: 10px 0;
    }
    .nav-row { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; }
    .nav-links { display: flex; flex-wrap: wrap; gap: 12px; }
    .nav-links a { text-decoration: none; color: #1e293b; font-weight: 600; font-size: 0.9rem; }
    .nav-links a:hover { color: #1d4ed8; }
    .font-controls button {
      border: 1px solid #cbd5e1; background: #fff; color: #0f172a;
      padding: 4px 10px; border-radius: 6px; cursor: pointer; font-weight: 600;
    }
    .block { margin: 28px 0; }
    .card {
      background: #ffffff; border: 1px solid #cbd5e1;
      border-radius: 14px; padding: 20px; box-shadow: 0 1px 3px rgba(15,23,42,0.04);
    }
    .badge {
      display: inline-block; background: #dbeafe; color: #1d4ed8;
      padding: 3px 10px; border-radius: 999px; font-size: 0.8rem; font-weight: 700;
    }
    .muted { color: #475569; }
    .grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px; margin-top: 12px; }
    @media (max-width: 820px) { .grid-2 { grid-template-columns: 1fr; } }
    .btn {
      border: none; background: #1d4ed8; color: #ffffff;
      padding: 8px 14px; border-radius: 8px; font-weight: 600;
      cursor: pointer; margin-right: 6px; margin-bottom: 6px;
    }
    .btn.secondary { background: #e2e8f0; color: #0f172a; }
    table { width: 100%; border-collapse: collapse; margin: 14px 0; }
    th, td { border: 1px solid #cbd5e1; padding: 8px 10px; text-align: left; }
    th { background: #f8fafc; }
    pre {
      background: #0f172a; color: #f8fafc; padding: 14px;
      border-radius: 10px; overflow-x: auto; font-size: 0.88rem;
    }
    .site-footer { text-align: center; padding: 28px 0 40px; color: #475569; font-size: 0.9rem; }
    .acad-grid-2col {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 16px;
      margin-top: 12px;
    }
    .acad-col-orig, .acad-col-tr {
      padding: 14px;
      border-radius: 10px;
      border: 1px solid #cbd5e1;
      background: #f8fafc;
    }
    .acad-col-tr {
      background: #eff6ff;
      border-color: #bfdbfe;
    }
    .acad-col-label {
      font-size: 0.78rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      margin-bottom: 6px;
      display: block;
    }
    .acad-col-orig .acad-col-label { color: #334155; }
    .acad-col-tr .acad-col-label { color: #1d4ed8; }
    .acad-visual-box {
      margin-top: 16px;
      padding: 12px;
      border-radius: 12px;
      background: #ffffff;
      border: 1px solid #e2e8f0;
    }
    .acad-filter-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 16px;
    }
    .acad-filter-btn {
      border: 1px solid #cbd5e1;
      background: #ffffff;
      color: #0f172a;
      padding: 6px 14px;
      border-radius: 999px;
      font-weight: 600;
      cursor: pointer;
    }
    .acad-filter-btn.active {
      background: #1d4ed8;
      color: #ffffff;
      border-color: #1d4ed8;
    }
    @media (max-width: 820px) {
      .acad-grid-2col { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <header class="top-bar">
    <div class="container">
      <h1>Autocad &amp; AutoLISP Practices</h1>
    </div>
  </header>

  <nav class="sticky-nav">
    <div class="container nav-row">
      <div class="nav-links">
        <a href="#tarihce-hazirlik">Tarihçe ve Hazırlık</a>
        <a href="#komutlar">Komutlar ve Görseller</a>
        <a href="#uygulamalar">İki Seçenekli Uygulamalar</a>
        <a href="#mimari-rehber">Mimari Çizim Rehberi</a>
        <a href="#hazir-kod">Hazır Kod (AutoLISP)</a>
        <a href="#sozluk-hata">Komut Satırı ve Hatalar</a>
        <a href="#akademik-kaynaklar">Akademik Kaynaklar</a>
      </div>
      <div class="font-controls">
        <button type="button" onclick="setFontSize(0.92)">A-</button>
        <button type="button" onclick="setFontSize(1.0)">A</button>
        <button type="button" onclick="setFontSize(1.15)">A+</button>
      </div>
    </div>
  </nav>

  <main class="container">
    <section id="komutlar" class="block">
      <h2>Komutlar Nasıl Çalışır? (Görsel ve Adım Adım Anlatım)</h2>
      <p>
        Aşağıdaki sekmelerden dilediğiniz komutu seçerek hem çalışma mantığını gösteren görseli
        hem de yeni başlayanlara özel adım adım açıklamayı inceleyebilirsiniz.
      </p>
      <div id="cmd-buttons"></div>
      <div id="cmd-detail" class="card" style="margin-top:16px;"></div>
    </section>

    <section id="uygulamalar" class="block">
      <h2>İki Seçenekli Uygulamalar: Elle Çizim ve Hazır Kod (AutoLISP)</h2>
      <p>
        Türk Bayrağı çizimi ile belgelerdeki uygulamalarda (sekizgen yıldız, ongen yıldız, panelli
        kapı, pah/yuvarlatma ve mekanik parçalar) iki seçenek sunuyoruz: <strong>1. Seçenek</strong> ile
        komutları tek tek kendiniz elle çizebilir, <strong>2. Seçenek</strong> ile hazır çizim kodunu
        kullanıp iskeleti hızlıca oluşturabilirsiniz. Üstelik sağdaki adımsal ekrandan her aşamanın
        nasıl göründüğünü adım adım izleyebilirsiniz.
      </p>
      <div id="practice-buttons"></div>
      <div id="practice-detail" class="card" style="margin-top:16px;"></div>
    </section>

    <section id="mimari-rehber" class="block">
      <h2>Mimari Çizim Rehberi: Sıra, Katman, Ölçek, Rölöve ve Kararlar</h2>
      <div class="grid-2">
        <div class="card">
          <span class="badge">Aks, Duvar, Kapı, Tarama ve Ölçü Sırası</span>
          <ol>
            <li><strong>Aks ve referans çizgileri:</strong> Önce duvar merkezlerini veya ana referans eksenlerini oluşturun.</li>
            <li><strong>Duvar kalınlıkları:</strong> OFFSET komutuyla duvar kalınlığı kadar öteleme yapın; köşeleri FILLET (0 yarıçap) veya TRIM ile temizleyin.</li>
            <li><strong>Kapı ve pencere boşlukları:</strong> Boşlukları açın, kapı kanadı için menteşe merkezli açılım yayını (ARC) veya blok çağrısını yerleştirin.</li>
            <li><strong>Tarama ve ölçülendirme:</strong> Kapalı kesit/yüzeylere HATCH uygulayın, ardından ölçü ve kotları ayrı katmana girin.</li>
          </ol>
        </div>
        <div class="card">
          <span class="badge">Alternatif Yollar</span>
          <ul>
            {% for item in alt_paths %}
            <li>{{ item }}</li>
            {% endfor %}
          </ul>
        </div>
      </div>
    </section>

    <section id="hazir-kod" class="block">
      <h2>Hazır Kod (AutoLISP) Temel Yapı Taşları</h2>
      <div class="card">
        <table>
          <thead>
            <tr><th>İfade</th><th>Ne İşe Yarar?</th></tr>
          </thead>
          <tbody>
            {% for expr, desc in lisp_basics %}
            <tr><td><code>{{ expr }}</code></td><td>{{ desc }}</td></tr>
            {% endfor %}
          </tbody>
        </table>
      </div>
    </section>

    <section id="sozluk-hata" class="block">
      <h2>Komut Satırı İfadeleri</h2>
      <div class="card">
        <table>
          <thead>
            <tr><th>Komut Satırı</th><th>Karşılığı</th></tr>
          </thead>
          <tbody>
            {% for en_p, tr_p in prompt_dict %}
            <tr><td><code>{{ en_p }}</code></td><td>{{ tr_p }}</td></tr>
            {% endfor %}
          </tbody>
        </table>
      </div>
    </section>

    <section id="akademik-kaynaklar" class="block">
      <h2>Akademik Kaynaklar (Rölöve, AutoCAD ve AutoLISP)</h2>
      <p>
        Seçilen akademik kaynaklarda <strong>sol sütunda orijinal metin</strong> (İngilizce veya Fransızca),
        <strong>sağ sütunda Türkçe çevirisi</strong> ve altında x3+ ölçekte açıklayıcı şemalar yer alır.
      </p>
      <div id="acad-filter-bar" class="acad-filter-bar"></div>
      <div id="acad-cards-container"></div>
    </section>
  </main>

  <footer class="site-footer">
    Website by Sezgi Yalçın
  </footer>

  <script>
    const COMMANDS_DATA = {{ commands_json | safe }};
    const PRACTICES_DATA = {{ practices_json | safe }};
    const ACADEMIC_SOURCES_DATA = {{ academic_sources_json | safe }};
    let activeCmdKey = COMMANDS_DATA[0].key;
    let activePracticeKey = PRACTICES_DATA[0].key;
    let activeStepIndex = 0;
    let activeAcadTopic = "Tümü";

    function setFontSize(scale) {
      document.documentElement.style.setProperty("--font-scale", scale + "rem");
    }

    function renderCommandButtons() {
      const wrap = document.getElementById("cmd-buttons");
      wrap.innerHTML = "";
      COMMANDS_DATA.forEach((cmd) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "btn" + (cmd.key === activeCmdKey ? "" : " secondary");
        btn.textContent = `${cmd.key} (${cmd.alias})`;
        btn.onclick = () => {
          activeCmdKey = cmd.key;
          renderCommandButtons();
          renderCommandDetail();
        };
        wrap.appendChild(btn);
      });
    }

    function renderCommandDetail() {
      const cmd = COMMANDS_DATA.find((c) => c.key === activeCmdKey) || COMMANDS_DATA[0];
      const stepsHtml = cmd.how_it_works.map((s) => `<li>${s}</li>`).join("");
      document.getElementById("cmd-detail").innerHTML = `
        <span class="badge">${cmd.category}</span>
        <h3>${cmd.title}</h3>
        <p><strong>Ne işe yararlar ve nerede karşımıza çıkar?</strong><br/>${cmd.summary}</p>
        <div class="grid-2">
          <div>
            <strong>AutoCAD Komut Görseli</strong>
            <img src="/diagram/cmd/${cmd.key.toLowerCase()}.svg" alt="${cmd.key} görseli" style="width:100%;margin-top:6px;border-radius:10px;" />
            <strong style="display:block;margin-top:14px;">AutoLISP Görseli (${cmd.key})</strong>
            <img src="/diagram/lisp/${cmd.key.toLowerCase()}.svg" alt="${cmd.key} AutoLISP görseli" style="width:100%;margin-top:6px;border-radius:10px;" />
          </div>
          <div>
            <strong>Adım adım nasıl kullanılır?</strong>
            <ol>${stepsHtml}</ol>
            <div style="margin-top:14px;padding:12px;background:#ffffff;border:1px solid #cbd5e1;border-radius:10px;">
              <strong>AutoLISP Nasıl Çalışır? (Kapsamlı Anlatım)</strong>
              <p style="margin-top:6px;margin-bottom:0;">${cmd.lisp_note}</p>
            </div>
          </div>
        </div>
      `;
    }

    function renderPracticeButtons() {
      const wrap = document.getElementById("practice-buttons");
      wrap.innerHTML = "";
      PRACTICES_DATA.forEach((p) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "btn" + (p.key === activePracticeKey ? "" : " secondary");
        btn.textContent = p.title.split(":")[0];
        btn.onclick = () => {
          activePracticeKey = p.key;
          activeStepIndex = 0;
          renderPracticeButtons();
          renderPracticeDetail();
        };
        wrap.appendChild(btn);
      });
    }

    function renderPracticeDetail() {
      const p = PRACTICES_DATA.find((item) => item.key === activePracticeKey) || PRACTICES_DATA[0];
      const rowsHtml = p.ratio_table
        .map((r) => `<tr><td>${r[0]}</td><td>${r[1]}</td><td><strong>${r[2]}</strong></td></tr>`)
        .join("");
      const manualHtml = p.manual_steps.map((s) => `<li>${s}</li>`).join("");
      const lispExpHtml = p.lisp_explanation.map((s) => `<li>${s}</li>`).join("");

      document.getElementById("practice-detail").innerHTML = `
        <span class="badge">${p.source_doc}</span>
        <h3>${p.title}</h3>
        <p>${p.beginner_summary}</p>

        <table>
          <thead>
            <tr><th>Ölçü / Adım</th><th>Oran / Kural</th><th>Değer / Açıklama</th></tr>
          </thead>
          <tbody>${rowsHtml}</tbody>
        </table>

        <div class="grid-2">
          <div>
            <strong>Görsel Adım Ekranı (Adım ${activeStepIndex + 1} / 4)</strong>
            <img src="/diagram/practice/${p.key}/step/${activeStepIndex + 1}.svg" alt="${p.key} adım ${activeStepIndex + 1}" style="width:100%;margin-top:8px;border-radius:10px;" />
            <div>
              <button type="button" class="btn secondary" onclick="changeStep(-1)">Önceki Adım</button>
              <button type="button" class="btn" onclick="changeStep(1)">Sonraki Adım</button>
            </div>
          </div>
          <div>
            <strong>1. Seçenek: Sadece AutoCAD ile Elle Adım Adım</strong>
            <ol>${manualHtml}</ol>
          </div>
        </div>

        <div style="margin-top:16px;">
          <strong>2. Seçenek: Hazır Kod (AutoLISP) ile İskelet Kurulumu</strong>
          <pre><code>${p.lisp_code}</code></pre>
          <button type="button" class="btn" onclick="copyLispCode()">Hazır Kodu Kopyala</button>
          <span id="copy-status" style="margin-left:8px;font-weight:600;color:#1d4ed8;"></span>
          <ul style="margin-top:12px;">${lispExpHtml}</ul>
        </div>
      `;
    }

    function changeStep(delta) {
      activeStepIndex = (activeStepIndex + delta + 4) % 4;
      renderPracticeDetail();
    }

    function copyLispCode() {
      const p = PRACTICES_DATA.find((item) => item.key === activePracticeKey) || PRACTICES_DATA[0];
      navigator.clipboard.writeText(p.lisp_code).then(() => {
        const el = document.getElementById("copy-status");
        if (el) el.textContent = "Kopyalandı.";
      });
    }

    function renderAcademicSources() {
      const filterBar = document.getElementById("acad-filter-bar");
      const container = document.getElementById("acad-cards-container");
      if (!filterBar || !container) return;

      const topics = ["Tümü", ...Array.from(new Set(ACADEMIC_SOURCES_DATA.map(item => item.topic)))];
      filterBar.innerHTML = topics.map(tp => {
        const cls = tp === activeAcadTopic ? "acad-filter-btn active" : "acad-filter-btn";
        return `<button type="button" class="${cls}" data-acad-topic="${encodeURIComponent(tp)}" onclick="selectAcadTopic(decodeURIComponent(this.dataset.acadTopic))">${tp}</button>`;
      }).join("");

      const items = activeAcadTopic === "Tümü"
        ? ACADEMIC_SOURCES_DATA
        : ACADEMIC_SOURCES_DATA.filter(item => item.topic === activeAcadTopic);

      container.innerHTML = items.map(src => `
        <article class="card" style="margin-bottom:20px;">
          <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;">
            <span class="badge">${src.topic}</span>
            <span class="muted" style="font-size:0.85rem;">${src.lang_label}</span>
          </div>
          <h3 style="margin:10px 0 4px;">${src.title}</h3>
          <p class="muted" style="margin:0 0 6px;font-size:0.9rem;"><strong>Kaynak:</strong> ${src.institution}</p>
          <p class="muted" style="margin:0 0 10px;font-size:0.85rem;">${src.open_access_note}</p>
          <div class="acad-grid-2col">
            <div class="acad-col-orig">
              <span class="acad-col-label">Orijinal Metin (${src.lang})</span>
              <p style="margin:0;">${src.original_text}</p>
            </div>
            <div class="acad-col-tr">
              <span class="acad-col-label">Türkçe Çeviri</span>
              <p style="margin:0;">${src.tr_text}</p>
            </div>
          </div>
          <p class="muted" style="margin:10px 0 0;font-size:0.86rem;"><strong>Terim Notu:</strong> ${src.term_note}</p>
          <div class="acad-visual-box">
            <img src="/diagram/academic/${src.id}.svg" alt="${src.title}" style="width:100%;height:auto;display:block;border-radius:10px;" />
          </div>
        </article>
      `).join("");
    }

    function selectAcadTopic(tp) {
      activeAcadTopic = tp;
      renderAcademicSources();
    }

    renderCommandButtons();
    renderCommandDetail();
    renderPracticeButtons();
    renderPracticeDetail();
    renderAcademicSources();
  </script>
</body>
</html>
"""


@app.route("/")
def index():
    import json

    return render_template_string(
        HTML_TEMPLATE,
        commands_json=json.dumps(COMMANDS, ensure_ascii=False),
        practices_json=json.dumps(PRACTICES, ensure_ascii=False),
        alt_paths=ALTERNATIVE_PATHS,
        lisp_basics=LISP_BASICS,
        prompt_dict=PROMPT_DICTIONARY,
        academic_sources_json=json.dumps(ACADEMIC_SOURCES, ensure_ascii=False),
    )


@app.route("/diagram/cmd/<cmd_name>.svg")
def diagram_cmd(cmd_name):
    svg_markup = build_command_svg(cmd_name.upper())
    return Response(svg_markup, mimetype="image/svg+xml")


@app.route("/diagram/lisp/<cmd_name>.svg")
def diagram_lisp(cmd_name):
    svg_markup = build_lisp_svg(cmd_name.upper())
    return Response(svg_markup, mimetype="image/svg+xml")


@app.route("/diagram/academic/<source_id>.svg")
def diagram_academic(source_id):
    svg_markup = build_academic_svg(source_id)
    return Response(svg_markup, mimetype="image/svg+xml")


@app.route("/diagram/practice/<practice_key>/step/<int:step_num>.svg")
def diagram_practice(practice_key, step_num):
    svg_markup = build_practice_step_svg(practice_key, step_num - 1)
    return Response(svg_markup, mimetype="image/svg+xml")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
