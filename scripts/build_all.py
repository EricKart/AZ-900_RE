#!/usr/bin/env python3
"""
build_all.py  -  regenerate every generated artifact in one shot.

Runs: build_questions -> generate_diagrams -> generate_pdfs -> generate_ppts
(diagrams first, because the PDFs and PPTs embed them).
"""
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = [
    "build_questions.py",   # quizzes, tests, flashcards, interactive data
    "generate_diagrams.py", # PNG diagrams (needed by PDFs & PPTs)
    "generate_pdfs.py",     # PDF books
    "generate_ppts.py",     # PowerPoint decks
]


def main():
    for step in STEPS:
        print(f"\n=== Running {step} ===")
        runpy.run_path(str(HERE / step), run_name="__main__")
    print("\nAll artifacts rebuilt successfully.")


if __name__ == "__main__":
    sys.exit(main())
