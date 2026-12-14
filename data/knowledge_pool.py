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
 {'index': 36,
  'key': 'XLINE',
  'alias': 'XL',
  'category': 'Mimari ve Rölöve Yardımcıları',
  'title': 'Sonsuz Yardımcı Doğru Çizme',
  'summary': 'Aks, düşey/yatay hizalama, açı veya offset referansı olarak iki yönde sonsuz uzanan '
             'inşaat/yardımcı çizgisi çizer.',
  'how_it_works': "1. XL yazıp Enter'a bas.\n"
                  '2. H (Hor), V (Ver), A (Ang), B (Bisect) veya O (Offset) seçeneğini gir.\n'
                  '3. Referans nokta ya da mesafe vererek yardımcı doğruyu yerleştir.',
  'lisp_note': '(command "_.xline" "_v" pt) düşey sonsuz eksen çizgisi üretir.',
  'pitfall': 'Sık Hata: Zoom Extents yapıldığında çizimin çok uzaklara taşması veya eksenlerin '
             'karışması.\n'
             'Neden: XLINE nesnelerinin yardımcı katmana alınmaması.\n'
             'Çözüm: Sonsuz çizgileri özel bir YARDIMCI/EKSEN katmanında tut ve işin bitince '
             'temizle veya kapat.'},
 {'index': 37,
  'key': 'RAY',
  'alias': 'RAY',
  'category': 'Mimari ve Rölöve Yardımcıları',
  'title': 'Tek Yönlü Işın / Yardımcı Doğru',
  'summary': 'Başlangıç noktasından seçilen ikinci noktaya doğru tek yönde sonsuza uzanan referans '
             'ışını oluşturur.',
  'how_it_works': "1. RAY yazıp Enter'a bas.\n"
                  '2. Başlangıç noktasını tıkla.\n'
                  "3. Geçiş yönünü belirleyen ikinci noktayı seç; çıkmak için Enter'a bas.",
  'lisp_note': '(command "_.ray" p1 p2) tek yönlü sonsuz ışın çizer.',
  'pitfall': 'Sık Hata: Işının ters yönde uzaması.\n'
             'Neden: İkinci noktanın başlangıç noktasına göre ters doğrultuda seçilmesi.\n'
             'Çözüm: Başlangıç ve yön noktasını doğru hizada seç, gerekiyorsa ROTATE ile çevir.'},
 {'index': 38,
  'key': 'DIVIDE',
  'alias': 'DIV',
  'category': 'Mimari ve Rölöve Yardımcıları',
  'title': 'Nesneyi Eşit Parçalara Bölme (Nokta / Blok)',
  'summary': 'Seçili çizgi, yay, daire, polyline veya spline boyunca eşit aralıklı nokta (Point) '
             'ya da blok işaretleri yerleştirir.',
  'how_it_works': "1. DIV yazıp Enter'a bas.\n"
                  '2. Bölünecek nesneyi seç.\n'
                  '3. Parça sayısını (2–32767) yaz veya B (Block) ile belirtilen bloğu eşit '
                  'aralıklarla yerleştir.',
  'lisp_note': '(command "_.divide" ent n) nesne boyunca n eşit bölme noktası koyar.',
  'pitfall': 'Sık Hata: Yerleştirilen noktaların ekranda görünmemesi.\n'
             'Neden: PDMODE sistem değişkeninin nokta görünümünü çok küçük/noktasal bırakması.\n'
             'Çözüm: PTYPE yazarak nokta stilini seç ve PDSIZE ile ekrandaki boyutunu ayarla.'},
 {'index': 39,
  'key': 'MEASURE',
  'alias': 'ME',
  'category': 'Mimari ve Rölöve Yardımcıları',
  'title': 'Belirli Aralıklarla Nokta veya Blok Yerleştirme',
  'summary': 'Nesne boyunca verilen sabit uzunluk (ör. her 50 cm veya 100 birim) aralıklarıyla '
             'nokta veya blok işaretleri koyar.',
  'how_it_works': "1. ME yazıp Enter'a bas.\n"
                  '2. Nesneyi seç.\n'
                  '3. Aralık uzunluğunu yaz veya B (Block) seçeneğini kullan.',
  'lisp_note': '(command "_.measure" ent dist) sabit aralıkla işaret koyar.',
  'pitfall': 'Sık Hata: Son parçanın tam aralıkta bitmemesi.\n'
             'Neden: Toplam uzunluğun aralık uzunluğuna tam bölünmemesi.\n'
             'Çözüm: Kalan parçayı rölöve/uygulama kuralına göre ölç veya DIVIDE ile eşit '
             'parçalara böl.'},
 {'index': 40,
  'key': 'BOUNDARY',
  'alias': 'BO',
  'category': 'Mimari ve Rölöve Yardımcıları',
  'title': 'Kapalı Bölgeden Polyline veya Region Üretme',
  'summary': 'Kesişen çizgilerle çevrili kapalı bir alandan yeni Polyline veya Region nesnesi '
             'oluşturur.',
  'how_it_works': "1. BO yazıp Enter'a bas.\n"
                  '2. Object type olarak Polyline veya Region seç.\n'
                  "3. Pick points ile kapalı bölgenin içine tıkla ve Enter'a bas.",
  'lisp_note': '(command "_.bpoly" pt) kapalı alandan polyline sınır üretir.',
  'pitfall': 'Sık Hata: Sınırın oluşturulmaması veya tüm çizime taşması.\n'
             'Neden: Bölgeyi çevreleyen çizgilerde küçük açıklık bulunması.\n'
             'Çözüm: Açık köşeleri FILLET/TRIM ile kapat ve noktayı kapalı alanın ortasına tıkla.'},
 {'index': 41,
  'key': 'REGION',
  'alias': 'REG',
  'category': 'Mimari ve Rölöve Yardımcıları',
  'title': 'Kapalı Konturlardan 2B Bölge (Region) Oluşturma',
  'summary': 'Kapalı ve düzlemsel çizgi, yay, daire veya polyline çevrimlerini alan/atalet hesabı '
             'yapılabilen Region nesnesine dönüştürür.',
  'how_it_works': "1. REG yazıp Enter'a bas.\n"
                  '2. Kapalı çevrimi oluşturan nesneleri seç.\n'
                  "3. Enter'a basarak Region nesnesini oluştur.",
  'lisp_note': '(command "_.region" ss "") kapalı çevrimden bölge oluşturur.',
  'pitfall': "Sık Hata: '0 loops extracted' mesajının çıkması.\n"
             'Neden: Seçilen çizgilerin uçlarının tam birleşmemesi veya aynı düzlemde olmaması.\n'
             'Çözüm: Köşeleri birleştir (JOIN/FILLET) ve tüm nesnelerin Z=0 düzleminde olduğundan '
             'emin ol.'},
 {'index': 42,
  'key': 'WBLOCK',
  'alias': 'W',
  'category': 'Dosya, Dış Kaynak ve Temizlik',
  'title': 'Seçili Nesneleri Dış .DWG Dosyasına Yazma',
  'summary': 'Seçili nesneleri veya tanımlı bir bloğu ayrı bir .dwg dosyası olarak diske kaydeder.',
  'how_it_works': "1. W yazıp Enter'a bas.\n"
                  '2. Source bölümünde Objects veya Block seç, baz noktayı ve nesneleri belirle.\n'
                  "3. Hedef dosya yolu ve adını seçip OK'a bas.",
  'lisp_note': '(command "_.wblock" filepath blockname) dış DWG dosyası yazar.',
  'pitfall': 'Sık Hata: Dışarı aktarılan dosyada beklenmeyen katman veya fazlalık nesne '
             'taşınması.\n'
             'Neden: Seçim setine yardımcı nesnelerin dahil olması veya baz noktanın kayık '
             'seçilmesi.\n'
             'Çözüm: Yalnızca gerekli nesneleri seç, net bir baz nokta ver ve gereksizleri PURGE '
             'ile temizle.'},
 {'index': 43,
  'key': 'XREF',
  'alias': 'XR',
  'category': 'Dosya, Dış Kaynak ve Temizlik',
  'title': 'Dış Referans (External Reference) Bağlama',
  'summary': 'Başka bir .dwg, .dxf, PDF veya görsel dosyasını çizime dinamik dış referans olarak '
             'bağlar.',
  'how_it_works': "1. XR yazıp Enter'a basarak External References paletini aç.\n"
                  '2. Attach DWG (veya PDF/Image) seçeneğine tıkla.\n'
                  '3. Dosyayı seç; Attach / Overlay, insertion point ve scale ayarlarını ver.',
  'lisp_note': '(command "_.xref" "_a" filepath pt 1 1 0) dış referans bağlar.',
  'pitfall': "Sık Hata: Dosya başka bilgisayarda açıldığında Xref'in kayıp (Unresolved) "
             'görünmesi.\n'
             'Neden: Mutlak (Full Path) dosya yolu verilmesi veya bağlı dosyanın taşınması.\n'
             'Çözüm: Relative Path kullan ve dosyaları düzenli klasör yapısında birlikte taşı.'},
 {'index': 44,
  'key': 'PURGE',
  'alias': 'PU',
  'category': 'Dosya, Dış Kaynak ve Temizlik',
  'title': 'Kullanılmayan Tanımları Temizleme',
  'summary': 'Çizimde kullanılmayan blok, katman, çizgi tipi, stil ve kayıtları temizleyerek '
             'dosyayı hafifletir.',
  'how_it_works': "1. PU yazıp Enter'a bas.\n"
                  '2. Temizlenecek kategorileri (Blocks, Layers, Linetypes, Styles vb.) incele.\n'
                  '3. Seçili veya tüm kullanılmayan öğeleri temizleyip pencereyi kapat.',
  'lisp_note': '(command "_.purge" "_a" "*" "_n") kullanılmayan öğeleri temizler.',
  'pitfall': 'Sık Hata: Gerekli görünen bir katman veya stilin listede görünmemesi.\n'
             'Neden: Nesne görünmese bile bir blok tanımı, tarama veya ölçü stili içinde referans '
             'veriliyor olması.\n'
             "Çözüm: Önce kullanılmayan blokları temizle, ardından PURGE'i tekrar çalıştır."},
 {'index': 45,
  'key': 'MATCHPROP',
  'alias': 'MA',
  'category': 'Tarama, Katman ve Yakalama',
  'title': 'Özellik Kopyalama (Match Properties)',
  'summary': 'Bir kaynak nesnenin katman, renk, çizgi tipi, kalınlık ve stil gibi özelliklerini '
             'diğer nesnelere aktarır.',
  'how_it_works': "1. MA yazıp Enter'a bas.\n"
                  '2. Özelliklerini kopyalamak istediğin kaynak nesneye tıkla.\n'
                  "3. Hedef nesnelere tek tek veya pencereyle tıkla; bitince Enter'a bas.",
  'lisp_note': '(command "_.matchprop" src_ent dest_ss) özellik aktarımı yapar.',
  'pitfall': 'Sık Hata: Bazı özelliklerin (ör. kalınlık veya ölçülendirme) hedef nesneye '
             'geçmemesi.\n'
             'Neden: MATCHPROP Settings içinde ilgili özelliğin kapalı olması.\n'
             'Çözüm: Komut aktifken S (Settings) yazıp aktarılmak istenen özellikleri işaretle.'},
 {'index': 46,
  'key': 'MTEXT',
  'alias': 'MT',
  'category': 'Yazı, Ölçü ve Görünüm',
  'title': 'Çok Satırlı Metin Oluşturma',
  'summary': 'Belirlenen bir metin kutusu içinde paragraf, satır kaydırma, sütun ve biçimlendirme '
             'destekli çok satırlı yazı oluşturur.',
  'how_it_works': "1. MT yazıp Enter'a bas.\n"
                  '2. Metin kutusunun iki köşesini seç.\n'
                  '3. Yazıyı yaz, yazı yüksekliğini/stilini düzenle ve kutu dışına tıklayarak çık.',
  'lisp_note': '(command "_.mtext" p1 "h" h "w" w p2 text "") çok satırlı metin yazar.',
  'pitfall': 'Sık Hata: Yazının paftada çok küçük veya devasa görünmesi.\n'
             'Neden: Metin yüksekliğinin çizim ölçeği/birimine göre ayarlanmaması.\n'
             'Çözüm: Pafta ölçeğine (ör. 1:50 veya 1:100) uygun metin yüksekliği ver ve Text Style '
             'tanımla.'},
 {'index': 47,
  'key': 'TEXT',
  'alias': 'DTEXT',
  'category': 'Yazı, Ölçü ve Görünüm',
  'title': 'Tek Satırlı Metin Oluşturma',
  'summary': 'Belirlenen nokta ve açıda doğrudan çizim alanına tek satırlı metin yerleştirir.',
  'how_it_works': "1. DT (veya TEXT) yazıp Enter'a bas.\n"
                  '2. Başlangıç noktasını seç, yazı yüksekliğini ve açısını gir.\n'
                  "3. Metin satırını yazıp Enter'a bas; yeni satır veya boş Enter ile çık.",
  'lisp_note': '(command "_.text" pt h ang str) tek satırlı metin oluşturur.',
  'pitfall': 'Sık Hata: Yazının yanlış açıda veya kayık hizada çıkması.\n'
             'Neden: Önceki kullanımda rotation angle değerinin 0 dışında kalması.\n'
             'Çözüm: Komut sırasında açı isteminde 0 yaz veya istenen açıyı açıkça gir.'},
 {'index': 48,
  'key': 'DIMCONTINUE',
  'alias': 'DCO',
  'category': 'Blok ve Ölçülendirme',
  'title': 'Sürekli Ölçülendirme (Continue Dimension)',
  'summary': 'Mevcut doğrusal, hizalı veya açısal ölçünün uzantı çizgisinden art arda zincir '
             'ölçüler ekler.',
  'how_it_works': "1. DCO yazıp Enter'a bas.\n"
                  '2. Gerekirse temel ölçü çizgisini seç.\n'
                  '3. Ardışık noktaları seçerek zincir ölçüleri yerleştir; bitince Esc/Enter ile '
                  'çık.',
  'lisp_note': '(command "_.dimcontinue" pt "") zincir ölçü ekler.',
  'pitfall': 'Sık Hata: Zincir ölçünün yanlış ölçü çizgisinden devam etmesi.\n'
             'Neden: Çizimde birden fazla ölçü bulunması ve baz ölçünün seçilmemesi.\n'
             "Çözüm: DCO'dan sonra Select komutuyla devam edilecek ölçü çizgisini açıkça seç."},
 {'index': 49,
  'key': 'DIMBASELINE',
  'alias': 'DBA',
  'category': 'Blok ve Ölçülendirme',
  'title': 'Taban Çizgisinden Ölçülendirme (Baseline Dimension)',
  'summary': 'Mevcut bir ölçünün ilk uzantı çizgisini sabit baz alarak kümülatif (artan mesafeli) '
             'ölçüler oluşturur.',
  'how_it_works': "1. DBA yazıp Enter'a bas.\n"
                  '2. Gerekirse baz ölçüyü seç.\n'
                  '3. Ardışık noktaları seçerek kümülatif ölçüleri yerleştir; bitince Esc/Enter '
                  'ile çık.',
  'lisp_note': '(command "_.dimbaseline" pt "") kümülatif ölçü ekler.',
  'pitfall': 'Sık Hata: Kümülatif ölçü çizgilerinin üst üste binmesi.\n'
             'Neden: DIMDLI (baseline spacing) mesafesinin küçük olması.\n'
             'Çözüm: Ölçü stilinde baseline aralığını uygun değere ayarla.'},
 {'index': 50,
  'key': 'LEADER',
  'alias': 'MLEADER',
  'category': 'Yazı, Ölçü ve Görünüm',
  'title': 'İşaret / Açıklama Oku (Multileader)',
  'summary': 'Bir detaya, malzeme notuna veya kot/mahal etiketine ok ucu, kırık çizgi ve '
             'metin/blok bağlayarak not ekler.',
  'how_it_works': "1. MLEADER yazıp Enter'a bas.\n"
                  '2. Ok ucunun değeceği noktayı seç.\n'
                  '3. İniş/kırık noktasını seç ve açıklama metnini yazıp dışarı tıkla.',
  'lisp_note': '(command "_.qleader" p1 p2 "" "" note) açıklama oku oluşturur.',
  'pitfall': 'Sık Hata: Ok ucunun ve yazının ölçekte dengesiz görünmesi.\n'
             'Neden: Multileader Style ölçeğinin çizim ölçeğiyle uyuşmaması.\n'
             'Çözüm: Multileader Style yöneticisinden arrowhead ve text ölçeğini ayarla.'},
 {'index': 51,
  'key': 'REGEN',
  'alias': 'RE',
  'category': 'Yazı, Ölçü ve Görünüm',
  'title': 'Çizimi Yeniden Oluşturma (Regenerate)',
  'summary': 'Ekran koordinatlarını ve eğri/yay/daire segmentasyonunu yeniden hesaplayarak görüntü '
             'bozukluklarını giderir.',
  'how_it_works': "1. RE yazıp Enter'a bas.\n"
                  '2. AutoCAD tüm görüntülenebilir nesneleri yeniden hesaplar ve çizim alanını '
                  'tazeler.',
  'lisp_note': '(command "_.regen") çizim ekranını yeniden oluşturur.',
  'pitfall': 'Sık Hata: Daire veya yayların köşeli (çokgen gibi) görünmesi.\n'
             'Neden: Görüntü çözünürlüğünün veya ekran önbelleğinin güncel olmaması.\n'
             'Çözüm: RE yap ve gerekirse VIEWRES değerini artır.'},
 {'index': 52,
  'key': 'ZOOM',
  'alias': 'Z',
  'category': 'Yazı, Ölçü ve Görünüm',
  'title': 'Görünüm Yakınlaştırma ve Kapsam',
  'summary': 'Çizim alanının görünüm büyütme/küçültme oranını değiştirir; tüm çizimi kapsama '
             '(Extents), pencereye sığdırma veya önceki görünüme dönme sağlar.',
  'how_it_works': "1. Z yazıp Enter'a bas.\n"
                  '2. W (Window), E (Extents), A (All), P (Previous) veya çarpan (ör. 0.5x, 2x) '
                  'seç.\n'
                  '3. İstenen pencereyi veya seçeneği onaylayarak görünümü güncelle.',
  'lisp_note': '(command "_.zoom" "_e") tüm çizimi ekrana sığdırır.',
  'pitfall': 'Sık Hata: Zoom Extents yapıldığında çizimin minicik görünmesi.\n'
             'Neden: Çizim alanında çok uzakta (ör. orijinden kilometrelerce uzakta) tek bir çizgi '
             'veya nokta bulunması.\n'
             'Çözüm: Uzaktaki artık nesneyi bulup sil veya çizimi (0,0) yakınında topla.'}]

