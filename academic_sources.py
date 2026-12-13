from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class AcademicSource:
    id: str
    title_tr: str
    authors_and_context: str
    category: str
    original_excerpt: str
    translation_tr: str
    survey_and_lisp_note: str
    visual_key: str


ACADEMIC_SOURCES: list[AcademicSource] = [
    AcademicSource(
        id="rolove-ucgenleme-01",
        title_tr="Rölövede Üçgenleme, Köşegen Kontrolü ve Ölçüm Doğruluğu",
        authors_and_context="Mimari Rölöve ve Ölçme Yöntemleri Literatürü",
        category="Rölöve ve Ölçme",
        original_excerpt=(
            "Recording cross-diagonals alongside perimeter dimensions and verifying triangle "
            "closure prevents angular distortion from accumulating during digital plan reconstruction."
        ),
        translation_tr=(
            "Çevre kenarlarının yanında çapraz köşegen ölçülerinin de alınması ve üçgen kapanmasının "
            "doğrulanması, çizimi sayısal ortama aktarırken biriken açı bozulmalarını önler."
        ),
        survey_and_lisp_note=(
            "Sahada ölçülen kenar ve köşegenleri AutoCAD'de CIRCLE ve OSNAP kesişimleriyle kontrol etmek "
            "eğik duvarları dik sanma hatasını engeller. AutoLISP tarafında (distance) ve (inters) "
            "fonksiyonları kesişim ve mesafe kontrolünü hızlandırır."
        ),
        visual_key="triangulation",
    ),
    AcademicSource(
        id="rolove-katman-olcek-02",
        title_tr="Mimari Teknik Çizimde Katman Düzeni, Ölçek ve Pafta Okunurluğu",
        authors_and_context="Mimari Temsil ve Teknik Çizim Literatürü",
        category="Katman, Ölçek ve Pafta",
        original_excerpt=(
            "Consistent layer hierarchy and graduated line weights separate structural walls, "
            "reference axes, openings, and annotations so drawings stay legible across scales."
        ),
        translation_tr=(
            "Tutarlı bir katman düzeni ve kademeli çizgi kalınlıkları; duvarları, eksenleri, "
            "açıklıkları ve notları ayırarak çizimin farklı ölçeklerde rahat okunmasını sağlar."
        ),
        survey_and_lisp_note=(
            "DUVAR, AKS, KAPI_PENCERE, ROLOVE_NOT, OLCU ve TARAMA ayrımı hem rölöve okumasını hem de "
            "LAYOUT / PAGESETUP / PLOT çıktısını düzenler. AutoLISP ile katman setini tek komutla kurmak "
            "farklı paftalarda aynı standartta çalışmayı kolaylaştırır."
        ),
        visual_key="layer_scale",
    ),
    AcademicSource(
        id="rolove-belgeleme-detay-03",
        title_tr="Mevcut Durum Belgelenmesi, Revizyon/Müdahale Notları ve Hizalama",
        authors_and_context="Koruma ve Restorasyon Rölöve Literatürü",
        category="Rölöve ve Belgeleme",
        original_excerpt=(
            "Accurate alignment of survey drawings, section cuts, and annotated notes preserves "
            "spatial relationships between existing masonry and later alterations."
        ),
        translation_tr=(
            "Rölöve çizimlerinin, kesitlerin ve açıklama notlarının doğru hizalanması; mevcut yapı "
            "ile sonraki değişiklikler arasındaki mekansal ilişkiyi korur."
        ),
        survey_and_lisp_note=(
            "ALIGN, REVCLOUD, MLEADER ve MTEXT birlikte kullanıldığında rölöve altlıkları doğru "
            "konuma oturur ve dikkat çekmesi gereken noktalar paftada net görünür."
        ),
        visual_key="alignment_notes",
    ),
    AcademicSource(
        id="lisp-parametrik-uretim-04",
        title_tr="AutoLISP ile Tekrarlayan Geometri ve Parametrik Çizim Kurguları",
        authors_and_context="Bilgisayar Destekli Tasarım ve Betikleme Literatürü",
        category="CAD ve AutoLISP",
        original_excerpt=(
            "Automating repetitive geometric steps and variable checks through short LISP routines "
            "reduces manual entry mistakes and keeps recurring elements uniform."
        ),
        translation_tr=(
            "Tekrarlayan çizim adımlarını ve değişken kontrollerini kısa LISP komutlarıyla otomatikleştirmek, "
            "elle giriş hatalarını azaltır ve yinelenen parçaları aynı ölçü düzeninde tutar."
        ),
        survey_and_lisp_note=(
            "(defun c:...), (polar), (getpoint), (getreal) ve sistem değişkenlerini güvenli yöneten "
            "(getvar) / (setvar) kullanımı, parametrik akslar, çokgen/yıldız kurguları, oranlı "
            "geometriler ve rölöve yardımcıları için sade bir temel sunar."
        ),
        visual_key="lisp_workflow",
    ),
    AcademicSource(
        id="cad-temizlik-veri-05",
        title_tr="Çizim Verisinde Temizlik, Çakışma Giderme ve Dosya Düzeni",
        authors_and_context="CAD Veri Yönetimi ve Çizim Kalitesi Literatürü",
        category="Çizim Temizliği",
        original_excerpt=(
            "Removing duplicate overlapping segments, unused definitions, and stray entities keeps "
            "CAD models clean for editing, area queries, and plotting."
        ),
        translation_tr=(
            "Çakışan üst üste çizgileri, kullanılmayan tanımları ve fazlalık öğeleri temizlemek; "
            "çizimi düzenleme, alan ölçme ve çıktı alma aşamalarında sağlıklı tutar."
        ),
        survey_and_lisp_note=(
            "OVERKILL, PURGE, REGEN ve ZOOM / PAN sırasıyla çalışmak; yanlışlıkla açık kalan sınırları, "
            "çift çizgileri ve şişmiş dosya boyutlarını erken yakalamaya yardımcı olur."
        ),
        visual_key="cleanup_flow",
    ),
    AcademicSource(
        id="rolove-koordinat-kot-06",
        title_tr="Koordinat Referansları, Kot Sorgulama ve Alan Hesaplarında Güvenilirlik",
        authors_and_context="Mimari Ölçüm ve Sayısal Temsil Literatürü",
        category="Rölöve ve Ölçme",
        original_excerpt=(
            "Verifying point coordinates, closed boundaries, and entity properties before extracting "
            "areas or elevations avoids systemic errors in survey documentation."
        ),
        translation_tr=(
            "Alan veya kot bilgisi çıkarmadan önce nokta koordinatlarını, kapalı sınırları ve nesne "
            "özelliklerini doğrulamak, rölöve belgelerindeki sistematik hataları önler."
        ),
        survey_and_lisp_note=(
            "ID, DIST, AREA, LIST ve BOUNDARY komutları birlikte kullanıldığında hem rölöve "
            "ölçüleri hem de mahal/alan dökümleri daha güvenli kontrol edilir."
        ),
        visual_key="triangulation",
    ),
]


