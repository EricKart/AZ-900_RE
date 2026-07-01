# 🎓 AZ-900: Microsoft Azure Fundamentals — Complete Study Kit

> **The only repo you need to pass AZ-900 with confidence.** 📘 Study guide · 🃏 Cheat sheets · 🧠 Tricks & mnemonics · ❓ Quizzes · 📝 Practice exams · 🖥️ Interactive tests · 📊 Diagrams · 📕 PDFs · 📽️ PowerPoints

<p align="center">
  <img alt="Exam" src="https://img.shields.io/badge/Exam-AZ--900-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white">
  <img alt="Level" src="https://img.shields.io/badge/Level-Fundamentals-00A4EF?style=for-the-badge">
  <img alt="Pass Score" src="https://img.shields.io/badge/Pass-700%2F1000-2ECC71?style=for-the-badge">
  <img alt="Cost" src="https://img.shields.io/badge/Cost-%2499_USD-F39C12?style=for-the-badge">
</p>

---

## 🧭 What is this?

A **complete, exam-focused learning system** for the Microsoft **AZ-900: Azure Fundamentals** certification. Everything is aligned to the **official skills outline** (three domains) and built to make you *understand* concepts — not just memorize them — with memory tricks, realistic practice questions, and beautiful visuals.

**Official exam page:** <https://learn.microsoft.com/en-us/credentials/certifications/azure-fundamentals/>

---

## 📂 Repository Map

| Folder | What's inside | Best for |
|---|---|---|
| 📘 [`study-guide/`](study-guide/) | Deep, detailed notes on every exam topic — the "book" | Learning from scratch |
| 🃏 [`cheat-sheets/`](cheat-sheets/) | One-page rapid-reference sheets per domain + master sheet | Last-minute revision |
| 🧠 [`tricks-mnemonics/`](tricks-mnemonics/) | Memory hooks, acronyms, analogies, "how to remember it" | Beating tricky questions |
| ❓ [`quizzes/`](quizzes/) | Short topic quizzes with explained answers | After each module |
| 📝 [`practice-tests/`](practice-tests/) | Full-length, exam-style mock exams (timed) | Exam readiness check |
| 🖥️ [`interactive/`](interactive/) | Browser-based quiz engine (timer, scoring, randomized) | Realistic test simulation |
| 📊 [`diagrams/`](diagrams/) | Flowcharts & architecture diagrams (PNG) | Visual learners |
| 📕 [`pdfs/`](pdfs/) | Print-ready PDF versions of guides & cheat sheets | Offline / printing |
| 📽️ [`ppts/`](ppts/) | Colorful slide decks per domain | Quick review / teaching |
| ⚙️ [`scripts/`](scripts/) | Python generators for PDFs, PPTs, diagrams, quizzes | Rebuilding artifacts |
| 🗃️ [`question-bank/`](question-bank/) | JSON source of truth for **all** questions | Adding/editing questions |

---

## 🎯 The Exam at a Glance

| Item | Detail |
|---|---|
| **Exam code** | AZ-900 |
| **Title** | Microsoft Certified: Azure Fundamentals |
| **Questions** | ~40–60 |
| **Duration** | 45 minutes (≈65 min total seat time) |
| **Passing score** | **700 / 1000** (scaled — *not* 70% of questions) |
| **Cost** | ~$99 USD (varies by region) |
| **Format** | MCQ, multiple-response, drag-drop, hot-area, yes/no, dropdowns |
| **Prerequisites** | None |
| **Validity** | Fundamentals certs **do not expire** |
| **Languages** | English + many others |

### 📊 Skills measured (weighting)

```
Describe cloud concepts ................ 25–30%   ██████████░░░░░░░░░░░░░░░░░░░░░░░░░░
Describe Azure architecture & services . 35–40%   ██████████████░░░░░░░░░░░░░░░░░░░░░░
Describe Azure management & governance . 30–35%   ████████████░░░░░░░░░░░░░░░░░░░░░░░░
```

> 📌 **Domain 2 (architecture & services) is the largest.** Prioritize it, but don't neglect the other two — the pass line is close.

---

## 🗓️ Suggested 2-Week Study Plan

| Day | Focus | Materials |
|---|---|---|
| 1–2 | Cloud concepts | `study-guide/01` → `quiz-01` |
| 3–5 | Architecture & core services | `study-guide/02` → `quiz-02`, `quiz-03` |
| 6–8 | Compute, networking, storage, identity | `study-guide/02` → `quiz-04`, `quiz-05` |
| 9–11 | Management & governance | `study-guide/03` → `quiz-06`, `quiz-07` |
| 12 | Cheat sheets + tricks/mnemonics | `cheat-sheets/`, `tricks-mnemonics/` |
| 13 | Practice Test 1 + review wrong answers | `practice-tests/`, `interactive/` |
| 14 | Practice Test 2 + weak-area revision | `practice-tests/`, `interactive/` |

✅ **You're ready when** you consistently score **85%+** on the practice tests *and* can explain *why* each wrong option is wrong.

---

## 🚀 Quick Start

### Read the study guide
Open [`study-guide/00-exam-overview.md`](study-guide/00-exam-overview.md) and work through the numbered files.

### Take the interactive test (no install needed)
```bash
# From the repo root, just open the file in your browser:
#   interactive/index.html
# Or serve it locally (recommended, avoids file:// quirks):
python -m http.server 8000
# then visit  http://localhost:8000/interactive/
```

### Rebuild the PDFs / PPTs / diagrams (optional)
```bash
pip install -r scripts/requirements.txt
python scripts/generate_diagrams.py
python scripts/generate_pdfs.py
python scripts/generate_ppts.py
python scripts/build_questions.py   # regenerates MD quizzes + interactive data
```

---

## 🧪 How the question bank stays honest

All questions live in [`question-bank/`](question-bank/) as JSON and are compiled by [`scripts/build_questions.py`](scripts/build_questions.py), which **enforces**:

- 🚫 **No duplicate questions** (hash check on question text).
- 🎲 **Balanced correct-answer positions** — the correct choice is *not* always "C". Positions are shuffled and the distribution is reported.
- 🧩 **Plausible distractors** — wrong options are realistic, not obvious throwaways.
- 🔀 **Randomized order** in the interactive engine every attempt, so it feels like the real test.

---

## ⚠️ Disclaimer

This is an **independent, unofficial** study resource created for learning. It is **not** affiliated with or endorsed by Microsoft. Always confirm exam details on the [official certification page](https://learn.microsoft.com/en-us/credentials/certifications/azure-fundamentals/), as Microsoft updates exam content periodically.

---

<p align="center"><b>Good luck! You've got this. 💪  →  Go pass AZ-900! 🏆</b></p>