LISP_GUIDE = {'intro': 'AutoLISP, AutoCAD içinde tekrarlayan çizim adımlarını otomatikleştirmenizi sağlayan '
          'parantezli (prefix) bir programlama dilidir. Her ifade (fonksiyon argüman1 argüman2 '
          '...) biçimindedir ve iç içe parantezler en içten dışa doğru değerlendirilir.',
 'concepts': [{'title': '1. Parantezli Sözdizimi ve Veri Tipleri',
               'detail': 'Tam sayılar (10), reel/ondalık sayılar (35.0), metinler ("DUVAR") ve '
                         "2B/3B noktalar '(100.0 50.0 0.0) listesi olarak yazılır. Kesme işareti "
                         "(') veya (list ...) fonksiyonu liste oluşturur."},
              {'title': '2. Değişken Atama (setq) ve Kullanıcı Girdisi (getpoint / getreal)',
               'detail': '(setq r 35.0) ile değişkene değer atanır. (getpoint "\\nMerkez seçin: ") '
                         'kullanıcıdan nokta, (getreal "\\nYarıçap: ") ondalıklı sayı alır.'},
              {'title': '3. Komut Çağırma (command) ve Yeni Komut Tanımlama (defun c:...)',
               'detail': '(defun c:KARE (/ p1 p2) ...) ile komut satırına KARE yazarak '
                         'çalıştırılabilen özel bir komut tanımlanır. (command "_.line" p1 p2 "") '
                         'içinde "" Enter tuşu anlamına gelir.'},
              {'title': '4. Yükleme ve Güvenlik (.lsp Dosyası)',
               'detail': 'Kodları .lsp uzantılı UTF-8/ASCII düz metin dosyasına kaydedip '
                         "AutoCAD'de APPLOAD komutuyla yükleyebilir veya doğrudan komut satırına "
                         'yapıştırarak test edebilirsiniz.'}],
 'sample_routines': [{'name': 'c:KARE (Parametrik Kare Çizici)',
                      'desc': 'Başlangıç noktası ve kenar uzunluğu alarak kapalı kare çizer.',
                      'code': '(defun c:KARE (/ p0 kenar p1 p2 p3)\n'
                              '  (setq p0 (getpoint "\\nBaslangic noktasi: "))\n'
                              '  (setq kenar (getreal "\\nKenar uzunlugu: "))\n'
                              '  (if (and p0 kenar (> kenar 0.0))\n'
                              '    (progn\n'
                              '      (setq p1 (list (+ (car p0) kenar) (cadr p0) 0.0)\n'
                              '            p2 (list (+ (car p0) kenar) (+ (cadr p0) kenar) 0.0)\n'
                              '            p3 (list (car p0) (+ (cadr p0) kenar) 0.0))\n'
                              '      (command "_.pline" p0 p1 p2 p3 "_c")\n'
                              '    )\n'
                              '  )\n'
                              '  (princ)\n'
                              ')'},
                     {'name': 'c:EKSENARTI (Eksen / Merkez Artısı)',
                      'desc': 'Seçilen merkez etrafında belirli kol boyunda yatay ve düşey eksen '
                              'çizgisi çizer.',
                      'code': '(defun c:EKSENARTI (/ c len)\n'
                              '  (setq c (getpoint "\\nMerkez noktasi: "))\n'
                              '  (setq len (getreal "\\nKol yarim boyu: "))\n'
                              '  (if (and c len (> len 0.0))\n'
                              '    (progn\n'
                              '      (command "_.line" (list (- (car c) len) (cadr c) 0.0) (list '
                              '(+ (car c) len) (cadr c) 0.0) "")\n'
                              '      (command "_.line" (list (car c) (- (cadr c) len) 0.0) (list '
                              '(car c) (+ (cadr c) len) 0.0) "")\n'
                              '    )\n'
                              '  )\n'
                              '  (princ)\n'
                              ')'}]}

