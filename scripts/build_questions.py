#!/usr/bin/env python3
"""
build_questions.py  -  AZ-900 question-bank compiler.

Reads the JSON source of truth in question-bank/, validates it, then generates:
  * quizzes/quiz-XX-*.md        (grouped by topic, with separate answer keys)
  * practice-tests/*.md         (two disjoint, exam-weighted mock exams)
  * quizzes/flashcards.md       (Q&A review deck)
  * interactive/assets/questions.js  (data for the browser quiz engine)
  * question-bank/all-questions.compiled.json  (combined, balanced)

Guarantees enforced:
  - No duplicate question text (hash check) -> build fails if found.
  - Every 'correct' index is valid for its options.
  - Correct-answer POSITIONS are re-balanced round-robin so the answer is not
    always the same letter. A distribution report is printed.
  - Two practice tests share NO questions with each other.

Deterministic: uses a fixed seed so re-runs produce identical output.
"""

import json
import hashlib
import random
from pathlib import Path
from collections import Counter, defaultdict

SEED = 900
random.seed(SEED)

ROOT = Path(__file__).resolve().parent.parent
QB_DIR = ROOT / "question-bank"
QUIZ_DIR = ROOT / "quizzes"
TEST_DIR = ROOT / "practice-tests"
INTERACTIVE_ASSETS = ROOT / "interactive" / "assets"

LETTERS = "ABCDEFGH"

# group id -> (quiz number, human title, short file slug)
GROUPS = [
    ("cloud-concepts",      1, "Cloud Concepts",              "cloud-concepts"),
    ("architecture-core",   2, "Azure Architecture Core",     "architecture-core"),
    ("compute-networking",  3, "Compute & Networking",        "compute-networking"),
    ("storage",             4, "Storage",                     "storage"),
    ("identity-security",   5, "Identity & Security",         "identity-security"),
    ("cost-governance",     6, "Cost & Governance",           "cost-governance"),
    ("tools-monitoring",    7, "Tools & Monitoring",          "tools-monitoring"),
]
GROUP_TITLE = {g[0]: g[2] for g in GROUPS}

DOMAIN_ORDER = ["Cloud Concepts", "Architecture & Services", "Management & Governance"]


# --------------------------------------------------------------------------- #
# Load
# --------------------------------------------------------------------------- #
def load_questions():
    questions = []
    for path in sorted(QB_DIR.glob("*.json")):
        if path.name.endswith(".compiled.json"):
            continue
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        for q in data:
            q["_source"] = path.name
            questions.append(q)
    return questions


# --------------------------------------------------------------------------- #
# Validate
# --------------------------------------------------------------------------- #
def validate(questions):
    errors = []
    ids = Counter(q["id"] for q in questions)
    for qid, n in ids.items():
        if n > 1:
            errors.append(f"Duplicate id: {qid} ({n} times)")

    seen_text = {}
    for q in questions:
        norm = " ".join(q["question"].lower().split())
        h = hashlib.sha256(norm.encode()).hexdigest()
        if h in seen_text:
            errors.append(f"Duplicate question text: {q['id']} == {seen_text[h]}")
        else:
            seen_text[h] = q["id"]

    for q in questions:
        opts = q.get("options", [])
        if len(opts) < 2:
            errors.append(f"{q['id']}: fewer than 2 options")
        if len(set(opts)) != len(opts):
            errors.append(f"{q['id']}: duplicate option text")
        corr = q.get("correct", [])
        if not corr:
            errors.append(f"{q['id']}: no correct answer")
        for c in corr:
            if c < 0 or c >= len(opts):
                errors.append(f"{q['id']}: correct index {c} out of range")
        if q.get("type") == "single" and len(corr) != 1:
            errors.append(f"{q['id']}: single-type must have exactly one correct answer")
        for field in ("group", "domain", "topic", "explanation"):
            if not q.get(field):
                errors.append(f"{q['id']}: missing '{field}'")
        if q["group"] not in GROUP_TITLE:
            errors.append(f"{q['id']}: unknown group '{q['group']}'")

    if errors:
        print("VALIDATION FAILED:")
        for e in errors:
            print("  -", e)
        raise SystemExit(1)
    print(f"[OK] Validation passed for {len(questions)} questions.")


