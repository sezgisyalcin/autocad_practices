"""Akademik Kaynaklar Modülü — Rölöve, AutoCAD ve AutoLISP (Genişletilmiş Öğretici Modül)."""

ACADEMIC_SOURCES = [
    {
        "id": "roelove_fotogrametri_01",
        "topic": "Rölöve & Belgeleme",
        "lang": "EN",
        "lang_label": "İngilizce Orijinal + Türkçe Çeviri",
        "title": "Trilateration, Diagonal Ties and Geometric Verification in Architectural Survey",
        "institution": "CIPA / ICOMOS Heritage Documentation Principles (Open-Access Architectural Survey Guidance)",
        "open_access_note": "Açık erişim mimari belgeleme ve rölöve metodolojisi yayınlarından derlenmiş öğretici kaynak.",
        "original_text": (
            "Measured surveys of historic and existing buildings rely on redundant linear and diagonal measurements "
            "so that non-orthogonal corners, wall settlements and irregular bays can be reconstructed without forcing "
            "artificial right angles. Recording baseline lengths together with cross-diagonals allows every vertex to "
            "be checked geometrically rather than assumed square on site."
        ),
        "tr_text": (
            "Tarihi ve mevcut yapıların rölöveleri, dik olmayan köşelerin, duvar oturmalarının ve düzensiz "
            "açıklıkların sahada yapay dik açılar varsayılmadan yeniden kurulabilmesi için birbirini doğrulayan "
            "doğrusal ve köşegen (diyagonal) ölçülere dayanır. Baz uzunluklarının çapraz köşegenlerle birlikte "
            "kaydedilmesi, her köşe noktasının sahada kare kabul edilmek yerine geometrik olarak doğrulanmasını sağlar."
        ),
        "teaching_guide": [
            "Rölövede bir odanın veya mekânın yalnızca dört kenarını ölçmek şekli tek başına kilitlemez; iki karşı köşe arasındaki çapraz köşegen ölçüsü alınmadıkça paralelkenar yamulması tespit edilemez.",
            "AutoCAD'e aktarırken önce A ve B referans noktalarını yerleştirin, ardından A merkezli R1 yarıçaplı ve B merkezli R2 yarıçaplı iki çember (CIRCLE) çizin; iki çemberin kesişim noktası (INTERSECTION) C köşesinin gerçek konumunu verir.",
            "Ölçülen köşegen ile çizimden okunan mesafe arasında fark çıkarsa sahada şeridin sarkması, engel üzerinden eğimli ölçüm veya köşe hatası olup olmadığını kontrol edin."
        ],
        "code_snippet": """;;; Iki bilinen noktadan (pA, pB) r1 ve r2 mesafelerindeki cember kesisimlerini bulan LISP
(defun c:ROLKESISIM ( / pA pB r1 r2 d a h xm ym rx ry k1 k2)
  (setq pA (getpoint "\\nA noktasi: ")
        pB (getpoint pA "\\nB noktasi: ")
        r1 (getreal "\\nA-C mesafesi (r1): ")
        r2 (getreal "\\nB-C mesafesi (r2): "))
  (setq d (distance pA pB))
  (if (and (> d 0.0) (<= d (+ r1 r2)) (>= d (abs (- r1 r2))))
    (progn
      (setq a (/ (- (* r1 r1) (* r2 r2) (* d d)) (* -2.0 d)))
      (setq h (sqrt (max 0.0 (- (* r1 r1) (* a a)))))
      (setq xm (+ (car pA) (/ (* a (- (car pB) (car pA))) d))
            ym (+ (cadr pA) (/ (* a (- (cadr pB) (cadr pA))) d))
            rx (/ (* (- h) (- (cadr pB) (cadr pA))) d)
            ry (/ (* h (- (car pB) (car pA))) d)
            k1 (list (+ xm rx) (+ ym ry) 0.0)
            k2 (list (- xm rx) (- ym ry) 0.0))
      (command "_.CIRCLE" pA r1 "_.CIRCLE" pB r2 "_.POINT" k1 "_.POINT" k2)
      (princ "\\nKesisim noktalari isaretlendi.")
    )
    (princ "\\nUyari: Verilen mesafeler ucgen esitsizligini saglamiyor.")
  )
  (princ)
)""",
        "term_note": "Trilateration (üçgenleme): Açı ölçer kullanmadan yalnızca kenar ve köşegen uzunluklarıyla nokta koordinatı bulma yöntemi.",
    },
    {
        "id": "roelove_fotogrametri_02",
        "topic": "Rölöve & Belgeleme",
        "lang": "FR",
        "lang_label": "Fransızca Orijinal + Türkçe Çeviri",
        "title": "Échelles de Relevé, Précision Métrique et Organisation Graphique",
        "institution": "Ministère de la Culture — Principes de Documentation et Relevé du Patrimoine (Accès Ouvert)",
        "open_access_note": "Açık erişim kültürel miras belgeleme ve rölöve metodolojisi yayınlarından uyarlanmış iki dilli öğretici kaynak.",
        "original_text": (
            "Le choix de l'échelle d'un relevé conditionne directement le niveau de détail graphique, la "
            "tolérance métrique admissible et la lisibilité finale de la planche. Une restitution à grande "
            "échelle (1:20 ou 1:50) exige la représentation des appareils, feuillures et déformations, tandis "
            "qu'un plan d'ensemble à plus petite échelle privilégie la structure spatiale et la hiérarchie des traits."
        ),
        "tr_text": (
            "Bir rölövenin ölçek seçimi; grafik ayrıntı düzeyini, kabul edilebilir ölçü toleransını ve "
            "paftanın son okunabilirliğini doğrudan belirler. Büyük ölçekli bir çizim (1:20 veya 1:50) "
            "taş örgü/derz düzenini, kasa/söve profillerini ve deformasyonları göstermeyi gerektirirken; "
            "daha küçük ölçekli genel plan mekânsal kurguyu ve çizgi hiyerarşisini öne çıkarır."
        ),
        "teaching_guide": [
            "Çizime başlamadan önce çizim birimini (örneğin 1 birim = 1 mm veya 1 cm) sabitleyin; aynı çizimde yarısını mm, yarısını cm girmek en yaygın ve yıkıcı ölçek hatasıdır.",
            "1:100 planda her 2 mm'lik mikro derzi çizmek paftayı karartır; buna karşılık 1:20 cephe/detay rölövesinde duvarı yalnızca tek kalın çizgiyle geçmek bilgi kaybına yol açar.",
            "Rölövede mevcut durum çizgileri ile restorasyon/tamamlama önerileri aynı katmana karışmamalıdır; AutoLISP ile standart katmanları başlangıçta otomatik oluşturmak düzeni korur."
        ],
        "code_snippet": """;;; Rolove icin standart katmanlari guvenli sekilde olusturan LISP komutu
(defun c:ROLKATMAN ( / katmanlar k ad renk cizgi)
  (setq katmanlar '(
    ("ROL_AKSLAR"   "7" "CENTER")
    ("ROL_DUVAR"    "1" "Continuous")
    ("ROL_DOGRAMA"  "3" "Continuous")
    ("ROL_KOT_METN" "4" "Continuous")
    ("ROL_BOZULMA"  "2" "DASHED")
  ))
  (foreach k katmanlar
    (setq ad (car k) renk (cadr k) cizgi (caddr k))
    (if (not (tblsearch "LAYER" ad))
      (progn
        (if (and (/= cizgi "Continuous") (not (tblsearch "LTYPE" cizgi)))
          (command "_.LINETYPE" "_Load" cizgi "acad.lin" "")
        )
        (command "_.LAYER" "_Make" ad "_Color" renk ad "")
        (if (tblsearch "LTYPE" cizgi)
          (command "_.LAYER" "_LType" cizgi ad "")
        )
      )
    )
  )
  (princ "\\nRolove katmanlari hazirlandi.")
  (princ)
)""",
        "term_note": "Échelle de relevé (rölöve ölçeği): Arazi ölçülerinin çizim düzlemine aktarılma oranı ve buna bağlı grafik genelleme düzeyi.",
    },
    {
        "id": "cad_koordinat_03",
        "topic": "AutoCAD Temelleri",
        "lang": "EN",
        "lang_label": "İngilizce Orijinal + Türkçe Çeviri",
        "title": "Cartesian, Relative and Polar Coordinate Entry in Precision CAD Drafting",
        "institution": "Open Engineering & Technical Graphics Curriculum (Open CAD Drafting Notes)",
        "open_access_note": "Açık erişim teknik resim ve CAD ders notlarından derlenen koordinat ve açı sistemi anlatımı.",
        "original_text": (
            "Precision computer-aided drafting replaces freehand estimation with explicit coordinate definitions: "
            "absolute coordinates reference the origin, relative coordinates (@dx,dy) measure displacement from "
            "the previous point, and polar coordinates (@distance<angle) define a point by radial distance and "
            "counter-clockwise angle from the positive X axis."
        ),
        "tr_text": (
            "Hassas bilgisayar destekli çizim, serbest el tahmininin yerine açık koordinat tanımlarını koyar: "
            "mutlak koordinatlar orijini referans alır, bağıl koordinatlar (@dx,dy) önceki noktadan yer "
            "değiştirmeyi ölçer ve kutupsal koordinatlar (@mesafe<açı) bir noktayı pozitif X ekseninden "
            "saat ibresinin ters yönünde ölçülen açı ve radyal mesafeyle tanımlar."
        ),
        "teaching_guide": [
            "Zincirleme çizim yaparken her noktada (0,0) tabanlı mutlak koordinat hesaplamak yorucudur; önceki noktadan 150 sağa, 80 yukarı gitmek için @150,80 yazmak çok daha hızlıdır.",
            "Eğimli duvar veya yıldız kolu çizerken @100<45 yazdığınızda uzunluk 100 birim, açı sağdan (0°) saatin tersine 45° olur.",
            "AutoLISP'te (polar pt ang dist) fonksiyonu tam olarak bu mantığı programatik olarak yapar; ancak ang değerini derece değil radyan (örneğin (* 45.0 (/ pi 180.0))) vermeniz gerekir."
        ],
        "code_snippet": """;;; Dereceyi radyana ceviren ve (polar) ile acili cizgi cizen LISP ornegi
(defun deg->rad (d) (* d (/ pi 180.0)))

(defun c:ACILICIZGI ( / p1 boy aci p2)
  (setq p1  (getpoint "\\nBaslangic noktasi: ")
        boy (getreal  "\\nUzunluk: ")
        aci (getreal  "\\nAci (derece, 0=sag, +CCW): "))
  (if (and p1 boy aci)
    (progn
      (setq p2 (polar p1 (deg->rad aci) boy))
      (command "_.LINE" p1 p2 "")
    )
  )
  (princ)
)""",
        "term_note": "Polar coordinates (kutupsal koordinatlar): Uzaklık ve açı bileşenleriyle nokta tanımlama; AutoCAD'de 0° sağda (+X) başlar ve saat yönünün tersine (CCW) artar.",
    },
    {
        "id": "cad_duzenleme_04",
        "topic": "AutoCAD Temelleri",
        "lang": "EN",
        "lang_label": "İngilizce Orijinal + Türkçe Çeviri",
        "title": "Constructive Editing Workflows: Offset, Trim, Extend and Fillet Discipline",
        "institution": "University CAD & Architectural Detailing Open Courseware",
        "open_access_note": "Açık erişim CAD düzenleme komutları ve teknik çizim temizliği üzerine hazırlanmış öğretici kaynak.",
        "original_text": (
            "Efficient drafting rarely draws every segment from scratch; instead, designers construct primary "
            "axes and boundaries, generate parallel wall or clearance offsets, intersect or trim excess linework, "
            "and join corners cleanly with zero or positive fillet radii while keeping object snaps active."
        ),
        "tr_text": (
            "Verimli çizimde nadiren her parça sıfırdan çizilir; bunun yerine tasarımcılar önce ana aksları "
            "ve sınırları kurar, paralel duvar veya pay ötelemeleri üretir, fazla çizgileri kesiştirip "
            "budar ve kenetlenmeleri açık tutarak sıfır veya pozitif yuvarlatma yarıçapıyla köşeleri temizce birleştirir."
        ),
        "teaching_guide": [
            "Duvar kalınlığı verecekken iki ayrı çizgiyi göz kararı çizmek yerine tek ekseni OFFSET (O) ile duvar kalınlığı kadar öteleyin; böylece paralellik garanti altına alınır.",
            "Kesişen ama tam köşede birleşmeyen iki doğruyu kesip uzatmak yerine FILLET (F) komutunda yarıçapı 0 (R -> 0) yapıp iki çizgiye tıklamak tek hamlede temiz köşe verir.",
            "Komut içinde yanlışlıkla ayarlanan FILLETRAD veya CHAMFERA değerleri sonraki çizimleri de etkiler; kod yazarken veya standart şablon kurarken bu değişkenleri bilinçli yönetin."
        ],
        "code_snippet": """;;; Iki cizgiyi keskin kosede (R=0) birlestiren ve eski FILLETRAD degerini koruyan LISP
(defun c:KESKINKOSE ( / old_rad e1 e2)
  (setq old_rad (getvar "FILLETRAD"))
  (setvar "FILLETRAD" 0.0)
  (setq e1 (entsel "\\nBirinci cizgiyi secin: ")
        e2 (entsel "\\nIkinci cizgiyi secin: "))
  (if (and e1 e2)
    (command "_.FILLET" e1 e2)
  )
  (setvar "FILLETRAD" old_rad)
  (princ)
)""",
        "term_note": "FILLETRAD: AutoCAD'de FILLET komutunun varsayılan köşe yuvarlatma yarıçapını tutan sistem değişkeni; 0.0 yapıldığında keskin köşe birleşimi sağlar.",
    },
    {
        "id": "lisp_veri_yapilari_05",
        "topic": "AutoLISP Programlama",
        "lang": "EN",
        "lang_label": "İngilizce Orijinal + Türkçe Çeviri",
        "title": "AutoLISP Expressions, Lists, Point Manipulation and Local Variable Scope",
        "institution": "Open-Access AutoLISP & CAD Customization Handbook",
        "open_access_note": "Açık erişim AutoLISP programlama kılavuzlarından önek (prefix) gösterim, liste ve kapsam kuralları.",
        "original_text": (
            "AutoLISP uses prefix parenthesized notation in which the operator appears first inside parentheses, "
            "such as (+ (* 2.0 15.0) 5.0). Two-dimensional and three-dimensional points are represented as lists "
            "of real numbers, accessed via car and cadr, while localizing symbols after a slash in defun prevents "
            "accidental state leakage across commands."
        ),
        "tr_text": (
            "AutoLISP, operatörün parantez içinde ilk sırada yer aldığı önek (prefix) parantezli yazım kullanır; "
            "(+ (* 2.0 15.0) 5.0) ifadesi buna örnektir. İki ve üç boyutlu noktalar gerçek sayılardan oluşan "
            "listeler olarak tutulur, car ve cadr ile okunur; defun tanımında eğik çizgi (/) sonrasında yerel "
            "değişken tanımlamak ise komutlar arasında istenmeyen durum sızıntısını önler."
        ),
        "teaching_guide": [
            "Matematikteki 10 + 20 * 3 ifadesi AutoLISP'te (+ 10 (* 20 3)) biçiminde yazılır; her açılan parantezin karşılığında kapanan parantez bulunmalıdır.",
            "Bir nokta listesinden X değerini almak için (car pt), Y değerini almak için (cadr pt) kullanın; yeni bir nokta üretirken (list (+ (car pt) dx) (+ (cadr pt) dy) 0.0) yazabilirsiniz.",
            "Komut başında (defun c:KOMUT (/ x y p1 p2) ...) şeklinde yerel değişken listesi vermek, başka bir LISP rutiniyle aynı değişken adını kullandığınızda çakışmayı engeller."
        ],
        "code_snippet": """;;; Nokta listesi bilesenlerini okuyup dikdortgen cizen LISP ornegi
(defun c:DIKDORTGENXY ( / p0 gen yuk p1)
  (setq p0  (getpoint "\\nSol alt kose: ")
        gen (getreal  "\\nGenislik (X): ")
        yuk (getreal  "\\nYukseklik (Y): "))
  (if (and p0 gen yuk)
    (progn
      (setq p1 (list (+ (car p0) gen) (+ (cadr p0) yuk) (caddr p0)))
      (command "_.RECTANG" p0 p1)
    )
  )
  (princ)
)""",
        "term_note": "car / cadr: LISP'te listenin ilk (X) ve ikinci (Y) elemanını döndüren temel liste erişim fonksiyonları.",
    },
    {
        "id": "lisp_dongu_secim_06",
        "topic": "AutoLISP Programlama",
        "lang": "EN",
        "lang_label": "İngilizce Orijinal + Türkçe Çeviri",
        "title": "Iteration Constructs and Filtered Selection Sets (ssget) in AutoLISP",
        "institution": "Open CAD Automation & LISP Reference Notes",
        "open_access_note": "Açık erişim AutoLISP otomasyon notlarından döngüler ve DXF filtreli seçim kümeleri anlatımı.",
        "original_text": (
            "Repetitive geometric generation in AutoLISP relies on repeat, while and foreach loops, whereas batch "
            "editing of existing drawing entities uses selection sets created with ssget. Supplying DXF group "
            "filters such as entity type (0) and layer name (8) allows routines to target only intended objects "
            "before iterating by index from 0 to (1- (sslength ss))."
        ),
        "tr_text": (
            "AutoLISP'te tekrarlayan geometri üretimi repeat, while ve foreach döngülerine dayanırken; mevcut "
            "çizim nesnelerinin toplu düzenlenmesi ssget ile oluşturulan seçim kümelerini kullanır. Nesne tipi (0) "
            "ve katman adı (8) gibi DXF grup filtreleri vermek, rutinlerin 0'dan (1- (sslength ss)) değerine "
            "kadar dizinle tarama yapmadan önce yalnızca hedeflenen nesnelere odaklanmasını sağlar."
        ),
        "teaching_guide": [
            "Çokgen köşeleri, radyal çizgiler veya yıldız ışınları üretirken aynı satırı kopyala-yapıştır yapmak yerine repeat veya while döngüsü kullanın; açı artışını döngü sayacından hesaplayın.",
            "Çizimdeki tüm duvar çizgilerini bulmak için (ssget '((0 . \"LINE\") (8 . \"DUVAR\"))) yazabilirsiniz; sonuç nil değilse (sslength ss) ile adedini öğrenip (ssname ss i) ile tek tek alabilirsiniz.",
            "while döngüsü yazarken döngü sonunda sayacı artırmayı ((setq i (1+ i))) unutursanız sonsuz döngü oluşabilir; her zaman çıkış koşulunun ilerlediğini doğrulayın."
        ],
        "code_snippet": """;;; Secilen nesneler arasindaki LINE nesnelerinin toplam uzunlugunu hesaplayan LISP
(defun c:TOPLAMBOY ( / ss i n en ed p1 p2 top)
  (setq top 0.0)
  (if (setq ss (ssget '((0 . "LINE"))))
    (progn
      (setq i 0 n (sslength ss))
      (while (< i n)
        (setq en (ssname ss i)
              ed (entget en)
              p1 (cdr (assoc 10 ed))
              p2 (cdr (assoc 11 ed)))
        (if (and p1 p2)
          (setq top (+ top (distance p1 p2)))
        )
        (setq i (1+ i))
      )
      (princ (strcat "\\nSecilen LINE sayisi: " (itoa n) " | Toplam uzunluk: " (rtos top 2 2)))
    )
    (princ "\\nSecimde LINE nesnesi bulunamadi.")
  )
  (princ)
)""",
        "term_note": "ssget / sslength / ssname: AutoLISP'te seçim kümesi oluşturan, eleman sayısını veren ve sıradaki nesnenin adını (ename) döndüren fonksiyonlar.",
    },
    {
        "id": "lisp_dxf_entmake_07",
        "topic": "AutoLISP Programlama",
        "lang": "EN",
        "lang_label": "İngilizce Orijinal + Türkçe Çeviri",
        "title": "Direct Entity Creation with entmake and Association List Editing via entget / entmod",
        "institution": "Open CAD Database & DXF Programming Documentation",
        "open_access_note": "Açık erişim DXF ve AutoLISP veritabanı programlama kaynaklarından derlenen nesne üretme ve düzenleme rehberi.",
        "original_text": (
            "While (command ...) simulates interactive keyboard entry, (entmake ...) constructs drawing entities "
            "directly from association lists of DXF group codes without invoking command prompts or object snap "
            "side effects. Existing entities can be inspected with (entget en), modified in memory with (subst ...), "
            "and committed back to the drawing database with (entmod ...)."
        ),
        "tr_text": (
            "(command ...) etkileşimli klavye girişini taklit ederken; (entmake ...), komut istemlerini veya "
            "kenetlenme (OSNAP) yan etkilerini çağırmadan DXF grup kodlarından oluşan ilişki listeleriyle "
            "doğrudan çizim nesneleri üretir. Mevcut nesneler (entget en) ile incelenebilir, bellekte "
            "(subst ...) ile değiştirilebilir ve (entmod ...) ile çizim veritabanına işlenebilir."
        ),
        "teaching_guide": [
            "Kullanıcının ekranında OSNAP açıkken (command \"_.LINE\" ...) çağırmak bazen yakındaki bir noktaya yapışmaya neden olabilir; (entmake) ise verdiğiniz tam (cons 10 p1) ve (cons 11 p2) koordinatlarına çizgi koyar.",
            "Bir nesnenin DXF listesini görmek için çizimde bir çizgi seçip komut satırına (entget (car (entsel))) yazabilirsiniz; 8 numaralı grup kodu katmanı, 10/11 başlangıç/bitiş noktalarını gösterir.",
            "Mevcut bir nesnenin katmanını değiştirmek için (entmod (subst (cons 8 \"YENIKATMAN\") (assoc 8 ed) ed)) kalıbını kullanabilirsiniz."
        ],
        "code_snippet": """;;; (entmake) ile dogrudan merkez eksen cizgisi ureten LISP fonksiyonu
(defun make-line (p1 p2 lay)
  (entmake (list
    '(0 . "LINE")
    (cons 8 lay)
    (cons 10 p1)
    (cons 11 p2)
  ))
)

(defun c:EKSENARTI ( / c r p1 p2 p3 p4)
  (setq c (getpoint "\\nMerkez nokta: ")
        r (getreal  "\\nYaricap/uzanti: "))
  (if (and c r (> r 0.0))
    (progn
      (setq p1 (list (- (car c) r) (cadr c) 0.0)
            p2 (list (+ (car c) r) (cadr c) 0.0)
            p3 (list (car c) (- (cadr c) r) 0.0)
            p4 (list (car c) (+ (cadr c) r) 0.0))
      (make-line p1 p2 "0")
      (make-line p3 p4 "0")
    )
  )
  (princ)
)""",
        "term_note": "entmake / entget / entmod: AutoLISP'te DXF çiftleriyle (noktalı liste: (grup_kodu . değer)) çizim veritabanı nesneleri üreten ve güncelleyen fonksiyonlar.",
    },
    {
        "id": "lisp_hata_uygulama_08",
        "topic": "AutoLISP Programlama",
        "lang": "EN",
        "lang_label": "İngilizce Orijinal + Türkçe Çeviri",
        "title": "Input Validation with initget, Error Recovery and Defensive AutoLISP Design",
        "institution": "Open CAD Software Engineering & LISP Best Practices",
        "open_access_note": "Açık erişim AutoLISP hata ayıklama, kullanıcı girdisi doğrulama ve güvenli komut tasarımı rehberi.",
        "original_text": (
            "Robust AutoLISP commands anticipate invalid inputs, zero or negative dimensions, null selections "
            "and user cancellation. Calling (initget ...) immediately before getreal, getint or getpoint "
            "constrains acceptable values, while restoring saved system variables inside a custom *error* "
            "handler prevents drawing modes from remaining altered after an interruption."
        ),
        "tr_text": (
            "Sağlam AutoLISP komutları geçersiz girdileri, sıfır veya negatif ölçüleri, boş seçimleri ve "
            "kullanıcı iptallerini öngörür. getreal, getint veya getpoint çağrısından hemen önce (initget ...) "
            "kullanmak kabul edilebilir değerleri sınırlar; özel bir *error* işleyicisi içinde kayıtlı sistem "
            "değişkenlerini geri yüklemek ise kesinti sonrası çizim modlarının bozuk kalmasını önler."
        ),
        "teaching_guide": [
            "Kullanıcı yarıçap girerken -25 veya 0 yazarsa çizim bozulur; (initget 6) çağrısı (2 = sıfırı engelle, 4 = negatifi engelle, 2+4=6) geçersiz sayıyı daha girerken reddeder.",
            "Bir komutu çalıştırırken ortasında ESC basarsanız, geçici olarak değiştirdiğiniz sistem değişkenleri eski haline dönmeyebilir; yerel bir hata yakalayıcı ile bunları geri almak profesyonel bir yaklaşımdır.",
            "Yeni bir LISP komutu yazarken önce küçük bir parçayı (örneğin yalnızca nokta hesabını) test edin, komut satırında sonucun beklediğiniz gibi geldiğini gördükten sonra çizim ve döngü kısmını ekleyin."
        ],
        "code_snippet": """;;; (initget 6) ile pozitif yaricap alip cember cizen guvenli LISP komutu
(defun c:GUVENLICEMBER ( / c r)
  (setq c (getpoint "\\nCember merkezi: "))
  (if c
    (progn
      (initget 6)
      (setq r (getreal "\\nYaricap (0 ve negatif olamaz): "))
      (if r
        (command "_.CIRCLE" c r)
        (princ "\\nGecerli bir yaricap girilmedi.")
      )
    )
  )
  (princ)
)""",
        "term_note": "initget bit kodları: 1 = boş girişi engeller, 2 = sıfırı engeller, 4 = negatif sayıları engeller (örneğin 6 = sıfır ve negatif engeli).",
    },
]