PRACTICE_SCENARIOS = [{'id': 'turk-bayragi',
  'title': 'Türk Bayrağı Oransal Geometrisi (G = 150, L = 225)',
  'level': 'Başlangıç — Oran & Eksen Disiplini',
  'summary': 'G (Genişlik) = 150 ve L (Boy) = 225 birim oranlarıyla eksen çizgileri (XLINE/LINE), '
             'dış/iç hilal daireleri (CIRCLE) ve beş köşeli yıldızın (POLYGON/LINE/TRIM) adım adım '
             'inşası.',
  'steps': ['G = 150 ve L = 225 boyutlarında dikdörtgeni RECTANGLE ile oluştur; yatay ve düşey '
            'referans eksenlerini XLINE/LINE ile çiz.',
            'Dış hilal merkezini sol kenardan 0.5G (75) içeride olacak şekilde belirle ve çapı '
            '0.5G (75) olan daireyi (CIRCLE, R=37.5) çiz.',
            'İç hilal merkezini dış merkezden 0.0625G (9.375) sağa kaydır ve çapı 0.4G (60) olan '
            'daireyi (CIRCLE, R=30) çiz; kesişimi TRIM ile düzenle.',
            'Yıldız merkezini iç hilalin en doğu noktasından 1/3G (50) sağa taşı ve çapı 0.25G '
            '(37.5) olan referans çemberi etrafında beş köşeli yıldızı oluştur.'],
  'lisp_snippet': '(defun c:BAYRAK150 (/ g l p0)\n'
                  "  (setq g 150.0 l 225.0 p0 '(0.0 0.0 0.0))\n"
                  '  (command "_.rectang" p0 (list l g 0.0))\n'
                  '  (command "_.circle" (list (* 0.5 g) (* 0.5 g) 0.0) (* 0.25 g))\n'
                  '  (princ "\\nBayrak temel geometrisi olusturuldu.")\n'
                  '  (princ)\n'
                  ')'},
 {'id': 'sekizgen-yildiz',
  'title': 'Sekizgen Yıldız Geometrisi (İç Yarıçap R = 35, Dış Yarıçap R = 91)',
  'level': 'Başlangıç / Orta — Dairesel Dizi & Kesişim',
  'summary': 'R1 = 35 ve R2 = 91 yarıçaplı eşmerkezli çemberler üzerinde 45° aralıklarla sekiz '
             'kollu yıldız formu oluşturma ve fazla çizgileri temizleme uygulaması.',
  'steps': ['Merkezi (0,0) olan R = 35 ve R = 91 yarıçaplı iki daireyi CIRCLE komutuyla çiz; 0°, '
            '45°, 90°... yardımcı ışınlarını (XLINE/LINE) ekle.',
            'Dış çember üzerindeki 0° noktası ile iç çemberdeki 22.5° ve -22.5° noktalarını '
            'birleştirerek tek bir yıldız kolu (PLINE) tanımla.',
            'ARRAYPOLAR ile oluşturulan kolu merkez etrafında 8 adet (360°) çoğalt.',
            'İç/dış yardımcı çemberleri sil veya yardımcı katmana taşıyıp birleşimi JOIN ile '
            'kontrol et.'],
  'lisp_snippet': '(defun c:YILDIZ8 (/ c r_in r_out i ang1 ang2 p_out p_in1 p_in2)\n'
                  "  (setq c '(0.0 0.0 0.0) r_in 35.0 r_out 91.0 i 0)\n"
                  '  (repeat 8\n'
                  '    (setq ang1 (* i (/ pi 4.0))\n'
                  '          ang2 (+ ang1 (/ pi 8.0))\n'
                  '          p_out (polar c ang1 r_out)\n'
                  '          p_in1 (polar c (- ang2 (/ pi 4.0)) r_in)\n'
                  '          p_in2 (polar c ang2 r_in))\n'
                  '    (command "_.line" p_in1 p_out "")\n'
                  '    (command "_.line" p_out p_in2 "")\n'
                  '    (setq i (1+ i))\n'
                  '  )\n'
                  '  (princ)\n'
                  ')'},
 {'id': 'ongen-yildiz',
  'title': 'Ongen Yıldız Geometrisi (İç Yarıçap R = 34, Dış Yarıçap R = 89)',
  'level': 'Orta — 36° Açılı Dairesel Çoğaltma',
  'summary': 'R1 = 34 ve R2 = 89 yarıçaplı iki çember üzerinde 36° açı adımlarıyla on kollu yıldız '
             'motifi üretme ve kapalı sınır (BOUNDARY/PLINE) elde etme alıştırması.',
  'steps': ['(0,0) merkezli R = 34 ve R = 89 yarıçaplı çemberleri çiz; 36° aralıklarla 10 açısal '
            'eksen belirle.',
            'Dış çemberdeki tepe noktası ile iki yandaki iç çember noktalarını birleştirerek tek '
            'modülü oluştur.',
            'ARRAYPOLAR veya döngüyle 10 koldan oluşan yıldızı tamamla.',
            'Köşe birleşimlerini JOIN ile kontrol ederek kapalı bir kontur elde et.'],
  'lisp_snippet': '(defun c:YILDIZ10 (/ c r_in r_out i ang_tip ang_l ang_r)\n'
                  "  (setq c '(0.0 0.0 0.0) r_in 34.0 r_out 89.0 i 0)\n"
                  '  (repeat 10\n'
                  '    (setq ang_tip (* i (/ (* 2.0 pi) 10.0))\n'
                  '          ang_l (- ang_tip (/ pi 10.0))\n'
                  '          ang_r (+ ang_tip (/ pi 10.0)))\n'
                  '    (command "_.line" (polar c ang_l r_in) (polar c ang_tip r_out) "")\n'
                  '    (command "_.line" (polar c ang_tip r_out) (polar c ang_r r_in) "")\n'
                  '    (setq i (1+ i))\n'
                  '  )\n'
                  '  (princ)\n'
                  ')'},
 {'id': 'kapi-mekanik-uygulama',
  'title': 'Kapı Kanadı & Mekanik Parça Uygulamaları',
  'level': 'Uygulamalı — Katman, Blok & Ölçülendirme',
  'summary': 'Mimari kapı kanadı/süpürgelik/kasa detayı ve mekanik flanş/burç çizimlerinde OFFSET, '
             'TRIM, FILLET, CHAMFER, BLOCK ve DIM komutlarının birlikte kullanımı.',
  'steps': ['DUVAR, KAPI, EKSEN ve OLCU katmanlarını LAYER ile aç; kapı açıklığı ve kasa/kanat '
            'kalınlıklarını OFFSET ve RECTANGLE ile çiz.',
            'Kapı dönüş yayını ARC ile tanımla; köşelerde keskinlik veya yumuşatma için FILLET ve '
            'TRIM kullan.',
            'Tekrarlanan elemanı BLOCK komutuyla tanımlayıp uygun baz noktayla yerleştir.',
            'Genişlik, yükseklik ve eksen ölçülerini DIM, DIMCONTINUE ve MTEXT notlarıyla '
            'tamamla.'],
  'lisp_snippet': '(defun c:KAPI90 (/ p0 w t_door)\n'
                  '  (setq p0 (getpoint "\\nKapi menteşe noktasi: ")\n'
                  '        w (getreal "\\nKapi genisligi: ")\n'
                  '        t_door (getreal "\\nKanat kalinligi: "))\n'
                  '  (if (and p0 w t_door)\n'
                  '    (progn\n'
                  '      (command "_.rectang" p0 (list (+ (car p0) t_door) (+ (cadr p0) w) 0.0))\n'
                  '      (command "_.arc" "_c" p0 (list (+ (car p0) w) (cadr p0) 0.0) (list (car '
                  'p0) (+ (cadr p0) w) 0.0))\n'
                  '    )\n'
                  '  )\n'
                  '  (princ)\n'
                  ')'}]

