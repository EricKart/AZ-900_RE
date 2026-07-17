# AZ-900: Microsoft Azure Fundamentals — Study Kit

A complete, self-contained study and teaching kit for **Exam AZ-900 (Microsoft Azure Fundamentals)**.
All content in this repository is **original material** authored from publicly available
[Microsoft Learn documentation](https://learn.microsoft.com/credentials/certifications/azure-fundamentals/).
It contains **no Microsoft courseware content**, so it can be freely shared with faculty and students.

> **Exam skill areas** (per the official study guide)
>
> | Study area | Weight |
> |---|---|
> | Describe cloud concepts | 25–30% |
> | Describe Azure architecture and services | 35–40% |
> | Describe Azure management and governance | 30–35% |

---

## 🚀 Quick start

| I want to… | Go to |
|---|---|
| Take the interactive quizzes & mock exams | **[index.html](index.html)** (open locally or via GitHub Pages) |
| Read the study notes | [`modules/`](modules/) — 4 chapters below |
| Teach with slides | [`pptx/`](pptx/) — 4 ready-to-present PowerPoint decks |
| Print / distribute the full course | [`pdf/AZ-900-Complete-Study-Guide.pdf`](pdf/AZ-900-Complete-Study-Guide.pdf) |
| Revise the morning of the exam | [`pdf/AZ-900-Cheat-Sheets.pdf`](pdf/AZ-900-Cheat-Sheets.pdf) |
| Memorize the tricky bits | [`pdf/AZ-900-Tricks-and-Mnemonics.pdf`](pdf/AZ-900-Tricks-and-Mnemonics.pdf) |
| Reuse the diagrams | [`diagrams/`](diagrams/) — original PNG diagrams |

### Hosting the quiz portal on GitHub Pages
1. Push this repository to GitHub.
2. **Settings → Pages → Source: Deploy from a branch → `main` / root**.
3. The portal is served at `https://<user>.github.io/<repo>/`.

---

## 📚 Course index

| # | Module (study notes) | Slides | Quizzes (timed, 1 min/question) |
|---|---|---|---|
| 0 | [Exam overview & strategy](modules/00-exam-overview.md) | [Deck 0](pptx/AZ900-00-Exam-Strategy.pptx) | — |
| 1 | [Cloud concepts](modules/01-cloud-concepts.md) | [Deck 1](pptx/AZ900-01-Cloud-Concepts.pptx) | Quiz 1 |
| 2 | [Azure architecture & services](modules/02-azure-architecture-services.md) | [Deck 2](pptx/AZ900-02-Architecture-and-Services.pptx) | Quiz 2 · Quiz 3 · Quiz 4 · Quiz 5 |
| 3 | [Management & governance](modules/03-management-governance.md) | [Deck 3](pptx/AZ900-03-Management-and-Governance.pptx) | Quiz 6 · Quiz 7 |
| — | **Final mock exam 1** (45 Q, exam-weighted, timed) | — | via [index.html](index.html) |
| — | **Final mock exam 2** (45 Q, exam-weighted, timed) | — | via [index.html](index.html) |

All quizzes are launched from **[index.html](index.html)** — light-themed, timed, one correct
answer per question, with a full **review mode** that explains why each option is right or wrong
(just like the real exam experience). The two final mock exams share **no questions** with each
other and mirror the official domain weighting.

**Section quiz map:** Quiz 1 Cloud Concepts · Quiz 2 Azure Architecture Core · Quiz 3 Compute &
Networking · Quiz 4 Storage · Quiz 5 Identity & Security · Quiz 6 Cost & Governance ·
Quiz 7 Tools & Monitoring.

---

## 🗂 Repository layout

```
├── index.html              ← Quiz & mock-exam portal (GitHub Pages entry point)
├── assets/                 ← Portal CSS + exam engine JS
├── quizzes/                ← Question banks (7 section quizzes + 2 final exams) + validate.js
├── modules/                ← Study notes, one markdown chapter per module
├── diagrams/               ← Original PNG diagrams (+ make_diagrams.py to regenerate)
├── pptx/                   ← PowerPoint decks (0–3) + build_pptx.py
├── pdf/                    ← Study guide, cheat sheets & mnemonics PDFs
│   └── src/                ← Markdown/scripts used to render the PDFs
├── requirements.txt        ← Python deps for the build scripts
└── _archive/               ← Earlier drafts (not part of the kit; safe to delete)
```

---

## 🗓️ Suggested 2-week study plan

| Day | Focus | Material |
|---|---|---|
| 1–2 | Exam overview + cloud concepts | Deck 0, Module 1 → Quiz 1 |
| 3–5 | Architecture & core services | Module 2 → Quiz 2, Quiz 3 |
| 6–8 | Compute, networking, storage, identity | Module 2 → Quiz 4, Quiz 5 |
| 9–11 | Management & governance | Module 3 → Quiz 6, Quiz 7 |
| 12 | Cheat sheets + tricks & mnemonics | `pdf/` |
| 13 | Final mock exam 1 + review wrong answers | Portal |
| 14 | Final mock exam 2 + weak-area revision | Portal |

✅ **You're ready when** you consistently score **85%+** on the mock exams *and* can explain
*why* each wrong option is wrong. (The real exam pass line is 700/1000 scaled — roughly the
70% pass mark the portal uses.)

---

## 🔧 Rebuilding the artifacts (optional)

The PDFs, decks, and diagrams are committed, so you only need this to regenerate them:

```bash
pip install -r requirements.txt
python diagrams/make_diagrams.py    # PNG diagrams
python pdf/src/build_pdf.py         # PDF books
python pptx/build_pptx.py           # PowerPoint decks
node quizzes/validate.js            # sanity-check the question banks
```

---

## 🔗 Official references (public Microsoft Learn)

- Certification page: <https://learn.microsoft.com/credentials/certifications/azure-fundamentals/>
- Official study guide: <https://learn.microsoft.com/credentials/certifications/resources/study-guides/az-900>
- Learning path — Cloud concepts: <https://learn.microsoft.com/training/paths/microsoft-azure-fundamentals-describe-cloud-concepts/>
- Learning path — Architecture & services: <https://learn.microsoft.com/training/paths/azure-fundamentals-describe-azure-architecture-services/>
- Learning path — Management & governance: <https://learn.microsoft.com/training/paths/describe-azure-management-governance/>
- Certifications home: <https://learn.microsoft.com/certifications>

---

*Independent, original educational content — not affiliated with or endorsed by Microsoft.
Always confirm exam details on the official certification page, as Microsoft updates exam
content periodically.*
