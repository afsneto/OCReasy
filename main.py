#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

import os
import pytesseract
import ocrmypdf
from pdf2image import convert_from_path

from tqdm import tqdm

__version__ = "1.0.0"

BASE_DIR = Path(__file__).parent.resolve()

os.environ["PATH"] = str(BASE_DIR / "tesseract") + os.pathsep + os.environ["PATH"]
pytesseract.pytesseract.tesseract_cmd = str(BASE_DIR / "tesseract" / "tesseract.exe")
POPPLER_PATH = str(BASE_DIR / "poppler" / "Library" / "bin")


LANG_MAP = {
    "en": "eng",
    "pt": "por",
}


def ocr_to_txt(input_path: Path, lang: str, output_path: Path) -> None:
    pages = convert_from_path(input_path, dpi=300, poppler_path=POPPLER_PATH)
    
    texts = []
    for page in tqdm(pages, desc="OCR", unit="pág"):
        text = pytesseract.image_to_string(page, lang=lang)
        texts.append(text)
    
    full_text = "\n\n--- Página {} ---\n\n".join(texts)
    output_path.write_text(full_text, encoding="utf-8")
    print(f"Salvo em: {output_path}")

def ocr_to_searchable_pdf(input_path: Path, lang: str, output_path: Path) -> None:
    import logging
    logging.getLogger("ocrmypdf").setLevel(logging.ERROR)

    # Garante que o output seja .pdf
    if output_path.suffix.lower() != ".pdf":
        output_path = output_path.with_suffix(".pdf")
        print(f"Aviso: extensão corrigida para .pdf → {output_path}")

    print("Gerando PDF pesquisável...")
    ocrmypdf.ocr(
        input_path,
        output_path,
        language=lang,
        progress_bar=True,
        skip_text=True,
        optimize=1,
    )
    print(f"Salvo em: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description=(
            "OCReasy — Extrai texto de PDFs escaneados via OCR.\n"
            "Suporta saída em .txt (texto puro) ou .pdf (PDF pesquisável).\n"
        ),
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "input",
        help="Caminho completo do arquivo PDF de entrada.\nExemplo: \"C:\\Users\\user\\Downloads\\documento.pdf\""
    )
    parser.add_argument(
        "output",
        help=(
            "Caminho do arquivo de saída.\n"
            "Use extensão .txt para texto puro ou .pdf para PDF pesquisável.\n"
            "Pode ser o mesmo caminho do input para sobrescrever (apenas para --format pdf).\n"
            "Exemplo: saida.txt  ou  saida.pdf"
        )
    )
    parser.add_argument(
        "--lang",
        choices=["en", "pt"],
        default="pt",
        help=(
            "Idioma do documento para o OCR.\n"
            "  pt  → Português (padrão)\n"
            "  en  → Inglês\n"
            "Exemplo: --lang en"
        )
    )
    parser.add_argument(
        "--format",
        choices=["txt", "pdf"],
        default="txt",
        help=(
            "Formato do arquivo de saída.\n"
            "  txt → Texto puro extraído (padrão)\n"
            "  pdf → PDF pesquisável com texto embutido (mantém imagens originais)\n"
            "Exemplo: --format pdf"
        )
    )
    parser.add_argument(
    "--version", action="version", version=f"OCReasy v{__version__}"
)
    args = parser.parse_args()

    input_path  = Path(args.input).resolve()
    output_path = Path(args.output).resolve()
    lang_code   = LANG_MAP[args.lang]

    if not input_path.exists():
        print(f"Erro: arquivo não encontrado: {input_path}", file=sys.stderr)
        sys.exit(1)

    if not input_path.suffix.lower() == ".pdf":
        print("Erro: o arquivo de entrada deve ser um PDF.", file=sys.stderr)
        sys.exit(1)

    if args.format == "txt":
        ocr_to_txt(input_path, lang_code, output_path)
    else:
        ocr_to_searchable_pdf(input_path, lang_code, output_path)

if __name__ == "__main__":
    main()