DICTIONARY_ENTRIES = [{'term': 'Alias (Komut Kısaltması)',
  'meaning': 'Komutun hızlı çağrılan kısa adı (ör. L = LINE, C = CIRCLE, TR = TRIM, PL = PLINE).'},
 {'term': 'Ortho Mode (F8)',
  'meaning': 'İmleç hareketini 0°, 90°, 180° ve 270° eksenleriyle sınırlandıran dik açı modu.'},
 {'term': 'OSNAP (Object Snap / F3)',
  'meaning': 'Endpoint, Midpoint, Center, Intersection gibi kesin geometrik noktalara kilitleme '
             'özelliği.'},
 {'term': 'Polyline (PLINE)',
  'meaning': 'Düz parça ve yayları tek bir nesnede tutan; alan, çevre ve kalınlık bilgisi '
             'verebilen bileşik çizgi.'},
 {'term': 'Crossing vs. Window',
  'meaning': 'Sağdan sola pencere (Crossing) değen her nesneyi, soldan sağa pencere (Window) '
             'yalnızca tamamen içine girenleri seçer.'},
 {'term': 'defun c:...',
  'meaning': "AutoLISP'te doğrudan AutoCAD komut satırından çalıştırılabilen yeni bir komut "
             'tanımlama kalıbı.'}]