def get_sources_by_category(category: str | None = None) -> list[AcademicSource]:
    """Kategoriye göre akademik kaynakları filtreler; boşsa tümünü döndürür."""
    if not category or category.lower() in {"tümü", "all"}:
        return list(ACADEMIC_SOURCES)
    target = category.strip().lower()
    return [src for src in ACADEMIC_SOURCES if src.category.lower() == target]


def serialize_sources_for_template(
    theme: dict[str, Any] | None = None,
    category: str | None = None,
) -> list[dict[str, Any]]:
    """Şablonlarda doğrudan kullanılacak sözlük listesi üretir."""
    from cad_visuals import build_academic_reference_svg

    t = theme or {}
    accent = t.get("accent", "#1D4E5F")
    ink = t.get("ink", "#14181F")
    muted = t.get("muted", "#525B68")
    soft = t.get("accent_soft", "#E3F1F4")

    items: list[dict[str, Any]] = []
    for src in get_sources_by_category(category):
        items.append(
            {
                "id": src.id,
                "topic": src.title_tr,
                "context": src.authors_and_context,
                "category": src.category,
                "original": src.original_excerpt,
                "translation": src.translation_tr,
                "note": src.survey_and_lisp_note,
                "svg": build_academic_reference_svg(
                    src.visual_key,
                    accent=accent,
                    ink=ink,
                    muted=muted,
                    soft=soft,
                ),
            }
        )
    return items