# --------------------------------------------------------------------------- #
# Balance correct-answer positions (single-answer questions)
# --------------------------------------------------------------------------- #
def balance_positions(questions):
    """Reorder options so the correct answer's position cycles A,B,C,D,...
    across the bank -> the correct letter is never fixed."""
    singles = [q for q in questions if q.get("type", "single") == "single"]
    singles.sort(key=lambda q: q["id"])
    for i, q in enumerate(singles):
        opts = q["options"]
        n = len(opts)
        target = i % n
        correct_idx = q["correct"][0]
        correct_val = opts[correct_idx]
        others = [o for j, o in enumerate(opts) if j != correct_idx]
        # place correct at target, fill the rest with the others in order
        new_opts = []
        oi = 0
        for pos in range(n):
            if pos == target:
                new_opts.append(correct_val)
            else:
                new_opts.append(others[oi])
                oi += 1
        q["options"] = new_opts
        q["correct"] = [target]

    # multi-answer questions: shuffle options, remap correct indices
    for q in questions:
        if q.get("type") == "multi":
            opts = q["options"]
            correct_vals = {opts[c] for c in q["correct"]}
            order = list(range(len(opts)))
            random.shuffle(order)
            q["options"] = [opts[i] for i in order]
            q["correct"] = sorted(i for i, o in enumerate(q["options"]) if o in correct_vals)


def distribution_report(questions):
    counts = Counter()
    for q in questions:
        for c in q["correct"]:
            counts[LETTERS[c]] += 1
    total = sum(counts.values())
    print("\nCorrect-answer position distribution:")
    for letter in sorted(counts):
        n = counts[letter]
        bar = "#" * n
        print(f"  {letter}: {n:3d} ({n/total*100:4.1f}%) {bar}")
    return counts


# --------------------------------------------------------------------------- #
# Markdown helpers
# --------------------------------------------------------------------------- #
def render_question_block(idx, q, show_id=True):
    lines = []
    tag = f" _(#{q['id']})_" if show_id else ""
    lines.append(f"**Q{idx}. {q['question']}**{tag}")
    lines.append("")
    for j, opt in enumerate(q["options"]):
        lines.append(f"- {LETTERS[j]}. {opt}")
    lines.append("")
    return "\n".join(lines)


def render_answer_block(idx, q):
    letters = ", ".join(LETTERS[c] for c in q["correct"])
    return (
        f"**Q{idx}. Answer: {letters}**  \n"
        f"{q['explanation']}\n"
    )


def write_quiz(group_id, quiznum, title, qs):
    qs = sorted(qs, key=lambda q: q["id"])
    slug = next(g[3] for g in GROUPS if g[0] == group_id)
    fname = QUIZ_DIR / f"quiz-{quiznum:02d}-{slug}.md"
    out = []
    out.append(f"# ❓ Quiz {quiznum} — {title}")
    out.append("")
    out.append(f"> {len(qs)} questions. Answer all, then check the **Answer Key** at the bottom. "
               f"Aim for **85%+** before moving on. No peeking! 🙈")
    out.append("")
    out.append("---")
    out.append("")
    for i, q in enumerate(qs, 1):
        out.append(render_question_block(i, q))
    out.append("---")
    out.append("")
    out.append("<details>")
    out.append("<summary>🔑 <b>Click to reveal the Answer Key & explanations</b></summary>")
    out.append("")
    for i, q in enumerate(qs, 1):
        out.append(render_answer_block(i, q))
    out.append("</details>")
    out.append("")
    fname.write_text("\n".join(out), encoding="utf-8")
    return fname