ALTERNATIVE_PATHS = [{'goal': 'İki nokta arasına düz çizgi çizmek',
  'path_a': 'LINE -> p1 -> p2 -> Enter',
  'path_b': 'PLINE -> p1 -> p2 -> Enter',
  'lisp': '(command "_.line" p1 p2 "")'},
 {'goal': 'Keskin köşeyi temizlemek veya birleştirmek',
  'path_a': 'FILLET (Radius = 0) -> 1. çizgi -> 2. çizgi',
  'path_b': 'TRIM ile taşan uçları kesmek',
  'lisp': '(command "_.fillet" e1 e2)'},
 {'goal': 'Eşit aralıklı kopya dizisi oluşturmak',
  'path_a': 'ARRAYPOLAR (dairesel) veya ARRAYRECT (ızgara)',
  'path_b': 'COPY ile ardışık hedef noktalar seçmek',
  'lisp': '(command "_.arraypolar" ss "" c "i" n "a" 360)'},
 {'goal': 'Rölövede çizimi gerçek boyuta getirmek',
  'path_a': 'SCALE -> Reference (R) -> mevcut boy -> gerçek boy',
  'path_b': 'ALIGN ile iki referans noktadan hizalayıp ölçeklemek',
  'lisp': '(command "_.scale" ss "" base "_r" cur_len real_len)'}]

