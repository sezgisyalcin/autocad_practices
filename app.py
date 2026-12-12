"""Autocad & AutoLISP Practices — Sezgi Yalçın."""

from flask import Flask, Response, render_template_string
from cad_visuals import (
    build_command_svg,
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
            "AutoCAD'de her doğruyu ayrı bir nesne olarak çizer. İster tek bir çizgiyi sonradan "
            "tek başına değiştirmek isteyin ister kapalı bir şekil kurun, en temel başlangıç komutudur."
        ),
        "how_it_works": [
            "Komutu L yazıp Enter ile başlatın veya Çizim panelinden Line simgesine tıklayın.",
            "İlk noktayı seçtikten sonra Orthomode açıksa fareyi sağa, sola, yukarı veya aşağı tutup doğrudan sayı girerek Enter'a basın.",
            "Mutlak koordinatta tüm noktalar 0,0 noktasına göre X,Y yazılır; eklemeli (bağıl) koordinatta ise önceki noktadan gidilecek uzaklık @X,Y şeklinde girilir.",
            "Açılı çizimlerde @uzunluk<açı biçimi kullanılır; açılar varsayılan olarak X ekseninin sağındaki 0 dereceden başlayıp saat ibresinin ters yönünde artar.",
            "Dynamic Input (F12) açıksa seçenekler ve ölçü kutuları imlecin yanında görünür; kutular arası geçiş için Tab tuşunu kullanabilirsiniz.",
            "Komut içindeyken son adımı geri almak için U, ilk noktayla kapatmak için C yazıp Enter'a basabilir, komuttan çıkmak için boş Enter'a basabilirsiniz."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (command \"_.LINE\" p1 p2 \"\") ifadesi iki nokta arasına tek bir doğru çizer; "
            "(polar p1 aci mesafe) fonksiyonu ise verilen açı ve mesafeye göre yeni noktayı otomatik hesaplar."
        ),
    },
    {
        "key": "CIRCLE",
        "alias": "C",
        "category": "Çizim",
        "title": "CIRCLE (C) — Merkez, Yarıçap, Çap ve Teğet Çember",
        "summary": (
            "Daire çizmek için kullanılır. Çizimde verilen ölçünün yarıçap (R) mı yoksa çap (Ø) mı "
            "olduğunu kontrol etmek, yanlış boyutta daire çizmemek için ilk adımdır."
        ),
        "how_it_works": [
            "Varsayılan yöntemde önce merkez noktası seçilir, ardından yarıçap (R) değeri girilir.",
            "Merkez seçildikten sonra D (Diameter) yazılırsa çap değeri girilir; merkez seçilmeden önce 3P (üç nokta), 2P (iki çap ucu) veya Ttr (iki çizgiye/çembere teğet ve yarıçap) seçenekleri kullanılabilir.",
            "Üç çizgi veya eğriye teğet çember için Draw menüsü/şeridinden Tan, Tan, Tan (TTT) seçeneği kullanılır.",
            "Teğet seçeneklerinde imleci teğetin oluşacağı tahmini bölgeye yakın tıklamak programın doğru noktayı bulmasını kolaylaştırır."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (command \"_.CIRCLE\" merkez yaricap) satırı verilen merkez ve yarıçapla çember üretir; "
            "çap verildiyse değeri ikiye bölerek yaricap değişkenine aktarmak en güvenli yoldur."
        ),
    },
    {
        "key": "ARC",
        "alias": "A",
        "category": "Çizim",
        "title": "ARC (A) — Yay Çizimi ve Kapı Kanadı Açılımı",
        "summary": (
            "Kavisli çizgi parçaları çizer. AutoCAD'de yaylar varsayılan olarak saat ibresinin ters yönünde "
            "ilerler; bu yüzden başlangıç ve bitiş noktalarının sırası yayın yönünü belirler."
        ),
        "how_it_works": [
            "3 Points seçeneği farklı üç noktadan geçen yayı çizer ve açı sistemi karmaşasına girmeden hızlı sonuç verir.",
            "Start, Center, End seçeneğinde başlangıç, merkez ve bitiş noktaları sırayla verilir; başlangıç ile merkez arası yarıçap sayılır.",
            "Start, Center, Angle veya Start, End, Radius seçenekleriyle merkez açısı veya yarıçap değeri girilebilir; kiriş uzunluğu (Length) yayın iki ucunu birleştiren düz mesafedir.",
            "Continue seçeneği son çizilen doğru veya yayın bitiş noktasından teğet devam eden yeni bir yay açar.",
            "Kapı kanadı çiziminde menteşenin bulunduğu dönüş noktası merkez gibi düşünülür; yay ters yönde çıkarsa nokta sırası değiştirilir veya Rotate ile döndürülür."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (command \"_.ARC\" \"_C\" merkez baslangic bitis) veya \"_S\" \"_C\" \"_A\" sıralamasıyla "
            "kapı açılım yayları istenen açı ve doğrultuda hatasız çizilebilir."
        ),
    },
    {
        "key": "ELLIPSE",
        "alias": "EL",
        "category": "Çizim",
        "title": "ELLIPSE (EL) — Elips ve Eliptik Yay Çizimi",
        "summary": (
            "Oval formlar, eğik düzlem kesitleri ve kemer detayları için kullanılır. Büyük ve küçük eksen "
            "ölçülerinin tam mı yoksa yarım mı girildiğine dikkat edilmelidir."
        ),
        "how_it_works": [
            "Center (C) seçeneğinde önce elips merkezini seçer, sonra birinci ve ikinci eksenlerin yarısını girersiniz (örneğin 120 büyük eksen için 60, 60 küçük eksen için 30).",
            "Merkez seçmeden doğrudan eksen uçlarıyla başlanırsa birinci eksen tam boyda, ikinci eksen ise yarım boyda girilir.",
            "Arc (A) seçeneği eliptik yay çizer; önce eksen ölçüleri verilir, sonra saat ibresinin ters yönünde başlangıç ve bitiş açıları girilir.",
            "Eliptik yay doğrudan istenen açıda zorlanırsa önce tam elips çizip eksen doğrularıyla TRIM komutuyla budamak çok pratiktir."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (command \"_.ELLIPSE\" \"_C\" merkez ucnokta1 yarimeksen2) yapısıyla merkezden "
            "doğrudan elips oluşturabilirsiniz."
        ),
    },
    {
        "key": "RECTANGLE",
        "alias": "REC",
        "category": "Çizim",
        "title": "RECTANGLE (REC) — Dikdörtgen, Pah ve Köşe Yuvarlatma",
        "summary": (
            "Karşılıklı iki köşeden veya ölçülerden tek parça Polyline dikdörtgen çizer. İçinde yapılan "
            "pah, yuvarlatma ve kalınlık ayarları sonraki çizimlerde de kayıtlı kalır."
        ),
        "how_it_works": [
            "İlk köşeden sonra D (Dimensions) ile X yönünde uzunluk ve Y yönünde genişlik girilip ekranda yön seçilerek tıklanır.",
            "C (Chamfer) ile iki pah mesafesi, F (Fillet) ile köşe yuvarlatma yarıçapı, A (Area) ile alan ve bir kenar, R (Rotation) ile dönüş açısı, W (Width) ile çizgi kalınlığı verilir.",
            "Elevation ve Thickness ayarları Z ekseniyle ilgili olduğu için iki boyutlu çizimlerde kullanılmaz.",
            "Önemli kural: Pah veya yuvarlatma işiniz bittiğinde aynı seçeneğe girip değeri 0 yapın; aksi halde sonraki dikdörtgenler de pahlı veya yuvarlatılmış çıkar."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (command \"_.RECTANG\" p1 p2) ile köşe koordinatlarından dikdörtgen çizilebilir; "
            "öncesinde Fillet veya Chamfer ayarının sıfır olduğundan emin olunmalıdır."
        ),
    },
    {
        "key": "POLYGON",
        "alias": "POL",
        "category": "Çizim",
        "title": "POLYGON (POL) — Düzgün Çokgen ve Yıldız Kurulumu",
        "summary": (
            "3 ile 1024 kenar arasında, tüm kenarları eşit ve Polyline yapısında düzgün çokgenler çizer. "
            "Daire içine mi yoksa dışına mı çizileceği ölçünün türüne göre seçilir."
        ),
        "how_it_works": [
            "Kenar sayısını girdikten sonra merkez seçilirse I (Inscribed: daire içine) veya C (Circumscribed: daire dışına) seçilir ve yarıçap girilir.",
            "Köşeden köşeye ölçü biliniyorsa Inscribed, iki paralel kenar arası (anahtar ağzı) biliniyorsa Circumscribed seçilir; aynı yarıçapta dışa çizilen çokgenin kenarı daha büyüktür.",
            "E (Edge) seçeneğinde kenar sayısı ve tek bir kenar boyu girilerek çokgen kurulur; mimari çizimlerde çok kullanışlıdır.",
            "Yıldız desenlerinde iç çokgenin köşeleri belirli sayıda atlanarak birleştirilir, uzatma ve budama ile yıldız formu netleştirilir."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (command \"_.POLYGON\" kenarsayisi merkez \"_I\" yaricap) veya \"_E\" seçeneğiyle "
            "çokgen iskeletleri tek adımda üretilebilir."
        ),
    },
    {
        "key": "PLINE",
        "alias": "PL",
        "category": "Çizim",
        "title": "PLINE (PL) — Tek Parça Birleşik Çizgi ve Kalınlık",
        "summary": (
            "Ardışık doğru ve yay parçalarını tek bir bütün nesne halinde çizer. Kapalı sınırların alanını "
            "ölçmede, ötelemede ve üç boyutlu işlemlerde büyük kolaylık sağlar."
        ),
        "how_it_works": [
            "Noktaları sırayla seçerek ilerler; C (Close) ile ilk noktaya dönüp kapalı şekil oluşturur, U (Undo) ile son noktayı geri alır.",
            "W (Width) seçeneğinde başlangıç ve bitiş genişliği farklı girilirse ok ucu, aynı girilirse sabit kalınlıkta çizgi oluşur; H (Halfwidth) ise eksenin iki yanına eşit kalınlık verir.",
            "Kalın çizgilerin içinin dolu (ON) veya boş (OFF) görünmesi FILL sistem değişkeniyle kontrol edilir.",
            "Yeni başlayanlar için parçaları önce ayrı çizip sonra birleştirmek, PLINE içinde doğrudan yay seçenekleriyle uğraşmaktan daha kolay olabilir."
        ],
        "lisp_note": (
            "Hazır çizim kodunda kapalı bir dış sınır veya profil oluşturmak için PLINE veya PEDIT birleşimi "
            "alan ve öteleme adımlarını sadeleştirir."
        ),
    },
    {
        "key": "JOIN",
        "alias": "J",
        "category": "Düzenleme",
        "title": "JOIN (J) — Doğru ve Yayları Tek Parçada Birleştirme",
        "summary": (
            "Aynı hizadaki veya uç uca gelen doğru ve yay parçalarını birleştirerek tek bir nesneye veya "
            "Polyline yapısına dönüştürür."
        ),
        "how_it_works": [
            "Önce kaynak nesne seçilir, ardından birleştirilecek diğer nesneler seçilip Enter ile işlem tamamlanır.",
            "Yayları birleştirirken seçme sırası önemlidir; birleştirme saat ibresinin ters yönünde çalıştığı için sıra değişirse yay yönü farklı olabilir.",
            "Uç uca duran doğru ve yaylar birleştirildiğinde tek bir Polyline oluşur ve üzerine tıklandığında tamamı seçilir."
        ],
        "lisp_note": (
            "Hazır çizim kodunda ayrı üretilmiş kenar veya yay parçalarını (command \"_.JOIN\" secim_kumesi \"\") "
            "ile tek bütüne toplamak sonraki öteleme işlemlerini kolaylaştırır."
        ),
    },
    {
        "key": "PEDIT",
        "alias": "PE",
        "category": "Düzenleme",
        "title": "PEDIT (PE) — Birleşik Çizgi Düzenleme ve Dönüştürme",
        "summary": (
            "Polyline nesnelerini düzenlemek veya ayrı çizgi ve yayları birleştirip Polyline'a çevirmek "
            "için kullanılır. Parçaları tekrar bağımsız yapmak için EXPLODE komutu kullanılır."
        ),
        "how_it_works": [
            "Polyline olmayan bir nesne seçildiğinde onu Polyline'a dönüştürmek isteyip istemediğiniz sorulur; onaylayıp J (Join) ile bağlı parçaları ekleyebilirsiniz.",
            "W (Width) tüm parçalara kalınlık verir; Close / Open şekli kapatır veya açar; Fit ve Spline köşelere eğri uydurur, Decurve ise eğriyi kaldırıp eski haline döndürür.",
            "Ltype gen seçeneğinde OFF yapıldığında eksen/kesik çizgiler köşelerde düzgün devam eder, ON yapıldığında köşelere nokta konur."
        ],
        "lisp_note": (
            "Hazır çizim kodunda mevcut bir sınırı Polyline'a çevirip kalınlık veya kapatma işlemi yapmak için "
            "PEDIT seçenekleri sıralı komutlarla çağrılabilir."
        ),
    },
    {
        "key": "ARRAYRECT",
        "alias": "AR",
        "category": "Düzenleme",
        "title": "ARRAYRECT — Dikdörtgensel Izgara ile Çoğaltma",
        "summary": (
            "Seçilen çizim veya blokları satır ve sütun düzeninde düzenli bir ızgara halinde çoğaltır. "
            "Tekil parçalara ayırmak gerektiğinde EXPLODE kullanılır."
        ),
        "how_it_works": [
            "Nesneleri seçip dikdörtgensel dizi seçildikten sonra kolon (Y eksenine paralel dikey sıralar) ve sıra (X eksenine paralel yatay sıralar) sayıları ile aralıkları ayarlanır.",
            "Çoğaltılan elemanlar varsayılan olarak dizi grubu halinde durur; tek tek düzenlemek isterseniz EXPLODE ile dağıtabilirsiniz."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (command \"_.ARRAYRECT\" secim \"\" \"_C\" kolon_sayisi \"_R\" sira_sayisi mesafe) "
            "ile aks veya pencere/delik ızgaraları hızla oluşturulabilir."
        ),
    },
    {
        "key": "ARRAYPOLAR",
        "alias": "PO",
        "category": "Düzenleme",
        "title": "ARRAYPOLAR — Merkez Etrafında Dairesel Çoğaltma",
        "summary": (
            "Bir merkez noktanın etrafında, verilen adet ve dolgu açısına göre nesneleri eşit aralıklarla "
            "dairesel olarak çoğaltır."
        ),
        "how_it_works": [
            "Çoğaltılacak nesne ve dönüş merkezi seçilir; eleman sayısı (I) ve toplam dolgu açısı (F, varsayılan 360 derece) belirlenir.",
            "Artı (+) açı saat ibresinin ters yönünde, eksi (-) açı saat yönünde çoğaltma yapar."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (command \"_.ARRAYPOLAR\" secim \"\" merkez \"_I\" adet \"_F\" aci) ile "
            "dairesel delik, kanat veya yıldız tekrarları kolayca kurulabilir."
        ),
    },
    {
        "key": "ARRAYPATH",
        "alias": "AP",
        "category": "Düzenleme",
        "title": "ARRAYPATH — Yol Çizgisi Boyunca Çoğaltma",
        "summary": (
            "Seçilen nesneyi düz, eğrisel veya kavisli bir yol çizgisi boyunca sıralı olarak çoğaltır."
        ),
        "how_it_works": [
            "Önce çoğaltılacak nesne, ardından yol çizgisi seçilir.",
            "Measure/Divide ile yol üzerindeki aralık veya adet belirlenir; Base point temel noktayı seçer, Tangent seçeneği ise nesnenin yol eğrisine teğet dönmesini sağlar."
        ],
        "lisp_note": (
            "Hazır çizim kodunda eğri bir aks veya kemer boyunca tekrar eden elemanları yerleştirmek için "
            "ARRAYPATH veya polar adım döngüsü kullanılabilir."
        ),
    },
    {
        "key": "SELECT",
        "alias": "W / C / F / R",
        "category": "Seçim ve Düzen",
        "title": "Seçme Yöntemleri ve APERTURE — Doğru Nesneyi Seçme",
        "summary": (
            "Düzenleme komutlarından önce hangi nesnelerin seçileceğini belirler. Yanlış nesneyi seçmemek "
            "veya seçimi hızlandırmak için farklı pencere ve filtre yöntemleri vardır."
        ),
        "how_it_works": [
            "Tek tek tıklayarak veya hiçbir komut yokken nesneye tıklayıp mavi gripler üzerinden düzenleme yapabilirsiniz.",
            "Soldan sağa çekilen Window (W — mavi düz pencere) yalnızca tamamen içine giren nesneleri seçer; sağdan sola çekilen Crossing (C — yeşil kesik pencere) içine giren ve değen tüm nesneleri seçer.",
            "All (veya Ctrl+A) ekrandaki her şeyi seçer; görünmeyen veya dışarıdaki nesneleri de etkileyebileceği için dikkatli kullanılmalıdır.",
            "Remove (R) yanlış seçileni seçimden çıkarır; Fence (F) çizgiyle üzerinden geçerek seçer; SELECTSIMILAR aynı özellikteki benzer nesneleri topluca seçer.",
            "İmleç ortasındaki seçme kutusu APERTURE komutuyla veya Options > Drafting > Aperture Size üzerinden ayarlanır."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (ssget \"_X\") veya (ssget) fonksiyonlarıyla belirli katman veya nesne türlerindeki "
            "elemanlar otomatik seçilip işlenebilir."
        ),
    },
    {
        "key": "ERASE",
        "alias": "E",
        "category": "Seçim ve Düzen",
        "title": "ERASE (E) — Fazlalık ve Hatalı Nesneleri Silme",
        "summary": (
            "Çizimdeki gereksiz veya hatalı çizgileri kaldırmak için kullanılır. Seçili nesnelerde "
            "klavyedeki Delete tuşu da aynı işi görür."
        ),
        "how_it_works": [
            "E yazıp Enter'a basın, silinecek nesneleri seçin ve seçimi bitirmek için tekrar Enter'a basın.",
            "Yanlışlıkla bir şey silinirse U (Undo) ile hemen geri alabilirsiniz."
        ],
        "lisp_note": (
            "Hazır çizim kodunda geçici yardımcı çizgileri iş bittikten sonra (command \"_.ERASE\" yardimci_kume \"\") "
            "ile temizleyerek çizimi tertemiz bırakabilirsiniz."
        ),
    },
    {
        "key": "UNDO",
        "alias": "U",
        "category": "Seçim ve Düzen",
        "title": "UNDO (U) ve REDO — Geri Alma ve İleri Alma",
        "summary": (
            "Yapılan adımları sondan başlayarak geri alır; REDO ise geri alınan adımı tekrar ileri getirir."
        ),
        "how_it_works": [
            "U yazıp Enter'a bastığınızda son adım geri alınır; UNDO komutunda kaç işlem geri alınacağını sayı olarak da girebilirsiniz.",
            "UNDO bazı ayar değişikliklerini de geri alabildiği için dikkatli kullanılmalı; fazla geri gidildiyse REDO ile ileri alınmalıdır."
        ],
        "lisp_note": (
            "Hazır çizim kodunda bir komutu tek seferde geri alınabilir tutmak için (command \"_.UNDO\" \"_Group\") ve "
            "\"_End\" bloklaması kullanmak büyük kolaylık sağlar."
        ),
    },
    {
        "key": "OFFSET",
        "alias": "O",
        "category": "Mimari Düzenleme",
        "title": "OFFSET (O) — Duvar, Aks ve İç/Dış Sınır Öteleme",
        "summary": (
            "Seçilen çizgi, yay, daire veya kapalı çoklu çizginin belirli bir mesafede paralel kopyasını "
            "oluşturur. Mimari çizimlerde duvar kalınlığı ve aks ötelemenin temel aracıdır."
        ),
        "how_it_works": [
            "Öteleme mesafesini sayı olarak girin, nesneyi seçin ve hangi tarafa kopya istiyorsanız o tarafta bir noktaya tıklayın.",
            "Kapalı bir şekil veya yıldız sınırında içeri veya dışarı eşit kalınlıkta şerit oluşturmak için çok etkilidir."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (command \"_.OFFSET\" mesafe nesne nokta \"\") ile duvar kalınlığı veya "
            "iç çerçeve ötelemeleri otomatik yapılabilir."
        ),
    },
    {
        "key": "TRIM",
        "alias": "TR",
        "category": "Mimari Düzenleme",
        "title": "TRIM (TR) — Kesişen Fazlalık Çizgileri Budama",
        "summary": (
            "Başka çizgilerle kesişen fazla kısımları temizler. Hilal oluşturmada, yıldız desenlerinde "
            "ve duvar/kapı kesişimlerinde vazgeçilmezdir."
        ),
        "how_it_works": [
            "Sınır çizgilerini seçip Enter'a basın (veya güncel sürümlerde doğrudan budanacak parçaya tıklayın), ardından silinecek fazla uçları seçin.",
            "Bir parça budanmıyorsa iki çizginin gerçekten kesişip kesişmediğini veya kapalı bir sınır oluşturup oluşturmadığını kontrol edin."
        ],
        "lisp_note": (
            "Hazır çizim kodunda kesişim noktaları ve temiz sınırlar önceden doğru koordinatla hesaplanırsa "
            "budama adımları minimuma iner."
        ),
    },
    {
        "key": "EXTEND",
        "alias": "EX",
        "category": "Mimari Düzenleme",
        "title": "EXTEND (EX) — Çizgiyi Hedef Sınıra Uzatma",
        "summary": (
            "Eksik kalan doğru veya yayları hedef bir çizgiye veya sınıra kadar uzatır. Yıldız çizimlerinde "
            "iç yıldız kenarlarını dış çokgene ulaştırmak için sık kullanılır."
        ),
        "how_it_works": [
            "Uzatmanın duracağı hedef sınır nesnesini seçip Enter'a basın, ardından uzamasını istediğiniz çizgi ucuna tıklayın.",
            "Hedef çizgi hizasında değilse çizgi uzamayabilir; önce yön ve hizayı kontrol edin."
        ],
        "lisp_note": (
            "Hazır çizim kodunda geometrik kesişim noktaları (inters fonksiyonu) doğrudan hesaplanabildiği için "
            "çizgiler çoğu zaman tam boyunda çizilebilir."
        ),
    },
    {
        "key": "FILLET",
        "alias": "F",
        "category": "Mimari Düzenleme",
        "title": "FILLET (F) — Köşe Yuvarlatma ve Keskin Köşe Birleştirme",
        "summary": (
            "İki çizginin kesiştiği köşeyi istenen yarıçapta yayla yuvarlatır. Yarıçap 0 yapıldığında "
            "ayrık iki çizgiyi tam köşede kesiştirerek birleştirir."
        ),
        "how_it_works": [
            "F yazdıktan sonra R (Radius) ile yuvarlatma yarıçapını girin ve birleşecek iki çizgiyi seçin.",
            "Köşeyi yuvarlatmadan tam birleştirmek için yarıçapı 0 yapın."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (setvar \"FILLETRAD\" yaricap) ve (command \"_.FILLET\" c1 c2) ile "
            "köşe yuvarlatmaları standart ölçüyle uygulanabilir."
        ),
    },
    {
        "key": "CHAMFER",
        "alias": "CHA",
        "category": "Mimari Düzenleme",
        "title": "CHAMFER (CHA) — Eğik Pah Kırma",
        "summary": (
            "İki çizginin köşesine verilen mesafe veya açıya göre eğik pah kırar."
        ),
        "how_it_works": [
            "CHA yazdıktan sonra D (Distance) ile birinci ve ikinci pah mesafelerini girin ve iki çizgiyi seçin.",
            "Açı vererek pah kırmak için A (Angle) seçeneğini kullanabilirsiniz."
        ],
        "lisp_note": (
            "Hazır çizim kodunda pah mesafeleri (setvar \"CHAMFERA\" d1) ve (setvar \"CHAMFERB\" d2) ile ayarlanıp "
            "(command \"_.CHAMFER\" c1 c2) çağrılabilir."
        ),
    },
    {
        "key": "HATCH",
        "alias": "H",
        "category": "Mimari Sunum",
        "title": "HATCH (H) — Kapalı Alan Tarama ve Renklendirme",
        "summary": (
            "Kapalı sınırların içini düz renk (SOLID) veya desen (duvar, beton, zemin, kaplama vb.) ile "
            "tarar. Sunum ve pafta okunurluğunu güçlendirir."
        ),
        "how_it_works": [
            "Taranacak kapalı alanın içine tıklayın veya kapalı nesneyi seçin; desen, ölçek ve açı değerlerini ayarlayın.",
            "Tarama oluşmuyorsa sınırda minik bir açıklık olup olmadığını kontrol edin."
        ],
        "lisp_note": (
            "Hazır çizim kodunda kapalı bir sınır oluşturulduktan sonra (command \"_.HATCH\" \"_P\" \"SOLID\" \"\" \"\" sinir \"\") "
            "ile bayrak veya kesit yüzeyleri otomatik doldurulabilir."
        ),
    },
    {
        "key": "LAYER",
        "alias": "LA",
        "category": "Mimari Düzen",
        "title": "LAYER (LA) — Katman Düzeni ve Kalem Mantığı",
        "summary": (
            "Duvar, aks, kapı, pencere, ölçü ve tarama gibi öğeleri ayrı katmanlarda tutar. Renk, çizgi "
            "tipi ve kalınlık düzenini tek merkezden yönetmenizi sağlar."
        ),
        "how_it_works": [
            "LA ile Layer Properties Manager penceresini açıp DUVAR, AKS, KAPI, OLCU gibi anlamlı katmanlar oluşturun.",
            "Çizime geçmeden önce ilgili katmanı aktif yapın; gerektiğinde katmanları gizleyip veya kilitleyip çalışmayı sadeleştirin."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (command \"_.LAYER\" \"_M\" \"DUVAR\" \"_C\" \"7\" \"\" \"\") ile gerekli katmanlar "
            "çizim başlamadan tek seferde oluşturulabilir."
        ),
    },
    {
        "key": "OSNAP",
        "alias": "OS",
        "category": "Mimari Düzen",
        "title": "OSNAP (OS) — Noktalara Hatasız Kenetlenme",
        "summary": (
            "Uç nokta (Endpoint), orta nokta (Midpoint), kesişim (Intersection), merkez (Center), diklik "
            "(Perpendicular) ve teğet (Tangent) noktalarına milimetrik tutunmanızı sağlar."
        ),
        "how_it_works": [
            "OS ile sık kullandığınız kenetlenmeleri açın; göz kararı tıklamak yerine işaret çıkan noktaya tıklayın.",
            "Tek bir noktada özel yakalama gerekirse Shift + sağ tık menüsünden anlık kenetlenme seçebilirsiniz."
        ],
        "lisp_note": (
            "Hazır çizim kodunda koordinatlar doğrudan sayı veya hesapla verildiğinden OSNAP müdahalesi gerekmez; "
            "ancak (getvar \"OSMODE\") ile mevcut ayarı saklayıp işlem sonunda geri yüklemek en doğrusudur."
        ),
    },
    {
        "key": "BLOCK",
        "alias": "B / I",
        "category": "Mimari Düzen",
        "title": "BLOCK (B) ve INSERT (I) — Tekrarlanan Parçaları Blok Yapma",
        "summary": (
            "Kapı, pencere, tefriş veya standart detayları tek bir blok olarak kaydedip (B) çizime tekrar "
            "tekrar çağırmanıza (I) yarar."
        ),
        "how_it_works": [
            "B ile blok adını, taban noktasını (örneğin kapı menteşe noktasını) ve nesneleri seçip blok oluşturun.",
            "I ile bloğu çizime çağırırken ölçek ve dönüş açısını ayarlayabilirsiniz."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (command \"_.INSERT\" blokadi nokta olcek_x olcek_y aci) ile kapı veya "
            "sembol blokları istenen nokta ve açıyla yerleştirilebilir."
        ),
    },
    {
        "key": "DIM",
        "alias": "DLI / DAL",
        "category": "Mimari Sunum",
        "title": "DIMLINEAR (DLI) ve DIMALIGNED (DAL) — Ölçülendirme",
        "summary": (
            "Çizimdeki yatay/düşey veya eğik mesafeleri teknik resme uygun şekilde ölçülendirir."
        ),
        "how_it_works": [
            "Yatay ve düşey ölçüler için DLI, eğik çizgilerin gerçek boyu için DAL kullanın.",
            "İki uç noktayı seçip ölçü çizgisini dışarı doğru uygun mesafeye bırakın."
        ],
        "lisp_note": (
            "Hazır çizim kodunda (command \"_.DIMLINEAR\" p1 p2 konum) ile sabit akslar veya referans çizgiler "
            "için hızlı ölçü dizileri üretilebilir."
        ),
    },
]

# Uygulamalar (hem Türk Bayrağı hem "uygulamalar" geçen belgelerdeki çizimler)
PRACTICES = [
    {
        "key": "turk_bayragi",
        "title": "Türk Bayrağı Çizimi (2893 Kanun Oranları — G=150, L=225)",
        "source_doc": "RECTANGLE-polygon UYGULAMALARI_2.pdf & Türk Bayrağı Kanunu (2893)",
        "beginner_summary": (
            "Türk Bayrağı çiziminde göz korkutacak hiçbir şey yok: tüm ölçüler Bayrak Genişliği (G) "
            "sayısına bağlı basit çarpanlardan gelir. Biz G = 150 birim alarak adım adım ilerleyeceğiz. "
            "İsterseniz önce komutları kendiniz elle girin, isterseniz hazır çizim koduyla saniyeler içinde "
            "iskeleti kurup son dokunuşları yapın."
        ),
        "ratio_table": [
            ("G (Genişlik)", "1.00 × G", "150"),
            ("L (Boy)", "1.50 × G", "225"),
            ("M (Uçkurluk genişliği)", "(1/30) × G", "5"),
            ("A (Dış ay merkezinin uçkurluktan uzaklığı)", "0.50 × G", "75"),
            ("B (Ay dış dairesi çapı)", "0.50 × G (R = 0.25 G)", "Ø75 (R = 37.5)"),
            ("C (Ay iç ve dış merkezleri arası)", "0.0625 × G", "9.375"),
            ("D (Ay iç dairesi çapı)", "0.40 × G (R = 0.20 G)", "Ø60 (R = 30)"),
            ("E (Yıldız dairesinin ay iç dairesinden uzaklığı)", "(1/3) × G", "50"),
            ("F (Yıldız dairesi çapı)", "0.25 × G (R = 0.125 G)", "Ø37.5 (R = 18.75)"),
        ],
        "manual_steps": [
            "1. Dış çerçeve ve uçkurluk: REC komutuyla 0,0 noktasından başlayıp @225,150 ölçüsünde bayrak dikdörtgenini çizin. Sol kenardan 5 birim içeride düşey bir çizgiyle uçkurluk payını ayırın.",
            "2. Orta eksen çizgisi: Bayrağın tam ortasından (Y = 75 hizasında) yatay bir yardımcı çizgi çekin; ay ve yıldız merkezleri bu çizgi üzerinde yer alacak.",
            "3. Dış ve iç ay çemberleri: Sol kenardan 75 birim sağda (X = 75, Y = 75) çapı 75 (yarıçapı 37.5) olan dış çemberi çizin. Aynı doğrultuda 9.375 birim sağda (X = 84.375, Y = 75) çapı 60 (yarıçapı 30) olan iç çemberi çizin.",
            "4. Hilal formunu netleştirme: İki çemberin kesişimi hilal sınırını verir; fazla kalan iç/dış yay parçalarını TRIM komutuyla temizleyin.",
            "5. Yıldız çemberi ve beş köşeli yıldız: İç çemberin en sağ noktasından (X = 114.375) 50 birim sağa giderek yıldız merkezini (X = 164.375, Y = 75) bulun ve çapı 37.5 (yarıçapı 18.75) olan çemberi çizin. Çember üzerindeki beş noktayı birer atlayarak LINE ile birleştirip beş köşeli yıldızı oluşturun ve içindeki fazla çizgileri TRIM ile budayın.",
            "6. Renklendirme (HATCH): Bayrak zeminini kırmızı SOLID, hilal ve yıldızı beyaz SOLID tarama ile doldurun. (Not: Belgedeki ikinci alıştırma şemasında Ø100, Ø80 ve R15 ölçülü ayrı bir pratik çizim de yer alır; resmi oranlarda 2893 sayılı kanun değerleri esas alınır.)"
        ],
        "lisp_code": """;;; Komut: TURKBAYRAGI (G = 150, L = 225)
(defun c:TURKBAYRAGI ( / g l m a b_r c d_r e f_r p0 p_mid c_dis c_ic c_yld pt_yld i ang1 ang2 p1 p2)
  (setq g 150.0)
  (setq l (* 1.5 g))
  (setq m (/ g 30.0))
  (setq a (* 0.5 g))
  (setq b_r (* 0.25 g))
  (setq c (* 0.0625 g))
  (setq d_r (* 0.20 g))
  (setq e (/ g 3.0))
  (setq f_r (* 0.125 g))

  (setq p0 (list 0.0 0.0 0.0))
  (setq p_mid (* 0.5 g))
  (command "_.RECTANG" p0 (list l g 0.0))
  (command "_.LINE" (list m 0.0 0.0) (list m g 0.0) "")
  (command "_.LINE" (list 0.0 p_mid 0.0) (list l p_mid 0.0) "")

  (setq c_dis (list a p_mid 0.0))
  (setq c_ic  (list (+ a c) p_mid 0.0))
  (command "_.CIRCLE" c_dis b_r)
  (command "_.CIRCLE" c_ic d_r)

  ;; Ic cemberin en sag noktasi: (+ a c d_r), ardindan E mesafesi, sonra yildiz yaricapi f_r
  (setq pt_yld (+ a c d_r e f_r))
  (setq c_yld (list pt_yld p_mid 0.0))
  (command "_.CIRCLE" c_yld f_r)

  ;; Bes koseli yildiz (180 derece sol/hilal yonunu gosterecek sekilde)
  (setq i 0)
  (while (< i 5)
    (setq ang1 (+ pi (* i (/ (* 2.0 pi) 5.0))))
    (setq ang2 (+ pi (* (+ i 2) (/ (* 2.0 pi) 5.0))))
    (setq p1 (polar c_yld ang1 f_r))
    (setq p2 (polar c_yld ang2 f_r))
    (command "_.LINE" p1 p2 "")
    (setq i (1+ i))
  )
  (princ "\nTurk Bayragi iskeleti cizildi (G=150, L=225). TRIM ve HATCH ile tamamlayabilirsiniz.")
  (princ)
)""",
        "lisp_explanation": [
            "(setq g 150.0) ile temel genişliği bir değişkene atıyoruz; kanundaki tüm oranlar bu sayıdan türetiliyor.",
            "RECTANG ve LINE çağrıları dış çerçeveyi, uçkurluk çizgisini ve yatay merkez eksenini kuruyor.",
            "CIRCLE satırları dış ay (R=37.5), iç ay (R=30) ve yıldız çemberini (R=18.75) tam koordinatlarına yerleştiriyor.",
            "while döngüsü ise yıldız çemberi üzerinde ikişer adım atlayarak beş köşeli yıldız kenarlarını otomatik çiziyor; budama ve taramayı isterseniz hemen ardından elle yapabilirsiniz."
        ],
    },
    {
        "key": "sekizgen_yildiz",
        "title": "Sekizgen Yıldız Uygulaması (R35 ve R91, 5 Birim Öteleme)",
        "source_doc": "RECTANGLE-polygon UYGULAMALARI_2.pdf (Sekizgen Yıldız Çizimi)",
        "beginner_summary": (
            "Merkezi aynı iki daire ve iki düzgün sekizgen kullanarak geometrik bir yıldız deseni "
            "kuracağız. İç sekizgenin köşelerini birer nokta atlayarak birleştirdiğimizde yıldız "
            "kolları ortaya çıkar."
        ),
        "ratio_table": [
            ("İç referans çember yarıçapı", "R35", "Merkez (0,0)"),
            ("Dış referans çember yarıçapı", "R91", "Merkez (0,0)"),
            ("Köşe atlama adımı", "1 köşe atlayarak", "8 kenarlı yıldız formu"),
            ("İç şerit öteleme ölçüsü", "5 birim içeri", "BOUNDARY + OFFSET"),
        ],
        "manual_steps": [
            "1. Merkez daireler: Aynı merkezden (örneğin 0,0) R35 ve R91 yarıçaplı iki çember çizin.",
            "2. Eşkenar sekizgenler: POLYGON komutuyla 8 kenarlı olarak iç ve dış çemberlerin içine düzgün sekizgenler çizin.",
            "3. Köşe atlayarak birleştirme: İç sekizgenin köşelerini birer köşe atlayarak LINE ile birleştirip iç yıldız kollarını oluşturun.",
            "4. Uzatma ve budama: Yıldız kenarlarını EXTEND ile dış sekizgene kadar uzatın, taşan veya gereksiz çizgileri TRIM ile temizleyin.",
            "5. Sınır ve öteleme: BOUNDARY ile kapalı alan sınırı oluşturun ve OFFSET ile 5 birim içeri öteleyin."
        ],
        "lisp_code": """;;; Komut: SEKIZGENYILDIZ (R35 ve R91)
(defun c:SEKIZGENYILDIZ ( / m r_ic r_dis i p1 p2)
  (setq m (list 0.0 0.0 0.0))
  (setq r_ic 35.0)
  (setq r_dis 91.0)
  (command "_.CIRCLE" m r_ic)
  (command "_.CIRCLE" m r_dis)
  (command "_.POLYGON" 8 m "_I" r_ic)
  (command "_.POLYGON" 8 m "_I" r_dis)

  (setq i 0)
  (while (< i 8)
    (setq p1 (polar m (* i (/ (* 2.0 pi) 8.0)) r_ic))
    (setq p2 (polar m (* (+ i 2) (/ (* 2.0 pi) 8.0)) r_ic))
    (command "_.LINE" p1 p2 "")
    (setq i (1+ i))
  )
  (princ "\nSekizgen yildiz ana iskeleti olusturuldu (R35 / R91).")
  (princ)
)""",
        "lisp_explanation": [
            "İki merkez çember ve iki sekizgen tek seferde oluşturuluyor.",
            "Döngüde (+ i 2) ifadesi birer köşe atlayarak yıldız çizgilerini çekiyor; ardından EXTEND, TRIM ve OFFSET ile son halini verebilirsiniz."
        ],
    },
    {
        "key": "ongen_yildiz",
        "title": "Ongen Yıldız Uygulaması (R34 ve R89, 2 Köşe Atlayarak)",
        "source_doc": "RECTANGLE-polygon UYGULAMALARI_2.pdf (Ongen Yıldız Çizimi)",
        "beginner_summary": (
            "Sekizgen yıldıza çok benzer mantıkla bu kez R34 ve R89 yarıçaplı çemberler ve 10 kenarlı "
            "ongenlerle çalışırız. Buradaki kilit nokta köşeleri 2'şer atlayarak birleştirmektir."
        ),
        "ratio_table": [
            ("İç referans çember yarıçapı", "R34", "Merkez (0,0)"),
            ("Dış referans çember yarıçapı", "R89", "Merkez (0,0)"),
            ("Köşe atlama adımı", "2 köşe atlayarak", "10 kenarlı yıldız formu"),
            ("Temizlik komutları", "EXTEND + TRIM", "Fazla çizgilerin budanması"),
        ],
        "manual_steps": [
            "1. Merkez çemberler: 0,0 merkezli R34 ve R89 yarıçaplı iki çember çizin.",
            "2. Eşkenar ongenler: POLYGON komutuyla 10 kenarlı olarak iç ve dış dairelerin içine ongenler çizin.",
            "3. İkişer köşe atlama: İç ongenin köşelerini 2'şer atlayarak LINE ile birleştirin.",
            "4. Uzatma ve budama: EXTEND ile dış sınıra uzatın, TRIM ile fazla parçaları temizleyin."
        ],
        "lisp_code": """;;; Komut: ONGENYILDIZ (R34 ve R89)
(defun c:ONGENYILDIZ ( / m r_ic r_dis i p1 p2)
  (setq m (list 0.0 0.0 0.0))
  (setq r_ic 34.0)
  (setq r_dis 89.0)
  (command "_.CIRCLE" m r_ic)
  (command "_.CIRCLE" m r_dis)
  (command "_.POLYGON" 10 m "_I" r_ic)
  (command "_.POLYGON" 10 m "_I" r_dis)

  (setq i 0)
  (while (< i 10)
    (setq p1 (polar m (* i (/ (* 2.0 pi) 10.0)) r_ic))
    (setq p2 (polar m (* (+ i 3) (/ (* 2.0 pi) 10.0)) r_ic))
    (command "_.LINE" p1 p2 "")
    (setq i (1+ i))
  )
  (princ "\nOngen yildiz iskeleti cizildi (R34 / R89). EXTEND ve TRIM ile temizleyin.")
  (princ)
)""",
        "lisp_explanation": [
            "10 kenarlı çokgen üzerinde (+ i 3) adımı iki köşe atlayarak bağlantıyı kurar.",
            "İskelet hazırlandıktan sonra EXTEND ve TRIM ile desen netleştirilir."
        ],
    },
    {
        "key": "mekanik_kapi",
        "title": "Diğer Uygulamalar: Panelli Kapı (52×110), Pah/Yuvarlatma ve Mekanik Parçalar",
        "source_doc": "POLYLİNE VE CİRCLE UYGULAMALARI_2.pdf, RECTANGLE-polygon UYGULAMALARI_2.pdf & Seçme İşlemleri",
        "beginner_summary": (
            "Belgelerdeki diğer uygulamalarda (52×110 panelli kapılar, Chamfer 5×5 ve Fillet R6/R10 "
            "dikdörtgenler, Ø10/Ø14/Ø20/Ø30 delikli plakalar, R4 yuvalar, R25/R70 yaylar ve Ø96/Ø42.5/Ø34 "
            "teğet çember düzenleri) temel mantık aynıdır: önce eksenler, sonra ana sınır, ardından "
            "delik/yay/elips ve en son budama."
        ),
        "ratio_table": [
            ("Panelli kapı dış ölçüsü", "52 × 110", "Üst ve alt panel + R33/R28 kemer veya R5 kavis"),
            ("Pahlı dikdörtgen örneği", "Chamfer 5 × 5", "Köşelerde 45° eğimli kesim"),
            ("Yuvarlatılmış dikdörtgen", "Fillet R6 / R10", "Köşelerde yay geçişi"),
            ("Teğet çember örneği", "Ttr + Ø8.5 / Ø42.5 / Ø34", "Merkez eksen ve teğet yakalama"),
        ],
        "manual_steps": [
            "1. Eksen ve dış çerçeve: Önce yatay-dikey eksenleri çizin; panelli kapıda 52×110, plakada ise dış kontur ölçüsünü girin.",
            "2. Köşe pahı ve yuvarlatma: Gerekli köşelerde Fillet veya Chamfer uygulayın; işiniz bitince değeri 0'a çekmeyi unutmayın.",
            "3. Delik, yuva ve yaylar: Merkez koordinatlarına göre CIRCLE ile delikleri, ARC ile kapı/kemer yaylarını çizin.",
            "4. Budama ve kontrol: Kesişen fazla çizgileri TRIM ile budayın ve ölçüleri kontrol edin."
        ],
        "lisp_code": """;;; Komut: KAPI52X110 (52x110 panelli kapi dis ve ic cerceve iskeleti)
(defun c:KAPI52X110 ( / p0)
  (setq p0 (list 0.0 0.0 0.0))
  (command "_.RECTANG" p0 (list 52.0 110.0 0.0))
  (command "_.RECTANG" (list 5.0 5.0 0.0) (list 47.0 30.0 0.0))
  (command "_.RECTANG" (list 5.0 35.0 0.0) (list 47.0 105.0 0.0))
  (princ "\n52x110 kapi dis ve ana panel cerceveleri olusturuldu.")
  (princ)
)""",
        "lisp_explanation": [
            "52×110 dış kapı çerçevesi ile alt ve üst panel sınırları tek komutla oluşturulur.",
            "Kemer yayı (R33/R28) veya R5 panel detayları üzerine eklenip TRIM ile temizlenebilir."
        ],
    },
]

# Komut satırındaki İngilizce ifadelerin sade Türkçe sözlüğü
PROMPT_DICTIONARY = [
    ("Specify first corner point", "İlk köşe noktasını seçin veya koordinat girin."),
    ("Specify other corner point or [Area/Dimensions/Rotation]", "Diğer köşeyi seçin ya da A (Alan), D (Ölçü) veya R (Döndürme) harfini yazıp Enter'a basın."),
    ("Enter number of sides", "Çokgenin kaç kenarlı olacağını sayı olarak girin."),
    ("Enter an option [Inscribed in circle / Circumscribed about circle]", "I (daire içine) veya C (daire dışına) harfini yazıp Enter'a basın."),
    ("Specify center of polygon or [Edge]", "Çokgen merkezini seçin veya kenar boyundan çizmek için E yazın."),
    ("Select objects", "İşlem yapılacak nesneleri seçin; seçim bitince Enter'a basın."),
    ("Select source object or multiple objects to join at once", "Birleştirilecek ilk (kaynak) çizgi veya yayı seçin."),
    ("Object selected is not a polyline. Do you want to turn it into one?", "Seçilen çizgi birleşik (Polyline) değil; birleşik çizgiye çevirmek için Enter'a basın."),
    ("Relative to last segment", "Açıyı son çizdiğiniz çizgi doğrusuna göre ölçün."),
    ("Increment angle", "Açı yakalama adımını (örneğin 15 derece) belirleyin."),
]

# Farklı yollardan aynı/benzer sonuca ulaşma rehberi
ALTERNATIVE_PATHS = [
    (
        "Ayrık çizgi ve yayları tek parça yapma",
        "JOIN (J) komutuyla doğrudan birleştirebilir veya PEDIT (PE) > Join seçeneğini kullanabilirsiniz. Uç uca bağlı parçalarda ikisi de tek parça (Polyline) üretir.",
        "Tek seferlik hızlı birleştirmede JOIN pratiktir; birleştirirken aynı anda kalınlık veya eğri ayarı da yapacaksanız PEDIT kullanışlıdır."
    ),
    (
        "Açılı dikdörtgen çizme",
        "RECTANG içinde R (Rotation) ile açı vererek çizebilir ya da önce düz dikdörtgen çizip ROTATE komutuyla istediğiniz açıya döndürebilirsiniz.",
        "Başlangıç noktası belli ve açı nettir ise doğrudan Rotation kullanmak, önce hizalayıp sonra açı vermek istiyorsanız ROTATE daha rahattır."
    ),
    (
        "Nesne silme",
        "E (ERASE) komutuyla nesneleri seçip Enter'a basabilir veya nesneleri seçtikten sonra klavyedeki Delete tuşuna basabilirsiniz.",
        "İkisi de aynı sonucu verir; komut satırında filtre/pencere seçenekleri kullanacaksanız E, hızlı seçimlerde Delete pratiktir."
    ),
    (
        "Eliptik yay elde etme",
        "ELLIPSE > A (Arc) ile başlangıç ve bitiş açısı verebilir ya da önce tam elips çizip eksen çizgileriyle TRIM komutuyla fazla kısmı budayabilirsiniz.",
        "Açı hesabı karışık geldiğinde tam elips çizip TRIM ile budamak yeni başlayanlar için çok daha anlaşılır bir yoldur."
    ),
]

# Hazır kod içindeki parantez ve temel satır rehberi
LISP_BASICS = [
    ("Parantezler ( )", "Hazır çizim kodunda her açılan ( parantezin mutlaka kapanan bir ) parantezi vardır. Parantez sayısı eşit değilse kod çalışmaz."),
    ("(defun c:KOMUTADI ...)", "AutoCAD komut satırında doğrudan yazıp çalıştırabileceğiniz yeni bir komut adı tanımlar."),
    ("(setq degisken deger)", "Bir sayı, nokta veya açıyı isimlendirilmiş bir kutuda (değişkende) saklar; örneğin (setq g 150.0)."),
    ("(polar nokta aci mesafe)", "Başlangıç noktasından belirli bir açı (radyan cinsinden) ve mesafedeki yeni noktayı hesaplar."),
    ("(command \"_.KOMUT\" ...)", "AutoCAD komutunu sanki siz klavyeden yazıyormuşsunuz gibi sırayla çalıştırır."),
]

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Autocad &amp; AutoLISP Practices</title>
  <style>
    :root {
      --bg: #f8fafc;
      --surface: #ffffff;
      --surface-alt: #f1f5f9;
      --ink: #0f172a;
      --muted: #475569;
      --accent: #1d4ed8;
      --accent-soft: #eff6ff;
      --border: #cbd5e1;
      --font-scale: 1rem;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      background: var(--bg);
      color: var(--ink);
      font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      font-size: var(--font-scale);
      line-height: 1.75;
    }
    header.top-bar {
      background: #0f172a;
      color: #f8fafc;
      padding: 28px 24px;
      border-bottom: 4px solid var(--accent);
    }
    .container {
      max-width: 1120px;
      margin: 0 auto;
      padding: 0 16px;
    }
    header h1 {
      margin: 0 0 8px 0;
      font-size: 2rem;
      letter-spacing: -0.02em;
    }
    header p.lead {
      margin: 0;
      color: #cbd5e1;
      max-width: 820px;
    }
    nav.sticky-nav {
      position: sticky;
      top: 0;
      z-index: 30;
      background: rgba(255, 255, 255, 0.96);
      backdrop-filter: blur(8px);
      border-bottom: 1px solid var(--border);
      padding: 10px 0;
    }
    .nav-row {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }
    .nav-links {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }
    .nav-links a {
      text-decoration: none;
      color: var(--ink);
      background: var(--surface-alt);
      padding: 6px 12px;
      border-radius: 8px;
      font-size: 0.9rem;
      font-weight: 600;
    }
    .nav-links a:hover {
      background: var(--accent-soft);
      color: var(--accent);
    }
    .font-controls button {
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--ink);
      border-radius: 6px;
      padding: 5px 10px;
      cursor: pointer;
      font-weight: 700;
    }
    section.block {
      margin: 28px 0;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 24px;
    }
    h2 {
      margin: 0 0 14px 0;
      font-size: 1.45rem;
      color: var(--ink);
      border-bottom: 2px solid var(--surface-alt);
      padding-bottom: 8px;
    }
    h3 {
      margin: 18px 0 8px 0;
      font-size: 1.15rem;
      color: #1e3a8a;
    }
    .grid-2 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 18px;
      align-items: start;
    }
    .card {
      background: var(--surface-alt);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
      margin-bottom: 14px;
    }
    ul, ol {
      padding-left: 22px;
      margin: 8px 0 14px 0;
    }
    li {
      margin-bottom: 8px;
    }
    pre {
      background: #0f172a;
      color: #e2e8f0;
      padding: 16px;
      border-radius: 10px;
      overflow-x: auto;
      font-size: 0.9rem;
      line-height: 1.55;
    }
    .btn {
      display: inline-block;
      background: var(--accent);
      color: #ffffff;
      border: none;
      border-radius: 8px;
      padding: 8px 14px;
      font-weight: 600;
      cursor: pointer;
      margin-right: 6px;
      margin-top: 6px;
    }
    .btn.secondary {
      background: #334155;
    }
    table {
      width: 100%;
      border-collapse: collapse;
      margin: 12px 0;
      font-size: 0.92rem;
    }
    th, td {
      border: 1px solid var(--border);
      padding: 8px 10px;
      text-align: left;
    }
    th {
      background: var(--surface-alt);
    }
    .badge {
      display: inline-block;
      background: var(--accent-soft);
      color: var(--accent);
      font-weight: 700;
      font-size: 0.8rem;
      padding: 3px 9px;
      border-radius: 999px;
      margin-bottom: 6px;
    }
    footer.site-footer {
      background: #0f172a;
      color: #e2e8f0;
      text-align: center;
      padding: 24px 16px;
      margin-top: 40px;
      font-weight: 600;
    }
  </style>
</head>
<body>
  <header class="top-bar">
    <div class="container">
      <h1>Autocad &amp; AutoLISP Practices</h1>
      <p class="lead">
        AutoCAD ve hazır çizim kodlarını (AutoLISP) hiç bilmeyen birinin bile rahatlıkla anlayacağı,
        sade Türkçe ile hazırlanmış adım adım görsel ve uygulamalı rehber.
      </p>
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
      </div>
      <div class="font-controls">
        <button type="button" onclick="setFontSize(0.92)">A-</button>
        <button type="button" onclick="setFontSize(1.0)">A</button>
        <button type="button" onclick="setFontSize(1.15)">A+</button>
      </div>
    </div>
  </nav>

  <main class="container">
    <section id="tarihce-hazirlik" class="block">
      <h2>AutoCAD ve AutoLISP'in Kısa Tarihi ile Çizim Hazırlığı</h2>
      <p>
        AutoCAD, kişisel bilgisayarlarda teknik çizim yapmayı yaygınlaştıran ilk CAD yazılımlarından
        biri olarak 1982 yılında ortaya çıktı. İlk yıllarda iki boyutlu çizim ve komut satırı ağırlıklı
        ilerleyen program, 1986 yılında AutoLISP desteğini ekleyerek kullanıcıların tekrarlayan
        çizim adımlarını kendi komutlarıyla hızlandırmasını sağladı. Zaman içinde Windows desteği,
        birleşik çizgi (Polyline) geliştirmeleri, blok ve katman yapılarıyla mimarlık, iç mimarlık,
        restorasyon ve mühendislik çizimlerinin temel araçlarından biri haline geldi.
      </p>

      <div class="grid-2">
        <div class="card">
          <span class="badge">Çizime Başlamadan Önce Kontrol Listesi</span>
          <ul>
            <li><strong>Önceki ayarları kontrol edin:</strong> Dikdörtgen (REC) içinde verdiğiniz pah, köşe yuvarlatma veya kalınlık ayarları sonraki çizimlerde de kalır; istemiyorsanız değeri 0 yapın.</li>
            <li><strong>Tarama dolgu ayarı (FILL):</strong> Kalın çizgi veya okların içi dolu görünsün istiyorsanız FILL açık (ON), boş çerçeve istiyorsanız kapalı (OFF) olmalıdır.</li>
            <li><strong>Yatay-dikey ve açı ayarları:</strong> Düz çizimlerde yatay-dikey kilit veya Polar açı adımı (örneğin 15 derece ve son çizgiye göre açı) çizim amacınıza uygun olmalıdır.</li>
            <li><strong>Kenetlenme (OSNAP):</strong> Uç, orta, kesişim veya merkez noktalarına hatasız tutunmak için ilgili yakalamaları açık tutun.</li>
          </ul>
        </div>
        <div class="card">
          <span class="badge">Çizim Sonrası Kontrol Listesi</span>
          <ul>
            <li><strong>Fazla çizgi ve taşmalar:</strong> Budanması gereken (TRIM) veya uzatılması gereken (EXTEND) çizgilerde eksik/fazla parça kalmadığını kontrol edin.</li>
            <li><strong>Açık köşeler ve birleşimler:</strong> Kapalı alan veya birleşik çizgi gerektiren yerlerde köşelerin tam birleştiğinden emin olun.</li>
            <li><strong>Katman ve düzen:</strong> Eksen, duvar, kapı ve ölçü çizgilerinin doğru katmanlarda toplandığını ve yardımcı çizgilerin kalabalık yapmadığını denetleyin.</li>
            <li><strong>Ölçü kontrolü:</strong> Yarıçap (R) ve çap (Ø) değerlerinin doğru girildiğini doğrulayın.</li>
          </ul>
        </div>
      </div>

      <h3>Ekran Düzeni, Fare Tuşları ve Komut Kısaltmaları</h3>
      <p>
        Fare tekerleğini ileri-geri çevirmek ekrana yakınlaşır veya uzaklaşır; tekerleğe basılı tutarak
        sürüklemek çizim ekranını kaydırır. Komut satırında bir işlemi onaylamak için Enter veya Space
        (boşluk) tuşu, aktif komutu iptal etmek için Esc tuşu kullanılır. Uzun komut adları yerine
        L (LINE), C (CIRCLE), A (ARC), EL (ELLIPSE), REC (RECTANGLE), POL (POLYGON), PL (PLINE),
        J (JOIN), PE (PEDIT), E (ERASE) ve U (UNDO) gibi kısa harfler yazmak çizimi çok hızlandırır.
      </p>
    </section>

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
            <li><strong>Tarama ve ölçülendirme:</strong> Kapalı kesit/yüzeylere HATCH uygulayın, ardından DLI veya DAL ile ölçüleri ekleyin.</li>
          </ol>
        </div>
        <div class="card">
          <span class="badge">Katman, Birim/Ölçek ve Rölöve Üçgenlemesi</span>
          <p>
            Çizimde 100 birimin 100 mm mi, 10 cm mi yoksa 1 m mi olduğunu proje başında belirleyin;
            örneğin mimari planda milimetre çalışıyorsanız 2400 yazdığınızda 2400 mm (240 cm) ilerlersiniz.
            Rölövede yalnızca kenar ölçüsü yetmez; köşegen (üçgenleme) ölçüleri alarak çapraz mesafeleri
            çember kesişimleriyle kontrol etmek yamuk açıları önler.
          </p>
        </div>
      </div>

      <h3>Hangi Durumda Hangi Komut Seçilir? ve Farklı Yollar</h3>
      <p>
        Kapalı sınırda alan hesabı veya düzgün öteleme gerekiyorsa PLINE veya PEDIT ile tek parça
        çizgi; köşeleri pahlı veya yuvarlatılmış dikdörtgen gerekiyorsa REC içindeki Chamfer/Fillet;
        merkez etrafında eşit tekrar gerekiyorsa ARRAYPOLAR daha uygundur.
      </p>
      <table>
        <thead>
          <tr>
            <th>İhtiyaç / Durum</th>
            <th>Farklı Yollar</th>
            <th>Hangisi Ne Zaman Kolay?</th>
          </tr>
        </thead>
        <tbody>
          {% for durum, yollar, not_metni in alt_paths %}
          <tr>
            <td><strong>{{ durum }}</strong></td>
            <td>{{ yollar }}</td>
            <td>{{ not_metni }}</td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
    </section>

    <section id="hazir-kod" class="block">
      <h2>Hazır Kod (AutoLISP) ile Küçük Adımdan Çizime</h2>
      <p>
        Hazır çizim kodu, AutoCAD'de sık yaptığınız adımları bir isim altında toplayıp tek komutla
        çalıştırmanızı sağlar. Bilgisayarınızdaki .lsp dosyasını AutoCAD'de APPLOAD komutuyla seçip
        Load dedikten sonra komut satırına tanımlanan komut adını yazıp Enter'a basmanız yeterlidir.
        Koddaki bir ölçüyü değiştirdikten sonra dosyayı kaydedip APPLOAD ile yeniden yüklemelisiniz.
      </p>
      <table>
        <thead>
          <tr>
            <th>Kod Yapısı</th>
            <th>Sade Türkçe Açıklaması</th>
          </tr>
        </thead>
        <tbody>
          {% for yapi, aciklama in lisp_basics %}
          <tr>
            <td><code>{{ yapi }}</code></td>
            <td>{{ aciklama }}</td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
    </section>

    <section id="sozluk-hata" class="block">
      <h2>Komut Satırı Sözlüğü ve Hızlı Hata Çözümleri</h2>
      <p>
        Köşeli parantez [ ... ] içindeki büyük harfler o seçeneği açan kısayoldur; açısal parantez
        &lt; ... &gt; içindeki değer ise Enter'a bastığınızda seçilecek varsayılan değerdir.
      </p>
      <table>
        <thead>
          <tr>
            <th>Komut Satırında Görünen İfade</th>
            <th>Ne Anlama Gelir, Ne Yapmalısınız?</th>
          </tr>
        </thead>
        <tbody>
          {% for ing, tr in prompt_dict %}
          <tr>
            <td><code>{{ ing }}</code></td>
            <td>{{ tr }}</td>
          </tr>
          {% endfor %}
        </tbody>
      </table>

      <h3>Sık Karşılaşılan Küçük Kazalar ve Hızlı Kurtarma</h3>
      <ul>
        <li><strong>Çizim budanmıyor (TRIM):</strong> Kesişmeyen veya sınır oluşturmayan çizgilerde budama çalışmayabilir; çizgilerin birbirini kestiğinden emin olun.</li>
        <li><strong>Dikdörtgen hep köşesi yuvarlatılmış/pahlı çıkıyor:</strong> REC komutuna girip Fillet veya Chamfer değerini 0 yapın.</li>
        <li><strong>Kapı yayı ters yönde oluştu:</strong> Merkez noktası ve başlangıç-bitiş sırasını kontrol edin; yay yönü saatin tersine göre işler.</li>
        <li><strong>Ekranda çizim kayboldu:</strong> Fare tekerleğiyle uzaklaşıp yakınlaşın veya ZOOM komutuyla çizim alanına dönün.</li>
        <li><strong>Hazır kod çalışmadı:</strong> Parantezlerin eksiksiz kapandığını, dosyanın kaydedildiğini ve APPLOAD ile yüklendiğini kontrol edin.</li>
      </ul>
    </section>
  </main>

  <footer class="site-footer">
    Website by Sezgi Yalçın
  </footer>

  <script>
    const COMMANDS_DATA = {{ commands_json | safe }};
    const PRACTICES_DATA = {{ practices_json | safe }};
    let activeCmdKey = COMMANDS_DATA[0].key;
    let activePracticeKey = PRACTICES_DATA[0].key;
    let activeStepIndex = 0;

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
        <p>${cmd.summary}</p>
        <div class="grid-2">
          <div>
            <img src="/diagram/cmd/${cmd.key.toLowerCase()}.svg" alt="${cmd.key} görseli" style="width:100%;border-radius:10px;" />
            <p style="margin-top:10px;"><strong>Hazır kod (AutoLISP) notu:</strong> ${cmd.lisp_note}</p>
          </div>
          <div>
            <strong>Adım adım nasıl kullanılır?</strong>
            <ol>${stepsHtml}</ol>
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

    renderCommandButtons();
    renderCommandDetail();
    renderPracticeButtons();
    renderPracticeDetail();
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
    )


@app.route("/diagram/cmd/<cmd_name>.svg")
def diagram_cmd(cmd_name):
    svg_markup = build_command_svg(cmd_name.upper())
    return Response(svg_markup, mimetype="image/svg+xml")


@app.route("/diagram/practice/<practice_key>/step/<int:step_num>.svg")
def diagram_practice(practice_key, step_num):
    svg_markup = build_practice_step_svg(practice_key, step_num - 1)
    return Response(svg_markup, mimetype="image/svg+xml")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