def build_academic_svg(source_id):
    w, h = 1560, 900
    title_map = {
        "roelove_fotogrametri_01": (
            "1. Rölöve Üçgenlemesi &amp; Kesişim Doğrulaması (x3+)",
            "ICOMOS / CIPA RÖLÖVE",
            "Rölövede çapraz ölçülerin çember kesişimine aktarılması ve AutoLISP ile kenar/köşegen kontrolü.",
        ),
        "roelove_fotogrametri_02": (
            "2. Rölöve Ölçeği, Hassasiyet ve Katman Otomasyonu (x3+)",
            "RÖLÖVE METODOLOJİSİ",
            "Farklı ölçeklerde doğru çizim yoğunluğu ve AutoLISP (tblsearch) ile güvenli katman oluşturma.",
        ),
        "cad_koordinat_03": (
            "3. CAD Koordinat Sistemleri ve AutoLISP (polar) Mantığı (x3+)",
            "KOORDİNAT &amp; RADYAN",
            "Mutlak/bağıl/kutupsal koordinatlar ve AutoLISP'te derece-radyan dönüşümüyle (polar) kullanımı.",
        ),
        "cad_duzenleme_04": (
            "4. CAD Düzenleme Komutları ve Sistem Değişkenleri (x3+)",
            "OFFSET / TRIM / FILLET",
            "OFFSET, TRIM, EXTEND ve FILLET çalışma mantığı ve OSMODE/FILLETRAD sistem değişkenlerinin korunması.",
        ),
        "lisp_veri_yapilari_05": (
            "5. AutoLISP Veri Tipleri, Listeler ve Yerel Değişkenler (x3+)",
            "AUTOLISP TEMELLERİ",
            "LISP'te liste/nokta erişimi (car, cadr, nth), yerel değişken (/) ve (polar) ile kapalı polyline kurulumu.",
        ),
        "lisp_dongu_secim_06": (
            "6. AutoLISP Döngüler ve Seçim Kümeleri (ssget) (x3+)",
            "DÖNGÜ &amp; SSGET",
            "repeat/while/foreach döngüleri ve DXF filtreli (ssget) seçim kümesi tarama mantığı.",
        ),
        "lisp_dxf_entmake_07": (
            "7. DXF Veritabanı: (entget), (entmod) ve (entmake) (x3+)",
            "DXF &amp; ENTMAKE",
            "AutoCAD çizim veritabanında nesne okuma, güncelleme ve (entmake) ile doğrudan geometri üretme.",
        ),
        "lisp_hata_uygulama_08": (
            "8. AutoLISP Hata Yönetimi, (initget) ve Temiz Kod (x3+)",
            "HATA YÖNETİMİ &amp; LISP",
            "initget ile güvenli kullanıcı girdisi, *error* ile sistem değişkeni geri yükleme ve modüler LISP yapısı.",
        ),
    }
    t_title, t_badge, t_cap = title_map.get(
        source_id,
        (
            "Akademik Kaynak Şeması — Rölöve, AutoCAD ve AutoLISP (x3+)",
            "AÇIK ERİŞİM REHBER",
            "Açık erişim rölöve, AutoCAD ve AutoLISP ilkelerinin adım adım uygulama şeması.",
        ),
    )
    body = (
        '<rect x="60" y="110" width="680" height="680" rx="12" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>'
        '<text x="84" y="148" font-size="18" font-weight="700" fill="#0f172a">Geometrik Doğrulama &amp; CAD Komut Mantığı</text>'
        '<polygon points="160,640 620,640 390,230" fill="#eff6ff" stroke="#1d4ed8" stroke-width="3"/>'
        '<circle cx="160" cy="640" r="8" fill="#dc2626"/><circle cx="620" cy="640" r="8" fill="#dc2626"/><circle cx="390" cy="230" r="8" fill="#16a34a"/>'
        '<line x1="160" y1="640" x2="390" y2="230" stroke="#475569" stroke-width="2" stroke-dasharray="8,6"/>'
        '<line x1="620" y1="640" x2="390" y2="230" stroke="#475569" stroke-width="2" stroke-dasharray="8,6"/>'
        '<text x="390" y="672" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle">Referans Baz &amp; Ölçülen Kenarlar</text>'
        '<text x="215" y="425" font-size="14" font-weight="700" fill="#1d4ed8">R1 / Mesafe 1</text>'
        '<text x="505" y="425" font-size="14" font-weight="700" fill="#1d4ed8">R2 / Mesafe 2</text>'
        '<text x="390" y="206" font-size="15" font-weight="700" fill="#15803d" text-anchor="middle">Hedef Nokta / Kesişim</text>'
        '<rect x="790" y="110" width="710" height="680" rx="12" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>'
        '<text x="820" y="148" font-size="18" font-weight="700" fill="#0f172a">Uygulama &amp; AutoLISP Öğrenme Adımları</text>'
        '<rect x="820" y="180" width="650" height="125" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>'
        '<text x="840" y="212" font-size="16" font-weight="700" fill="#1d4ed8">1. Ölçü / Girdi Doğrulama</text>'
        '<text x="840" y="242" font-size="14" fill="#334155">Koordinat, açı veya rölöve kenarını netleştir; (initget) ile geçersiz değeri engelle.</text>'
        '<text x="840" y="268" font-size="14" fill="#334155">Açı hesaplarında dereceyi radyana (* deg (/ pi 180.0)) çevirmeyi unutma.</text>'
        '<rect x="820" y="325" width="650" height="125" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>'
        '<text x="840" y="357" font-size="16" font-weight="700" fill="#0f766e">2. CAD Komutu veya (entmake)</text>'
        '<text x="840" y="387" font-size="14" fill="#334155">OFFSET, TRIM, FILLET veya (entmake) ile nesne üret; katman (LAYER) disiplinini koru.</text>'
        '<text x="840" y="413" font-size="14" fill="#334155">OSMODE ve FILLETRAD gibi sistem değişkenlerini iş bitiminde eski haline döndür.</text>'
        '<rect x="820" y="470" width="650" height="135" rx="10" fill="#eff6ff" stroke="#93c5fd"/>'
        '<text x="840" y="502" font-size="16" font-weight="700" fill="#1e3a8a">3. Döngü, Seçim Kümesi &amp; Test</text>'
        '<text x="840" y="532" font-size="14" fill="#1e293b">repeat / while / foreach ve (ssget) filtreleriyle çoklu nesneleri güvenle işle.</text>'
        '<text x="840" y="558" font-size="14" fill="#1e293b">Komut satırında küçük parçaları test edip APPLOAD ile güncel .lsp dosyasını yükle.</text>'
    )
    return (
        f'<svg viewBox="0 0 {w} {h}" width="100%" '
        f'xmlns="http://www.w3.org/2000/svg" '
        f'style="background:#f8fafc;border:1.5px solid #cbd5e1;border-radius:14px;'
        f'font-family:Inter,Arial,sans-serif;max-width:100%;height:auto;display:block;">'
        "<defs>"
        f'<pattern id="acadGrid_{source_id}" width="32" height="32" patternUnits="userSpaceOnUse">'
        f'<path d="M 32 0 L 0 0 0 32" fill="none" stroke="#e2e8f0" stroke-width="1"/>'
        "</pattern>"
        f'<marker id="acadArrow_{source_id}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        '<path d="M 0 1 L 10 5 L 0 9 z" fill="#1d4ed8"/>'
        "</marker>"
        "</defs>"
        f'<rect width="{w}" height="{h}" fill="url(#acadGrid_{source_id})"/>'
        f'<rect x="24" y="20" width="{w - 48}" height="56" rx="10" fill="#0f172a"/>'
        f'<text x="42" y="55" font-size="22" font-weight="700" fill="#f8fafc">{t_title}</text>'
        f'<rect x="{w - 290}" y="30" width="246" height="36" rx="18" fill="#1d4ed8"/>'
        f'<text x="{w - 167}" y="53" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">{t_badge}</text>'
        f"{body}"
        f'<rect x="24" y="{h - 64}" width="{w - 48}" height="42" rx="8" fill="#eff6ff" stroke="#bfdbfe"/>'
        f'<text x="40" y="{h - 38}" font-size="14" font-weight="600" fill="#1e3a8a">{t_cap}</text>'
        "</svg>"
    )
