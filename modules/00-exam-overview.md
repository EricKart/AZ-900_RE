# 📋 Module 0 — AZ-900 Exam Overview & How to Study

> **Read this first.** It sets the map for everything else and explains *how* to pass, not just *what* to learn.

---

## 🎯 1. What the certification proves

**AZ-900 (Microsoft Certified: Azure Fundamentals)** proves you understand **cloud concepts** and **core Azure services, plus how Azure is priced, governed, secured, and managed**. It is the entry point to Microsoft's Azure certification path.

It is a **fundamentals** exam — it tests *understanding and awareness*, not hands-on configuration. You will **not** be asked to write PowerShell or build a VM step-by-step. You **will** be asked things like *"Which service should you use to…?"* and *"Which statements about availability zones are true?"*

> 🧠 **Mindset:** Think like a decision-maker choosing the right Azure service and understanding its trade-offs — not like an engineer typing commands.

---

## 🗺️ 2. The three domains (memorize this shape)

| # | Domain | Weight | What it covers |
|---|---|---|---|
| 1 | **Describe cloud concepts** | **25–30%** | Cloud computing, shared responsibility, cloud models (public/private/hybrid), consumption model, IaaS/PaaS/SaaS, benefits (HA, scalability, elasticity, etc.) |
| 2 | **Describe Azure architecture & services** | **35–40%** | Regions, zones, resource groups, subscriptions, management groups; compute, networking, storage, identity, security |
| 3 | **Describe Azure management & governance** | **30–35%** | Cost management, governance & compliance (Policy, locks, Purview), deployment tools (portal, CLI, ARM, Arc), monitoring (Advisor, Monitor, Service Health) |

> 🧠 **Mnemonic — "C.A.M."**: **C**oncepts → **A**rchitecture → **M**anagement. The exam flows in that order of abstraction: *ideas → building blocks → running the estate.*

---

## 📊 3. Exam logistics

| Item | Detail |
|---|---|
| **Questions** | ~40–60 (unscored trial questions may be mixed in) |
| **Time** | 45 minutes answering; ~65 minutes total seat time |
| **Passing score** | **700 / 1000** — a *scaled* score, **not** 70% of questions correct |
| **Cost** | ~$99 USD (region-dependent; students/vouchers may be cheaper) |
| **Delivery** | Online proctored (from home) **or** at a Pearson VUE test center |
| **Retake policy** | 24-hour wait after a 1st fail; 14-day wait for subsequent retakes |
| **Expiry** | **Never** — Fundamentals certifications do not expire |

### ❗ The "scaled score" trap
700/1000 is **not** "get 70% right." Microsoft weights harder questions more. Practical takeaway: **aim for ~80%+ on practice tests** to have a comfortable margin.

---

## 🧩 4. Question formats you'll meet

| Format | Description | Tip |
|---|---|---|
| **Single choice (MCQ)** | Pick 1 of 4 | Eliminate 2 obviously wrong first |
| **Multiple response** | "Select all that apply" — pick 2–3 | Question states *how many* to pick; no partial credit |
| **Yes/No series** | 3 statements, answer Yes/No each | Read each independently |
| **Drag & drop** | Match items to categories/order | Common for IaaS/PaaS/SaaS, shared responsibility |
| **Hot area / dropdown** | Click regions of an image / choose from dropdowns | Read the sentence fully before choosing |
| **Case-style "best service"** | "Which service should you use?" | Match the *keyword* in the question to the service's purpose |

> ⚠️ **You cannot go back** in some sections that use a "review screen" pattern, but most AZ-900 delivery lets you mark & review. Don't leave anything blank — **there is no penalty for guessing.**

---

## 🧠 5. How to actually pass (study strategy)

1. **Learn concepts first, memorize lists second.** If you understand *why* availability zones exist, you won't confuse them with regions.
2. **Master the "which service?" mapping.** ~40% of the exam is really *"pick the right service for this scenario."* The [cheat-sheets](../pdf/AZ-900-Cheat-Sheets.pdf) and [tricks](../pdf/AZ-900-Tricks-and-Mnemonics.pdf) PDFs are built for exactly this.
3. **Do questions actively.** Passive reading ≠ passing. Use the section quizzes in the [quiz portal](../index.html) after each module and its two mock exams near the end. Download the repo and open `index.html` in a browser.
4. **Review every wrong answer** and read *why the other options are wrong*. That's where the real learning is.
5. **Time-box practice tests** to 45 minutes to build exam stamina.

### 🎯 Readiness checklist (tick before booking)
- [ ] I can explain CapEx vs OpEx and the consumption model.
- [ ] I can place any service into IaaS / PaaS / SaaS.
- [ ] I can draw the hierarchy: Management group → Subscription → Resource group → Resource.
- [ ] I know region vs region pair vs availability zone.
- [ ] I can pick the right compute service (VM vs App Service vs Functions vs Containers).
- [ ] I can pick the right storage redundancy (LRS/ZRS/GRS/GZRS).
- [ ] I know the identity terms (Entra ID, MFA, SSO, Conditional Access, RBAC, Zero Trust).
- [ ] I can name the governance tools (Policy, Locks, Purview, Blueprints) and what each does.
- [ ] I know the monitoring tools (Advisor, Monitor, Service Health, Log Analytics, App Insights).
- [ ] I score **85%+** on two different practice tests.

---

## 📌 6. Exam-day tips

- ✅ **Read the last sentence of the question first** — it tells you what's actually being asked.
- ✅ **Watch for absolute words** ("always", "never", "only") — often signal a wrong option.
- ✅ **"Microsoft-managed" vs "customer-managed"** framing distinguishes IaaS/PaaS/SaaS and shared-responsibility answers.
- ✅ **Free vs paid:** Some services (Azure Advisor, Azure Policy, Cost Management, Microsoft Entra ID Free tier, resource groups, management groups) are **free** — Microsoft loves asking this.
- ✅ **Flag & move on** if stuck; don't burn 5 minutes on one item.
- ✅ **Never leave blanks** — guess; no negative marking.

---

## ➡️ Next

Continue to **[Module 1 — Cloud Concepts](01-cloud-concepts.md)**.

| Module | Link |
|---|---|
| 1 · Cloud concepts | [01-cloud-concepts.md](01-cloud-concepts.md) |
| 2 · Architecture & services | [02-azure-architecture-services.md](02-azure-architecture-services.md) |
| 3 · Management & governance | [03-management-governance.md](03-management-governance.md) |