ACADEMIC_SOURCES = [{'id': 'AUTODESK-CAD-REF',
  'title': 'AutoCAD Command Reference & Developer Documentation',
  'authors_or_body': 'Autodesk Official Documentation',
  'year': '2024–2026',
  'domain': 'CAD Komutları & Sistem Değişkenleri',
  'summary_tr': 'AutoCAD komut satırı sözdizimi, nesne yakalama (OSNAP), katman/ölçek yönetimi ve '
                'sistem değişkenlerinin resmi teknik referansıdır. Başlangıç seviyesinde komut '
                'adımlarını ve seçenekleri standartlara uygun biçimde öğrenmek için temel '
                'kaynaktır.',
  'application_tr': '52 komutun adım adım kullanımı, kısayollar (alias) ve sık karşılaşılan '
                    'hata/çözüm notlarının doğrulanmasında kullanılmıştır.'},
 {'id': 'AUTODESK-AUTOLISP',
  'title': "AutoLISP Developer's Guide & Functions Reference",
  'authors_or_body': 'Autodesk Official Documentation',
  'year': '2024–2026',
  'domain': 'AutoLISP Programlama & Otomasyon',
  'summary_tr': 'AutoLISP ifadelerinin parantezli yapısını, veri tiplerini (tam sayı, reel sayı, '
                'metin, nokta listesi), (defun c:...) komut tanımlamalarını ve (command "_....") '
                'ile AutoCAD komutlarının otomasyonunu açıklar.',
  'application_tr': 'Sitedeki AutoLISP temel rehberi, seçki kutusu/örnek rutinler ve her komutun '
                    'LISP notları bu resmi dokümantasyon yapısına dayanır.'},
 {'id': 'ICOMOS-RECORDING-1996',
  'title': 'Principles for the Recording of Monuments, Groups of Buildings and Sites',
  'authors_or_body': 'ICOMOS (11th General Assembly, Sofia)',
  'year': '1996',
  'domain': 'Mimari Belgeleme & Rölöve',
  'summary_tr': 'Anıtların, yapı gruplarının ve sit alanlarının ölçülmesi, belgelenmesi ve '
                'arşivlenmesi için uluslararası temel ilkeleri belirler. Ölçü doğruluğu, yöntemin '
                'açıklığı, müdahalesiz kayıt ve kalıcı arşivleme vurgulanır.',
  'application_tr': 'Rölöve, ölçek (SCALE/ALIGN), yardımcı eksenler (XLINE/RAY) ve katmanlı '
                    '(LAYER) çizim düzeni anlatımlarında belgeleme disiplini olarak temel '
                    'alınmıştır.'},
 {'id': 'ICOMOS-STRUCTURES-2003',
  'title': 'Principles for the Analysis, Conservation and Structural Restoration of Architectural '
           'Heritage',
  'authors_or_body': 'ICOMOS Charter',
  'year': '2003',
  'domain': 'Koruma & Restorasyon Metodolojisi',
  'summary_tr': 'Mimari mirasın analiz, koruma ve strüktürel restorasyon süreçlerinde önce '
                'belgeleme ve tanı (diagnosis), ardından minimum müdahale ve özgün malzeme/biçime '
                'saygı ilkelerini ortaya koyar.',
  'application_tr': 'Çizim düzeninde özgün geometrinin bozulmadan korunması, katman ayrımı ve '
                    'kontrollü düzenleme (OFFSET, TRIM, PURGE, XREF) yaklaşımlarıyla '
                    'ilişkilendirilmiştir.'},
 {'id': 'WADA-HAISHOKU-1933',
  'title': 'A Dictionary of Color Combinations (Haishoku Sōkan)',
  'authors_or_body': 'Sanzo Wada (1933–1934 Orijinal Baskı; Seigensha 2010 Seçkisi)',
  'year': '1933 / 2010',
  'domain': 'Renk Kuramı & Görsel Tasarım',
  'summary_tr': "Sanzo Wada'nın iki, üç ve dört renkli uyumları sistematik biçimde bir araya "
                'getirdiği renk kombinasyonları çalışmasıdır.',
  'application_tr': 'Arayüzdeki temaların renk seçimi ve kontrast düzeninde referans alınmıştır.'}]

