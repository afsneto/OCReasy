# OCReasy

A lightweight command-line tool that extracts text from scanned PDF files using OCR (Optical Character Recognition).  
Supports output as **plain text (`.txt`)** or **searchable PDF (`.pdf`)**, with built-in support for Portuguese and English documents.

> ⚠️ **Operating system:** OCReasy was developed and tested exclusively for **Windows**. The bundled executables (Tesseract and Poppler) are Windows 64-bit binaries and will not work on macOS or Linux.

> **Note:** OCReasy is intended for image-based PDFs (scanned documents). Digitally generated PDFs already contain embedded text and do not require OCR.

---

## Requirements

- Python 3.10+
- Dependencies listed in `requirements.txt`
- Folders `tesseract\` and `poppler-26.02.0\` present in the project directory (see **Bundled Executables** section below)

### Installing Python dependencies

```bash
pip install -r requirements.txt
```

---

## Bundled Executables

OCReasy relies on two external executables that must be present in the project folder. **Neither needs to be installed system-wide** — simply extract or copy the folders as shown in the project structure below.

### Tesseract OCR `v5.5.0.20241111`

The OCR engine responsible for text recognition.

- **Download:** [github.com/UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki)
- **File used:** `tesseract-ocr-w64-setup-5.5.0.20241111.exe`
- Install it and copy the contents of the installation folder (default: `C:\Users\<user>\AppData\Local\Programs\Tesseract-OCR\`) into the `tesseract\` folder in the project
- Make sure the language files `por.traineddata` and `eng.traineddata` are present under `tesseract\tessdata\`

### Poppler `v26.02.0-0`

Utility for converting PDF pages into images.

- **Download:** [github.com/oschwartz10612/poppler-windows/releases](https://github.com/oschwartz10612/poppler-windows/releases)
- **File used:** `Release-26.02.0-0.zip`
- Extract the `.zip` directly into the project folder — the resulting directory must be named `poppler-26.02.0\`

---

## Project Structure

```
OCReasy/
├── main.py
├── requirements.txt
├── README.md
├── tesseract/
│   ├── tesseract.exe
│   └── tessdata/
│       ├── por.traineddata
│       └── eng.traineddata
└── poppler-26.02.0/
    └── Library/
        └── bin/
```

---

## Usage

```bash
python main.py <input> <output> [--lang {pt,en}] [--format {txt,pdf}]
```

---

## Parameters

| Parameter | Required | Description |
|---|---|---|
| `input` | ✅ | Full path to the input PDF file. Use quotes if the path contains spaces. |
| `output` | ✅ | Path to the output file. Use `.txt` or `.pdf` extension matching the chosen format. |
| `--lang` | ❌ | Document language for OCR. `pt` for Portuguese (default) or `en` for English. |
| `--format` | ❌ | Output format. `txt` for plain text (default) or `pdf` for searchable PDF. |

---

## Examples

### Extract text to `.txt` in Portuguese (default)
```bash
python main.py "C:\Users\user\Downloads\document.pdf" output.txt
```

### Extract text to `.txt` in English
```bash
python main.py "C:\Users\user\Downloads\document.pdf" output.txt --lang en
```

### Generate searchable PDF in Portuguese
```bash
python main.py "C:\Users\user\Downloads\document.pdf" output.pdf --format pdf
```

### Generate searchable PDF in English
```bash
python main.py "C:\Users\user\Downloads\document.pdf" output.pdf --lang en --format pdf
```

### Overwrite the original file with a searchable PDF
```bash
python main.py "C:\Users\user\Downloads\document.pdf" "C:\Users\user\Downloads\document.pdf" --format pdf
```

---

## Help

```bash
python main.py --help
```

---

## Notes

- Paths containing spaces must be wrapped in double quotes: `"C:\My Documents\file.pdf"`
- When using `--format pdf`, the output file extension is automatically corrected to `.pdf` if a different extension is provided
- OCR quality depends on the resolution and clarity of the scanned PDF. Scans below 300 DPI tend to produce poor results
- For bilingual documents, choose the predominant language
