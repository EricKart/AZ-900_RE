# 🛠️ Module 3 — Describe Azure Management & Governance (30–35%)

> **"Running the estate."** Four themes: (A) **Cost management**, (B) **Governance & compliance**, (C) **Tools to deploy/manage**, (D) **Monitoring**. Lots of *"which tool does X?"* and *"is it free?"* questions.

---

# Part A — Cost Management

## 3.1 💵 Factors that affect cost ⭐

| Factor | How it affects cost |
|---|---|
| **Resource type** | Type & size of resource (a big VM vs a small one; premium vs standard storage) |
| **Consumption** | Pay-as-you-go for what you use; reservations can lower it |
| **Region (location)** | The **same resource costs different amounts in different regions** (power, labor, taxes) |
| **Network traffic** | **Ingress (inbound) is usually free; egress (outbound/data leaving a region) is charged.** Billing zones affect egress rates |
| **Billing zone** | Geographic grouping used to price data-transfer/egress |
| **Subscription type** | Free trial vs pay-as-you-go vs enterprise agreements have different pricing |

> 🧠 **Trick:** **Ingress = In = usually free. Egress = Exit = you pay.** Data *leaving* Azure/regions costs money.

### Ways to minimize cost
- 🔻 **Right-size** resources; shut down/deallocate unused VMs.
- 📅 **Azure Reservations** (1- or 3-year commit) → big discounts vs pay-as-you-go.
- 💡 **Azure Hybrid Benefit** → reuse existing Windows Server/SQL licenses.
- 🎯 **Spot VMs** → deep discounts for interruptible workloads.
- 🏷️ **Tags** to track and allocate spend by department/project.
- 📊 **Budgets & alerts** in Cost Management to catch overspend.
- 🌍 Pick a **cheaper region** where latency/compliance allow.

## 3.2 🧮 Cost tools ⭐ (know which is which)

| Tool | Purpose | When |
|---|---|---|
| **Pricing Calculator** | **Estimate** the cost of Azure services **before** deploying | Planning a new deployment's cost |
| **Total Cost of Ownership (TCO) Calculator** | **Compare** the cost of running **on-premises vs Azure** | Building a business case to migrate |
| **Microsoft Cost Management** | **Analyze, monitor, and control actual spend** after deploying; set **budgets & alerts** | Ongoing cost governance |
| **Microsoft Cost Management + Billing** | View invoices, payment methods, manage billing | Administering the account/invoices |