WADA_THEMES = [{'id': 'wada-01',
  'code': 'W-01',
  'name': 'Amasya Sabah Sisi',
  'bg': '#F6F4EF',
  'surface': '#FFFFFF',
  'ink': '#1C242B',
  'muted': '#556270',
  'accent': '#2B5B6C',
  'accent2': '#C86D51',
  'border': '#DCE2E6',
  'colors': ['#F6F4EF', '#FFFFFF', '#2B5B6C', '#C86D51', '#1C242B']},
 {'id': 'wada-02',
  'code': 'W-02',
  'name': 'Gece Laciverti & Bakır',
  'bg': '#121923',
  'surface': '#1A2432',
  'ink': '#EEF2F6',
  'muted': '#9AA8B8',
  'accent': '#5B9AA9',
  'accent2': '#D9825B',
  'border': '#2B394B',
  'colors': ['#121923', '#1A2432', '#5B9AA9', '#D9825B', '#EEF2F6']},
 {'id': 'wada-03',
  'code': 'W-03',
  'name': 'Taş Sıvası & Kiremit',
  'bg': '#F7F3EE',
  'surface': '#FFFDF9',
  'ink': '#26211D',
  'muted': '#665C54',
  'accent': '#B4533C',
  'accent2': '#3E6B5C',
  'border': '#E3D9CE',
  'colors': ['#F7F3EE', '#FFFDF9', '#B4533C', '#3E6B5C', '#26211D']},
 {'id': 'wada-04',
  'code': 'W-04',
  'name': 'İndigo & Keten',
  'bg': '#F4F6F8',
  'surface': '#FFFFFF',
  'ink': '#192231',
  'muted': '#526071',
  'accent': '#274C77',
  'accent2': '#A37B56',
  'border': '#D6DEE8',
  'colors': ['#F4F6F8', '#FFFFFF', '#274C77', '#A37B56', '#192231']},
 {'id': 'wada-05',
  'code': 'W-05',
  'name': 'Yosun Yeşili & Fildişi',
  'bg': '#F3F5F2',
  'surface': '#FCFDFB',
  'ink': '#1D2620',
  'muted': '#55635A',
  'accent': '#3B6E52',
  'accent2': '#C47D4E',
  'border': '#D8E0DA',
  'colors': ['#F3F5F2', '#FCFDFB', '#3B6E52', '#C47D4E', '#1D2620']},
 {'id': 'wada-06',
  'code': 'W-06',
  'name': 'Kömür & Bebek Mavisi',
  'bg': '#14171C',
  'surface': '#1E232B',
  'ink': '#F1F5F9',
  'muted': '#94A3B8',
  'accent': '#7CC6FE',
  'accent2': '#F4A261',
  'border': '#2D3542',
  'colors': ['#14171C', '#1E232B', '#7CC6FE', '#F4A261', '#F1F5F9']},
 {'id': 'wada-07',
  'code': 'W-07',
  'name': 'Pudra Gül & Grafit',
  'bg': '#F8F4F5',
  'surface': '#FFFFFF',
  'ink': '#231F20',
  'muted': '#635B5E',
  'accent': '#B56576',
  'accent2': '#355070',
  'border': '#E5DADF',
  'colors': ['#F8F4F5', '#FFFFFF', '#B56576', '#355070', '#231F20']},
 {'id': 'wada-08',
  'code': 'W-08',
  'name': 'Hardal & Derin Çivit',
  'bg': '#F7F5EE',
  'surface': '#FFFEFA',
  'ink': '#1E2229',
  'muted': '#5A5F69',
  'accent': '#C2882B',
  'accent2': '#284B63',
  'border': '#E2DEC9',
  'colors': ['#F7F5EE', '#FFFEFA', '#C2882B', '#284B63', '#1E2229']},
 {'id': 'wada-09',
  'code': 'W-09',
  'name': 'Kumtaşı & Seladon',
  'bg': '#F5F2EC',
  'surface': '#FDFBF7',
  'ink': '#24221E',
  'muted': '#615D54',
  'accent': '#5E8B7E',
  'accent2': '#A65A48',
  'border': '#DFD9CE',
  'colors': ['#F5F2EC', '#FDFBF7', '#5E8B7E', '#A65A48', '#24221E']},
 {'id': 'wada-10',
  'code': 'W-10',
  'name': 'Bordo & Kireç Taşı',
  'bg': '#F8F3F3',
  'surface': '#FFFFFF',
  'ink': '#24191B',
  'muted': '#665256',
  'accent': '#8C2F39',
  'accent2': '#4A6B5D',
  'border': '#E5D7D9',
  'colors': ['#F8F3F3', '#FFFFFF', '#8C2F39', '#4A6B5D', '#24191B']},
 {'id': 'wada-11',
  'code': 'W-11',
  'name': 'Kobalt & Sıcak Kum',
  'bg': '#F3F5F8',
  'surface': '#FFFFFF',
  'ink': '#18202C',
  'muted': '#515E70',
  'accent': '#2E5EAA',
  'accent2': '#C98A4B',
  'border': '#D5DCE6',
  'colors': ['#F3F5F8', '#FFFFFF', '#2E5EAA', '#C98A4B', '#18202C']},
 {'id': 'wada-12',
  'code': 'W-12',
  'name': 'Zeytin & Kül Grisi',
  'bg': '#F3F4F1',
  'surface': '#FAFBF9',
  'ink': '#20241E',
  'muted': '#5A6056',
  'accent': '#5C6F4A',
  'accent2': '#9E5B40',
  'border': '#D8DDD3',
  'colors': ['#F3F4F1', '#FAFBF9', '#5C6F4A', '#9E5B40', '#20241E']},
 {'id': 'wada-13',
  'code': 'W-13',
  'name': 'Gece Ormanı & Kehribar',
  'bg': '#111917',
  'surface': '#192421',
  'ink': '#ECF3F0',
  'muted': '#92A8A0',
  'accent': '#52B788',
  'accent2': '#E9A84C',
  'border': '#283934',
  'colors': ['#111917', '#192421', '#52B788', '#E9A84C', '#ECF3F0']},
 {'id': 'wada-14',
  'code': 'W-14',
  'name': 'Adaçayı & Koyu Kahve',
  'bg': '#F2F5F4',
  'surface': '#FFFFFF',
  'ink': '#221D1A',
  'muted': '#5E554F',
  'accent': '#5A7D76',
  'accent2': '#8D5B4C',
  'border': '#D6DFDC',
  'colors': ['#F2F5F4', '#FFFFFF', '#5A7D76', '#8D5B4C', '#221D1A']},
 {'id': 'wada-15',
  'code': 'W-15',
  'name': 'Porselen Mavisi & Mercan',
  'bg': '#F3F6F9',
  'surface': '#FFFFFF',
  'ink': '#1B263B',
  'muted': '#54657D',
  'accent': '#3A6EA5',
  'accent2': '#D96B52',
  'border': '#D5DFEA',
  'colors': ['#F3F6F9', '#FFFFFF', '#3A6EA5', '#D96B52', '#1B263B']},
 {'id': 'wada-16',
  'code': 'W-16',
  'name': 'Kestane & Sis Grisi',
  'bg': '#F5F4F2',
  'surface': '#FDFCFB',
  'ink': '#231E1C',
  'muted': '#5F5955',
  'accent': '#7F4F3E',
  'accent2': '#5C768D',
  'border': '#DFDCD7',
  'colors': ['#F5F4F2', '#FDFCFB', '#7F4F3E', '#5C768D', '#231E1C']},
 {'id': 'wada-17',
  'code': 'W-17',
  'name': 'Çam Yeşili & Krema',
  'bg': '#F4F6F4',
  'surface': '#FFFFFF',
  'ink': '#1B241E',
  'muted': '#526056',
  'accent': '#2D5A43',
  'accent2': '#C87D55',
  'border': '#D7E0DA',
  'colors': ['#F4F6F4', '#FFFFFF', '#2D5A43', '#C87D55', '#1B241E']},
 {'id': 'wada-18',
  'code': 'W-18',
  'name': 'Deniz Mavisi & Pirinç',
  'bg': '#F2F5F7',
  'surface': '#FFFFFF',
  'ink': '#17222D',
  'muted': '#4F6070',
  'accent': '#1F5673',
  'accent2': '#B98B38',
  'border': '#D4DEE6',
  'colors': ['#F2F5F7', '#FFFFFF', '#1F5673', '#B98B38', '#17222D']},
 {'id': 'wada-19',
  'code': 'W-19',
  'name': 'Leylak Gri & Mürdüm',
  'bg': '#F6F4F8',
  'surface': '#FFFFFF',
  'ink': '#221D29',
  'muted': '#5D5569',
  'accent': '#6D4C7D',
  'accent2': '#4C7A73',
  'border': '#DFD9E6',
  'colors': ['#F6F4F8', '#FFFFFF', '#6D4C7D', '#4C7A73', '#221D29']},
 {'id': 'wada-20',
  'code': 'W-20',
  'name': 'Terracotta & Buz Mavisi',
  'bg': '#F8F4F1',
  'surface': '#FFFFFF',
  'ink': '#221F1D',
  'muted': '#615A55',
  'accent': '#C05A42',
  'accent2': '#4A7C9B',
  'border': '#E4DBD4',
  'colors': ['#F8F4F1', '#FFFFFF', '#C05A42', '#4A7C9B', '#221F1D']},
 {'id': 'wada-21',
  'code': 'W-21',
  'name': 'Koyu Mürekkep & Altın',
  'bg': '#15171C',
  'surface': '#1E2128',
  'ink': '#F3F4F6',
  'muted': '#9CA3AF',
  'accent': '#D4A359',
  'accent2': '#639FAB',
  'border': '#2F3440',
  'colors': ['#15171C', '#1E2128', '#D4A359', '#639FAB', '#F3F4F6']},
 {'id': 'wada-22',
  'code': 'W-22',
  'name': 'Nane & Koyu Kiremit',
  'bg': '#F2F6F5',
  'surface': '#FFFFFF',
  'ink': '#1D2422',
  'muted': '#54625E',
  'accent': '#3E7C71',
  'accent2': '#B35443',
  'border': '#D5E2DF',
  'colors': ['#F2F6F5', '#FFFFFF', '#3E7C71', '#B35443', '#1D2422']},
 {'id': 'wada-23',
  'code': 'W-23',
  'name': 'Sıcak Bej & Çelik Mavi',
  'bg': '#F6F3EC',
  'surface': '#FDFBF7',
  'ink': '#1F242B',
  'muted': '#5B626C',
  'accent': '#3B6285',
  'accent2': '#B87344',
  'border': '#E1DBD0',
  'colors': ['#F6F3EC', '#FDFBF7', '#3B6285', '#B87344', '#1F242B']},
 {'id': 'wada-24',
  'code': 'W-24',
  'name': 'Kül Pembe & Orman',
  'bg': '#F8F4F5',
  'surface': '#FFFFFF',
  'ink': '#1F2622',
  'muted': '#5A635E',
  'accent': '#3A6B55',
  'accent2': '#B86B77',
  'border': '#E4DCE0',
  'colors': ['#F8F4F5', '#FFFFFF', '#3A6B55', '#B86B77', '#1F2622']},
 {'id': 'wada-25',
  'code': 'W-25',
  'name': 'Gök Mavisi & Ceviz',
  'bg': '#F3F6F9',
  'surface': '#FFFFFF',
  'ink': '#211C18',
  'muted': '#5E554E',
  'accent': '#3C789E',
  'accent2': '#8A5A3C',
  'border': '#D7E0E8',
  'colors': ['#F3F6F9', '#FFFFFF', '#3C789E', '#8A5A3C', '#211C18']},
 {'id': 'wada-26',
  'code': 'W-26',
  'name': 'Sarı Ochre & Lacivert',
  'bg': '#F8F5EE',
  'surface': '#FFFEFA',
  'ink': '#182232',
  'muted': '#536073',
  'accent': '#23436B',
  'accent2': '#C78D2E',
  'border': '#E3DEC8',
  'colors': ['#F8F5EE', '#FFFEFA', '#23436B', '#C78D2E', '#182232']},
 {'id': 'wada-27',
  'code': 'W-27',
  'name': 'Sisli Yeşil & Bakır',
  'bg': '#F2F5F3',
  'surface': '#FFFFFF',
  'ink': '#1D2420',
  'muted': '#55615A',
  'accent': '#467564',
  'accent2': '#BA6A4A',
  'border': '#D6DFDA',
  'colors': ['#F2F5F3', '#FFFFFF', '#467564', '#BA6A4A', '#1D2420']},
 {'id': 'wada-28',
  'code': 'W-28',
  'name': 'Koyu Slate & Mercan Gül',
  'bg': '#14181F',
  'surface': '#1D232D',
  'ink': '#F1F5F9',
  'muted': '#94A3B8',
  'accent': '#E07A7A',
  'accent2': '#67B7A5',
  'border': '#2C3545',
  'colors': ['#14181F', '#1D232D', '#E07A7A', '#67B7A5', '#F1F5F9']},
 {'id': 'wada-29',
  'code': 'W-29',
  'name': 'Keten & Derin Petrol',
  'bg': '#F5F3EE',
  'surface': '#FDFCF9',
  'ink': '#172429',
  'muted': '#516268',
  'accent': '#1E5F6E',
  'accent2': '#B5794C',
  'border': '#E0DDD3',
  'colors': ['#F5F3EE', '#FDFCF9', '#1E5F6E', '#B5794C', '#172429']},
 {'id': 'wada-30',
  'code': 'W-30',
  'name': 'Kireç Beyazı & Koyu Çivit',
  'bg': '#FAF9F6',
  'surface': '#FFFFFF',
  'ink': '#161B26',
  'muted': '#525B6E',
  'accent': '#243B6B',
  'accent2': '#B85D43',
  'border': '#E2DFD7',
  'colors': ['#FAF9F6', '#FFFFFF', '#243B6B', '#B85D43', '#161B26']}]
