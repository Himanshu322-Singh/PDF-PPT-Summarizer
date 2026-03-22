# AI-Powered PDF & PPT Summarizer (Minimal)

A small demo app that extracts text from PDF/PPT files and summarizes with OpenAI.

## Features

- Upload PDF or PPTX (also tries PPT).
- Extract text using PyMuPDF and python-pptx.
- Summarize text with OpenAI `text-davinci-003`.
- Minimal web UI with Flask.

## Prerequisites

- Python 3.8+
- OpenAI API key (set in environment variable `OPENAI_API_KEY`).

## Install

```bash
cd PDF-PPT-Summarizer
python -m pip install -r requirements.txt
```

## Set API key

Windows (PowerShell):

```powershell
$env:OPENAI_API_KEY = "your_key_here"
```

Linux/macOS:

```bash
export OPENAI_API_KEY="your_key_here"
```

## Run

```bash
python app.py
```

Open `http://localhost:5000` in browser.

## Notes

- Intended as a simple, minimal sample only.
- Not production hardened or secure.
- If summary fails, check API key and limit/billing.
