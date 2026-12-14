# -*- coding: utf-8 -*-
"""Ortak Bilgi Havuzu (52 AutoCAD Komutu, AutoLISP, Uygulamalar, Sözlük, Alternatifler, Akademik Kaynaklar ve Sanzo Wada Temaları)."""

COMMANDS = [{'index': 1,
  'key': 'LINE',
  'alias': 'L',
  'category': 'Çizim Temelleri',
  'title': 'Doğru Parçası Çizme',
  'summary': 'İki nokta veya açı ve uzunluk girerek ardışık düz çizgi segmentleri oluşturur.',
  'how_it_works': "1. Komut satırına L yazıp Enter'a bas.\n"
                  '2. Başlangıç noktasını seç.\n'
                  '3. @uzunluk<açı (ör. @150<0) veya ortogonal açıkken sayı girerek bitiş '
                  'noktasını belirle.\n'
                  '4. Çizimden çıkmak için Enter veya Esc tuşuna bas.',
  'lisp_note': '(command "_.line" p1 p2 "") ile iki nokta arasında doğrudan çizgi üretilebilir.',
  'pitfall': 'Sık Hata: Dikey/yatay çizgilerin hafif eğik çıkması.\n'
             'Neden: ORTHO (F8) veya Polar Tracking kapalıyken fareyle rastgele nokta seçilmesi.\n'
             "Çözüm: F8 ile Ortho'yu aç veya @100<90 gibi kesin koordinat/açı yaz."},
 {'index': 2,
  'key': 'CIRCLE',
  'alias': 'C',
  'category': 'Çizim Temelleri',
  'title': 'Daire Çizme',
  'summary': 'Merkez ve yarıçap/çap veya geometrik referans noktalarına göre tam daire çizer.',
  'how_it_works': "1. C yazıp Enter'a bas.\n"
                  '2. Merkez noktasını tıkla veya koordinat gir.\n'
                  "3. Yarıçap değerini yaz (çap gireceksen D yazıp Enter'a bas ve çapı gir).",
  'lisp_note': '(command "_.circle" center rad) ifadesi merkez ve yarıçap ile daire çizer.',
  'pitfall': 'Sık Hata: Yarıçap yerine çap girmek veya tam tersi.\n'
             'Neden: Komut satırındaki varsayılan Radius istemine dikkat edilmemesi.\n'
             'Çözüm: Komut satırındaki [3P/2P/Ttr (tan tan radius)] seçeneklerini kontrol et.'},
 {'index': 3,
  'key': 'ARC',
  'alias': 'A',
  'category': 'Çizim Temelleri',
  'title': 'Yay Çizme',
  'summary': 'Başlangıç, merkez, bitiş, açı veya teğet koşullarına göre dairesel yay oluşturur.',
  'how_it_works': "1. A yazıp Enter'a bas.\n"
                  '2. Başlangıç noktasını seç.\n'
                  '3. Ara/merkez ve bitiş noktalarını veya Enter ile son çizgiye teğet devam '
                  'modunu kullan.',
  'lisp_note': '(command "_.arc" p1 p2 p3) üç nokta üzerinden yay üretir.',
  'pitfall': 'Sık Hata: Yayın ters yönde kıvrılması.\n'
             "Neden: AutoCAD'de açı ve yay yönünün varsayılan olarak saat yönünün tersine (CCW) "
             'ilerlemesi.\n'
             'Çözüm: Nokta sırasını tersine çevir veya Draw > Arc alt seçeneklerinden '
             'Center/Start/End seç.'},
 {'index': 4,
  'key': 'ELLIPSE',
  'alias': 'EL',
  'category': 'Çizim Temelleri',
  'title': 'Elips ve Eliptik Yay Çizme',
  'summary': 'Büyük ve küçük eksen uçları veya merkez + iki eksen yarıçapı ile elips çizer.',
  'how_it_works': "1. EL yazıp Enter'a bas.\n"
                  '2. İlk eksen uç noktasını seç.\n'
                  '3. Diğer eksen uç noktasını ve ardından diğer eksen mesafesini gir.',
  'lisp_note': '(command "_.ellipse" p1 p2 dist) eksen uçları ve ikinci eksen uzaklığıyla elips '
               'oluşturur.',
  'pitfall': 'Sık Hata: İkinci mesafenin eksen uzunluğu sanılıp iki kat büyük girilmesi.\n'
             'Neden: Komutun ikinci adımda merkezden uzaklığı (yarı eksen) istemesi.\n'
             'Çözüm: Merkezden dış kenara olan mesafeyi gir veya Center seçeneğini kullan.'},
 {'index': 5,
  'key': 'RECTANGLE',
  'alias': 'REC',
  'category': 'Çizim Temelleri',
  'title': 'Dikdörtgen Çizme',
  'summary': 'Karşılıklı iki köşe veya genişlik-yükseklik değerleriyle tek parça (polyline) '
             'dikdörtgen üretir.',
  'how_it_works': "1. REC yazıp Enter'a bas.\n"
                  '2. İlk köşeyi seç.\n'
                  '3. @genişlik,yükseklik (ör. @225,150) yaz veya Dimensions (D) seçeneğini '
                  'kullan.',
  'lisp_note': '(command "_.rectang" p1 p2) iki köşe noktasıyla kapalı dikdörtgen çizer.',
  'pitfall': 'Sık Hata: Dikdörtgenin beklenenden çok küçük veya çok büyük görünmesi.\n'
             'Neden: Çizim birimi (mm/cm/m) ile girilen değerin uyuşmaması veya ekrana uzak/yakın '
             'olunması.\n'
             'Çözüm: Ölçü birimini kontrol et ve Z -> E (Zoom Extents) yap.'},
 {'index': 6,
  'key': 'POLYGON',
  'alias': 'POL',
  'category': 'Çizim Temelleri',
  'title': 'Düzgün Çokgen Çizme',
  'summary': 'Kenar sayısı belirlenen eşkenar ve eş açılı çokgeni iç teğet (Inscribed) veya dış '
             'teğet (Circumscribed) çizer.',
  'how_it_works': "1. POL yazıp Enter'a bas.\n"
                  '2. Kenar sayısını (ör. 8 veya 10) gir.\n'
                  '3. Merkez noktasını seç.\n'
                  '4. I (Inscribed) veya C (Circumscribed) seçip yarıçapı yaz.',
  'lisp_note': '(command "_.polygon" n center "I" r) çokgen oluşturur.',
  'pitfall': 'Sık Hata: Yıldız veya çokgen yarıçapının daire teğetinde kayması.\n'
             'Neden: Inscribed (köşeler çemberde) ile Circumscribed (kenar ortaları çemberde) '
             'farkının karıştırılması.\n'
             'Çözüm: Referans dairesi çizip I veya C modunu amacına göre seç.'},
 {'index': 7,
  'key': 'PLINE',
  'alias': 'PL',
  'category': 'Çoklu Çizgi ve Birleştirme',
  'title': 'Çoklu Çizgi (Polyline) Çizme',
  'summary': 'Düz segment ve yayları tek bir bağlı nesnede birleştirir; genişlik (Width) ve '
             'alan/uzunluk bilgisi sunar.',
  'how_it_works': "1. PL yazıp Enter'a bas.\n"
                  '2. Başlangıç noktasını seç.\n'
                  '3. İstersen W (Width) ile başlangıç/bitiş kalınlığı ver, noktaları sırayla gir '
                  've C (Close) ile kapat.',
  'lisp_note': '(command "_.pline" p1 "w" 0 0 p2 p3 "c") kapalı polyline üretir.',
  'pitfall': 'Sık Hata: Kalınlığın çizim bittikten sonra da kalıcı olması.\n'
             "Neden: PLINE içinde Width değiştirildikten sonra 0'a sıfırlanmaması.\n"
             'Çözüm: Komut içinde W -> 0 -> 0 yaparak kalınlığı varsayılan sıfıra döndür.'},
 {'index': 8,
  'key': 'JOIN',
  'alias': 'J',
  'category': 'Çoklu Çizgi ve Birleştirme',
  'title': 'Nesneleri Birleştirme',
  'summary': 'Uç uca gelen veya hizalı çizgi, yay, polyline ve spline nesnelerini tek nesneye '
             'dönüştürür.',
  'how_it_works': "1. J yazıp Enter'a bas.\n"
                  '2. Birleştirilecek kaynak nesneyi seç.\n'
                  "3. Eklenecek diğer nesneleri seçip Enter'a bas.",
  'lisp_note': '(command "_.join" ss "") seçim kümesindeki uyumlu nesneleri birleştirir.',
  'pitfall': 'Sık Hata: Nesnelerin birleşmemesi.\n'
             'Neden: Uç noktalar arasında boşluk olması, farklı Z kotlarında bulunmaları veya '
             'geometrinin uyumsuz olması.\n'
             'Çözüm: OSNAP ile Endpoint yakala ve nesnelerin aynı düzlemde (Z=0) olduğundan emin '
             'ol.'},
 {'index': 9,
  'key': 'PEDIT',
  'alias': 'PE',
  'category': 'Çoklu Çizgi ve Birleştirme',
  'title': 'Polyline Düzenleme',
  'summary': 'Polyline nesnelerini açma/kapama, kalınlık verme, tepe noktası (vertex) düzenleme ve '
             'spline/fit yumuşatma işlemlerini yapar.',
  'how_it_works': "1. PE yazıp Enter'a bas.\n"
                  "2. Polyline (veya çizgi/yay) seç; çizgiyse 'Do you want to turn it into one?' "
                  'sorusuna Y de.\n'
                  '3. Join, Width, Close veya Edit vertex seçeneklerinden birini kullan.',
  'lisp_note': '(command "_.pedit" ent "j" ss "" "x") nesneyi düzenleyip çıkar.',
  'pitfall': 'Sık Hata: Vertex düzenlerken hangi köşenin seçili olduğunun karıştırılması.\n'
             "Neden: Aktif köşede 'x' işaretinin gözden kaçması.\n"
             'Çözüm: Next (N) ile işareti hedef köşeye taşı ve Move/Insert/Straighten ile '
             'düzenle.'},
 {'index': 10,
  'key': 'ARRAYRECT',
  'alias': 'ARRAYRECT',
  'category': 'Dizi ve Çoğaltma',
  'title': 'Dikdörtgensel Dizi',
  'summary': 'Nesneleri satır, sütun ve istenirse seviye (katman/yükseklik) aralıklarıyla ızgara '
             'düzeninde çoğaltır.',
  'how_it_works': "1. ARRAYRECT yazıp Enter'a bas.\n"
                  "2. Çoğaltılacak nesneleri seçip Enter'a bas.\n"
                  '3. Bağlamsal şeritten veya komut satırından Columns, Rows ve aralık '
                  'mesafelerini gir.',
  'lisp_note': '(command "_.arrayrect" ss "" "col" 4 "row" 3)',
  'pitfall': 'Sık Hata: Aralık girerken toplam mesafe ile merkezler arası mesafenin '
             'karıştırılması.\n'
             'Neden: Dizi ayarlarında toplam uzunluk (Total) yerine aralık (Spacing) mantığının '
             'gözden kaçması.\n'
             'Çözüm: Komut satırındaki Count ve Spacing/Total seçeneklerini netleştir.'},
 {'index': 11,
  'key': 'ARRAYPOLAR',
  'alias': 'ARRAYPOLAR',
  'category': 'Dizi ve Çoğaltma',
  'title': 'Dairesel (Polar) Dizi',
  'summary': 'Nesneleri bir merkez nokta etrafında belirli adet ve açı aralığıyla dairesel olarak '
             'çoğaltır.',
  'how_it_works': "1. ARRAYPOLAR yazıp Enter'a bas.\n"
                  "2. Çoğaltılacak nesneleri seçip Enter'a bas.\n"
                  '3. Dönme merkezini seç.\n'
                  '4. Items (adet) ve Fill angle / Between açısını belirle.',
  'lisp_note': '(command "_.arraypolar" ss "" center "i" 8 "a" 360)',
  'pitfall': 'Sık Hata: Kopyaların merkez etrafında kendi ekseninde dönmemesi veya yanlış '
             'dönmesi.\n'
             'Neden: Rotate items ayarının kapalı olması veya açı işaretinin ters verilmesi.\n'
             'Çözüm: Rotate Items seçeneğini aktif tut ve açıyı kontrol et.'},
 {'index': 12,
  'key': 'ARRAYPATH',
  'alias': 'ARRAYPATH',
  'category': 'Dizi ve Çoğaltma',
  'title': 'Yol Boyunca Dizi',
  'summary': 'Nesneleri çizgi, yay, polyline veya spline gibi bir yol eğrisi boyunca eşit ya da '
             'belirli aralıklarla sıralar.',
  'how_it_works': "1. ARRAYPATH yazıp Enter'a bas.\n"
                  "2. Çoğaltılacak nesneleri seçip Enter'a bas.\n"
                  '3. Rehber yol eğrisini seç.\n'
                  '4. Aralık mesafesini ve hizalama/yön seçeneklerini ayarla.',
  'lisp_note': '(command "_.arraypath" ss "" path_ent)',
  'pitfall': 'Sık Hata: Nesnelerin yol eğrisine dik veya teğet oturmaması.\n'
             'Neden: Path alignment/tangent ayarının veya baz noktasının yol ile ilişkisinin '
             'kontrol edilmemesi.\n'
             'Çözüm: Tangent to path seçeneğini kontrol et ve yol eğrisini temiz/tek parça tut.'},
 {'index': 13,
  'key': 'SELECT',
  'alias': 'SE',
  'category': 'Seçim, Silme ve Geri Alma',
  'title': 'Nesne Seçim Kümesi Oluşturma',
  'summary': 'Düzenleme komutlarından önce veya bağımsız olarak nesneleri pencere, kesme penceresi '
             'veya filtrelerle seçer.',
  'how_it_works': "1. SELECT yazıp Enter'a bas.\n"
                  '2. Nesnelere tıkla, soldan sağa (tam kapsayan pencere) veya sağdan sola (kesen '
                  'pencere) sürükle.\n'
                  "3. Seçimi onaylamak için Enter'a bas.",
  'lisp_note': '(ssget "_X") veya (ssget) ile LISP içinde seçim seti oluşturulabilir.',
  'pitfall': 'Sık Hata: Pencere seçiminde istenmeyen nesnelerin de seçilmesi.\n'
             'Neden: Sağdan sola sürüklemenin (Crossing) değen her şeyi, soldan sağa sürüklemenin '
             '(Window) yalnızca tamamen içine girenleri seçmesi.\n'
             'Çözüm: Kesin seçim için soldan sağa pencere veya Shift+tık ile seçimden çıkarma '
             'kullan.'},
 {'index': 14,
  'key': 'ERASE',
  'alias': 'E',
  'category': 'Seçim, Silme ve Geri Alma',
  'title': 'Nesne Silme',
  'summary': 'Çizim alanındaki seçili nesneleri kalıcı olarak kaldırır.',
  'how_it_works': "1. E yazıp Enter'a bas (veya önce nesneleri seçip Delete'e bas).\n"
                  '2. Silinecek nesneleri seç.\n'
                  "3. Enter'a basarak silme işlemini tamamla.",
  'lisp_note': '(command "_.erase" ss "") seçili nesneleri çizimden siler.',
  'pitfall': 'Sık Hata: Yanlışlıkla önemli bir çizgi veya blok parçasının silinmesi.\n'
             'Neden: Kesişen seçim penceresinde arka plandaki nesnelerin fark edilmemesi.\n'
             "Çözüm: Hemen U (Undo) yazıp Enter'a basarak silmeyi geri al."},
 {'index': 15,
  'key': 'UNDO',
  'alias': 'U',
  'category': 'Seçim, Silme ve Geri Alma',
  'title': 'İşlemleri Geri Alma',
  'summary': 'Önceki komutları veya belirlenen adım sayısını geriye alarak çizimi önceki durumuna '
             'döndürür.',
  'how_it_works': "1. Tek adımı geri almak için U yazıp Enter'a bas (veya Ctrl+Z kullan).\n"
                  '2. Birden fazla adımı geri almak için UNDO yazıp sayı gir veya Back/Mark '
                  'seçeneklerini kullan.',
  'lisp_note': '(command "_.undo" 1) tek adımı geri alır.',
  'pitfall': 'Sık Hata: UNDO komutunun sınırlanmış veya blok/grup içinde beklenmedik davranması.\n'
             'Neden: UNDO Control ayarının kısıtlı olması veya komut grubu (Begin/End) içinde '
             'kalınması.\n'
             'Çözüm: UNDO -> All veya Control -> All seçeneğini kontrol et.'},
 {'index': 16,
  'key': 'OFFSET',
  'alias': 'O',
  'category': 'Düzenleme ve Kesme',
  'title': 'Paralel / Eşmerkezli Kopyalama (Offset)',
  'summary': 'Çizgi, daire, yay veya polyline nesnelerini belirli bir mesafede paralel ya da '
             'eşmerkezli olarak kopyalar.',
  'how_it_works': "1. O yazıp Enter'a bas.\n"
                  '2. Offset mesafesini yaz (veya T -> Through ile nokta seç).\n'
                  "3. Kaynak nesneye ve kopyalanacak tarafa tıkla; çıkmak için Enter'a bas.",
  'lisp_note': '(command "_.offset" dist ent pt "") paralel/eşmerkezli kopya üretir.',
  'pitfall': 'Sık Hata: Küçük mesafelerde (ör. 1-2 mm) offsetin içeri doğru kendi üzerine '
             'katlanması.\n'
             'Neden: Offset mesafesinin eğrilik yarıçapından büyük olması veya kırık köşelerde '
             'segmentlerin kısalması.\n'
             'Çözüm: Mesafeyi kontrol et ve gerekiyorsa oluşan küçük taşmaları TRIM ile temizle.'},
 {'index': 17,
  'key': 'TRIM',
  'alias': 'TR',
  'category': 'Düzenleme ve Kesme',
  'title': 'Fazlalık / Kesişen Kısımları Budama',
  'summary': 'Diğer nesnelerle kesişen veya sınır oluşturan çizgi, yay, daire ve polyline '
             'parçalarını keser.',
  'how_it_works': "1. TR yazıp Enter'a bas.\n"
                  '2. Budamak istediğin parçalara doğrudan tıkla veya sürükleyerek kes (veya önce '
                  'sınır nesneleri seç).\n'
                  '3. Bitince Enter veya Esc ile çık.',
  'lisp_note': '(command "_.trim" "" ent pt "") seçili noktadaki parçayı budar.',
  'pitfall': 'Sık Hata: Budanmak istenen çizginin hiç kesilmemesi veya tamamının silinmesi.\n'
             'Neden: Sınır nesneyle gerçek kesişimin bulunmaması veya nesnenin '
             'blok/hatched/kilitle kapalı olması.\n'
             'Çözüm: Kesişimi EXTEND ile tamamla veya nesnenin katmanının kilitli olmadığını '
             'kontrol et.'},
 {'index': 18,
  'key': 'EXTEND',
  'alias': 'EX',
  'category': 'Düzenleme ve Kesme',
  'title': 'Çizgi ve Nesneleri Sınır Nesneye Uzatma',
  'summary': 'Çizgi, yay veya açık polyline uçlarını hedef sınır nesneye kadar uzatır.',
  'how_it_works': "1. EX yazıp Enter'a bas.\n"
                  '2. Uzatmak istediğin nesnenin sınır tarafındaki ucuna tıkla (veya Shift '
                  'basılıyken TRIM davranışı kullan).\n'
                  '3. Bitince Enter ile çık.',
  'lisp_note': '(command "_.extend" "" ent pt "") nesneyi sınır nesneye uzatır.',
  'pitfall': 'Sık Hata: Nesnenin uzamaması.\n'
             'Neden: Uzantı doğrultusunun hedef sınır nesneyle kesişmemesi veya sınırın farklı '
             'düzlemde olması.\n'
             'Çözüm: Nesnenin doğru ucundan seç ve hedef sınırın uzantı hattında olduğundan emin '
             'ol.'},
 {'index': 19,
  'key': 'FILLET',
  'alias': 'F',
  'category': 'Düzenleme ve Kesme',
  'title': 'Köşe Yuvarlatma (Radius = 0 ile Keskin Köşe)',
  'summary': 'İki çizgi, yay veya polyline segmentini belirli bir yarıçapta yayla yuvarlatır; '
             'yarıçap 0 iken keskin köşede birleştirir.',
  'how_it_works': "1. F yazıp Enter'a bas.\n"
                  '2. Yarıçap değiştirmek için R yazıp yarıçap değerini gir (ör. 0 veya 10).\n'
                  '3. İlk ve ikinci çizgiyi seç (birden fazla köşe için Multiple / M kullan).',
  'lisp_note': '(command "_.fillet" e1 e2) ayarlı yarıçapla köşeyi yuvarlatır.',
  'pitfall': 'Sık Hata: İki çizginin birleşmemesi veya beklenmeyen yay oluşması.\n'
             'Neden: Mevcut FILLET RADIUS değerinin sıfırdan farklı kalması veya çizgilerin '
             'paralel olması.\n'
             'Çözüm: F -> R -> 0 yap veya istenen yarıçapı açıkça gir.'},
 {'index': 20,
  'key': 'CHAMFER',
  'alias': 'CHA',
  'category': 'Düzenleme ve Kesme',
  'title': 'Köşe Pah Kırma',
  'summary': 'İki çizgi veya polyline kenarını mesafe (Distance) veya mesafe-açı (Angle) '
             'değerleriyle eğimli düz çizgiyle pahlar.',
  'how_it_works': "1. CHA yazıp Enter'a bas.\n"
                  '2. D (Distance) yazıp birinci ve ikinci pah mesafelerini gir (veya A ile mesafe '
                  've açı gir).\n'
                  '3. Pahlanacak iki kenarı seç.',
  'lisp_note': '(command "_.chamfer" e1 e2) ayarlı mesafe/açıyla pah kırar.',
  'pitfall': 'Sık Hata: Pah mesafelerinin yanlış kenarlara uygulanması.\n'
             'Neden: Birinci ve ikinci çizgi seçme sırasının mesafe sırasıyla karıştırılması.\n'
             'Çözüm: İlk seçilen kenara 1. mesafe, ikinci seçilene 2. mesafe uygulandığını dikkate '
             'al.'},
 {'index': 21,
  'key': 'HATCH',
  'alias': 'H',
  'category': 'Tarama, Katman ve Yakalama',
  'title': 'Alan Tarama ve Dolgu',
  'summary': 'Kapalı sınırlar içine desenli tarama, düz renk (Solid) veya gradyan dolgu '
             'yerleştirir.',
  'how_it_works': "1. H yazıp Enter'a bas.\n"
                  '2. Deseni (ör. ANSI31, SOLID), ölçeği (Scale) ve açıyı seç.\n'
                  '3. Kapalı alanın içine tıkla veya Select boundary objects ile sınır nesneyi '
                  'seç.',
  'lisp_note': '(command "_.bhatch" "p" "ansi31" scale angle pt "") tarama üretir.',
  'pitfall': 'Sık Hata: Taramanın hiç oluşmaması veya tüm çizimi kaplaması.\n'
             "Neden: Sınırda 1-2 mm'lik açık boşluk (gap) bulunması veya tarama ölçeğinin çok "
             'küçük/büyük olması.\n'
             'Çözüm: Sınırları kapat, Gap tolerance ayarla ve Scale değerini çizim birimine göre '
             'düzenle.'},
 {'index': 22,
  'key': 'LAYER',
  'alias': 'LA',
  'category': 'Tarama, Katman ve Yakalama',
  'title': 'Katman Yönetimi',
  'summary': 'Çizim elemanlarını renk, çizgi tipi (Linetype), çizgi kalınlığı (Lineweight), '
             'görünürlük ve yazdırma özelliklerine göre katmanlara ayırır.',
  'how_it_works': "1. LA yazıp Enter'a basarak Layer Properties Manager'ı aç.\n"
                  '2. Yeni katman oluştur, adını yaz, renk ve çizgi tipini ata.\n'
                  '3. Kullanmak istediğin katmana çift tıklayarak aktif (current) yap.',
  'lisp_note': '(command "_.layer" "m" "DUVAR" "c" "7" "" "") yeni katman açıp aktif yapar.',
  'pitfall': 'Sık Hata: Yeni çizilen nesnelerin yanlış katmanda oluşması.\n'
             'Neden: Çizime başlamadan önce aktif katmanın (Current Layer) kontrol edilmemesi.\n'
             'Çözüm: Katmanları baştan kur (DUVAR, Eksen, Ölçü, Tarama vb.) ve çizim sırasında '
             'aktif katmanı izle.'},
 {'index': 23,
  'key': 'OSNAP',
  'alias': 'OS',
  'category': 'Tarama, Katman ve Yakalama',
  'title': 'Nesne Yakalama Modları (Object Snap)',
  'summary': 'İmleci geometrik referans noktalarına (Endpoint, Midpoint, Center, Quadrant, '
             'Intersection, Perpendicular) milimetrik kilitler.',
  'how_it_works': "1. OS yazıp Enter'a bas (veya F3 ile aç/kapat).\n"
                  '2. Endpoint, Midpoint, Center, Intersection ve Perpendicular gibi gerekli '
                  'kutuları işaretle.\n'
                  '3. Komut sırasında imleç referans noktasına yaklaştığında işaret çıkınca tıkla.',
  'lisp_note': '(setvar "OSMODE" 16383) veya geçici yakalamada "_end" / "_mid" ön eki kullanılır.',
  'pitfall': 'Sık Hata: Çizgilerin göz kararı kayık bağlanması veya yanlış noktaya yapışması.\n'
             "Neden: OSNAP'in kapalı olması ya da Nearest/Perpendicular gibi modların gereksiz "
             'yere açık kalması.\n'
             "Çözüm: Endpoint, Midpoint ve Center'ı temel tut; tek seferlik kesin nokta için "
             'Shift+Sağ Tık kullan.'},
 {'index': 24,
  'key': 'BLOCK',
  'alias': 'B',
  'category': 'Blok ve Ölçülendirme',
  'title': 'Blok Tanımlama',
  'summary': 'Birden fazla nesneyi tek bir tanımlı blok nesnesi (Block Definition) olarak '
             'adlandırıp baz noktasıyla birlikte kaydeder.',
  'how_it_works': "1. B yazıp Enter'a bas.\n"
                  '2. Blok adını yaz ve Pick point ile baz (insertion) noktasını seç.\n'
                  "3. Select objects ile bloklanacak nesneleri seç ve OK'a bas.",
  'lisp_note': '(command "_.block" name base ss "") blok tanımı oluşturur.',
  'pitfall': 'Sık Hata: Bloğu çağırırken (INSERT) baz noktasının nesneden çok uzakta kalması.\n'
             'Neden: Pick point ile mantıklı bir köşe/merkez seçilmemesi.\n'
             'Çözüm: Kapı menteşesi, pencere ortası veya aks kesişimi gibi net bir baz nokta seç.'},
 {'index': 25,
  'key': 'DIM',
  'alias': 'DIM',
  'category': 'Blok ve Ölçülendirme',
  'title': 'Ölçülendirme',
  'summary': 'Doğrusal, hizalı, açısal, yarıçap, çap ve sürekli ölçülendirme nesneleri oluşturur.',
  'how_it_works': "1. DIM yazıp Enter'a bas.\n"
                  '2. Ölçülecek çizgiyi, kenarı, yayı veya iki noktayı seç.\n'
                  '3. Ölçü çizgisinin yerleştirileceği konuma tıklayarak bırak.',
  'lisp_note': '(command "_.dimlinear" p1 p2 p_loc) doğrusal ölçü üretir.',
  'pitfall': 'Sık Hata: Ölçü yazılarının çok küçük/büyük görünmesi veya ondalık/birimlerin yanlış '
             'çıkması.\n'
             'Neden: Dimstyle (DIMSCALE / metin yüksekliği) ve çizim ölçeğinin uyuşmaması.\n'
             'Çözüm: Ölçülendirme stilinde (DIMSTYLE) yazı yüksekliğini ve birimleri çizim '
             'ölçeğine göre ayarla.'},
 {'index': 26,
  'key': 'MOVE',
  'alias': 'M',
  'category': 'Düzenleme ve Kesme',
  'title': 'Nesne Taşıma',
  'summary': 'Seçili nesneleri belirli bir yön ve mesafede (veya iki nokta arası farkla) yeni '
             'konuma taşır.',
  'how_it_works': "1. M yazıp Enter'a bas.\n"
                  "2. Taşınacak nesneleri seçip Enter'a bas.\n"
                  '3. Baz noktayı seç ve hedef noktayı tıkla ya da @dx,dy / mesafe gir.',
  'lisp_note': '(command "_.move" ss "" p_base p_dest) seçili nesneleri taşır.',
  'pitfall': 'Sık Hata: Nesnelerin beklenen mesafeden farklı yere kayması.\n'
             "Neden: Baz nokta seçerken yanlış snap noktasının yakalanması veya ORTHO'nun kapalı "
             'olması.\n'
             'Çözüm: Net bir köşe/merkez yakala ve gerekirse F8 ile Ortho modunu aç.'},
 {'index': 27,
  'key': 'COPY',
  'alias': 'CO',
  'category': 'Dizi ve Çoğaltma',
  'title': 'Nesne Kopyalama',
  'summary': 'Seçili nesnelerin bir veya birden fazla kopyasını belirtilen baz nokta ve hedef '
             'noktalara yerleştirir.',
  'how_it_works': "1. CO yazıp Enter'a bas.\n"
                  "2. Kopyalanacak nesneleri seçip Enter'a bas.\n"
                  "3. Baz noktayı seç ve ardışık hedef noktaları tıkla; çıkmak için Enter'a bas.",
  'lisp_note': '(command "_.copy" ss "" p_base p_dest) nesnelerin kopyasını oluşturur.',
  'pitfall': 'Sık Hata: Tek kopya alındıktan sonra komutun devam etmesi veya fazla kopya '
             'bırakılması.\n'
             'Neden: COPY komutunun varsayılan olarak çoklu (multiple) kopyalama modunda '
             'çalışması.\n'
             'Çözüm: İstediğin kopya sayısı tamamlandığında Enter veya Esc ile komuttan çık.'},
 {'index': 28,
  'key': 'ROTATE',
  'alias': 'RO',
  'category': 'Düzenleme ve Kesme',
  'title': 'Nesne Döndürme',
  'summary': 'Seçili nesneleri bir dönme merkezi etrafında belirli bir açıyla veya referans '
             '(Reference) açısıyla döndürür.',
  'how_it_works': "1. RO yazıp Enter'a bas.\n"
                  "2. Döndürülecek nesneleri seçip Enter'a bas.\n"
                  '3. Dönme merkezini seç ve dönme açısını gir (veya R ile mevcut açıyı referans '
                  'göster).',
  'lisp_note': '(command "_.rotate" ss "" center ang) nesneleri döndürür.',
  'pitfall': 'Sık Hata: Eğik bir çizgiyi yatay/dikey hizalamakta zorlanılması.\n'
             'Neden: Toplam açıyı zihinden hesaplamaya çalışmak.\n'
             'Çözüm: ROTATE içinde R (Reference) seçeneğini kullanıp mevcut iki noktayı göster ve '
             'hedef açıyı gir.'},
 {'index': 29,
  'key': 'SCALE',
  'alias': 'SC',
  'category': 'Düzenleme ve Kesme',
  'title': 'Nesne Ölçeklendirme',
  'summary': 'Seçili nesneleri bir baz noktaya göre oransal olarak büyütür veya küçültür (ör. mm '
             '-> cm/m veya 1:100 ölçek düzeni).',
  'how_it_works': "1. SC yazıp Enter'a bas.\n"
                  "2. Ölçeklenecek nesneleri seçip Enter'a bas.\n"
                  '3. Baz noktayı seç ve ölçek faktörünü (ör. 0.1, 2) veya R (Reference) ile '
                  'gerçek uzunluğu gir.',
  'lisp_note': '(command "_.scale" ss "" base factor) nesneleri ölçekler.',
  'pitfall': 'Sık Hata: Rölöve/çizimde bilinen bir kenarı tam boyuta getirememek.\n'
             'Neden: Çarpanı deneme-yanılma ile girmek.\n'
             'Çözüm: SCALE -> R (Reference) ile mevcut kenarın iki ucunu göster, ardından gerçek '
             'ölçü değerini yaz.'},
 {'index': 30,
  'key': 'MIRROR',
  'alias': 'MI',
  'category': 'Dizi ve Çoğaltma',
  'title': 'Simetri / Ayna Görüntüsü Alma',
  'summary': 'Seçili nesnelerin bir ayna eksenine göre simetrik kopyasını oluşturur; istenirse '
             'orijinal nesneyi siler.',
  'how_it_works': "1. MI yazıp Enter'a bas.\n"
                  "2. Simetrisi alınacak nesneleri seçip Enter'a bas.\n"
                  '3. Ayna ekseninin birinci ve ikinci noktasını seç.\n'
                  '4. Kaynak nesneler silinsin mi sorusuna N (No) veya Y (Yes) de.',
  'lisp_note': '(command "_.mirror" ss "" p1 p2 "n") simetri kopyası üretir.',
  'pitfall': 'Sık Hata: Yazıların veya blokların ayna görüntüsünde ters görünmesi.\n'
             'Neden: MIRRTEXT sistem değişkeninin 1 olması.\n'
             'Çözüm: Komut satırına MIRRTEXT yazıp 0 yaparak metin yönünü koru.'},
 {'index': 31,
  'key': 'STRETCH',
  'alias': 'S',
  'category': 'Düzenleme ve Kesme',
  'title': 'Sınır İçindeki Geometriyi Esnetme / Uzatma',
  'summary': 'Kesme penceresi (Crossing) içine giren tepe/uç noktaları kaydırırken pencere dışında '
             'kalan bağlantıları korur.',
  'how_it_works': "1. S yazıp Enter'a bas.\n"
                  '2. Sağdan sola sürükleyerek (Crossing) esnetilecek köşe/uçları kapsayan bir '
                  "pencere çiz ve Enter'a bas.\n"
                  '3. Baz nokta ve hedef yer değiştirme noktasını seç.',
  'lisp_note': '(command "_.stretch" "_c" p1 p2 "" p_base p_dest) geometriyi esnetir.',
  'pitfall': 'Sık Hata: Tüm nesnenin MOVE gibi yer değiştirmesi veya hiç esnememesi.\n'
             'Neden: Seçim penceresinin soldan sağa yapılması veya nesnenin tamamının pencere '
             'içinde kalması.\n'
             'Çözüm: Sadece hareket edecek uç/köşeleri sağdan sola pencere içine al.'},
 {'index': 32,
  'key': 'EXPLODE',
  'alias': 'X',
  'category': 'Çoklu Çizgi ve Birleştirme',
  'title': 'Birleşik Nesneyi Parçalama',
  'summary': 'Polyline, blok, grup, dizi veya dimension nesnesini temel alt bileşenlerine (çizgi, '
             'yay vb.) ayırır.',
  'how_it_works': "1. X yazıp Enter'a bas.\n"
                  '2. Parçalanacak nesneyi seç.\n'
                  "3. Enter'a basarak parçalama işlemini tamamla.",
  'lisp_note': '(command "_.explode" ss "") nesneyi alt parçalarına ayırır.',
  'pitfall': "Sık Hata: Kalın polyline'ın patlatıldıktan sonra kalınlığının kaybolması.\n"
             'Neden: Temel LINE ve ARC nesnelerinin Polyline Width özelliğini taşımaması.\n'
             'Çözüm: Gerekmedikçe blok veya polyline patlatma; katman ve blok yapısını koru.'},
 {'index': 33,
  'key': 'ALIGN',
  'alias': 'AL',
  'category': 'Düzenleme ve Kesme',
  'title': 'İki Nokta veya Üç Noktayla Hizalama ve Ölçekleme',
  'summary': 'Nesneleri kaynak noktalardan hedef noktalara taşır, döndürür ve istenirse '
             'ölçekleyerek tam oturtur.',
  'how_it_works': "1. AL yazıp Enter'a bas.\n"
                  "2. Hizalanacak nesneleri seçip Enter'a bas.\n"
                  '3. 1. kaynak ve 1. hedef noktayı, sonra 2. kaynak ve 2. hedef noktayı seç; '
                  'Scale objects sorusunda Y veya N seç.',
  'lisp_note': '(command "_.align" ss "" p1 t1 p2 t2 "" "n") hizalama yapar.',
  'pitfall': 'Sık Hata: Nesnenin beklenmedik şekilde büyümesi veya küçülmesi.\n'
             "Neden: İkinci nokta çifti verildikten sonra 'Scale objects based on alignment "
             "points?' sorusuna Y denmesi.\n"
             'Çözüm: Yalnızca konum ve açı hizalaması istiyorsan N seç.'},
 {'index': 34,
  'key': 'BREAK',
  'alias': 'BR',
  'category': 'Düzenleme ve Kesme',
  'title': 'Nesneyi Bölme veya Arasını Açma',
  'summary': 'Çizgi, yay, daire veya polyline üzerinde iki nokta seçerek araya boşluk açar ya da '
             'tek noktada böler.',
  'how_it_works': "1. BR yazıp Enter'a bas.\n"
                  '2. Nesneyi seç (veya First / F ile ilk kırılma noktasını ayrıca belirle).\n'
                  '3. İkinci noktayı seçerek aralığı kes veya aynı noktayı seçerek tek kırılma '
                  'yap.',
  'lisp_note': '(command "_.break" ent p1 p2) iki nokta arasında kırılma açar.',
  'pitfall': 'Sık Hata: Daireyi tam saat yönünün tersinde kırarken beklenmeyen parçanın gitmesi.\n'
             'Neden: Circle/Arc üzerinde kırılma yönünün seçilme noktasına göre saat yönünün '
             'tersine işlemesi.\n'
             'Çözüm: İlk noktayı kırılma başlangıcında seç, ikinci noktayı yön boyunca ilerleyerek '
             'tıkla.'},
 {'index': 35,
  'key': 'LENGTHEN',
  'alias': 'LEN',
  'category': 'Düzenleme ve Kesme',
  'title': 'Çizgi ve Yay Uzunluğunu Ayarlama',
  'summary': 'Açık çizgi, yay veya polyline uçlarını Delta, Percent, Total veya Dynamic '
             'seçenekleriyle hassas uzunluğa getirir.',
  'how_it_works': "1. LEN yazıp Enter'a bas.\n"
                  '2. DE (Delta), P (Percent), T (Total) veya DY (Dynamic) seçeneğini gir.\n'
                  '3. Hedef değeri yazıp uzatılacak/kısaltılacak nesnenin ucuna tıkla.',
  'lisp_note': '(command "_.lengthen" "_t" total_len ent) toplam uzunluğu ayarlar.',
  'pitfall': 'Sık Hata: Kapalı polyline veya dairede uzunluk değişiminin çalışmaması.\n'
             "Neden: LENGTHEN'in açık (open) çizgi, yay ve açık polyline'larda uçtan işlem "
             'yapması.\n'
             'Çözüm: Nesnenin açık olduğundan emin ol ve uç noktasının hangi tarafında kalacağını '
             'kontrol et.'},