> 🧠 **Trick:**
> - **Pricing** Calculator → **P**redict the price of a **P**lanned deployment.
> - **TCO** Calculator → **T**ransition — compare on-prem **T**o cloud.
> - **Cost Management** → **M**anage/**M**onitor money you're **already** spending.

> 💡 Both calculators are **free** and require **no Azure account**. Cost Management is **free** to use (you pay only for the resources).

> ⚠️ **Exam traps:**
> - "Estimate cost **before** deploying" → **Pricing Calculator**.
> - "Compare **on-prem vs Azure**" → **TCO Calculator**.
> - "Set a **budget** and get **alerts** on current spend" → **Microsoft Cost Management**.

---

# Part B — Governance & Compliance

## 3.3 📐 Governance tools ⭐

| Tool | What it does | Key point |
|---|---|---|
| **Azure Policy** | Creates/enforces **rules** for resources to keep them **compliant** (e.g., "only allow VMs in West Europe", "all storage must be encrypted"). Can **audit** or **deny** non-compliant deployments and remediate. | **Enforces standards**; evaluates compliance. **Free.** |
| **Resource locks** | Prevent accidental **deletion or modification** of resources. Two types: **CanNotDelete** (read/modify but not delete) and **ReadOnly** (view only, no changes/delete). | Protect critical resources; apply at any scope. |
| **Azure Blueprints** | Package artifacts (policies, RBAC, ARM templates, RGs) into a **repeatable environment definition** for governed, compliant deployments. | *Being deprecated in favor of Template Specs + deployment stacks, but may appear on the exam.* |
| **Resource tags** | Metadata **name/value pairs** on resources (e.g., `Environment=Prod`, `Dept=Finance`) for organizing, cost tracking, and policy targeting. | Not inherited by default; enforce via Policy. |
| **Microsoft Purview** | **Unified data governance & compliance** — discover, classify, map, and manage data across on-prem, multicloud, and SaaS. | Data governance/catalog. |
| **Service Trust Portal** | Microsoft's portal for **compliance reports, audit docs, and certifications** (ISO, SOC, GDPR, etc.). | Where to *get compliance documentation*. |
| **Microsoft Privacy / Trust Center** | Info on how Microsoft handles privacy & security. | Trust & privacy principles. |

> 🧠 **Trick — Policy vs Lock vs RBAC:**
> - **Azure Policy** = *what resources are allowed to exist / how they're configured* ("no VMs bigger than X").
> - **Resource lock** = *stop this specific thing from being deleted/changed*.
> - **RBAC** = *who is allowed to do things*.

> ⚠️ **Exam traps:**
> - "Ensure all resources comply with corporate standards / enforce rules on resource config" → **Azure Policy**.
> - "Prevent a production resource from being **accidentally deleted**" → **Resource lock (CanNotDelete)**.
> - "Where do I find Azure **compliance/audit reports** (ISO, SOC)?" → **Service Trust Portal**.
> - "Govern/classify **data** across the org" → **Microsoft Purview**.
> - "Tag resources for **cost tracking**" → **Resource tags**.

---

# Part C — Tools to Deploy & Manage Azure

## 3.4 🧰 Management & deployment tools ⭐

### Interactive / interface tools
| Tool | Description |
|---|---|
| **Azure portal** | Web-based **GUI** to manage all Azure resources visually; customizable dashboards. Good for one-off tasks & learning. |
| **Azure Cloud Shell** | Browser-based shell (in the portal) — run **Bash or PowerShell** without installing anything; authenticated automatically. |
| **Azure Mobile App** | Monitor/manage resources from a phone. |

### Command-line / scripting tools
| Tool | Description |
|---|---|
| **Azure CLI** | Cross-platform **command-line** tool (`az ...`). Great for scripts/automation on Linux/Mac/Windows. |
| **Azure PowerShell** | Manage Azure with **PowerShell cmdlets** (`Az` module). Preferred by Windows admins. |

> 🧠 CLI and PowerShell do the **same job** — pick by preference/existing skills. Both run in **Cloud Shell**.

### Infrastructure as Code (IaC)
| Tool | Description |
|---|---|
| **Azure Resource Manager (ARM)** | The **deployment & management layer** for Azure. *Every* request (portal, CLI, PowerShell, SDK) goes **through ARM**. Provides consistency, RBAC, tags, locks. |
| **ARM templates** | **JSON** files that **declaratively** define resources to deploy — repeatable, consistent **Infrastructure as Code**. Idempotent. |
| **Bicep** | A cleaner, simpler **domain-specific language** that compiles to ARM (easier than JSON). |

> 🧠 **Trick:** **ARM** is the *engine* every deployment goes through. **ARM templates / Bicep** are the *blueprints* (IaC) you feed it. IaC = define infra in **code**, deploy **repeatably**.

### Hybrid / multicloud management
| Tool | Description |
|---|---|
| **Azure Arc** | **Extends Azure management & governance** to resources **outside Azure** — on-prem servers, Kubernetes, and **other clouds**. Manage everything with Azure tools (Policy, RBAC, Monitor) from one place. |

> ⚠️ **Exam traps:**
> - "Deploy resources **repeatably** using declarative JSON / IaC" → **ARM templates**.
> - "Run **Bash or PowerShell** in the browser with no install" → **Azure Cloud Shell**.
> - "**Manage on-prem and multicloud** servers with Azure governance tools" → **Azure Arc**.
> - "Graphical way to manage Azure" → **Azure portal**.
> - "Every deployment request passes through this layer" → **Azure Resource Manager**.

---

# Part D — Monitoring Tools

## 3.5 📡 Monitoring & health tools ⭐ (don't confuse these!)

| Tool | Answers the question… | Scope |
|---|---|---|
| **Azure Advisor** | *"How can I improve MY resources?"* — personalized **recommendations** across **Cost, Security, Reliability, Operational excellence, Performance**. | Your resources' best practices |
| **Azure Service Health** | *"Is **AZURE ITSELF** having problems that affect me?"* — **service issues, planned maintenance, health advisories** for services/regions **you use**. | Azure platform status (personalized) |
| **Azure Monitor** | *"How are my resources **performing**?"* — the **umbrella** platform that **collects, analyzes, and acts on telemetry** (metrics & logs) from Azure, on-prem, and other clouds. Set **alerts**, dashboards, autoscale. | Full-stack observability |

### Inside Azure Monitor
| Component | Purpose |
|---|---|
| **Log Analytics** | Write & run **queries (KQL)** against collected **log** data. |
| **Application Insights** | **Application Performance Monitoring (APM)** — monitor live web app availability, performance, usage, failures. |
| **Azure Monitor Alerts** | Notify or auto-act when a metric/log condition is met. |
| **Metrics & Dashboards** | Visualize numeric performance data over time. |

```
                 ┌───────────── AZURE MONITOR (umbrella) ─────────────┐
   Data in  →    │  Metrics   |   Logs (Log Analytics/KQL)            │  → Alerts
   (Azure,       │  Application Insights (APM)  |  Dashboards          │  → Autoscale
   on-prem,      └────────────────────────────────────────────────────┘  → Visualize
   other cloud)
```

> 🧠 **Trick — the "3 A/S" distinction:**
> - **Advisor** → **A**dvice for **your** resources (cost/security/reliability/performance/ops).
> - **Service Health** → is **AZURE** (the **S**ervice) healthy right now?
> - **Monitor** → **M**etrics & logs — how are things performing (the big collector).

> ⚠️ **Exam traps:**
> - "Get **recommendations** to optimize cost/security/performance of my resources" → **Azure Advisor**.
> - "Is there an **Azure outage or planned maintenance** affecting my region/services?" → **Azure Service Health**.
> - "Collect **metrics and logs** and fire **alerts** across the estate" → **Azure Monitor**.
> - "Monitor a **live web application's** performance/failures" → **Application Insights**.
> - "Query collected **log** data with KQL" → **Log Analytics**.

---

## 🆓 "Is it free?" quick reference (Microsoft loves this)
**Free to use** (you pay only for the resources they act on): **Azure Advisor, Azure Policy, Microsoft Cost Management, Pricing Calculator, TCO Calculator, Azure portal, Cloud Shell (storage may cost), Resource groups, Management groups, Microsoft Entra ID Free tier, VNets, Azure Service Health, Resource locks, Tags.**
**Costs money:** VMs, storage data, egress bandwidth, ExpressRoute, most compute/data services, Defender for Cloud enhanced plans.

---

## ✅ Module 3 Key Takeaways

1. **Cost factors:** resource type/size, consumption, **region**, **egress** traffic. **Ingress free, egress paid.**
2. **Cost tools:** **Pricing Calculator** (estimate before), **TCO Calculator** (on-prem vs Azure), **Cost Management** (monitor + budgets after).
3. **Governance:** **Azure Policy** (enforce rules) · **Resource locks** (prevent delete/change) · **Blueprints** (repeatable env) · **Tags** (metadata/cost) · **Purview** (data governance) · **Service Trust Portal** (compliance docs).
4. **Deploy/manage:** **Portal** (GUI) · **CLI/PowerShell** · **Cloud Shell** (browser) · **ARM + ARM templates/Bicep** (IaC) · **Azure Arc** (hybrid/multicloud).
5. **Monitoring:** **Advisor** (recommendations) · **Service Health** (Azure status) · **Monitor** (metrics/logs/alerts) → **Log Analytics** (KQL) + **Application Insights** (APM).

➡️ **You've covered all three domains!** Now consolidate with:
- 🃏 [Cheat sheets](../cheat-sheets/)
- 🧠 [Tricks & mnemonics](../tricks-mnemonics/)
- 📝 [Practice tests](../practice-tests/) & 🖥️ [interactive tests](../interactive/)

📝 **Practice:** [Quiz 6 — Cost & Governance](../quizzes/quiz-06-cost-governance.md) · [Quiz 7 — Tools & Monitoring](../quizzes/quiz-07-tools-monitoring.md)