def build_exam_weighted(questions, size):
    """Return a domain-weighted sample (~exam weighting)."""
    weights = {
        "Cloud Concepts": 0.27,
        "Architecture & Services": 0.38,
        "Management & Governance": 0.35,
    }
    by_domain = defaultdict(list)
    for q in questions:
        by_domain[q["domain"]].append(q)
    for d in by_domain:
        random.shuffle(by_domain[d])
    picked = []
    for d in DOMAIN_ORDER:
        n = round(size * weights[d])
        picked.extend(by_domain[d][:n])
    return picked


def write_practice_test(num, qs, minutes=45):
    qs = list(qs)
    random.shuffle(qs)
    fname = TEST_DIR / f"practice-test-{num}.md"
    out = []
    out.append(f"# 📝 Practice Test {num} — AZ-900 (Full Mock Exam)")
    out.append("")
    out.append(f"> ⏱️ **{len(qs)} questions · {minutes} minutes.** Simulate the real exam: no notes, "
               f"time yourself, answer everything (no penalty for guessing). "
               f"Passing target here: **80%+**.")
    out.append("")
    dcount = Counter(q["domain"] for q in qs)
    out.append("**Domain mix:** " + " · ".join(f"{d}: {dcount[d]}" for d in DOMAIN_ORDER if dcount[d]))
    out.append("")
    out.append("---")
    out.append("")
    for i, q in enumerate(qs, 1):
        out.append(render_question_block(i, q, show_id=False))
    out.append("---")
    out.append("")
    out.append("<details>")
    out.append("<summary>🔑 <b>Answer Key & explanations (click to reveal)</b></summary>")
    out.append("")
    for i, q in enumerate(qs, 1):
        out.append(render_answer_block(i, q))
    out.append("</details>")
    out.append("")
    out.append(f"### 📊 Score yourself\n\n"
               f"| Correct | Percentage | Verdict |\n|---|---|---|\n"
               f"| {len(qs)} | 100% | 🏆 Perfect |\n"
               f"| {round(len(qs)*0.8)}+ | 80%+ | ✅ Exam-ready |\n"
               f"| {round(len(qs)*0.7)} | 70% | ⚠️ Borderline — revise weak areas |\n"
               f"| < {round(len(qs)*0.7)} | <70% | ❌ Keep studying |\n")
    fname.write_text("\n".join(out), encoding="utf-8")
    return fname


def write_flashcards(questions):
    qs = sorted(questions, key=lambda q: q["id"])
    fname = QUIZ_DIR / "flashcards.md"
    out = []
    out.append("# 🃏 AZ-900 Q&A Flashcards")
    out.append("")
    out.append(f"> {len(qs)} quick recall cards built from the whole question bank. "
               f"Cover the answer, quiz yourself, reveal.")
    out.append("")
    by_group = defaultdict(list)
    for q in qs:
        by_group[q["group"]].append(q)
    for gid, _, title, _ in GROUPS:
        group_qs = by_group.get(gid, [])
        if not group_qs:
            continue
        out.append(f"## {title}")
        out.append("")
        for q in group_qs:
            ans = "; ".join(q["options"][c] for c in q["correct"])
            out.append(f"<details><summary><b>{q['question']}</b></summary>\n\n"
                       f"**Answer:** {ans}\n\n{q['explanation']}\n</details>")
            out.append("")
        out.append("---")
        out.append("")
    fname.write_text("\n".join(out), encoding="utf-8")
    return fname


def write_interactive_data(questions):
    INTERACTIVE_ASSETS.mkdir(parents=True, exist_ok=True)
    payload = [
        {
            "id": q["id"],
            "group": q["group"],
            "domain": q["domain"],
            "topic": q["topic"],
            "difficulty": q.get("difficulty", "medium"),
            "type": q.get("type", "single"),
            "question": q["question"],
            "options": q["options"],
            "correct": q["correct"],
            "explanation": q["explanation"],
        }
        for q in sorted(questions, key=lambda q: q["id"])
    ]
    js = ("// AUTO-GENERATED by scripts/build_questions.py - do not edit by hand.\n"
          "window.QUESTION_BANK = " + json.dumps(payload, ensure_ascii=False, indent=2) + ";\n")
    fname = INTERACTIVE_ASSETS / "questions.js"
    fname.write_text(js, encoding="utf-8")
    return fname, len(payload)


