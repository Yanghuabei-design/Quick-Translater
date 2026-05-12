<<<<<<< HEAD
# Quick-Translater
=======
# QuickTranslater

> 轻量级桌面翻译工具 | A lightweight desktop translator

A sleek, native desktop translator built with Python `tkinter`. Translate text instantly between Chinese and English with auto-detection — no browser needed, no bloat.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Features

- **Auto-detect & translate** — Paste or type text, and it automatically detects whether it's Chinese or English and translates in 300ms.
- **Screenshot OCR** — Capture any area on your screen and extract text for translation (requires Tesseract OCR).
- **Always-on-top** — Stays on top of your other windows so you can translate while working.
- **Drag anywhere** — Drag the title bar to move the window anywhere on screen.
- **Translation cache** — Frequently translated text is cached locally for instant results.
- **Native look** — Clean, macOS-inspired design with rounded cards and a light color scheme.

## Screenshot

```text
┌──────────────────────────────────────┐
│  Quick Translator     [Screenshot] [Close]
├──────────────────┬───────────────────┤
│  Input           │  Translation      │
│                  │                   │
│  Hello world     │  你好，世界       │
│                  │                   │
│                  │                   │
└──────────────────┴───────────────────┘
```

## Getting Started

### Prerequisites

- Python 3.8+
- Tesseract OCR (for screenshot translation)

### Install

```bash
# Clone the repository
git clone https://github.com/Yanghuabei-design/Quick-Translater.git
cd Quick-Translater

# Install dependencies
pip install -r requirements.txt
```

> **For screenshot OCR:** Install [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki) and add it to your system PATH. During installation, select the **Chinese Simplified** language pack.

### Usage

```bash
python main.py
```

Or launch the packaged executable from `dist/`.

## How It Works

| When you...      | What happens                                                              |
| ---------------- | ------------------------------------------------------------------------- |
| Type/paste text  | App auto-detects language (Chinese → English, otherwise Chinese)          |
| Wait 300ms       | Translation fires via **MyMemory API** (cached results return instantly)  |
| Click Screenshot | Fullscreen overlay appears — drag to select a region → OCR extracts text  |
| Press Esc        | Cancel screenshot mode                                                     |

## Tech Stack

| Component        | Tech                          |
| ---------------- | ----------------------------- |
| GUI              | tkinter + PIL                 |
| Translation API  | MyMemory API (free)           |
| OCR              | pytesseract + Tesseract OCR   |
| Packaging        | PyInstaller                   |

## License

[MIT](LICENSE)

---

**QuickTranslater** — built with Python, powered by open source.
>>>>>>> 3b0fbd8 (Add project documentation and build configuration)
