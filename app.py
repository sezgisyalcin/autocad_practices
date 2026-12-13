"""Autocad & AutoLISP Practices — Sezgi Yalçın."""

from flask import Flask, Response, render_template_string
from academic_sources import ACADEMIC_SOURCES, build_academic_svg
from cad_visuals import (
    build_command_svg,
    build_lisp_svg,
    build_practice_step_svg,
)

app = Flask(__name__)

WADA_DESCRIPTION = (
    "Web sitesinin temaları Sanzo Wada'nın A Dictionary of Color Combinations "
    "kitabındaki renk kombinasyonlarından alınmıştır."
)

WADA_THEMES = [
    # 2 Renkli (14)
    {"code": "094", "count": 2, "name": "Dusky Green & Ivory Buff", "colors": ["#093C3B", "#CBB691"]},
    {"code": "057", "count": 2, "name": "Taupe Brown & Slate Color", "colors": ["#632845", "#21283A"]},
    {"code": "109", "count": 2, "name": "Pale Lemon Yellow & Blackish Olive", "colors": ["#D9CB9C", "#3F453B"]},
    {"code": "070", "count": 2, "name": "Lincoln Green & Raw Sienna", "colors": ["#44432B", "#B75312"]},
    {"code": "052", "count": 2, "name": "Deep Prussian Blue & Warm Cream", "colors": ["#12263A", "#EAE2D0"]},
    {"code": "088", "count": 2, "name": "Prussian Blue & Buff", "colors": ["#1D3557", "#E6D5B8"]},
    {"code": "097", "count": 2, "name": "Corinthian Pink & Etruscan Red", "colors": ["#CCA4B8", "#B33621"]},
    {"code": "081", "count": 2, "name": "Dark Olive & Warm Sand", "colors": ["#2B3323", "#E3D5BE"]},
    {"code": "096", "count": 2, "name": "Indigo & Pale Parchment", "colors": ["#1B264F", "#EDE6D6"]},
    {"code": "113", "count": 2, "name": "Seashell Pink & Vandyke Brown", "colors": ["#D1BCB4", "#3B281D"]},
    {"code": "120", "count": 2, "name": "Cameo Pink & Pompeian Red", "colors": ["#BEA3AD", "#86101D"]},
    {"code": "069", "count": 2, "name": "Black & Warm Gray", "colors": ["#161518", "#8F9097"]},
    {"code": "104", "count": 2, "name": "Deep Slate Green & Cream", "colors": ["#1F3A34", "#EFE8D8"]},
    {"code": "079", "count": 2, "name": "Green Blue & Madder Brown", "colors": ["#1E6F83", "#5C1E18"]},

    # 3 Renkli (10)
    {"code": "DARK", "count": 3, "name": "Black, Soft Ivory & Ice Cyan", "colors": ["#090A0C", "#F5F3EE", "#A8DADC"]},
    {"code": "216", "count": 3, "name": "Jasper Red, Black & Green", "colors": ["#C34018", "#1A181F", "#2C6B4B"]},
    {"code": "155", "count": 3, "name": "Benzol Green, Jasper Red & Deep Indigo", "colors": ["#036A6F", "#C43914", "#1E1A1C"]},
    {"code": "146", "count": 3, "name": "Khaki, Diamine Green & Deep Grayish Olive", "colors": ["#B26D0A", "#115D1D", "#4F4329"]},
    {"code": "245", "count": 3, "name": "Oil Green, Slate Color & Dark Tyrian Blue", "colors": ["#D3D6E2", "#656D0E", "#D4D8E3"]},
    {"code": "150", "count": 3, "name": "Seashell Pink, Citron Yellow & Glaucous Green", "colors": ["#D1BBB5", "#98950E", "#9AB3BB"]},
    {"code": "162", "count": 3, "name": "Dark Teal, Warm Cream & Burnt Sienna", "colors": ["#144552", "#F1ECE1", "#B85028"]},
    {"code": "194", "count": 3, "name": "Charcoal, Pale Sand & Cerulean", "colors": ["#222629", "#E8DFC8", "#2B6CB0"]},
    {"code": "211", "count": 3, "name": "Deep Plum, Ivory & Sage Green", "colors": ["#3B1D36", "#F3EFE6", "#6B8E7B"]},
    {"code": "203", "count": 3, "name": "Vinaceous Cinnamon, Lincoln Green & Pale Lemon Yellow", "colors": ["#C08F7A", "#424020", "#D3C89F"]},

    # 4 Renkli (7)
    {"code": "038B", "count": 4, "name": "Diamine Green, Deep Lyons Blue, Warm Cream & Soft Sand", "colors": ["#116323", "#0F2B8E", "#F4EFE4", "#DFD3BC"]},
    {"code": "290", "count": 4, "name": "Lincoln Green, Victoris Lake, Pale Lemon Yellow & Cobalt Green", "colors": ["#3E3C23", "#4F2A31", "#D0C797", "#8EB199"]},
    {"code": "260", "count": 4, "name": "Old Rose, Sea Green, Glaucous Green & Vinaceous Cinnamon", "colors": ["#A85266", "#2E9588", "#A6B5B7", "#C59788"]},
    {"code": "280", "count": 4, "name": "Lincoln Green, Taupe Brown, Eugenia Red & Laelia Pink", "colors": ["#404022", "#613244", "#AB393E", "#AD85A3"]},
    {"code": "265", "count": 4, "name": "Olive Yellow, Old Rose, Dull Violet Black & Apricot Yellow", "colors": ["#958322", "#B34458", "#161634", "#E7BA01"]},
    {"code": "310", "count": 4, "name": "Olive, Pinkish Cinnamon, Deep Slate Olive & Sulphur Yellow", "colors": ["#655B13", "#C69569", "#202120", "#CCC9B3"]},
    {"code": "320", "count": 4, "name": "Oil Green, Coral Red, Light Glaucous Blue & Sulphur Yellow", "colors": ["#747312", "#C47672", "#9EB2C1", "#CBC8B4"]},
]