def write_indexes(questions):
    # quizzes/README.md
    by_group = Counter(q["group"] for q in questions)
    out = ["# ❓ Quizzes", "", "Topic-by-topic quizzes with hidden answer keys. Do the matching "
           "[study-guide](../study-guide/) module first.", "", "| Quiz | Topic | Questions |", "|---|---|---|"]
    for gid, num, title, slug in GROUPS:
        out.append(f"| {num} | [{title}](quiz-{num:02d}-{slug}.md) | {by_group.get(gid,0)} |")
    out.append("")
    out.append("Also: [🃏 Flashcards (all Q&A)](flashcards.md)")
    out.append("")
    out.append("➡️ When you're ready, take the full [practice tests](../practice-tests/) and the "
               "[interactive test](../interactive/).")
    (QUIZ_DIR / "README.md").write_text("\n".join(out), encoding="utf-8")

    # practice-tests/README.md
    out = ["# 📝 Practice Tests", "", "Full-length, exam-weighted mock exams. The two tests share **no "
           "questions** with each other. Time yourself (45 min) and aim for **80%+**.", "",
           "| Test | Link |", "|---|---|",
           "| Practice Test 1 | [practice-test-1.md](practice-test-1.md) |",
           "| Practice Test 2 | [practice-test-2.md](practice-test-2.md) |", "",
           "Prefer an auto-scored, randomized version? Use the [interactive test](../interactive/)."]
    (TEST_DIR / "README.md").write_text("\n".join(out), encoding="utf-8")


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
def main():
    for d in (QUIZ_DIR, TEST_DIR, INTERACTIVE_ASSETS):
        d.mkdir(parents=True, exist_ok=True)

    questions = load_questions()
    validate(questions)
    balance_positions(questions)
    distribution_report(questions)

    # Quizzes by group
    by_group = defaultdict(list)
    for q in questions:
        by_group[q["group"]].append(q)
    print("\nQuizzes:")
    for gid, num, title, _ in GROUPS:
        f = write_quiz(gid, num, title, by_group[gid])
        print(f"  [OK] {f.relative_to(ROOT)} ({len(by_group[gid])} q)")

    # Two disjoint, exam-weighted practice tests
    pool = list(questions)
    random.shuffle(pool)
    test1 = build_exam_weighted(pool, 45)
    used = {q["id"] for q in test1}
    remaining = [q for q in questions if q["id"] not in used]
    test2 = build_exam_weighted(remaining, 45)
    print("\nPractice tests:")
    f1 = write_practice_test(1, test1)
    print(f"  [OK] {f1.relative_to(ROOT)} ({len(test1)} q)")
    f2 = write_practice_test(2, test2)
    print(f"  [OK] {f2.relative_to(ROOT)} ({len(test2)} q)")
    overlap = {q['id'] for q in test1} & {q['id'] for q in test2}
    print(f"  Overlap between tests: {len(overlap)} (should be 0)")

    # Flashcards
    fc = write_flashcards(questions)
    print(f"\nFlashcards: [OK] {fc.relative_to(ROOT)}")

    # Interactive data
    jf, n = write_interactive_data(questions)
    print(f"Interactive data: [OK] {jf.relative_to(ROOT)} ({n} q)")

    # Compiled combined JSON
    compiled = QB_DIR / "all-questions.compiled.json"
    compiled.write_text(json.dumps(
        [{k: v for k, v in q.items() if not k.startswith("_")} for q in
         sorted(questions, key=lambda q: q["id"])],
        ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Compiled bank: [OK] {compiled.relative_to(ROOT)}")

    # Indexes
    write_indexes(questions)
    print("Indexes: [OK] quizzes/README.md, practice-tests/README.md")

    print(f"\nDONE. Total questions: {len(questions)}")


if __name__ == "__main__":
    main()
