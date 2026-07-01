# 🗃️ Question Bank (source of truth)

All exam questions live here as JSON. Everything else (quizzes, practice tests, flashcards, the interactive test) is **generated** from these files by [`../scripts/build_questions.py`](../scripts/build_questions.py).

| File | Domain |
|---|---|
| [`01-cloud-concepts.json`](01-cloud-concepts.json) | Cloud Concepts |
| [`02-architecture-services.json`](02-architecture-services.json) | Architecture & Services |
| [`03-management-governance.json`](03-management-governance.json) | Management & Governance |
| `all-questions.compiled.json` | Auto-generated combined + balanced bank (do not edit) |

## Question schema
```jsonc
{
  "id": "CC-001",                 // unique, PREFIX-### (CC/AC/CN/ST/IS/CG/TM)
  "group": "cloud-concepts",      // maps to a quiz (see build script)
  "domain": "Cloud Concepts",
  "topic": "CapEx vs OpEx",
  "difficulty": "easy",           // easy | medium | hard
  "type": "single",               // single | multi
  "question": "….",
  "options": ["…", "…", "…", "…"],
  "correct": [0],                 // list of indices into options
  "explanation": "why right + why the others are wrong"
}
```

## Rules enforced at build time
- 🚫 No duplicate question text.
- ✅ Every `correct` index must be valid; `single` must have exactly one.
- 🎲 Correct-answer **positions are auto-balanced** — do not worry about where you put the right option.

## To add a question
1. Append an object to the right domain file with a new unique `id`.
2. Run `python ../scripts/build_questions.py`.
3. The quizzes, tests, flashcards, and interactive test update automatically.
