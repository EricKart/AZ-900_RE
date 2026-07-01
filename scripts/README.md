# ⚙️ Generation Scripts

Python scripts that build every generated artifact from source. Study materials work fine without running these — use this only to **rebuild** after editing sources.

## Setup
```bash
pip install -r requirements.txt
```

## Rebuild everything
```bash
python build_all.py
```

## Or run individually
| Script | Builds | Reads from |
|---|---|---|
| [`build_questions.py`](build_questions.py) | Quizzes, practice tests, flashcards, interactive `questions.js`, compiled JSON | `../question-bank/*.json` |
| [`generate_diagrams.py`](generate_diagrams.py) | PNG diagrams | (self-contained) |
| [`generate_pdfs.py`](generate_pdfs.py) | PDF books & cheat sheets | `../study-guide/`, `../cheat-sheets/`, `../diagrams/` |
| [`generate_ppts.py`](generate_ppts.py) | PowerPoint decks | `../diagrams/` |
| [`mdpdf.py`](mdpdf.py) | (helper) Markdown → ReportLab converter | — |

> Run order matters: **diagrams before PDFs/PPTs** (they embed the PNGs). `build_all.py` handles this for you.

## Validation guarantees (build_questions.py)
- Fails the build on any **duplicate question text** or invalid answer index.
- **Re-balances** correct-answer positions round-robin (correct answer is never a fixed letter) and prints the distribution.
- Ensures the two practice tests share **no** questions.