# Her komut için kapsamlı, başlangıç seviyesine uygun, sade Türkçe açıklamalar ve AutoLISP karşılıkları.
COMMANDS = [
    {'key': 'LINE', 'alias': 'L', 'category': 'Çizim', 'title': 'LINE (L) — Doğru Parçası ve Koordinat Yöntemleri', 'summary': "AutoCAD'de her doğruyu ayrı bir nesne olarak çizer. İster tek bir çizgiyi sonradan tek başına değiştirmek isteyin ister kapalı bir şekil kurun, en temel başlangıç komutudur. Yeni başlayan biri için en önemli fark şudur: LINE ile çizdiğiniz bir dikdörtgen aslında birbirine değen 4 ayrı çizgi parçasıdır; birine tıkladığınızda yalnızca o kenar seçilir.", 'how_it_works': ["Komutu başlatmak için komut satırına L yazıp Enter'a (veya Space tuşuna) basın ya da Çizim (Draw) panelindeki Line simgesine tıklayın.", "İlk noktayı (başlangıç noktası) ekranda tıklayarak seçin veya 0,0 gibi bir koordinat yazıp Enter'a basın.", "İkinci noktayı seçerken serbest tıklayabilir, Orthomode (F8) açıksa fareyi sağa, sola, yukarı veya aşağı tutup doğrudan bir uzunluk (örneğin 100) yazıp Enter'a basabilirsiniz.", 'Mutlak koordinat kullanıyorsanız her noktayı başlangıç noktasına (0,0) göre X,Y biçiminde girersiniz; eklemeli (bağıl) koordinatta ise önceki noktadan gidilecek farkı @X,Y olarak yazarsınız.', 'Açılı bir doğru çizecekseniz @uzunluk<açı yazımını kullanın (örneğin @80<30); açılar varsayılan olarak sağdaki 0 dereceden başlayıp saat ibresinin ters yönünde artar.', 'Dynamic Input (F12) açıksa ölçü ve açı kutuları imlecin yanında görünür; kutular arasında geçiş yapmak için Tab tuşuna basabilirsiniz.', "Çizim sırasında son noktayı geri almak için U, ilk noktayla şekli kapatmak için C yazıp Enter'a basın; komuttan çıkmak için boş Enter'a veya Esc tuşuna basın."], 'lisp_note': 'AutoLISP tarafında (command "_.LINE" p1 p2 "") satırı p1 ve p2 noktaları arasına tek bir doğru çizer; sondaki boş tırnak "" komutu bitirmek için verilen boş Enter karşılığıdır. Birden fazla noktayı zincirleme çizmek istediğinizde veya bir noktadan belirli açı ve mesafedeki hedefi bulmak istediğinizde (polar nokta aci mesafe) fonksiyonu büyük kolaylık sağlar; burada açının radyan cinsinden verildiğini unutmamak gerekir (örneğin (* pi 0.5) 90 dereceye karşılık gelir).'},
    {'key': 'CIRCLE', 'alias': 'C', 'category': 'Çizim', 'title': 'CIRCLE (C) — Merkez, Yarıçap, Çap ve Teğet Çember', 'summary': 'Daire çizmek için kullanılır. Teknik çizimde ve AutoLISP kodlarında en sık karıştırılan konu, verilen ölçünün yarıçap (R) mı yoksa çap (Ø) mı olduğudur. Dairenin merkezinden kenarına olan uzaklık yarıçap, bir kenardan merkezden geçip karşı kenara olan tam uzunluk ise çaptır.', 'how_it_works': ["C yazıp Enter'a basın ve çemberin merkez noktasını seçin.", "Varsayılan olarak program sizden yarıçap (Radius) ister; örneğin 25 yazıp Enter'a basarsanız çapı 50 olan bir daire çizilir.", "Elinizdeki ölçü çap (Ø) ise merkez seçildikten sonra D (Diameter) yazıp Enter'a basın, ardından çap değerini girin.", 'Merkez belirlemeden önce 3P (üç noktadan geçen çember), 2P (iki çap uç noktası verilen çember) veya Ttr (iki nesneye teğet ve yarıçapı belli çember) seçeneklerini kullanabilirsiniz.', 'Üç çizgi veya eğriye aynı anda teğet daire çizmek için Draw menüsü/şeridinden Tan, Tan, Tan (TTT) seçeneğini tercih edin.', "Teğet (Ttr / TTT) seçimlerinde imleci dairenin değeceği tahmini bölgeye yakın tıklamak, AutoCAD'in doğru teğet noktasını bulmasını kolaylaştırır."], 'lisp_note': 'AutoLISP\'te (command "_.CIRCLE" merkez yaricap) ifadesi merkez noktası ve yarıçap değeriyle daire çizer. Eğer teknik resimde veya ödevde çap (Ø) değeri verilmişse, kodu yazarken (/ cap 2.0) ile ikiye bölüp yarıçapa çevirmek yanlış boyutta çember çizmenizi önler. Noktaları (list x y 0.0) şeklinde tanımlayıp değişkenlerde saklamak aynı merkeze eşmerkezli halkalar veya eksen çemberleri kurarken süreci çok hızlandırır.'},
    {'key': 'ARC', 'alias': 'A', 'category': 'Çizim', 'title': 'ARC (A) — Yay Çizimi ve Kapı Kanadı Açılımı', 'summary': "Kavisli çizgi parçaları çizmek için kullanılır. AutoCAD'de yaylar varsayılan olarak saat ibresinin ters yönünde (CCW) ilerler; bu yüzden başlangıç ve bitiş noktalarının sırası, yayın hangi yönde kıvrılacağını doğrudan belirler.", 'how_it_works': ["A yazıp Enter'a basın veya yay yöntemlerinden (3-Point, Start-Center-End, Start-End-Radius vb.) ihtiyacınıza uygun olanı seçin.", '3 Points yöntemi yay üzerindeki üç noktayı tıklayarak hızlı sonuç verir ve açı yönü karışıklığını azaltır.', 'Start, Center, End yönteminde önce yayın başlangıcını, sonra merkezini, en son bitiş noktasını seçin; başlangıç ile merkez arasındaki mesafe yarıçap sayılır.', 'Start, Center, Angle veya Start, End, Radius seçenekleriyle merkez açısını ya da yarıçap değerini sayısal olarak girebilirsiniz.', 'Continue seçeneği, en son çizdiğiniz doğru veya yayın bitiş noktasından teğet devam eden yeni bir yay başlatır.', 'Mimari planda kapı kanadı açılımı çizerken kapının menteşe/dönüş noktasını merkez gibi düşünün; yay ters yöne açılırsa nokta sırasını değiştirin veya ROTATE ile çevirin.'], 'lisp_note': 'AutoLISP içinde (command "_.ARC" "_C" merkez baslangic bitis) veya "_S" "_C" "_A" gibi seçenek kodlarıyla yaylar parametrik olarak çizilebilir. Kapı açılımı veya dairesel kavis üretirken (polar merkez aci yaricap) fonksiyonu ile başlangıç ve bitiş noktalarını matematiksel olarak hesaplamak, ekranda fareyle nokta aramaktan çok daha tutarlı ve tekrarlanabilir sonuç verir.'},
    {'key': 'ELLIPSE', 'alias': 'EL', 'category': 'Çizim', 'title': 'ELLIPSE (EL) — Elips ve Eliptik Yay Çizimi', 'summary': 'Oval formlar, eğik kesitler, kemer profilleri ve perspektif/izometrik benzeri kavisler için kullanılır. Büyük ve küçük eksen ölçülerinin tam eksen mi yoksa yarım eksen mi olduğu mutlaka kontrol edilmelidir.', 'how_it_works': ["EL yazıp Enter'a basın; merkezden başlamak istiyorsanız C (Center) seçeneğini girin.", 'Merkez seçildikten sonra birinci eksenin uç noktasını (veya yarı uzunluğunu) verin, ardından ikinci eksenin yarım uzunluğunu girin; örneğin yatay genişliği 120 olan bir elips için merkezden 60 birim uzaklık girilir.', 'Merkez seçmeden doğrudan eksen uçlarıyla başlanırsa birinci eksen tam boyda, ikinci eksen ise yarım boyda girilir.', 'Eliptik yay çizmek için Arc (A) seçeneğini kullanın; eksen ölçülerinden sonra başlangıç ve bitiş açılarını girin.', 'Açılı eliptik yayda doğrudan açı girmek zor gelirse önce tam bir elips çizip eksen çizgileriyle TRIM komutuyla fazla kısmı budayabilirsiniz.'], 'lisp_note': 'AutoLISP\'te (command "_.ELLIPSE" "_C" merkez eksen_ucu ikinci_yari_eksen) yapısıyla elipsler tek satırda oluşturulabilir. İkinci eksen değerinin elipsin toplam yüksekliği değil, merkezden tepeye olan yarı mesafe olduğunu unutmayın; özellikle mimari kemer veya kesit çizimlerinde değişkenleri yarı/tam eksen mantığına göre adlandırmak karışıklığı önler.'},
    {'key': 'RECTANGLE', 'alias': 'REC', 'category': 'Çizim', 'title': 'RECTANGLE (REC) — Dikdörtgen, Pah ve Köşe Yuvarlatma', 'summary': 'Karşılıklı iki köşeden veya doğrudan ölçü girerek tek parça (Polyline) dikdörtgen çizer. LINE ile çizilen dört ayrı çizginin aksine tek bir bütün nesne üretir; ayrıca içinde verdiğiniz pah, yuvarlatma ve kalınlık ayarları sonraki dikdörtgenlerde de kayıtlı kalır.', 'how_it_works': ["REC yazıp Enter'a basın ve ilk köşe noktasını seçin.", 'İkinci köşeyi @genislik,yukseklik şeklinde yazabilir veya D (Dimensions) seçeneğini seçip önce X yönü uzunluğunu, sonra Y yönü genişliğini girip yönü tıklayabilirsiniz.', 'Köşeleri eğik kesmek için C (Chamfer) ile pah mesafelerini, köşeleri yuvarlatmak için F (Fillet) ile yarıçapı ayarlayabilirsiniz.', 'A (Area) ile alan ve bir kenar, R (Rotation) ile eğik dikdörtgen açısı, W (Width) ile çizgi kalınlığı verilebilir.', 'Dikkat: Chamfer veya Fillet işiniz bittiğinde aynı seçeneğe tekrar girip değeri 0 yapın; aksi halde sonraki tüm dikdörtgenler pahlı veya yuvarlatılmış çıkar.'], 'lisp_note': 'AutoLISP\'te (command "_.RECTANG" p1 p2) ile iki köşe noktası arasında dikdörtgen çizilir. Ancak kullanıcı daha önce AutoCAD\'de Fillet veya Chamfer değerini değiştirmişse, komut beklenmedik şekilde köşeleri yuvarlatabilir veya kesebilir. Bu nedenle kod içinde (setvar "FILLETRAD" 0.0) gibi değişkenleri kontrol etmek veya sıfırlamak güvenli bir AutoLISP alışkanlığıdır.'},
    {'key': 'POLYGON', 'alias': 'POL', 'category': 'Çizim', 'title': 'POLYGON (POL) — Düzgün Çokgen ve Yıldız Kurulumu', 'summary': '3 ile 1024 kenar arasında, tüm kenarları ve iç açıları eşit, tek parça Polyline yapısında düzgün çokgenler çizer. Eşkenar üçgen, kare, beşgen, sekizgen ve ongen gibi geometrilerin yanı sıra yıldız desenlerinin temel iskeletini kurar.', 'how_it_works': ["POL yazıp Enter'a basın ve kenar sayısını (örneğin 8 veya 10) girin.", 'Merkez seçecekseniz merkez noktasını tıklayın; ardından I (Inscribed in circle — hayali çemberin içinde) veya C (Circumscribed about circle — hayali çemberin dışında) seçip yarıçap girin.', 'Köşeden merkeze ölçü biliniyorsa Inscribed, iki paralel kenar arası (anahtar ağzı) biliniyorsa Circumscribed seçilir; aynı yarıçapta dışa çizilen çokgenin kenarları daha büyük olur.', 'Tek bir kenar uzunluğu biliniyorsa merkez seçmeden önce E (Edge) yazıp kenarın iki ucunu veya uzunluğunu girin.', 'Yıldız çizimlerinde çokgen köşelerini belirli sayıda atlayarak (örneğin 1 veya 2 köşe atlayıp) LINE ile birleştirebilir, taşmaları TRIM veya EXTEND ile temizleyebilirsiniz.'], 'lisp_note': 'AutoLISP\'te (command "_.POLYGON" kenar_sayisi merkez "_I" yaricap) veya "_E" seçeneğiyle çokgenler otomatik çizilir. Yıldız çizimlerinde (polar merkez aci yaricap) ile çokgen köşelerini döngü içinde sırayla bulup (+ i 2) veya (+ i 3) gibi adımlarla birleştirmek, elle köşe sayma hatalarını ortadan kaldırır.'},
    {'key': 'PLINE', 'alias': 'PL', 'category': 'Çizim', 'title': 'PLINE (PL) — Tek Parça Birleşik Çizgi ve Kalınlık', 'summary': 'Ardışık doğru ve yay parçalarını tek bir birleşik nesne (Polyline) halinde çizer. Kapalı sınırların alanını ölçmede, OFFSET ile düzgün paralel sınır oluşturmada ve sonraki düzenleme adımlarında büyük kolaylık sağlar.', 'how_it_works': ["PL yazıp Enter'a basın ve ilk noktayı seçin.", "Ardışık noktaları seçerek ilerleyin; son noktayı geri almak için U, ilk noktaya dönüp şekli kapatmak için C yazıp Enter'a basın.", 'Kalınlık vermek için W (Width) seçeneğine girip başlangıç ve bitiş genişliğini girin; farklı değerler ok ucu benzeri daralan/genişleyen çizgi, aynı değer sabit kalınlık üretir.', 'H (Halfwidth) seçeneği kalınlığı merkezin iki yanına yarı yarıya dağıtır; kalın çizgilerin içinin dolu görünmesi FILL sistem değişkenine bağlıdır.', 'Komut içindeyken yay moduna geçmek için A (Arc), tekrar düz çizgiye dönmek için L (Line) yazabilirsiniz.'], 'lisp_note': 'AutoLISP\'te (command "_.PLINE" p1 p2 p3 "_C") veya tekil noktalarla (command "_.PLINE") çağrısı tek parça sınır oluşturur. Kapalı alan veya sınır çizgisi elde etmek, sonrasında (command "_.OFFSET" ...) veya alan sorgulamaları yaparken tek bir nesne referansı üzerinden ilerlemeyi çok daha düzenli hale getirir.'},
    {'key': 'JOIN', 'alias': 'J', 'category': 'Düzenleme', 'title': 'JOIN (J) — Doğru ve Yayları Tek Parçada Birleştirme', 'summary': 'Aynı doğrultudaki veya uç uca gelen doğru ve yay parçalarını birleştirerek tek bir nesneye veya Polyline yapısına dönüştürür. Parçalı çizilmiş kenarları tek bütün yapmak için pratiktir.', 'how_it_works': ["J yazıp Enter'a basın ve birleştirmek istediğiniz kaynak nesneyi seçin.", "Ardından eklenecek diğer doğru veya yay parçalarını seçip Enter'a basın.", 'Yayları birleştirirken seçme sırası önemlidir; birleştirme yay yönü mantığıyla çalıştığı için sıra değiştiğinde yay yönü farklı çıkabilir.', 'Uç uca temas eden çizgi ve yaylar birleştiğinde tek bir Polyline oluşur; üzerine tıkladığınızda tamamı birlikte seçilir.'], 'lisp_note': 'AutoLISP\'te (command "_.JOIN" secim_kumesi "") ifadesiyle bir seçim kümesindeki uygun parçalar tek bütün haline getirilebilir. Önce parçalı çizgiler üretip ardından JOIN ile birleştirmek, özellikle ara kesişim veya yardımcı referansların kullanıldığı otomasyonlarda temiz geometri sağlar.'},
    {'key': 'PEDIT', 'alias': 'PE', 'category': 'Düzenleme', 'title': 'PEDIT (PE) — Birleşik Çizgi Düzenleme ve Dönüştürme', 'summary': "Polyline nesnelerini düzenlemek veya ayrı doğru/yayları birleştirip Polyline'a çevirmek için kullanılır. Birleşik nesneyi tekrar bağımsız parçalara ayırmak istediğinizde EXPLODE komutu devreye girer.", 'how_it_works': ["PE yazıp Enter'a basın ve düzenlemek istediğiniz çizgi veya Polyline'ı seçin.", "Seçilen nesne Polyline değilse 'Do you want to turn it into one?' sorusu gelir; Enter'a basarak Polyline'a çevirebilirsiniz.", 'J (Join) ile uç uca bağlı diğer nesneleri ekleyin, W (Width) ile tüm parçalara eşit kalınlık verin, Close/Open ile şekli kapatın veya açın.', 'Fit ve Spline köşelere yumuşak eğri uydurur; Decurve eğriyi kaldırıp eski köşeli haline döndürür.'], 'lisp_note': 'AutoLISP\'te (command "_.PEDIT" nesne "_J" secim "" "_X") gibi sıralı seçeneklerle bir nesneyi Polyline\'a çevirip birleştirme veya kalınlık verme işlemleri otomatikleştirilebilir. Komut seçeneklerinin İngilizce/evrensel karşılıklarında alt çizgi ve büyük harf düzenine (_J, _W, _C) dikkat etmek komutun takılmadan çalışmasını sağlar.'},
    {'key': 'ARRAYRECT', 'alias': 'AR', 'category': 'Düzenleme', 'title': 'ARRAYRECT — Dikdörtgensel Izgara ile Çoğaltma', 'summary': 'Seçilen nesne veya blokları satır (X ekseni doğrultusu) ve sütun/kolon (Y ekseni doğrultusu) düzeninde düzenli bir ızgara halinde çoğaltır. Tekil düzenleme gerekiyorsa EXPLODE ile dağıtılır.', 'how_it_works': ["ARRAYRECT (veya AR) yazıp çoğaltılacak nesneleri seçin ve Enter'a basın.", 'Dikdörtgensel dizi (Rectangular) seçildiğinde kolon (dikey sıralar) ve sıra (yatay sıralar) sayılarını ve aralarındaki mesafeyi girin.', 'Oluşan dizi tek bir dizi nesnesi olarak durur; içindeki bir elemanı bağımsız değiştirmek isterseniz EXPLODE komutuyla parçalara ayırın.'], 'lisp_note': 'AutoLISP\'te (command "_.ARRAYRECT" secim "" "_C" kolon_sayisi "_R" sira_sayisi aralik) ile aks, pencere veya delik ızgaraları hızla oluşturulabilir. Dizi oluşturduktan sonra tekil nesne üzerinde işlem yapılacaksa EXPLODE adımını kodda açıkça belirtmek gerekir.'},
    {'key': 'ARRAYPOLAR', 'alias': 'PO', 'category': 'Düzenleme', 'title': 'ARRAYPOLAR — Merkez Etrafında Dairesel Çoğaltma', 'summary': 'Belirlenen bir merkez noktanın etrafında, verilen adet ve toplam açıya göre nesneleri eşit aralıklarla dairesel olarak çoğaltır. Çark dişleri, radyal akslar ve dairesel tekrarlarda çok pratiktir.', 'how_it_works': ["ARRAYPOLAR yazıp çoğaltılacak nesneyi seçin ve Enter'a basın.", 'Dönüş merkez noktasını seçin; ardından eleman sayısını (Items) ve toplam dolgu açısını (Fill angle, varsayılan 360°) belirleyin.', 'Pozitif açı saat ibresinin ters yönünde, negatif açı ise saat yönünde çoğaltma yapar.'], 'lisp_note': 'AutoLISP\'te (command "_.ARRAYPOLAR" secim "" merkez "_I" adet "_F" aci) ile dairesel tekrarlar oluşturulabilir; alternatif olarak döngü içinde (polar merkez aci yaricap) ile kendi nokta/nesne yerleşiminizi adım adım da üretebilirsiniz.'},
    {'key': 'ARRAYPATH', 'alias': 'AP', 'category': 'Düzenleme', 'title': 'ARRAYPATH — Yol Çizgisi Boyunca Çoğaltma', 'summary': 'Seçilen nesneyi düz bir doğru, eğri, yay veya Polyline gibi bir yol çizgisi boyunca sıralı olarak çoğaltır. Eğri duvar/aks boyunca tekrar eden elemanlarda zaman kazandırır.', 'how_it_works': ["ARRAYPATH yazıp çoğaltılacak nesneyi seçin ve Enter'a basın.", 'Yol olarak kullanılacak çizgi veya eğriyi seçin.', 'Aralık (Between) veya adet/bölme seçeneklerini ayarlayın; nesnenin yola göre dönmesini istiyorsanız teğet (Tangent) yönünü kontrol edin.'], 'lisp_note': "AutoLISP'te eğri bir yol boyunca nesne yerleştirmek için ARRAYPATH çağrılabilir veya yol üzerindeki noktalar hesaplanıp her birine INSERT/CIRCLE/LINE komutu uygulanabilir."},
    {'key': 'SELECT', 'alias': 'W / C / F / R', 'category': 'Seçim ve Düzen', 'title': 'Seçme Yöntemleri ve APERTURE — Doğru Nesneyi Seçme', 'summary': "Düzenleme komutlarından önce veya komut içindeki 'Select objects' adımında hangi nesnelerin etkileneceğini belirler. Yanlış çizgiyi silmemek veya budamamak için pencere yönünü ve seçim seçeneklerini doğru bilmek gerekir.", 'how_it_works': ['Tek bir nesneye tıklayarak seçebilirsiniz; hiçbir komut aktif değilken tıkladığınızda mavi tutamaçlar (grip) görünür.', 'Soldan sağa sürüklenen Window (W — düz pencere) yalnızca pencerenin TAM içine giren nesneleri seçer.', 'Sağdan sola sürüklenen Crossing (C — kesikli pencere) pencerenin içine giren ve sınırına değen TÜM nesneleri seçer.', 'All (veya Ctrl+A) çizimdeki her şeyi seçer; görünmeyen veya kilitli olmayan dışarıdaki nesneleri de kapsayabileceği için dikkatli kullanın.', 'Remove (R) yanlışlıkla seçtiğiniz nesneyi seçimden çıkarır; Fence (F) çizgi çekerek üzerinden geçtiği nesneleri seçer; SELECTSIMILAR benzer özellikteki nesneleri toplar.', 'İmleç ortasındaki seçme kutusu boyutunu APERTURE komutuyla ayarlayabilirsiniz.'], 'lisp_note': 'AutoLISP\'te (ssget) fonksiyonu kullanıcıdan etkileşimli seçim almak için, (ssget "_X") ise çizimdeki nesneleri otomatik toplamak için kullanılır. Seçim kümesi boş dönerse (nil) sonraki komutların hata vermemesi için seçim kümesinin varlığını kontrol etmek önemlidir.'},
    {'key': 'ERASE', 'alias': 'E', 'category': 'Seçim ve Düzen', 'title': 'ERASE (E) — Fazlalık ve Hatalı Nesneleri Silme', 'summary': 'Çizimdeki gereksiz, hatalı veya işi bitmiş yardımcı çizgileri silmek için kullanılır. Seçili nesnelerde klavyedeki Delete tuşu da aynı işlevi görür.', 'how_it_works': ["E yazıp Enter'a basın ve silinecek nesneleri seçin.", "Seçimi tamamlamak için tekrar Enter'a basın; nesneler çizimden kaldırılır.", "Yanlışlıkla bir şey silerseniz hemen U yazıp Enter'a basarak geri alabilirsiniz."], 'lisp_note': 'AutoLISP\'te (command "_.ERASE" nesne_veya_kume "") ile geçici yardımcı çizgiler iş bittikten sonra otomatik temizlenebilir. Bu sayede hem çizim ekranı sade kalır hem de sonradan karışıklık çıkmaz.'},
    {'key': 'UNDO', 'alias': 'U', 'category': 'Seçim ve Düzen', 'title': 'UNDO (U) ve REDO — Geri Alma ve İleri Alma', 'summary': 'Yapılan işlemleri sondan başa doğru geri alır; REDO ise geri alınan adımı tekrar ileri getirir. Deneme-yanılma yaparken en güvenli kurtarma adımıdır.', 'how_it_works': ["U yazıp Enter'a bastığınızda en son işlem geri alınır.", 'UNDO komutuna girip adım sayısı veya seçenek belirleyerek birden fazla işlemi de geri alabilirsiniz.', "Fazla geri gittiğinizi fark ederseniz REDO yazıp Enter'a basarak adımları geri getirin."], 'lisp_note': 'AutoLISP\'te uzun bir çizim rutini yazarken (command "_.UNDO" "_Group") ile başlatıp (command "_.UNDO" "_End") ile bitirmek, kullanıcının tek bir U komutuyla tüm kodun ürettiği çizimi topluca geri alabilmesini sağlar.'},
    {'key': 'OFFSET', 'alias': 'O', 'category': 'Mimari Düzenleme', 'title': 'OFFSET (O) — Duvar, Aks ve İç/Dış Sınır Öteleme', 'summary': "Seçilen doğru, yay, çember veya Polyline'ın belirli bir mesafede paralel kopyasını oluşturur. Mimari çizimde duvar kalınlığı verme, aks kaydırma ve iç/dış çerçeve oluşturmada temel komuttur.", 'how_it_works': ["O yazıp Enter'a basın ve öteleme mesafesini sayı olarak girip Enter'a basın.", 'Kopyasını almak istediğiniz çizgiyi veya kapalı şekli tıklayın.', 'Oluşacak yeni çizginin hangi tarafta (sağ/sol, iç/dış, yukarı/aşağı) olacağını göstermek için o tarafta bir noktaya tıklayın.'], 'lisp_note': 'AutoLISP\'te (command "_.OFFSET" mesafe nesne yon_noktasi "") ifadesiyle duvar kalınlığı veya şerit genişliği otomatik ötelenebilir. Kapalı bir Polyline ötelenirken yön noktasının içeride mi dışarıda mı seçildiği sonucu doğrudan belirler.'},
    {'key': 'TRIM', 'alias': 'TR', 'category': 'Mimari Düzenleme', 'title': 'TRIM (TR) — Kesişen Fazlalık Çizgileri Budama', 'summary': 'Başka çizgilerle kesişen fazla kısımları budayarak temizler. Hilal oluşturmada, yıldız desenlerinde, kapı boşluklarında ve kesişen eksenlerde vazgeçilmezdir.', 'how_it_works': ["TR yazıp Enter'a basın; kesişen çizgiler arasında budamak istediğiniz fazla parçaya tıklayın.", "Sınır belirlemek isterseniz önce sınır çizgilerini seçip Enter'a basın, sonra budanacak parçaları seçin.", 'Bir parça budanmıyorsa çizgilerin gerçekten kesişip kesişmediğini veya kapalı bir sınır oluşturup oluşturmadığını kontrol edin.'], 'lisp_note': 'AutoLISP\'te çizgileri taşkın çizip TRIM ile budamak yerine, mümkün olduğunda (inters p1 p2 p3 p4) fonksiyonu ile kesişim noktasını doğrudan hesaplayıp çizgiyi tam boyunda çizmek çok daha hatasızdır; yine de gerekirse (command "_.TRIM" ...) çağrısı da kullanılabilir.'},
    {'key': 'EXTEND', 'alias': 'EX', 'category': 'Mimari Düzenleme', 'title': 'EXTEND (EX) — Çizgiyi Hedef Sınıra Uzatma', 'summary': 'Eksik kalan doğru veya yayları hedef bir çizgiye veya sınıra kadar uzatır. Yıldız çizimlerinde iç yıldız kollarını dış çokgene ulaştırmak için sık kullanılır.', 'how_it_works': ["EX yazıp Enter'a basın ve uzamasını istediğiniz çizgi ucuna tıklayın.", "Hedef sınır seçecekseniz önce sınır nesnesini seçip Enter'a basın, ardından uzayacak çizgi ucunu tıklayın.", 'Çizgi uzamıyorsa doğrultusunun hedef sınıra ulaşıp ulaşmadığını kontrol edin.'], 'lisp_note': "AutoLISP'te hedef doğruya veya kesişime uzanacak bir çizgi üretirken (inters ...) ile kesişim koordinatını bulmak, ara komut sayısını azaltır ve kodun okunurluğunu artırır."},
    {'key': 'FILLET', 'alias': 'F', 'category': 'Mimari Düzenleme', 'title': 'FILLET (F) — Köşe Yuvarlatma ve Keskin Köşe Birleştirme', 'summary': 'İki çizginin birleştiği köşeyi belirlenen yarıçapta bir yayla yuvarlatır. Yarıçap 0 yapıldığında ise ayrık duran iki çizgiyi tam köşede kesiştirerek birleştirir.', 'how_it_works': ["F yazıp Enter'a basın; yuvarlatma yarıçapını ayarlamak için R yazıp yarıçap değerini girin.", 'Köşeyi yuvarlatmadan tam birleştirmek istiyorsanız yarıçapı 0 yapın.', 'Birleşecek birinci ve ikinci çizgiyi seçin.'], 'lisp_note': 'AutoLISP\'te (setvar "FILLETRAD" yaricap) ile yarıçap ayarlanıp (command "_.FILLET" c1 c2) çağrılabilir. Köşe birleştirmelerde yarıçap değerinin kod içinde açıkça verilmesi, önceki çizimlerden kalan sürpriz değerleri engeller.'},
    {'key': 'CHAMFER', 'alias': 'CHA', 'category': 'Mimari Düzenleme', 'title': 'CHAMFER (CHA) — Eğik Pah Kırma', 'summary': 'İki çizginin köşesine verilen mesafe veya açıya göre eğik pah kırar. Keskin köşe yerine eğimli kesim istenen detaylarda kullanılır.', 'how_it_works': ["CHA yazıp Enter'a basın; mesafe vermek için D yazıp birinci ve ikinci pah mesafelerini girin.", 'Açı ile pah kırmak için A seçeneğini kullanabilirsiniz.', 'Pah kırılacak iki çizgiyi seçin.'], 'lisp_note': 'AutoLISP\'te (setvar "CHAMFERA" d1) ve (setvar "CHAMFERB" d2) ayarlandıktan sonra (command "_.CHAMFER" c1 c2) ile eğik pah kırma işlemi otomatik uygulanabilir.'},
    {'key': 'HATCH', 'alias': 'H', 'category': 'Mimari Sunum', 'title': 'HATCH (H) — Kapalı Alan Tarama ve Renklendirme', 'summary': 'Kapalı sınırların içini düz renk (SOLID) veya desen (duvar, beton, zemin, kaplama vb.) ile doldurur. Pafta ve sunumlarda yüzeyleri ayırt etmeyi kolaylaştırır.', 'how_it_works': ["H yazıp Enter'a basın; SOLID veya desen seçip ölçek ve açı ayarlarını yapın.", "Kapalı alanın içine tıklayın veya kapalı sınırı seçip Enter'a basın.", 'Tarama oluşmuyorsa sınırda açık kalan küçük bir boşluk olup olmadığını kontrol edin.'], 'lisp_note': 'AutoLISP\'te (command "_.HATCH" "_P" "SOLID" "" "" sinir "") gibi çağrılarla kapalı sınırlar tarama veya renkle doldurulabilir. Sınırın gerçekten kapalı olması HATCH\'in başarılı çalışması için şarttır.'},
    {'key': 'LAYER', 'alias': 'LA', 'category': 'Mimari Düzen', 'title': 'LAYER (LA) — Katman Düzeni ve Kalem Mantığı', 'summary': 'Duvar, aks, kapı, pencere, ölçü ve tarama gibi farklı çizim öğelerini ayrı katmanlarda toplar. Renk, çizgi tipi ve kalınlık yönetimini tek merkezden düzenler.', 'how_it_works': ["LA yazıp Enter'a basın ve Layer Properties Manager penceresini açın.", 'DUVAR, AKS, KAPI, OLCU gibi anlaşılır katman isimleri oluşturup renk ve çizgi tiplerini tanımlayın.', 'Çizime geçmeden önce çalışacağınız katmanı aktif yapın; gerektiğinde katmanları kapatıp açarak ekranı sadeleştirin.'], 'lisp_note': 'AutoLISP\'te (command "_.LAYER" "_M" "DUVAR" "_C" "7" "" "") ile "DUVAR" katmanı oluşturulup aktif hale getirilebilir. Kod başında gerekli katmanları oluşturmak, üretilen çizimin doğrudan doğru katmanda yer almasını sağlar.'},
    {'key': 'OSNAP', 'alias': 'OS', 'category': 'Mimari Düzen', 'title': 'OSNAP (OS) — Noktalara Hatasız Kenetlenme', 'summary': 'Uç nokta (Endpoint), orta nokta (Midpoint), kesişim (Intersection), merkez (Center), diklik (Perpendicular) ve teğet (Tangent) noktalarına milimetrik tutunmayı sağlar.', 'how_it_works': ["OS yazıp Enter'a basın ve sık kullanacağınız kenetlenme kutularını işaretleyin.", 'Çizim sırasında imleç yaklaştığında çıkan yeşil/sarı kenetlenme işaretini gördüğünüz anda tıklayın.', 'O an kapalı olan özel bir yakalama gerekirse Shift + sağ tık menüsünden tek seferlik seçebilirsiniz.'], 'lisp_note': 'AutoLISP\'te (setq eski_os (getvar "OSMODE")) ile mevcut kenetlenme ayarını saklamak ve kod sonunda (setvar "OSMODE" eski_os) ile geri yüklemek, kullanıcının çalışma düzenini bozmamak için çok iyi bir pratiktir.'},
    {'key': 'BLOCK', 'alias': 'B / I', 'category': 'Mimari Düzen', 'title': 'BLOCK (B) ve INSERT (I) — Tekrarlanan Parçaları Blok Yapma', 'summary': 'Kapı, pencere, mobilya veya standart sembol gibi tekrarlanan nesneleri tek bir blok olarak kaydetmeye (B) ve çizime tekrar tekrar yerleştirmeye (I) yarar.', 'how_it_works': ["B yazıp Enter'a basın; blok adını, taban noktasını (örneğin kapı menteşe köşesi) ve nesneleri seçip blok oluşturun.", 'I yazıp bloğu seçin; yerleştirme noktasını, X/Y ölçeğini ve dönüş açısını girin.'], 'lisp_note': 'AutoLISP\'te (command "_.INSERT" blok_adi nokta olcek_x olcek_y aci) ile tanımlı bloklar istenen koordinat ve açıyla çizime eklenebilir.'},
    {'key': 'DIM', 'alias': 'DLI / DAL', 'category': 'Mimari Sunum', 'title': 'DIMLINEAR (DLI) ve DIMALIGNED (DAL) — Ölçülendirme', 'summary': 'Çizimdeki yatay/düşey veya eğik uzunlukları teknik çizim standardına uygun ölçü çizgisi ve yazısıyla gösterir.', 'how_it_works': ["Yatay veya düşey mesafeler için DLI, eğik çizginin kendi doğrultusundaki gerçek boyu için DAL yazıp Enter'a basın.", 'Ölçülecek iki noktayı seçin ve ölçü çizgisinin duracağı yeri tıklayın.'], 'lisp_note': 'AutoLISP\'te (command "_.DIMLINEAR" p1 p2 konum_noktasi) ile iki nokta arasındaki ölçü otomatik eklenebilir.'},
]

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

  (setq pt_yld (+ a c d_r e f_r))
  (setq c_yld (list pt_yld p_mid 0.0))
  (command "_.CIRCLE" c_yld f_r)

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
      --bg: #CBB691;
      --surface: #DFD0B5;
      --surface-alt: #CBB691;
      --ink: #093C3B;
      --muted: #335857;
      --accent: #093C3B;
      --accent-contrast: #F8F6F0;
      --accent-soft: rgba(9, 60, 59, 0.12);
      --border: rgba(9, 60, 59, 0.24);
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
      transition: background-color 0.25s ease, color 0.25s ease;
    }

    /* Görseller (SVG/IMG/Canvas/Video) temalardan etkilenmez */
    img,
    svg,
    video,
    canvas,
    .no-theme {
      filter: none !important;
      mix-blend-mode: normal !important;
    }

    header.top-bar {
      background: var(--accent);
      color: var(--accent-contrast);
      padding: 28px 24px;
      border-bottom: 4px solid var(--border);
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
    nav.sticky-nav {
      position: sticky;
      top: 0;
      z-index: 30;
      background: var(--surface);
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
      background: var(--bg);
      border: 1px solid var(--border);
      padding: 6px 12px;
      border-radius: 8px;
      font-size: 0.9rem;
      font-weight: 600;
    }
    .nav-links a:hover {
      background: var(--accent);
      color: var(--accent-contrast);
    }
    .font-controls {
      display: inline-flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 6px;
    }
    .font-controls button {
      border: 1px solid var(--border);
      background: var(--bg);
      color: var(--ink);
      border-radius: 6px;
      padding: 5px 10px;
      cursor: pointer;
      font-weight: 700;
    }
    .font-controls button.dark-theme-btn.is-active {
      background: var(--accent);
      color: var(--accent-contrast);
      border-color: var(--accent);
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
      border-bottom: 2px solid var(--border);
      padding-bottom: 8px;
    }
    h3 {
      margin: 18px 0 8px 0;
      font-size: 1.15rem;
      color: var(--ink);
    }
    .grid-2 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 18px;
      align-items: start;
    }
    .diagram-stack {
      display: flex;
      flex-direction: column;
      gap: 18px;
      margin-top: 12px;
    }
    .diagram-frame {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 12px;
    }
    .diagram-img {
      width: 100%;
      max-height: 540px;
      object-fit: contain;
      height: auto;
      display: block;
      margin-top: 8px;
      border-radius: 10px;
    }
    .card {
      background: var(--bg);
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
      background: var(--accent);
      color: var(--accent-contrast);
      padding: 16px;
      border-radius: 10px;
      overflow-x: auto;
      font-size: 0.9rem;
      line-height: 1.55;
    }
    .btn {
      display: inline-block;
      background: var(--accent);
      color: var(--accent-contrast);
      border: 1px solid var(--accent);
      border-radius: 8px;
      padding: 8px 14px;
      font-weight: 600;
      cursor: pointer;
      margin-right: 6px;
      margin-top: 6px;
    }
    .btn.secondary {
      background: var(--bg);
      color: var(--ink);
      border: 1px solid var(--border);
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
      background: var(--surface);
    }
    .badge {
      display: inline-block;
      background: var(--accent-soft);
      color: var(--ink);
      border: 1px solid var(--border);
      font-weight: 700;
      font-size: 0.8rem;
      padding: 3px 9px;
      border-radius: 999px;
      margin-bottom: 6px;
    }
    footer.site-footer {
      background: var(--accent);
      color: var(--accent-contrast);
      text-align: center;
      padding: 24px 16px;
      margin-top: 40px;
      font-weight: 600;
    }

    /* Sanzo Wada Tema Seçici Stilleri */
    .wada-header-row {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 14px;
    }
    .wada-active-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: 999px;
      padding: 5px 12px;
      font-size: 0.88rem;
      font-weight: 600;
    }
    .wada-mini-swatches {
      display: inline-flex;
      border-radius: 4px;
      overflow: hidden;
      border: 1px solid var(--border);
    }
    .wada-mini-swatches span {
      width: 16px;
      height: 16px;
      display: block;
    }
    .wada-filter-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin: 12px 0 16px;
    }
    .wada-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(245px, 1fr));
      gap: 12px;
    }
    .wada-theme-card {
      background: var(--bg);
      color: var(--ink);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px;
      text-align: left;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }
    .wada-theme-card.is-active {
      outline: 2px solid var(--accent);
    }
    .wada-card-swatches {
      display: flex;
      height: 28px;
      border-radius: 6px;
      overflow: hidden;
      border: 1px solid var(--border);
    }
    .wada-card-swatches > div {
      flex: 1;
    }
    .wada-card-code {
      font-size: 0.76rem;
      font-weight: 700;
      color: var(--muted);
    }
    .wada-card-name {
      font-size: 0.88rem;
      font-weight: 600;
      line-height: 1.3;
    }
    .wada-card-hex {
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 0.74rem;
      color: var(--muted);
    }

    .acad-grid-2col {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 16px;
      margin-top: 12px;
    }
    .acad-col-orig, .acad-col-tr {
      border-radius: 10px;
      padding: 14px 16px;
      line-height: 1.65;
      background: var(--surface);
      border: 1px solid var(--border);
    }
    .acad-col-label {
      font-size: 0.78rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      margin-bottom: 6px;
      display: block;
      color: var(--ink);
    }
    .acad-visual-box {
      margin-top: 16px;
      padding: 12px;
      border-radius: 12px;
      background: var(--surface);
      border: 1px solid var(--border);
    }
    .acad-filter-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 16px;
    }
    .acad-filter-btn {
      border: 1px solid var(--border);
      background: var(--bg);
      color: var(--ink);
      padding: 6px 14px;
      border-radius: 999px;
      font-weight: 600;
      cursor: pointer;
    }
    .acad-filter-btn.active {
      background: var(--accent);
      color: var(--accent-contrast);
      border-color: var(--accent);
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
        <a href="#wada-temalar">Temalar</a>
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
        <button type="button" id="dark-theme-toggle" class="dark-theme-btn" onclick="toggleDarkTheme()">Dark Theme</button>
      </div>
    </div>
  </nav>

  <main class="container">
    <section id="wada-temalar" class="block">
      <div class="wada-header-row">
        <h2 style="margin:0;border:none;padding:0;">Tema Seçimi</h2>
        <div class="wada-active-pill">
          <span class="wada-mini-swatches" id="wada-active-swatches"></span>
          <span id="wada-active-label"></span>
        </div>
      </div>
      <p style="margin:0 0 10px;">{{ wada_description }}</p>
      <div>
        <button type="button" class="btn" onclick="applyRandomWadaTheme()">Rastgele Tema (R)</button>
      </div>
      <div class="wada-filter-bar" role="group" aria-label="Renk sayısına göre filtrele">
        <button type="button" class="btn" data-wada-filter="all" onclick="setWadaFilter('all')">Tümü (31)</button>
        <button type="button" class="btn secondary" data-wada-filter="2" onclick="setWadaFilter('2')">2 Renkli (14)</button>
        <button type="button" class="btn secondary" data-wada-filter="3" onclick="setWadaFilter('3')">3 Renkli (10)</button>
        <button type="button" class="btn secondary" data-wada-filter="4" onclick="setWadaFilter('4')">4 Renkli (7)</button>
      </div>
      <div class="wada-grid" id="wada-theme-grid"></div>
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
        kullanıp iskeleti hızlıca oluşturabilirsiniz. Üstelik adımsal ekrandan her aşamanın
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

    <section id="akademik-kaynaklar" class="block">
      <h2>Akademik Kaynaklar (Rölöve, AutoCAD ve AutoLISP)</h2>
      <p>
        Seçilen akademik kaynaklarda <strong>sol sütunda orijinal metin</strong> (İngilizce veya Fransızca),
        <strong>sağ sütunda Türkçe çevirisi</strong> ve altında açıklayıcı şemalar yer alır.
      </p>
      <div id="acad-filter-bar" class="acad-filter-bar"></div>
      <div id="acad-cards-container"></div>
    </section>
  </main>

  <footer class="site-footer">
    Website Belongs to Sezgi Yalçın · Created as a Learning Project
  </footer>

  <script>
    const WADA_THEMES_DATA = {{ wada_themes_json | safe }};
    const COMMANDS_DATA = {{ commands_json | safe }};
    const PRACTICES_DATA = {{ practices_json | safe }};
    const ACADEMIC_SOURCES_DATA = {{ academic_sources_json | safe }};

    const WADA_STORAGE_KEY = "wada_selected_theme_code";
    const DARK_THEME_STORAGE_KEY = "standalone_dark_theme_enabled";

    let activeWadaCode = localStorage.getItem(WADA_STORAGE_KEY) || "094";
    let isDarkThemeActive = localStorage.getItem(DARK_THEME_STORAGE_KEY) === "true";
    let activeWadaFilter = "all";

    let activeCmdKey = COMMANDS_DATA[0].key;
    let activePracticeKey = PRACTICES_DATA[0].key;
    let activeStepIndex = 0;
    let activeAcadTopic = "Tümü";

    function hexToRgb(hex) {
      const clean = hex.replace("#", "");
      return {
        r: parseInt(clean.slice(0, 2), 16),
        g: parseInt(clean.slice(2, 4), 16),
        b: parseInt(clean.slice(4, 6), 16)
      };
    }

    function luminance(hex) {
      const { r, g, b } = hexToRgb(hex);
      const mapChannel = (c) => {
        const s = c / 255;
        return s <= 0.03928 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
      };
      return 0.2126 * mapChannel(r) + 0.7152 * mapChannel(g) + 0.0722 * mapChannel(b);
    }

    function mixHex(hexA, hexB, weight = 0.25) {
      const a = hexToRgb(hexA);
      const b = hexToRgb(hexB);
      const r = Math.round(a.r * (1 - weight) + b.r * weight);
      const g = Math.round(a.g * (1 - weight) + b.g * weight);
      const bl = Math.round(a.b * (1 - weight) + b.b * weight);
      return `#${r.toString(16).padStart(2, "0")}${g.toString(16).padStart(2, "0")}${bl.toString(16).padStart(2, "0")}`.toUpperCase();
    }

    function syncDarkThemeButton() {
      const btn = document.getElementById("dark-theme-toggle");
      if (!btn) return;
      btn.classList.toggle("is-active", isDarkThemeActive);
      btn.textContent = isDarkThemeActive ? "Dark Theme: Açık" : "Dark Theme";
      btn.setAttribute("aria-pressed", String(isDarkThemeActive));
    }

    function applyStandaloneDarkTheme() {
      const root = document.documentElement;
      root.style.setProperty("--bg", "#050505");
      root.style.setProperty("--surface", "#0D0F12");
      root.style.setProperty("--surface-alt", "#14171D");
      root.style.setProperty("--ink", "#F5F3EE");
      root.style.setProperty("--muted", "#C4C9D4");
      root.style.setProperty("--accent", "#A8DADC");
      root.style.setProperty("--accent-contrast", "#050505");
      root.style.setProperty("--accent-soft", "rgba(168, 220, 222, 0.14)");
      root.style.setProperty("--border", "rgba(245, 243, 238, 0.18)");
      syncDarkThemeButton();
    }

    function toggleDarkTheme() {
      isDarkThemeActive = !isDarkThemeActive;
      localStorage.setItem(DARK_THEME_STORAGE_KEY, String(isDarkThemeActive));
      if (isDarkThemeActive) {
        applyStandaloneDarkTheme();
      } else {
        applyWadaTheme(activeWadaCode, { keepDarkTheme: false });
      }
    }

    function applyWadaTheme(code, options = {}) {
      const theme = WADA_THEMES_DATA.find((t) => t.code === code) || WADA_THEMES_DATA[0];
      activeWadaCode = theme.code;
      localStorage.setItem(WADA_STORAGE_KEY, activeWadaCode);

      if (!options.keepDarkTheme && isDarkThemeActive) {
        isDarkThemeActive = false;
        localStorage.setItem(DARK_THEME_STORAGE_KEY, "false");
      }

      document.getElementById("wada-active-label").textContent = `#${theme.code} — ${theme.name}`;
      document.getElementById("wada-active-swatches").innerHTML = theme.colors
        .map((hex) => `<span style="background-color:${hex}" title="${hex}"></span>`)
        .join("");

      if (isDarkThemeActive) {
        applyStandaloneDarkTheme();
        renderWadaGrid();
        return;
      }

      const byLumDesc = [...theme.colors].sort((a, b) => luminance(b) - luminance(a));
      const byLumAsc = [...theme.colors].sort((a, b) => luminance(a) - luminance(b));

      const bg = byLumDesc[0];
      const ink = byLumAsc[0];
      const accent = theme.colors[1] || byLumAsc[1] || ink;

      const isLightBg = luminance(bg) > 0.45;
      const surface = isLightBg ? mixHex(bg, "#FFFFFF", 0.28) : mixHex(bg, "#FFFFFF", 0.12);
      const surfaceAlt = isLightBg ? mixHex(bg, "#000000", 0.05) : mixHex(bg, "#FFFFFF", 0.06);
      const muted = isLightBg ? mixHex(ink, bg, 0.35) : mixHex(ink, bg, 0.45);
      const accentContrast = luminance(accent) > 0.4 ? "#141414" : "#F8F8F6";
      const accentSoft = isLightBg ? "rgba(20, 20, 20, 0.08)" : "rgba(248, 248, 246, 0.12)";
      const border = isLightBg ? "rgba(20, 20, 20, 0.2)" : "rgba(248, 248, 246, 0.24)";

      const root = document.documentElement;
      root.style.setProperty("--bg", bg);
      root.style.setProperty("--surface", surface);
      root.style.setProperty("--surface-alt", surfaceAlt);
      root.style.setProperty("--ink", ink);
      root.style.setProperty("--muted", muted);
      root.style.setProperty("--accent", accent);
      root.style.setProperty("--accent-contrast", accentContrast);
      root.style.setProperty("--accent-soft", accentSoft);
      root.style.setProperty("--border", border);

      syncDarkThemeButton();
      renderWadaGrid();
    }

    function setWadaFilter(filterVal) {
      activeWadaFilter = filterVal;
      document.querySelectorAll("[data-wada-filter]").forEach((btn) => {
        const isCurrent = btn.dataset.wadaFilter === filterVal;
        btn.className = isCurrent ? "btn" : "btn secondary";
      });
      renderWadaGrid();
    }

    function renderWadaGrid() {
      const grid = document.getElementById("wada-theme-grid");
      if (!grid) return;

      const items =
        activeWadaFilter === "all"
          ? WADA_THEMES_DATA
          : WADA_THEMES_DATA.filter((t) => t.count === Number(activeWadaFilter));

      grid.innerHTML = items
        .map((theme) => {
          const activeClass = !isDarkThemeActive && theme.code === activeWadaCode ? "is-active" : "";
          const swatches = theme.colors
            .map((hex) => `<div style="background-color:${hex}"></div>`)
            .join("");

          return `
            <button type="button" class="wada-theme-card ${activeClass}" onclick="applyWadaTheme('${theme.code}')">
              <div class="wada-card-swatches">${swatches}</div>
              <div class="wada-card-code">#${theme.code} · ${theme.count} RENK</div>
              <div class="wada-card-name">${theme.name}</div>
              <div class="wada-card-hex">${theme.colors.join(" · ")}</div>
            </button>
          `;
        })
        .join("");
    }

    function applyRandomWadaTheme() {
      const pool = WADA_THEMES_DATA.filter((t) => t.code !== activeWadaCode);
      const next = pool[Math.floor(Math.random() * pool.length)] || WADA_THEMES_DATA[0];
      applyWadaTheme(next.code);
    }

    document.addEventListener("keydown", (e) => {
      const tag = document.activeElement ? document.activeElement.tagName : "";
      if (tag === "INPUT" || tag === "TEXTAREA") return;
      if (e.key === "r" || e.key === "R") {
        applyRandomWadaTheme();
      }
    });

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
        <div class="diagram-stack">
          <div class="diagram-frame">
            <strong>AutoCAD Komut Görseli</strong>
            <img class="no-theme diagram-img" src="/diagram/cmd/${cmd.key.toLowerCase()}.svg" alt="${cmd.key} görseli" />
          </div>
          <div class="diagram-frame">
            <strong>AutoLISP Görseli (${cmd.key})</strong>
            <img class="no-theme diagram-img" src="/diagram/lisp/${cmd.key.toLowerCase()}.svg" alt="${cmd.key} AutoLISP görseli" />
          </div>
        </div>
        <div style="margin-top:18px;">
          <strong>Adım adım nasıl kullanılır?</strong>
          <ol>${stepsHtml}</ol>
          <div style="margin-top:14px;padding:12px;background:var(--surface);border:1px solid var(--border);border-radius:10px;">
            <strong>AutoLISP Nasıl Çalışır? (Kapsamlı Anlatım)</strong>
            <p style="margin-top:6px;margin-bottom:0;">${cmd.lisp_note}</p>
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

        <div class="diagram-frame" style="margin-top:14px;">
          <strong>Görsel Adım Ekranı (Adım ${activeStepIndex + 1} / 4)</strong>
          <img class="no-theme diagram-img" src="/diagram/practice/${p.key}/step/${activeStepIndex + 1}.svg" alt="${p.key} adım ${activeStepIndex + 1}" />
          <div style="margin-top:8px;">
            <button type="button" class="btn secondary" onclick="changeStep(-1)">Önceki Adım</button>
            <button type="button" class="btn" onclick="changeStep(1)">Sonraki Adım</button>
          </div>
        </div>

        <div style="margin-top:18px;">
          <strong>1. Seçenek: Sadece AutoCAD ile Elle Adım Adım</strong>
          <ol>${manualHtml}</ol>
        </div>

        <div style="margin-top:16px;">
          <strong>2. Seçenek: Hazır Kod (AutoLISP) ile İskelet Kurulumu</strong>
          <pre><code>${p.lisp_code}</code></pre>
          <button type="button" class="btn" onclick="copyLispCode()">Hazır Kodu Kopyala</button>
          <span id="copy-status" style="margin-left:8px;font-weight:600;"></span>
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

      const topics = ["Tümü", ...Array.from(new Set(ACADEMIC_SOURCES_DATA.map((item) => item.topic)))];
      filterBar.innerHTML = topics.map((tp) => {
        const cls = tp === activeAcadTopic ? "acad-filter-btn active" : "acad-filter-btn";
        return `<button type="button" class="${cls}" data-acad-topic="${encodeURIComponent(tp)}" onclick="selectAcadTopic(decodeURIComponent(this.dataset.acadTopic))">${tp}</button>`;
      }).join("");

      const items = activeAcadTopic === "Tümü"
        ? ACADEMIC_SOURCES_DATA
        : ACADEMIC_SOURCES_DATA.filter((item) => item.topic === activeAcadTopic);

      container.innerHTML = items.map((src) => `
        <article class="card" style="margin-bottom:20px;">
          <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;">
            <span class="badge">${src.topic}</span>
            <span style="font-size:0.85rem;color:var(--muted);">${src.lang_label}</span>
          </div>
          <h3 style="margin:10px 0 4px;">${src.title}</h3>
          <p style="margin:0 0 6px;font-size:0.9rem;color:var(--muted);"><strong>Kaynak:</strong> ${src.institution}</p>
          <p style="margin:0 0 10px;font-size:0.85rem;color:var(--muted);">${src.open_access_note}</p>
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
          <p style="margin:10px 0 0;font-size:0.86rem;color:var(--muted);"><strong>Terim Notu:</strong> ${src.term_note}</p>
          <div class="acad-visual-box">
            <img class="no-theme diagram-img" src="/diagram/academic/${src.id}.svg" alt="${src.title}" />
          </div>
        </article>
      `).join("");
    }

    function selectAcadTopic(tp) {
      activeAcadTopic = tp;
      renderAcademicSources();
    }

    applyWadaTheme(activeWadaCode, { keepDarkTheme: isDarkThemeActive });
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
        wada_description=WADA_DESCRIPTION,
        wada_themes_json=json.dumps(WADA_THEMES, ensure_ascii=False),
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
