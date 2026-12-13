COMMANDS_DATA = [
    # --- AutoCAD Komutları ---
    {
        "group": "AutoCAD",
        "category": "Çizim (Draw)",
        "name": "LINE",
        "alias": "L",
        "syntax": "LINE -> [Başlangıç Noktası] -> [Bitiş Noktası]",
        "description": "İki nokta arasında düz doğru parçaları çizer. Aksların, cephe kenarlarının ve yardımcı konstrüksiyon çizgilerinin temelidir.",
        "arch_note": "Mimari çizimde aks ve yapı sınırlarını hızlı oluşturmak için F8 (Ortho) ile birlikte kullanılır."
    },
    {
        "group": "AutoCAD",
        "category": "Çizim (Draw)",
        "name": "PLINE",
        "alias": "PL",
        "syntax": "PLINE -> [Başlangıç] -> [Arc / Halfwidth / Length / Width / Close]",
        "description": "Düz çizgi ve yay segmentlerini tek bir bağlı nesne (polyline) halinde çizer; kalınlık ve kapalı alan bilgisi taşır.",
        "arch_note": "Kapalı oda/mahal sınırları, duvar konturları ve alan-çevre sorgularında LINE yerine tercih edilir."
    },
    {
        "group": "AutoCAD",
        "category": "Çizim (Draw)",
        "name": "CIRCLE",
        "alias": "C",
        "syntax": "CIRCLE -> [Merkez] -> [Yarıçap / Diameter / 2P / 3P / Ttr]",
        "description": "Merkez-yarıçap, çap, iki/üç nokta veya iki nesneye teğet (Ttr) koşullarıyla daire çizer.",
        "arch_note": "Kolon kesitleri, dairesel merdivenler ve geometrik oran/yay konstrüksiyonlarında kullanılır."
    },
    {
        "group": "AutoCAD",
        "category": "Çizim (Draw)",
        "name": "RECTANG",
        "alias": "REC",
        "syntax": "RECTANG -> [İlk Köşe] -> [Karşı Köşe veya @genislik,yukseklik]",
        "description": "Belirtilen boyut veya köşe noktalarıyla kapalı dikdörtgen polyline üretir.",
        "arch_note": "Modüler eleman, pencere/kapı şablonu ve pafta antet çerçevelerinde pratiktir."
    },
    {
        "group": "AutoCAD",
        "category": "Çizim (Draw)",
        "name": "POLYGON",
        "alias": "POL",
        "syntax": "POLYGON -> [Kenar Sayısı] -> [Merkez] -> [Inscribed / Circumscribed] veya [Edge]",
        "description": "3 ile 1024 kenar arasında düzgün çokgen çizer.",
        "arch_note": "Geometrik yıldız, çokgen plan/detay veya eksenel simetri konstrüksiyonlarında yardımcı geometri sağlar."
    },
    {
        "group": "AutoCAD",
        "category": "Çizim (Draw)",
        "name": "HATCH",
        "alias": "H",
        "syntax": "HATCH -> [Desen / Solid / Gradient] -> [Kapalı Alan Seçimi]",
        "description": "Kapalı sınırların içini malzeme taraması, düz dolgu (Solid) veya gradyan ile doldurur.",
        "arch_note": "Kesitlerde beton, kargir, ahşap veya dolgu yüzeylerini ayırt etmek için standart tarama desenleriyle kullanılır."
    },
    {
        "group": "AutoCAD",
        "category": "Düzenleme (Modify)",
        "name": "OFFSET",
        "alias": "O",
        "syntax": "OFFSET -> [Mesafe] -> [Nesne] -> [Yön Seçimi]",
        "description": "Seçilen çizgi, yay, daire veya polyline'a belirli mesafede paralel kopyalar oluşturur.",
        "arch_note": "Duvar kalınlıkları, sıva/kaplama payları ve aks paralellerinde en temel düzenleme komutudur."
    },
    {
        "group": "AutoCAD",
        "category": "Düzenleme (Modify)",
        "name": "TRIM",
        "alias": "TR",
        "syntax": "TRIM -> [Sınırlar (veya Enter=Tümü)] -> [Budanacak Parçalar]",
        "description": "Kesişen sınırlardan taşan çizgi ve yay parçalarını temizler.",
        "arch_note": "Duvar kesişimleri, aks taşmaları ve tarama sınırlarının temizlenmesinde sıkça kullanılır."
    },
    {
        "group": "AutoCAD",
        "category": "Düzenleme (Modify)",
        "name": "EXTEND",
        "alias": "EX",
        "syntax": "EXTEND -> [Sınırlar (veya Enter=Tümü)] -> [Uzatılacak Nesneler]",
        "description": "Açık çizgi veya yay uçlarını hedef sınıra kadar uzatır.",
        "arch_note": "Eksik kalan duvar veya aks çizgilerini referans çizgiye tam oturtmak için kullanılır."
    },
    {
        "group": "AutoCAD",
        "category": "Düzenleme (Modify)",
        "name": "FILLET",
        "alias": "F",
        "syntax": "FILLET -> [Radius / Polyline] -> [1. Nesne] -> [2. Nesne]",
        "description": "İki segmenti belirli yarıçaplı bir yayla yuvarlatır; yarıçap 0 iken köşede keskin birleştirir.",
        "arch_note": "Kesişen iki çizgiyi Radius=0 ile temiz köşe haline getirmek mimari çizimde çok pratiktir."
    },
    {
        "group": "AutoCAD",
        "category": "Düzenleme (Modify)",
        "name": "MIRROR",
        "alias": "MI",
        "syntax": "MIRROR -> [Nesneler] -> [Simetri Ekseni 1. Nokta] -> [2. Nokta] -> [Kaynak Silinsin mi?]",
        "description": "Belirlenen simetri doğrusuna göre nesnelerin ayna görüntüsünü üretir.",
        "arch_note": "Simetrik plan aksları, cephe elemanları ve tefriş yerleşimlerinde zaman kazandırır."
    },
    {
        "group": "AutoCAD",
        "category": "Organizasyon (Layers & Blocks)",
        "name": "LAYER",
        "alias": "LA",
        "syntax": "LAYER",
        "description": "Katmanları oluşturur; renk, çizgi tipi, çizgi kalınlığı (Lineweight), görünürlük ve kilitleme ayarlarını yönetir.",
        "arch_note": "Rölöve, restitüsyon, müdahale ve yeni ek çizimlerini ayrı katmanlarda tutmak pafta okunabilirliğini korur."
    },
    {
        "group": "AutoCAD",
        "category": "Görünüm & Koordinat",
        "name": "UCS",
        "alias": "UCS",
        "syntax": "UCS -> [World / Object / Origin / ZAxis / 3point]",
        "description": "Kullanıcı Koordinat Sistemini (UCS) taşır veya döndürür.",
        "arch_note": "Eğik cephe, açılı duvar veya rölöve düzleminde dik açı (Ortho) ile çalışmak için yerel UCS tanımlanır."
    },
    {
        "group": "AutoCAD",
        "category": "Görünüm & Koordinat",
        "name": "OSNAP",
        "alias": "OS",
        "syntax": "OSNAP (F3)",
        "description": "Endpoint, Midpoint, Center, Intersection, Perpendicular ve Tangent gibi kesin yakalama noktalarını yönetir.",
        "arch_note": "Geometrik kapanma ve ölçüm hassasiyeti için göz kararı tıklama yerine OSNAP kullanılmalıdır."
    },

    # --- AutoLISP Komutları / İfadeleri ---
    {
        "group": "AutoLISP",
        "category": "Değişken ve Aritmetik",
        "name": "setq",
        "alias": "LISP Fonksiyonu",
        "syntax": "(setq degisken-adi deger)",
        "description": "Bir sembole sayı, nokta listesi `(list x y z)`, metin veya hesaplama sonucu atar.",
        "arch_note": "Örneğin `(setq duvar-kalinlik 0.20)` ile parametrik ölçüleri tek değişkende toplayabilirsiniz."
    },
    {
        "group": "AutoLISP",
        "category": "Komut Tanımlama",
        "name": "defun c:",
        "alias": "Özel Komut",
        "syntax": "(defun c:KOMUTADI (/ yerel1 yerel2) ...)",
        "description": "AutoCAD komut satırından doğrudan çağrılabilen yeni bir kullanıcı komutu tanımlar.",
        "arch_note": "`c:` öneki verildiğinde kullanıcı AutoCAD komut satırına doğrudan `KOMUTADI` yazarak betiği çalıştırır."
    },
    {
        "group": "AutoLISP",
        "category": "Kullanıcı Girdisi",
        "name": "getpoint & getreal",
        "alias": "Etkileşim Girdisi",
        "syntax": "(getpoint \"\\nNokta secin: \") / (getreal \"\\nOlcu girin: \")",
        "description": "Kullanıcıdan çizim ekranından bir koordinat noktası (`getpoint`) veya ondalıklı sayı (`getreal`) alır.",
        "arch_note": "Parametrik çizim rutinlerinde başlangıç noktası ve temel boyutları kullanıcıdan almak için kullanılır."
    },
    {
        "group": "AutoLISP",
        "category": "AutoCAD Komut Çağrısı",
        "name": "command",
        "alias": "Komut Yürütücü",
        "syntax": "(command \"_.LINE\" p1 p2 \"\")",
        "description": "AutoCAD yerleşik komutlarını LISP içinden argümanlarıyla birlikte sıralı olarak çalıştırır.",
        "arch_note": "Komut ve seçenek adlarının başına `_.` koymak, farklı dil sürümlerinde uyumluluk sağlar."
    },
    {
        "group": "AutoLISP",
        "category": "DXF ve Nesne Üretimi",
        "name": "entmake & tblsearch",
        "alias": "DXF Veritabanı",
        "syntax": "(tblsearch \"LAYER\" \"AD\") / (entmake (list ...))",
        "description": "`tblsearch` ile katman/stil/blok tablosunda kayıt arar; `entmake` ile DXF grup kodlarından doğrudan nesne veya katman üretir.",
        "arch_note": "Çizim betiğinin önce gerekli katmanları oluşturup sonra nesneleri yerleştirmesini sağlar."
    },
    {
        "group": "AutoLISP",
        "category": "Sistem Değişkenleri",
        "name": "getvar & setvar",
        "alias": "Sistem Değişkeni",
        "syntax": "(getvar \"OSMODE\") / (setvar \"OSMODE\" 0)",
        "description": "AutoCAD sistem değişkenlerinin değerini okur veya değiştirir.",
        "arch_note": "Otomatik çizim sırasında yakalama sıçramalarını önlemek için `OSMODE` geçici kapatılıp iş bitince geri yüklenir."
    }
]
