# 🖥️ Interactive Practice Exam

A zero-dependency, browser-based AZ-900 exam simulator. Randomizes question **and** option order on every attempt, times you, scores you, and explains every answer.

## ▶️ How to run

**Option A — local web server (recommended):**
```bash
# from the repo root
python -m http.server 8000
# then open:  http://localhost:8000/interactive/
```

**Option B — open the file directly:** double-click `index.html`.
> Some browsers block loading `assets/questions.js` from `file://`. If the counter says "Could not load questions", use Option A.

## ✨ Features
- **Modes:** 🏆 Full Mock Exam (45 Q, 45-min timer, exam-weighted) · 📚 Topic Quiz · 🔥 Marathon (all questions).
- **Randomized** question order and answer-option order each attempt (correct answer is never in a fixed spot).
- **Timer** with warning/danger colors; auto-submits at 0:00.
- **Instant feedback** toggle (reveal + explain after each answer) or exam-style (results at the end).
- **Flag questions** 🚩, jump around with the number grid, keyboard shortcuts (`1–6` to answer, `←/→` to navigate).
- **Results:** score ring, pass/fail verdict, **per-domain breakdown**, time used, and a full **review** with explanations.

## 🔄 Updating questions
Questions come from [`assets/questions.js`](assets/questions.js), which is auto-generated. To change questions, edit the JSON in [`../question-bank/`](../question-bank/) and run:
```bash
python ../scripts/build_questions.py
```
