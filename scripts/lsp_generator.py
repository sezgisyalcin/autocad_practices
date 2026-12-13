"""Python'dan .lsp dosyası üreten yardımcı betik."""

from pathlib import Path


def generate_lsp_text(key: str, lisp_code: str) -> str:
    header = (
        f";;; Otomatik üretildi — Uygulama: {key}\n"
        ";;; AutoCAD'de APPLOAD ile yükleyip ilgili komutu çalıştırabilirsiniz.\n\n"
    )
    return header + lisp_code.strip() + "\n"


def write_all_practices_lsp(practices: list[dict], out_dir: str = "output_lsp") -> list[Path]:
    target = Path(out_dir)
    target.mkdir(parents=True, exist_ok=True)
    written = []
    for item in practices:
        file_path = target / f"{item['key']}.lsp"
        file_path.write_text(generate_lsp_text(item["key"], item["lisp_code"]), encoding="utf-8")
        written.append(file_path)
    return written
