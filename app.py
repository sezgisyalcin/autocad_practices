from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AutoCAD & AutoLISP Mimari & Rölöve Rehberi</title>
    <style>
        :root {
            --bg-main: #f4f7f6;
            --bg-card: #ffffff;
            --accent-blue: #a8d8ea;
            --accent-pink: #f3d1dc;
            --accent-green: #d4edda;
            --text-dark: #2c3e50;
            --text-muted: #5f6c7b;
            --border-color: #dce4e7;
            --code-bg: #23272e;
            --code-text: #98c379;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Calibri', 'Segoe UI', sans-serif;
            background-color: var(--bg-main);
            color: var(--text-dark);
            line-height: 1.6;
        }
        header {
            background: linear-gradient(135deg, var(--accent-blue), var(--accent-pink));
            padding: 2rem 1rem;
            text-align: center;
            border-bottom: 2px solid var(--border-color);
        }
        header h1 { font-size: 2.1rem; margin-bottom: 0.3rem; }
        header p { font-size: 1.05rem; color: var(--text-dark); }
        .container {
            max-width: 1120px;
            margin: 2rem auto;
            padding: 0 1rem;
            display: grid;
            grid-template-columns: 300px 1fr;
            gap: 1.5rem;
        }
        .sidebar, .content-area {
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 1.4rem;
        }
        .sidebar h3 {
            font-size: 1.05rem;
            margin: 1rem 0 0.6rem 0;
            padding-bottom: 0.3rem;
            border-bottom: 1px solid var(--border-color);
            color: var(--text-muted);
        }
        .sidebar h3:first-child { margin-top: 0; }
        .lesson-btn {
            display: block;
            width: 100%;
            text-align: left;
            padding: 0.65rem 0.85rem;
            margin-bottom: 0.4rem;
            background: var(--bg-main);
            border: 1px solid var(--border-color);
            border-radius: 6px;
            cursor: pointer;
            font-family: inherit;
            font-size: 0.95rem;
            transition: all 0.2s;
        }
        .lesson-btn:hover { background-color: #e8f4f8; }
        .lesson-btn.active {
            background-color: var(--accent-blue);
            font-weight: bold;
            border-color: #89c4da;
        }
        .lesson-btn.lisp-btn.active {
            background-color: var(--accent-pink);
            border-color: #e2b4c3;
        }
        .cmd-box {
            background: var(--code-bg);
            color: var(--code-text);
            padding: 1.1rem;
            border-radius: 6px;
            font-family: 'Consolas', 'Courier New', monospace;
            font-size: 0.9rem;
            margin: 1rem 0;
            overflow-x: auto;
            white-space: pre-wrap;
        }
        .note-box {
            background: #eef7fa;
            border-left: 4px solid var(--accent-blue);
            padding: 0.9rem 1rem;
            margin: 1rem 0;
            border-radius: 0 6px 6px 0;
            font-size: 0.95rem;
        }
        .simulator-grid {
            margin-top: 1.8rem;
            padding-top: 1.5rem;
            border-top: 2px solid var(--border-color);
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1.2rem;
        }
        .sim-card, .lisp-builder-card {
            background: var(--bg-main);
            padding: 1.1rem;
            border-radius: 6px;
            border: 1px solid var(--border-color);
        }
        .lisp-builder-card {
            margin-top: 1.4rem;
        }
        .sim-card h4, .lisp-builder-card h4 { margin-bottom: 0.5rem; }
        input[type="text"], textarea {
            width: 100%;
            padding: 0.6rem;
            border: 1px solid var(--border-color);
            border-radius: 4px;
            font-family: 'Consolas', monospace;
            font-size: 0.9rem;
            margin-bottom: 0.6rem;
        }
        textarea {
            background-color: var(--code-bg);
            color: var(--code-text);
            min-height: 180px;
            resize: vertical;
            line-height: 1.45;
        }
        .builder-controls {
            display: flex;
            gap: 0.6rem;
            align-items: center;
            flex-wrap: wrap;
        }
        .builder-controls input[type="text"] {
            width: 240px;
            margin-bottom: 0;
        }
        button.run-btn {
            padding: 0.55rem 1.1rem;
            background-color: var(--accent-blue);
            border: 1px solid var(--border-color);
            border-radius: 4px;
            cursor: pointer;
            font-weight: bold;
            font-family: inherit;
            transition: opacity 0.2s;
        }
        button.run-btn:hover { opacity: 0.88; }
        button.run-btn.lisp-run { background-color: var(--accent-pink); }
        button.run-btn.download-btn { background-color: var(--accent-green); }
        .sim-output {
            margin-top: 0.7rem;
            font-size: 0.92rem;
            min-height: 1.8rem;
        }
        @media (max-width: 860px) {
            .container { grid-template-columns: 1fr; }
            .simulator-grid { grid-template-columns: 1fr; }
            .builder-controls input[type="text"] { width: 100%; }
        }
    </style>
</head>
<body>
    <header>
        <h1>AutoCAD & AutoLISP Mimari & Rölöve Rehberi</h1>
        <p>Mimari Çizim, Rölöve Triangülasyonu, Duvar/Aks ve Otomasyon Betikleri</p>
    </header>

    <div class="container">
        <aside class="sidebar">
            <h3>Bölüm 1: AutoCAD & Rölöve</h3>
            <button class="lesson-btn active" onclick="loadLesson(0, this)">1. Temel Çizim (Draw)</button>
            <button class="lesson-btn" onclick="loadLesson(1, this)">2. Düzenleme (Modify)</button>
            <button class="lesson-btn" onclick="loadLesson(2, this)">3. Katmanlar (Layers)</button>
            <button class="lesson-btn" onclick="loadLesson(3, this)">4. Rölöve Çizim Tekniği (Triangülasyon)</button>
            <button class="lesson-btn" onclick="loadLesson(4, this)">5. Ölçülendirme ve Bloklar</button>

            <h3>Bölüm 2: AutoLISP Otomasyonu</h3>
            <button class="lesson-btn lisp-btn" onclick="loadLesson(5, this)">6. AutoLISP Nedir & Nasıl Yüklenir?</button>
            <button class="lesson-btn lisp-btn" onclick="loadLesson(6, this)">7. Sözdizimi ve Değişkenler</button>
            <button class="lesson-btn lisp-btn" onclick="loadLesson(7, this)">8. Mimari Örnek: Otomatik Kot</button>
            <button class="lesson-btn lisp-btn" onclick="loadLesson(8, this)">9. Mimari Örnek: Blok Sayıcı</button>
            <button class="lesson-btn lisp-btn" onclick="loadLesson(9, this)">10. Mimari Örnek: Çift Çizgi Duvar</button>
            <button class="lesson-btn lisp-btn" onclick="loadLesson(10, this)">11. Mimari Örnek: Aks Baloncuğu</button>
            <button class="lesson-btn lisp-btn" onclick="loadLesson(11, this)">12. Rölöve Örnek: Triangülasyon Noktası</button>
        </aside>

        <main class="content-area">
            <div id="lesson-content"></div>

            <div class="simulator-grid">
                <div class="sim-card">
                    <h4>AutoCAD Komut Satırı Pratiği</h4>
                    <p style="font-size: 0.88rem; margin-bottom: 0.5rem;">Kısayol deneyin: <code>L</code>, <code>PL</code>, <code>C</code>, <code>O</code>, <code>TR</code>, <code>LA</code>, <code>APPLOAD</code></p>
                    <input type="text" id="cmd-input" placeholder="AutoCAD komutu girin...">
                    <button class="run-btn" onclick="checkCommand()">Komutu Çalıştır</button>
                    <div id="sim-output" class="sim-output"></div>
                </div>

                <div class="sim-card">
                    <h4>AutoLISP İfade Çözümleyici</h4>
                    <p style="font-size: 0.88rem; margin-bottom: 0.5rem;">Ön ekli (Prefix) ifade deneyin: <code>(+ 120 240)</code> veya <code>(/ 300 2)</code></p>
                    <input type="text" id="lisp-input" placeholder="Örn: (+ 15 25)">
                    <button class="run-btn lisp-run" onclick="evalLisp()">İfadeyi Değerlendir</button>
                    <div id="lisp-output" class="sim-output"></div>
                </div>
            </div>

            <div class="lisp-builder-card">
                <h4>LISP Dosyası (.lsp) Oluştur ve İndir</h4>
                <p style="font-size: 0.9rem; margin-bottom: 0.7rem;">
                    Aşağıdaki editöre kendi AutoLISP kodunuzu yazın veya derslerdeki kodu aktarıp doğrudan <code>.lsp</code> uzantılı dosya olarak indirin.
                </p>
                <textarea id="lisp-editor" spellcheck="false">(defun c:MERHABA ()
  (princ "\\nAutoCAD mimari otomasyon betigi yuklendi!")
  (princ)
)</textarea>
                <div class="builder-controls">
                    <input type="text" id="lsp-filename" value="mimari_araclar.lsp" placeholder="Dosya adı (örn: duvar.lsp)">
                    <button class="run-btn download-btn" onclick="downloadLsp()">.LSP Dosyasını İndir</button>
                    <button class="run-btn" onclick="clearEditor()">Temizle</button>
                </div>
                <div id="download-status" class="sim-output"></div>
            </div>
        </main>
    </div>

    <script>
        const lessons = [
            {
                title: "1. Temel Çizim Komutları (Draw)",
                desc: "Mimari plan ve kesit çizimlerinde hız kazanmak için fare yerine komut satırı kısayolları kullanılır.",
                note: "Kapalı alan (mahal/duvar) oluştururken LINE yerine POLYLINE (PL) kullanmak, alan hesabını (AREA) kolaylaştırır.",
                code: "L  (LINE)      -> Bağımsız düz çizgi parçaları çizer.\\nPL (POLYLINE)  -> Tek parça birleşik çizgi ve yaylar oluşturur.\\nC  (CIRCLE)    -> Merkez ve yarıçap belirterek çember çizer.\\nREC(RECTANGLE) -> İki köşe noktasıyla dikdörtgen oluşturur.",
                isLisp: false
            },
            {
                title: "2. Düzenleme Komutları (Modify)",
                desc: "Duvar kalınlığı vermek, kesişimleri temizlemek ve aksları çoğaltmak için kullanılır.",
                note: "TRIM (TR) ve EXTEND (EX) komutlarında Shift tuşuna basılı tutarak iki komut arasında anlık geçiş yapabilirsiniz.",
                code: "O  (OFFSET) -> Nesneyi belirli mesafede paralel kopyalar (Örn: 20 cm duvar).\\nTR (TRIM)   -> Kesişen çizgilerin fazlalıklarını budar.\\nEX (EXTEND) -> Çizgiyi hedef sınıra kadar uzatır.\\nM  (MOVE)   -> Nesneyi taşır. | CO (COPY) -> Kopyalar.",
                isLisp: false
            },
            {
                title: "3. Katman Yönetimi (Layers)",
                desc: "Rölöve, restitüsyon ve uygulama projelerinde çizgi kalınlıkları ve tipleri katmanlarla yönetilir.",
                note: "Hiçbir mimari elemanı '0' katmanında bırakmayın; '0' katmanı yalnızca blok tanımları için kullanılmalıdır.",
                code: "LA (LAYER) -> Layer Properties Manager penceresini açar.\\nÖnerilen Katmanlar: R_MEVCUT_DUVAR, R_BOZULMA, R_KOTU, M_AKS, M_OLCU",
                isLisp: false
            },
            {
                title: "4. Rölöve Çizim Tekniği (Triangülasyon / Çapraz Ölçü)",
                desc: "Tarihi yapılarda duvarlar nadiren tam 90 derecedir. Sahadan alınan kenar ve köşegen (diyagonal) ölçüleri çember kesişimiyle çizime aktarılır.",
                note: "Bir odanın A ve B köşeleri sabitlendikten sonra C köşesini bulmak için A'dan |AC| yarıçaplı, B'den |BC| yarıçaplı iki çember (CIRCLE) çizilip kesişim noktası (Intersection OSNAP) yakalanır.",
                code: "1. Referans kenarı (A-B) düz çizgi (LINE) olarak çizin.\\n2. C (CIRCLE) komutu ile A noktasından diyagonal mesafe yarıçaplı çember çizin.\\n3. C (CIRCLE) komutu ile B noktasından komşu duvar uzunluğu yarıçaplı çember çizin.\\n4. İki çemberin kesişim noktasına çizgi çekip yardımcı çemberleri silin.",
                isLisp: false
            },
            {
                title: "5. Ölçülendirme ve Bloklar",
                desc: "Tekrarlayan yapı elemanlarını (kapı, pencere, tefriş) bloklamak dosya boyutunu düşürür ve toplu güncellemeyi sağlar.",
                note: "Rölövede eğik duvarların gerçek uzunluğunu göstermek için DIMLINEAR yerine mutlaka DIMALIGNED (DAL) kullanın.",
                code: "DLI (DIMLINEAR)  -> Yatay ve dikey doğrusal ölçü alır.\\nDAL (DIMALIGNED) -> Eğik duvarlara paralel gerçek ölçü alır.\\nB   (BLOCK)      -> Seçili nesnelerden yeni blok tanımlar.\\nI   (INSERT)     -> Tanımlı bloğu çizime yerleştirir.",
                isLisp: false
            },
            {
                title: "6. AutoLISP Nedir & AutoCAD'e Nasıl Yüklenir?",
                desc: "AutoLISP, AutoCAD içine gömülü bir programlama dilidir. Tekrarlayan çizim ve hesaplama işlemlerini tek komuta indirir.",
                note: "Sayfanın en altındaki editörden '.lsp' dosyanızı oluşturup indirdikten sonra aşağıdaki adımlarla AutoCAD'e tanıtabilirsiniz.",
                code: "1. AutoCAD komut satırına APPLOAD (kısaca AP) yazıp Enter'a basın.\\n2. Açılan pencerede indirdiğiniz '.lsp' dosyasını seçip 'Load' deyin.\\n3. Her açılışta otomatik yüklenmesi için sağ alttaki 'Startup Suite' (Çanta ikonu) içine ekleyin.",
                isLisp: false
            },
            {
                title: "7. AutoLISP Sözdizimi ve Değişkenler",
                desc: "AutoLISP'te her işlem parantez içindedir ve operatör/fonksiyon adı her zaman en başta (Prefix Notation) yer alır.",
                note: "Komut satırından çağrılabilir bir fonksiyon tanımlamak için fonksiyon adının başına mutlaka 'c:' konur.",
                code: "; Noktali virgul yorum satiridir\\n(setq duvar_kalinligi 20)          ; Degiskene deger atama\\n(setq nokta (getpoint \\"\\nNokta secin: \\")) ; Kullanicidan koordinat alma\\n\\n(defun c:MERHABA ()               ; AutoCAD'de MERHABA komutu olusturur\\n  (princ \\"\\nMimari otomasyon hazir!\\")\\n  (princ)\\n)",
                isLisp: true,
                suggestedFile: "merhaba.lsp"
            },
            {
                title: "8. Mimari Örnek: Otomatik Kot Yazdırma",
                desc: "Kesit veya görünüşlerde tıkladığınız noktanın Y koordinatını (kotunu) otomatik olarak çizime yazan betik.",
                note: "Bu kodu 'kot_yazdir.lsp' olarak indirip yükledikten sonra komut satırına KOT yazmanız yeterlidir.",
                code: "(defun c:KOT (/ pt y_val kot_metin)\\n  (setq pt (getpoint \\"\\nKot alinacak noktayi tiklayin: \\"))\\n  (setq y_val (/ (cadr pt) 100.0)) ; cm cizimi metreye cevirir\\n  (setq kot_metin (strcat (if (>= y_val 0) \\"+\\" \\"\\") (rtos y_val 2 2)))\\n  (command \\"TEXT\\" pt 15 0 kot_metin)\\n  (princ)\\n)",
                isLisp: true,
                suggestedFile: "kot_yazdir.lsp"
            },
            {
                title: "9. Mimari Örnek: Blok (Kapı/Pencere) Sayıcı",
                desc: "Projede belirli bir isimdeki bloğun toplam kaç adet kullanıldığını saniyeler içinde hesaplar.",
                note: "Metraj çıkarırken tek tek sayma hatasını ortadan kaldırır.",
                code: "(defun c:BLOKSAY (/ ad ss sayi)\\n  (setq ad (getstring T \\"\\nSayilacak blok adini girin: \\"))\\n  (setq ss (ssget \\"X\\" (list (cons 0 \\"INSERT\\") (cons 2 ad))))\\n  (if ss\\n    (progn\\n      (setq sayi (sslength ss))\\n      (princ (strcat \\"\\n\\" ad \\" blogundan toplam \\" (itoa sayi) \\" adet bulundu.\\"))\\n    )\\n    (princ (strcat \\"\\n\\" ad \\" blogu bulunamadi.\\"))\\n  )\\n  (princ)\\n)",
                isLisp: true,
                suggestedFile: "blok_sayici.lsp"
            },
            {
                title: "10. Mimari Örnek: Çift Çizgi Duvar Çizici",
                desc: "Duvar kalınlığını girip iki nokta tıklayarak tek seferde paralel iki duvar çizgisi oluşturur.",
                note: "Komut adı: DUVAR. Tıklanan iki nokta arasındaki açıya göre duvar kalınlığını otomatik dik yönde öteler.",
                code: "(defun c:DUVAR (/ kal p1 p2 aci dik p3 p4)\\n  (setq kal (getreal \\"\\nDuvar kalinligini girin (orn: 20): \\"))\\n  (setq p1 (getpoint \\"\\nDuvar baslangic noktasi: \\"))\\n  (setq p2 (getpoint p1 \\"\\nDuvar bitis noktasi: \\"))\\n  (setq aci (angle p1 p2))\\n  (setq dik (+ aci (/ pi 2.0)))\\n  (setq p3 (polar p1 dik kal))\\n  (setq p4 (polar p2 dik kal))\\n  (command \\"LINE\\" p1 p2 \\"\\")\\n  (command \\"LINE\\" p3 p4 \\"\\")\\n  (princ)\\n)",
                isLisp: true,
                suggestedFile: "cift_duvar.lsp"
            },
            {
                title: "11. Mimari Örnek: Otomatik Aks Baloncuğu",
                desc: "Tıkladığınız aks ucuna sabit yarıçaplı daire ve içine aks harfi/numarası (A, B, 1, 2...) yerleştirir.",
                note: "Komut adı: AKSBALON. Çizim ölçeğine göre daire yarıçapını (25) ve yazı yüksekliğini (20) kod içinden değiştirebilirsiniz.",
                code: "(defun c:AKSBALON (/ harf pt)\\n  (setq harf (getstring \\"\\nAks harfi veya numarasi (orn: A, 1): \\"))\\n  (setq pt (getpoint \\"\\nAks balonu merkezini tiklayin: \\"))\\n  (command \\"CIRCLE\\" pt 25)\\n  (command \\"TEXT\\" \\"J\\" \\"MC\\" pt 20 0 harf)\\n  (princ)\\n)",
                isLisp: true,
                suggestedFile: "aks_balonu.lsp"
            },
            {
                title: "12. Rölöve Örnek: Triangülasyon (İki Mesafeden Nokta Bulma)",
                desc: "Sahada iki bilinen köşeden (P1 ve P2) ölçülen iki mesafe (R1 ve R2) ile üçüncü köşeyi yardımcı çember çizmeden doğrudan oluşturur.",
                note: "Komut adı: ROLOVE3. Kosinüs teoremi kullanarak iki mesafenin kesişim koordinatını matematiksel olarak hesaplar.",
                code: "(defun c:ROLOVE3 (/ p1 p2 r1 r2 d a h aci p_orta p_sonuc)\\n  (setq p1 (getpoint \\"\\n1. Referans koseyi tiklayin: \\"))\\n  (setq p2 (getpoint p1 \\"\\n2. Referans koseyi tiklayin: \\"))\\n  (setq r1 (getreal \\"\\n1. Koseden olculen mesafe: \\"))\\n  (setq r2 (getreal \\"\\n2. Koseden olculen mesafe: \\"))\\n  (setq d (distance p1 p2))\\n  (if (or (> d (+ r1 r2)) (< d (abs (- r1 r2))))\\n    (princ \\"\\nHATA: Girilen mesafeler bir ucgen olusturmuyor!\\")\\n    (progn\\n      (setq a (/ (+ (- (* r1 r1) (* r2 r2)) (* d d)) (* 2.0 d)))\\n      (setq h (sqrt (max 0.0 (- (* r1 r1) (* a a)))))\\n      (setq aci (angle p1 p2))\\n      (setq p_orta (polar p1 aci a))\\n      (setq p_sonuc (polar p_orta (+ aci (/ pi 2.0)) h))\\n      (command \\"LINE\\" p1 p_sonuc p2 \\"\\")\\n      (princ \\"\\nRolove kosesi cizildi.\\")\\n    )\\n  )\\n  (princ)\\n)",
                isLisp: true,
                suggestedFile: "rolove_triangulasyon.lsp"
            }
        ];

        const commandDict = {
            "L": "LINE: İlk noktayı belirleyin (Specify first point).",
            "PL": "PLINE: Birleşik çizgi başlangıç noktasını seçin.",
            "C": "CIRCLE: Çember merkezini belirleyin (Rölöve triangülasyonunda mesafe yayı için kullanılır).",
            "REC": "RECTANG: İlk köşe noktasını belirleyin.",
            "TR": "TRIM: Budanacak nesneleri seçin.",
            "EX": "EXTEND: Uzatılacak nesneleri seçin.",
            "O": "OFFSET: Öteleme mesafesini (örneğin duvar için 20) girin.",
            "LA": "LAYER: Layer Properties Manager penceresi açıldı.",
            "DAL": "DIMALIGNED: Eğik duvarlara paralel gerçek ölçü alır.",
            "B": "BLOCK: Blok tanımlama penceresi açıldı.",
            "AP": "APPLOAD: Load/Unload Applications (.lsp yükleme) penceresi açıldı.",
            "APPLOAD": "APPLOAD: Load/Unload Applications (.lsp yükleme) penceresi açıldı."
        };

        let currentLessonIndex = 0;

        function loadLesson(index, btn) {
            currentLessonIndex = index;
            document.querySelectorAll('.lesson-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            const l = lessons[index];
            const transferBtn = l.isLisp
                ? `<button class="run-btn lisp-run" style="margin-bottom: 0.5rem;" onclick="sendToEditor()">Bu Kodu Aşağıdaki LISP Editörüne Aktar</button>`
                : "";

            document.getElementById('lesson-content').innerHTML = `
                <h2>${l.title}</h2>
                <p style="margin-top: 0.7rem;">${l.desc}</p>
                <div class="note-box"><strong>İpucu:</strong> ${l.note}</div>
                <div class="cmd-box">${l.code}</div>
                ${transferBtn}
            `;
        }

        function sendToEditor() {
            const l = lessons[currentLessonIndex];
            if (!l || !l.isLisp) return;
            document.getElementById('lisp-editor').value = l.code;
            if (l.suggestedFile) {
                document.getElementById('lsp-filename').value = l.suggestedFile;
            }
            const status = document.getElementById('download-status');
            status.innerHTML = `<strong>Aktarıldı:</strong> "${l.title}" kodu editöre yüklendi. Düzenleyip indirebilirsiniz.`;
            status.style.color = "#2c3e50";
            document.getElementById('lisp-editor').scrollIntoView({ behavior: 'smooth' });
        }

        function downloadLsp() {
            const code = document.getElementById('lisp-editor').value;
            let filename = document.getElementById('lsp-filename').value.trim();
            const status = document.getElementById('download-status');

            if (!code.trim()) {
                status.innerHTML = "İndirilecek kod alanı boş olamaz.";
                status.style.color = "#c62828";
                return;
            }

            if (!filename) {
                filename = "ozel_komut.lsp";
            } else if (!filename.toLowerCase().endsWith(".lsp")) {
                filename += ".lsp";
            }

            const blob = new Blob([code], { type: "text/plain;charset=utf-8" });
            const url = URL.createObjectURL(blob);
            const a = document.createElement("a");
            a.href = url;
            a.download = filename;
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            URL.revokeObjectURL(url);

            status.innerHTML = `<strong>İndirildi:</strong> <code>${filename}</code> oluşturuldu. AutoCAD'de <code>APPLOAD</code> komutuyla yükleyebilirsiniz.`;
            status.style.color = "#2e7d32";
        }

        function clearEditor() {
            document.getElementById('lisp-editor').value = "";
            document.getElementById('download-status').innerHTML = "";
        }

        function checkCommand() {
            const val = document.getElementById('cmd-input').value.trim().toUpperCase();
            const out = document.getElementById('sim-output');
            if (commandDict[val]) {
                out.innerHTML = `<strong>Aktif Komut:</strong> ${commandDict[val]}`;
                out.style.color = "#2e7d32";
            } else {
                out.innerHTML = `Bilinmeyen komut: "${val}". L, PL, C, O, TR, DAL, LA veya APPLOAD deneyin.`;
                out.style.color = "#c62828";
            }
        }

        function evalLisp() {
            const raw = document.getElementById('lisp-input').value.trim();
            const out = document.getElementById('lisp-output');
            const match = raw.match(/^\\(\\s*([+\\-*/])\\s+(-?\\d+(?:\\.\\d+)?)\\s+(-?\\d+(?:\\.\\d+)?)\\s*\\)$/);
            if (!match) {
                out.innerHTML = `Geçerli bir temel ifade girin. Örnek: <code>(+ 20 15)</code> veya <code>(/ 300 2)</code>`;
                out.style.color = "#c62828";
                return;
            }
            const op = match[1];
            const a = parseFloat(match[2]);
            const b = parseFloat(match[3]);
            let res;
            if (op === '+') res = a + b;
            else if (op === '-') res = a - b;
            else if (op === '*') res = a * b;
            else if (op === '/') res = b !== 0 ? (a / b) : "Sıfıra bölme hatası";

            out.innerHTML = `<strong>AutoLISP Çıktısı:</strong> <code>${res}</code>`;
            out.style.color = "#2e7d32";
        }

        loadLesson(0, document.querySelector('.lesson-btn'));
    </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
