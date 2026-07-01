# 🧠 AZ-900 Tricks, Mnemonics & Analogies

> The exam is ~40% *"which service/tool do I pick?"* These memory hooks make the answer jump out. Learn the **trick**, then the **trap it defeats**.

---

## 🎯 Master mnemonics

| Mnemonic | Unlocks |
|---|---|
| **C.A.M.** | The 3 domains in order: **C**oncepts → **A**rchitecture → **M**anagement |
| **"Cap you Buy, Op you Rent"** | **Cap**Ex = buy hardware; **Op**Ex = rent (cloud) |
| **"I Provide Software"** | **I**aaS → **P**aaS → **S**aaS: control drops, provider responsibility rises |
| **"My Super Rich Roommate"** | Hierarchy: **M**gmt group → **S**ubscription → **R**esource group → **R**esource |
| **"Data & ID are mine, Physical is theirs"** | Shared responsibility constants |
| **Onion 🧅** | Defense in depth = layers, **data at the center** |

---

## ☁️ Domain 1 — Cloud Concepts

### CapEx vs OpEx
> 🧠 **CapEx = Capital = Cash upfront = you own the Cap(ital).** OpEx = you pay to **Op**erate = **cloud**.

### IaaS / PaaS / SaaS — the 🍕 pizza ladder
> On-prem = cook at home · **IaaS** = take-&-bake · **PaaS** = delivery · **SaaS** = dine out.
> The more you move down (I→P→S), the **less you do**.

Classify fast:
- Has an **OS you patch**? → **IaaS** (VM)
- You **deploy code** but don't touch the OS? → **PaaS** (App Service, Functions, SQL DB)
- You just **log in and use it**? → **SaaS** (Microsoft 365)

### Scalability vs Elasticity
> 🧠 **Scalability = you CAN grow. Elasticity = it grows itself (auto).**
> **Up = bigger** (vertical). **Out = more** (horizontal). "sc-**OUT**-ing for more friends" = more machines.

### HA vs Reliability
> 🧠 **H**A = avoid down-time (**H**old it up). **R**eliability = **R**ecover from failure.

### Deployment models
> 🧠 **Public** = apartment (shared, cheap). **Private** = your house (control, costly). **Hybrid** = house + storage unit when you overflow. **Multi** = don't put all eggs in one landlord.

---

## 🏗️ Domain 2 — Architecture & Services

### Geography ladder
> 🧠 **Region = city · Availability Zone = separate buildings in the city · Datacenter = one building · Region pair = two cities for backup.**
> AZ protects a **building**; region pair protects a **city**.

### Hierarchy
> 🧠 **"My Super Rich Roommate"** — top to bottom. Governance **falls downhill** (inheritance).
> RGs **can't nest** (no "group in a group"); management groups **can**.

### Compute picker — keyword → service
| If the question says… | Answer |
|---|---|
| "full control of the **operating system**" | **Virtual Machines** |
| "host a **website / web API**" | **App Service** |
| "**event**-driven / **trigger** / **pay only when it runs** / **scale to zero**" | **Functions** |
| "**Kubernetes** / orchestrate many containers" | **AKS** |
| "run **a container** quickly, no orchestration" | **Container Instances** |
| "**serverless containers** without managing Kubernetes" | **Container Apps** |
| "**virtual desktops** / remote Windows" | **Azure Virtual Desktop** |

> 🧠 **"Functions = Fire-and-forget on a trigger."** **"AKS = Kubernetes."** **"ACI = A Container Instantly."**

### Networking
> 🧠 **VPN** = a locked car on the **public highway** (encrypted, over internet).
> **ExpressRoute** = your **private toll road** (never touches the internet; express = fast & dedicated).

### Storage tiers — temperature
> 🧠 **Hot** = touch it daily (cheap to read). **Cool/Cold** = rarely. **Archive** = in the **attic** — cheapest to store, but takes **hours** to fetch.

### Storage redundancy
> 🧠 **L-Z-G-GZ** = expanding blast radius protection:
> **L**RS = one **L**ocation (datacenter) · **Z**RS = **Z**ones (1 region) · **G**RS = **G**eo (2 regions) · **GZ**RS = both (best).
> **RA-** prefix = **R**ead **A**nytime from the copy.
> More letters ≈ more protection ≈ more cost.

### Identity & security
> 🧠 **AuthenticatioN** = your **N**ame (who). **AuthoriZation** = your **Z**one of access (what).
> **MFA factors:** **K.H.A.** — **K**now (password), **H**ave (phone), **A**re (fingerprint).
> **RBAC ladder:** **Owner > Contributor > Reader** ("Own it, Contribute to it, just Read it").
> **Zero Trust** = "trust no one, verify everyone." **Defense in depth** = onion 🧅 with **data** at the core.

---

## 🛠️ Domain 3 — Management & Governance

### Network cost
> 🧠 **Ingress = In the door = FREE. Egress = Exit = you pay.**

### Cost tools — 3 P/T/M
> 🧠 **P**ricing = **P**redict a **P**lanned deployment (before).
> **T**CO = **T**ransition/**T**oggle **on-prem vs cloud**.
> **M**anagement = **M**onitor **M**oney already spent (+ budgets/alerts).

### Governance trio
> 🧠 **Policy = what's allowed** · **Lock = don't delete/change** · **RBAC = who can act**.
> Compliance **documents** (ISO/SOC)? → **Service Trust Portal** ("trust = compliance paperwork").
> Govern **data**? → **Purview** ("**P**urview = **P**rotect your data").

### Deploy tools
> 🧠 **ARM = the engine** every request drives through. **ARM templates/Bicep = the blueprint (IaC, JSON)**.
> **Cloud Shell** = shell **in the browser**. **Arc** = stretch Azure's **arc** over on-prem + other clouds.

### Monitoring — the 3 A/S/M
> 🧠 **A**dvisor = **A**dvice for **your** resources.
> **S**ervice Health = is the **S**ervice (Azure) healthy?
> **M**onitor = **M**etrics + logs (the big collector). Inside it: **Log Analytics** (KQL) + **App Insights** (apps).

---

## 🧯 Universal test-taking tricks

1. **Read the last line first** — it states what's asked.
2. **Absolute words** ("always/never/only/all") are usually **wrong** in fundamentals.
3. **"Managed by Microsoft"** points to **PaaS/SaaS**; **"you configure/patch"** points to **IaaS**.
4. **"Without managing infrastructure / servers"** ⇒ **serverless (Functions)** or PaaS.
5. **"Free"** questions → recall the free list (Advisor, Policy, Cost Management, calculators, RGs, MGs, VNets, Service Health).
6. **Two options are near-identical?** The subtle-difference one is often the answer — read carefully.
7. **No penalty for guessing** — never leave blanks; eliminate 2, then pick.
8. **Match the keyword** in the question to the service's *one-word job* from the [cheat sheets](../cheat-sheets/).

> 🏆 If you can recite the pizza ladder, the geography ladder, the hierarchy, the redundancy L-Z-G-GZ, and the 3 A/S/M monitoring split — you're already most of the way to a pass.
