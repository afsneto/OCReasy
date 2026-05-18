# OCReasy

Extrai texto de arquivos PDF escaneados via OCR (Reconhecimento Óptico de Caracteres).  
Suporta saída em **texto puro (`.txt`)** ou **PDF pesquisável (`.pdf`)**, com suporte a documentos em português e inglês.

> ⚠️ **Sistema operacional:** OCReasy foi desenvolvido e testado exclusivamente para **Windows**. Os executáveis bundled (Tesseract e Poppler) são binários Windows 64-bit e não funcionarão em macOS ou Linux.

> **Importante:** OCReasy é indicado para PDFs de imagens (escaneados). PDFs gerados digitalmente já possuem texto embutido e não precisam de OCR.

---

## Requisitos

- Python 3.10+
- Dependências listadas em `requirements.txt`
- Pastas `tesseract\` e `poppler-26.02.0\` presentes no diretório do projeto (ver seção **Executáveis bundled** abaixo)

### Instalação das dependências Python

```bash
pip install -r requirements.txt
```

---

## Executáveis bundled

OCReasy utiliza dois executáveis externos que devem estar presentes na pasta do projeto. Eles **não precisam ser instalados no sistema** — basta extrair/copiar as pastas conforme a estrutura indicada abaixo.

### Tesseract OCR `v5.5.0.20241111`

Motor de OCR responsável pelo reconhecimento de texto.

- **Download:** [github.com/UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki)
- **Arquivo utilizado:** `tesseract-ocr-w64-setup-5.5.0.20241111.exe`
- Instale e copie o conteúdo da pasta de instalação (padrão: `C:\Users\<user>\AppData\Local\Programs\Tesseract-OCR\`) para a pasta `tesseract\` no projeto
- Certifique-se de que os arquivos de língua `por.traineddata` e `eng.traineddata` estejam presentes em `tesseract\tessdata\`

### Poppler `v26.02.0-0`

Utilitário para conversão de páginas PDF em imagens.

- **Download:** [github.com/oschwartz10612/poppler-windows/releases](https://github.com/oschwartz10612/poppler-windows/releases)
- **Arquivo utilizado:** `Release-26.02.0-0.zip`
- Extraia o `.zip` diretamente na pasta do projeto — o diretório resultante deve ser `poppler-26.02.0\`

---

## Estrutura esperada do projeto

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

## Uso

```bash
python main.py <input> <output> [--lang {pt,en}] [--format {txt,pdf}]
```

---

## Parâmetros

| Parâmetro | Obrigatório | Descrição |
|---|---|---|
| `input` | ✅ | Caminho completo do PDF de entrada. Use aspas se houver espaços no caminho. |
| `output` | ✅ | Caminho do arquivo de saída. Use extensão `.txt` ou `.pdf` conforme o formato escolhido. |
| `--lang` | ❌ | Idioma do documento. `pt` para português (padrão) ou `en` para inglês. |
| `--format` | ❌ | Formato de saída. `txt` para texto puro (padrão) ou `pdf` para PDF pesquisável. |

---

## Exemplos

### Extrair texto para `.txt` em português (padrão)
```bash
python main.py "C:\Users\user\Downloads\documento.pdf" saida.txt
```

### Extrair texto para `.txt` em inglês
```bash
python main.py "C:\Users\user\Downloads\document.pdf" saida.txt --lang en
```

### Gerar PDF pesquisável em português
```bash
python main.py "C:\Users\user\Downloads\documento.pdf" saida.pdf --format pdf
```

### Gerar PDF pesquisável em inglês
```bash
python main.py "C:\Users\user\Downloads\document.pdf" saida.pdf --lang en --format pdf
```

### Sobrescrever o arquivo original com PDF pesquisável
```bash
python main.py "C:\Users\user\Downloads\documento.pdf" "C:\Users\user\Downloads\documento.pdf" --format pdf
```

---

## Ajuda via terminal

```bash
python main.py --help
```

---

## Observações

- Caminhos com espaços devem ser envolvidos em aspas duplas: `"C:\Meus Documentos\arquivo.pdf"`
- O argumento `--format pdf` corrige automaticamente a extensão do arquivo de saída para `.pdf` caso seja informada outra extensão
- A qualidade do OCR depende da resolução e nitidez do PDF escaneado. Scans abaixo de 300 DPI tendem a produzir resultados ruins
- Para documentos bilíngues, escolha o idioma predominante no texto