```[cite: 26]

**Akademik / Teknik Kaynaklar (Türkçe Özet):**
* **Autodesk Official Documentation (2024–2026) – *AutoCAD Command Reference & Developer Documentation* ve *AutoLISP Developer's Guide & Functions Reference*:** Komut sözdizimi, sistem değişkenleri, veri tipleri ve `(defun c:...)` / `(command ...)` otomasyon yapısının temel referansıdır.
* **ICOMOS (1996) – *Principles for the Recording of Monuments, Groups of Buildings and Sites*:** Mimari belgeleme ve rölövede ölçü doğruluğu, yöntemin açıklığı ve düzenli kayıt ilkelerini ortaya koyar.
* **ICOMOS Charter (2003) – *Principles for the Analysis, Conservation and Structural Restoration of Architectural Heritage*:** Koruma ve restorasyon süreçlerinde önce belgeleme ve tanı, ardından minimum müdahale ve özgün biçime saygı yaklaşımını temel alır.
* **Sanzo Wada (1933 / 2010) – *A Dictionary of Color Combinations (Haishoku Sōkan)*:** Çoklu renk uyumlarını sistematik biçimde sunan temel renk kuramı ve görsel tasarım kaynağıdır.

Bunu repodaki `data/knowledge_pool.py` dosyasına yapıştırıp pushladığında Render'daki `SyntaxError` ortadan kalkacaktır. Başka bir dosyada veya logda takılırsan paylaşabilirsin.
