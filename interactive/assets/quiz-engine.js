/* ===========================================================================
   AZ-900 Interactive Exam Engine (vanilla JS, no dependencies)
   Data source: window.QUESTION_BANK (from assets/questions.js)
   =========================================================================== */
(function () {
  "use strict";

  const BANK = Array.isArray(window.QUESTION_BANK) ? window.QUESTION_BANK : [];
  const LETTERS = "ABCDEFGH";

  const GROUP_TITLES = {
    "cloud-concepts": "☁️ Cloud Concepts",
    "architecture-core": "🏗️ Azure Architecture Core",
    "compute-networking": "🖥️ Compute & Networking",
    "storage": "💾 Storage",
    "identity-security": "🔐 Identity & Security",
    "cost-governance": "💵 Cost & Governance",
    "tools-monitoring": "📡 Tools & Monitoring",
  };
  const GROUP_ORDER = Object.keys(GROUP_TITLES);
  const DOMAIN_WEIGHTS = {
    "Cloud Concepts": 0.27,
    "Architecture & Services": 0.38,
    "Management & Governance": 0.35,
  };

  // ---- DOM helpers -------------------------------------------------------
  const $ = (id) => document.getElementById(id);
  const el = (tag, cls, html) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  };
  function show(screenId) {
    document.querySelectorAll(".screen").forEach((s) => s.classList.remove("active"));
    $(screenId).classList.add("active");
    window.scrollTo({ top: 0, behavior: "smooth" });
  }
  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }
  function esc(s) {
    return String(s).replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
  }

  // ---- Session state -----------------------------------------------------
  let session = null;
  let timerHandle = null;

  // ---- Build a session ---------------------------------------------------
  function pickQuestions(mode, topic, timed) {
    if (mode === "marathon") return shuffle(BANK);
    if (mode === "topic") return shuffle(BANK.filter((q) => q.group === topic));

    // exam: 45 questions, domain-weighted
    const size = 45;
    const byDomain = {};
    BANK.forEach((q) => {
      (byDomain[q.domain] = byDomain[q.domain] || []).push(q);
    });
    const picked = [];
    Object.keys(DOMAIN_WEIGHTS).forEach((d) => {
      const pool = shuffle(byDomain[d] || []);
      const n = Math.round(size * DOMAIN_WEIGHTS[d]);
      picked.push(...pool.slice(0, n));
    });
    return shuffle(picked);
  }

  function prepareQuestion(q, shuffleOpts) {
    // create a per-attempt copy with (optionally) shuffled options
    let order = q.options.map((_, i) => i);
    if (shuffleOpts) order = shuffle(order);
    const options = order.map((i) => q.options[i]);
    const correct = order
      .map((origIdx, newIdx) => (q.correct.includes(origIdx) ? newIdx : -1))
      .filter((i) => i >= 0);
    return { ref: q, options, correct, selected: [], flagged: false };
  }

  function startSession() {
    const mode = document.querySelector('input[name="mode"]:checked').value;
    const topic = $("topic-select").value;
    const timed = $("opt-timer").checked && mode === "exam";
    const instant = $("opt-instant").checked;
    const shuffleOpts = $("opt-shuffle-opts").checked;

    const chosen = pickQuestions(mode, topic, timed);
    if (!chosen.length) {
      alert("No questions found for that selection.");
      return;
    }
    session = {
      mode,
      instant,
      timed,
      questions: chosen.map((q) => prepareQuestion(q, shuffleOpts)),
      current: 0,
      startTime: Date.now(),
      remaining: 45 * 60, // seconds (exam)
      finished: false,
    };
    buildDots();
    renderQuestion();
    show("quiz-screen");
    if (timed) startTimer();
    else $("timer").style.display = "none";
    $("timer").style.display = timed ? "" : "none";
  }

  // ---- Timer -------------------------------------------------------------
  function startTimer() {
    updateTimerLabel();
    timerHandle = setInterval(() => {
      session.remaining--;
      updateTimerLabel();
      if (session.remaining <= 0) {
        clearInterval(timerHandle);
        finishSession(true);
      }
    }, 1000);
  }
  function updateTimerLabel() {
    const t = $("timer");
    const m = Math.floor(session.remaining / 60);
    const s = session.remaining % 60;
    t.textContent = `${m}:${String(s).padStart(2, "0")}`;
    t.classList.toggle("warn", session.remaining <= 300 && session.remaining > 60);
    t.classList.toggle("danger", session.remaining <= 60);
  }
  function fmtElapsed(sec) {
    const m = Math.floor(sec / 60);
    const s = sec % 60;
    return `${m}:${String(s).padStart(2, "0")}`;
  }

  // ---- Render ------------------------------------------------------------
  function buildDots() {
    const wrap = $("dots");
    wrap.innerHTML = "";
    session.questions.forEach((_, i) => {
      const d = el("button", "dot", i + 1);
      d.addEventListener("click", () => {
        session.current = i;
        renderQuestion();
      });
      wrap.appendChild(d);
    });
  }
  function refreshDots() {
    [...$("dots").children].forEach((d, i) => {
      const q = session.questions[i];
      d.classList.toggle("answered", q.selected.length > 0);
      d.classList.toggle("current", i === session.current);
      d.classList.toggle("flagged", q.flagged);
    });
  }

  function renderQuestion() {
    const q = session.questions[session.current];
    const ref = q.ref;
    const total = session.questions.length;

    $("progress-text").textContent = `${session.current + 1} / ${total}`;
    $("progress-fill").style.width = `${((session.current + 1) / total) * 100}%`;

    $("q-domain").textContent = ref.domain;
    $("q-topic").textContent = ref.topic;
    $("q-diff").textContent = ref.difficulty || "medium";
    $("q-text").textContent = ref.question;

    const multi = q.correct.length > 1;
    $("q-hint").textContent = multi ? `Select ${q.correct.length} answers.` : "";

    const flag = $("flag-btn");
    flag.classList.toggle("on", q.flagged);

    const answered = q.selected.length > 0;
    const reveal = session.instant && answered;

    const box = $("answers");
    box.innerHTML = "";
    q.options.forEach((opt, i) => {
      const a = el("button", "answer");
      a.appendChild(el("span", "letter", LETTERS[i]));
      a.appendChild(el("span", "text", esc(opt)));
      if (q.selected.includes(i)) a.classList.add("selected");
      if (reveal) {
        a.classList.add("disabled");
        if (q.correct.includes(i)) a.classList.add("correct");
        else if (q.selected.includes(i)) a.classList.add("wrong");
      }
      a.addEventListener("click", () => selectAnswer(i));
      box.appendChild(a);
    });

    const ex = $("explain");
    if (reveal) {
      const ok = arraysEqual(q.selected.slice().sort(), q.correct.slice().sort());
      ex.hidden = false;
      ex.innerHTML = `<b>${ok ? "✅ Correct!" : "❌ Not quite."}</b> ${esc(ref.explanation)}`;
    } else {
      ex.hidden = true;
    }

    $("prev-btn").disabled = session.current === 0;
    const last = session.current === total - 1;
    $("next-btn").style.display = last ? "none" : "";
    $("submit-btn").style.display = last ? "inline-block" : "none";

    refreshDots();
  }

  function selectAnswer(i) {
    const q = session.questions[session.current];
    if (session.instant && q.selected.length > 0) return; // locked after answering
    const multi = q.correct.length > 1;
    if (multi) {
      const idx = q.selected.indexOf(i);
      if (idx >= 0) q.selected.splice(idx, 1);
      else q.selected.push(i);
    } else {
      q.selected = [i];
      if (session.instant) {
        renderQuestion();
        return;
      }
      // auto-advance a beat later in normal mode for flow
    }
    renderQuestion();
  }

  function arraysEqual(a, b) {
    return a.length === b.length && a.every((v, i) => v === b[i]);
  }

  // ---- Finish & score ----------------------------------------------------
  function finishSession(auto) {
    if (session.finished) return;
    const unanswered = session.questions.filter((q) => q.selected.length === 0).length;
    if (!auto && unanswered > 0) {
      if (!confirm(`You have ${unanswered} unanswered question(s). Finish anyway?`)) return;
    }
    session.finished = true;
    if (timerHandle) clearInterval(timerHandle);

    let correct = 0;
    const domainStats = {};
    session.questions.forEach((q) => {
      const ok = arraysEqual(q.selected.slice().sort((a, b) => a - b), q.correct.slice().sort((a, b) => a - b));
      if (ok) correct++;
      const d = q.ref.domain;
      domainStats[d] = domainStats[d] || { ok: 0, total: 0 };
      domainStats[d].total++;
      if (ok) domainStats[d].ok++;
    });
    const total = session.questions.length;
    const pct = Math.round((correct / total) * 100);
    const elapsed = Math.round((Date.now() - session.startTime) / 1000);

    renderResult(correct, total, pct, elapsed, domainStats);
    show("result-screen");
  }

  function renderResult(correct, total, pct, elapsed, domainStats) {
    const ring = $("score-ring");
    const color = pct >= 80 ? "var(--green)" : pct >= 70 ? "var(--amber)" : "var(--red)";
    ring.style.setProperty("--deg", (pct * 3.6) + "deg");
    ring.style.background = `conic-gradient(${color} 0deg, ${color} ${pct * 3.6}deg, rgba(255,255,255,0.08) ${pct * 3.6}deg)`;
    $("score-num").textContent = pct + "%";

    let verdict, line;
    if (pct >= 90) { verdict = "🏆 Outstanding!"; line = "You're more than ready for AZ-900."; }
    else if (pct >= 80) { verdict = "✅ Exam-ready!"; line = "Solid — you'd very likely pass. Review the misses and book it."; }
    else if (pct >= 70) { verdict = "⚠️ Borderline"; line = "Close. Target your weak domains below and retry."; }
    else { verdict = "❌ Keep studying"; line = "Revisit the study guide and cheat sheets, then try again."; }
    $("verdict").textContent = verdict;
    $("result-line").textContent = line;

    $("stat-correct").textContent = correct;
    $("stat-total").textContent = total;
    $("stat-time").textContent = fmtElapsed(elapsed);

    const db = $("domain-breakdown");
    db.innerHTML = "";
    Object.keys(domainStats).forEach((d) => {
      const s = domainStats[d];
      const p = Math.round((s.ok / s.total) * 100);
      const row = el("div", "db-row");
      row.appendChild(el("div", "db-head", `<span>${esc(d)}</span><span>${s.ok}/${s.total} · ${p}%</span>`));
      const bar = el("div", "db-bar");
      const fill = el("div", "db-fill");
      fill.style.width = p + "%";
      bar.appendChild(fill);
      row.appendChild(bar);
      db.appendChild(row);
    });

    // build review (hidden until requested)
    const rl = $("review-list");
    rl.hidden = true;
    rl.innerHTML = "";
    session.questions.forEach((q, i) => {
      const ok = arraysEqual(q.selected.slice().sort((a, b) => a - b), q.correct.slice().sort((a, b) => a - b));
      const item = el("div", "review-item " + (ok ? "ok" : "bad"));
      item.appendChild(el("div", "rq", `${ok ? "✅" : "❌"} Q${i + 1}. ${esc(q.ref.question)}`));
      const correctTxt = q.correct.map((c) => `${LETTERS[c]}. ${esc(q.options[c])}`).join("; ");
      item.appendChild(el("div", "ra correct", `Correct: ${correctTxt}`));
      if (!ok) {
        const yourTxt = q.selected.length
          ? q.selected.map((c) => `${LETTERS[c]}. ${esc(q.options[c])}`).join("; ")
          : "(no answer)";
        item.appendChild(el("div", "ra your", `Your answer: ${yourTxt}`));
      }
      item.appendChild(el("div", "rex", esc(q.ref.explanation)));
      rl.appendChild(item);
    });
  }

  // ---- Wire up UI --------------------------------------------------------
  function init() {
    if (!BANK.length) {
      $("bank-count").textContent = "⚠️ Could not load questions.js — serve this folder over http:// (see README).";
      return;
    }
    $("bank-count").textContent = `📚 ${BANK.length} questions loaded across ${GROUP_ORDER.length} topics.`;

    // populate topic select
    const sel = $("topic-select");
    GROUP_ORDER.forEach((g) => {
      const count = BANK.filter((q) => q.group === g).length;
      if (!count) return;
      const o = el("option");
      o.value = g;
      o.textContent = `${GROUP_TITLES[g]} (${count})`;
      sel.appendChild(o);
    });

    document.querySelectorAll('input[name="mode"]').forEach((r) => {
      r.addEventListener("change", () => {
        $("topic-picker").hidden = document.querySelector('input[name="mode"]:checked').value !== "topic";
      });
    });

    $("start-btn").addEventListener("click", startSession);
    $("prev-btn").addEventListener("click", () => { if (session.current > 0) { session.current--; renderQuestion(); } });
    $("next-btn").addEventListener("click", () => {
      if (session.current < session.questions.length - 1) { session.current++; renderQuestion(); }
    });
    $("submit-btn").addEventListener("click", () => finishSession(false));
    $("flag-btn").addEventListener("click", () => {
      const q = session.questions[session.current];
      q.flagged = !q.flagged;
      renderQuestion();
    });
    $("review-btn").addEventListener("click", () => {
      const rl = $("review-list");
      rl.hidden = !rl.hidden;
      $("review-btn").textContent = rl.hidden ? "🔍 Review answers" : "🙈 Hide review";
      if (!rl.hidden) rl.scrollIntoView({ behavior: "smooth" });
    });
    $("retry-btn").addEventListener("click", () => show("start-screen"));

    // keyboard: 1-6 select, arrows navigate
    document.addEventListener("keydown", (e) => {
      if (!session || session.finished || !$("quiz-screen").classList.contains("active")) return;
      if (e.key >= "1" && e.key <= "8") {
        const idx = parseInt(e.key, 10) - 1;
        const q = session.questions[session.current];
        if (idx < q.options.length) selectAnswer(idx);
      } else if (e.key === "ArrowRight") {
        $("next-btn").click();
      } else if (e.key === "ArrowLeft") {
        $("prev-btn").click();
      }
    });
  }

  document.addEventListener("DOMContentLoaded", init);
})();
