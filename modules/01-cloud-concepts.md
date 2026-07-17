# ☁️ Module 1 — Describe Cloud Concepts (25–30%)

> **Foundational domain.** Everything else in Azure rests on these ideas. Expect definitions, "which model?", drag-and-drop for IaaS/PaaS/SaaS, and shared-responsibility questions.

**In this module:** what cloud computing is · shared responsibility model · cloud deployment models · consumption-based model (CapEx vs OpEx) · cloud service types (IaaS/PaaS/SaaS) · benefits of the cloud.

---

## 1.1 ☁️ What is cloud computing?

**Cloud computing** = delivery of computing services — **compute, storage, networking, databases, software, analytics, and intelligence** — over the **internet** ("the cloud"), paying **only for what you use**.

Instead of buying and running your own servers, you **rent** capacity from a cloud provider (Microsoft Azure, AWS, Google Cloud) that runs massive global datacenters.

### The 5 things you can get from the cloud
| Resource | Example |
|---|---|
| 🖥️ **Compute** | Virtual machines, containers, serverless functions |
| 💾 **Storage** | Blobs, files, disks, databases |
| 🌐 **Networking** | Virtual networks, load balancers, VPNs |
| 🧠 **Analytics/AI** | Data warehouses, machine learning, cognitive services |
| 📦 **Software** | Ready-to-use apps (email, CRM) delivered as a service |

> 🧠 **Analogy:** Cloud is like **electricity**. You don't build a power plant in your basement — you plug in and pay for what you consume. You can use a little or a lot, and scale instantly.

---

## 1.2 💰 CapEx vs OpEx (know this cold)

| | **CapEx — Capital Expenditure** | **OpEx — Operational Expenditure** |
|---|---|---|
| **What** | Upfront spend on physical assets you own | Ongoing pay-as-you-go spend for services |
| **Example** | Buy servers, datacenter, networking hardware | Monthly Azure bill for VMs used |
| **Cloud?** | Traditional **on-premises** | The **cloud** model |
| **Accounting** | Depreciated over years | Deducted in the same period |
| **Cash flow** | Big upfront, predict demand years ahead | Low upfront, scale with actual need |

> 🧠 **Trick:** **Cap**Ex = you buy the **cap**ital (hardware). **Op**Ex = you pay to **op**erate (rent). **Cloud = OpEx.**

### Consumption-based model
The cloud uses a **consumption-based (pay-as-you-go)** model:
- ✅ **No upfront cost** for hardware.
- ✅ **Pay only for the resources you use** (per second/minute/GB/transaction).
- ✅ **Stop paying** when you deprovision/turn things off.
- ✅ Rent capacity **elastically** — grow and shrink with demand.

This is why cloud aligns spend with actual usage and avoids over-provisioning ("just in case") or under-provisioning (can't handle a spike).

---

## 1.3 🤝 The Shared Responsibility Model ⭐ (high-yield)

Security and management duties are **split** between the **cloud provider** and the **customer**. Who owns what depends on the **service type**.

```
          ON-PREM        IaaS          PaaS          SaaS
        ┌─────────┐   ┌─────────┐   ┌─────────┐   ┌─────────┐
Data    │   YOU   │   │   YOU   │   │   YOU   │   │   YOU   │   ← Data & access are ALWAYS yours
Accounts│   YOU   │   │   YOU   │   │   YOU   │   │   YOU   │
Devices │   YOU   │   │   YOU   │   │  shared │   │  shared │
Identity│   YOU   │   │  shared │   │  shared │   │  shared │
OS      │   YOU   │   │   YOU   │   │ PROVIDER│   │ PROVIDER│
Network │   YOU   │   │  shared │   │ PROVIDER│   │ PROVIDER│
Runtime │   YOU   │   │   YOU   │   │ PROVIDER│   │ PROVIDER│
Physical│   YOU   │   │ PROVIDER│   │ PROVIDER│   │ PROVIDER│   ← Physical is provider once you're in cloud
        └─────────┘   └─────────┘   └─────────┘   └─────────┘
```

### The rules that never change
- 🔒 **You ALWAYS own:** your **data**, your **information**, and your **accounts/identities** — in *every* model, including SaaS.
- 🏢 **Provider ALWAYS owns:** the **physical hosts, physical network, and physical datacenter** — in *every* cloud model.
- 🔀 **Everything in between shifts** toward the provider as you move **IaaS → PaaS → SaaS**.

> 🧠 **Golden rule:** *"The more the provider manages, the less you manage — but you never hand off your data and identities."*

> ⚠️ **Exam trap:** "Who is responsible for the physical security of the datacenter?" → **Always the cloud provider**, regardless of service type. "Who is responsible for the data and user access?" → **Always the customer.**

---

## 1.4 🏗️ Cloud Service Types — IaaS, PaaS, SaaS ⭐

Think of it as a **pizza-as-a-service** analogy or a **rental spectrum**: from "you manage almost everything" to "you just use the app."

| | **IaaS** (Infrastructure) | **PaaS** (Platform) | **SaaS** (Software) |
|---|---|---|---|
| **You get** | Virtualized hardware (VMs, storage, networks) | A managed platform to build/deploy apps | Ready-to-use software |
| **You manage** | OS, runtime, apps, data | Just your app + data | Nothing but your data/settings |
| **Provider manages** | Physical + virtualization + host | Everything up to the runtime | Everything |
| **Most control** | ✅ Maximum control/flexibility | ⚖️ Balanced | ❌ Least control, most convenience |
| **Azure examples** | **Virtual Machines**, Virtual Networks, managed disks | **App Service**, Azure SQL Database, Azure Functions | **Microsoft 365**, Dynamics 365 |
| **Best for** | Lift-and-shift, full OS control, legacy apps | Developers who want to code, not patch servers | End users who just need the app |

### 🍕 Pizza analogy
| Model | Analogy |
|---|---|
| **On-prem** | Make pizza at home (you buy everything) |
| **IaaS** | Take-and-bake (provider gives kitchen/oven, you cook) |
| **PaaS** | Pizza delivery (you provide the table & drinks) |
| **SaaS** | Dining out (you just eat) |

> 🧠 **Mnemonic — "I Provide Software"**: **I**aaS you manage most, **P**aaS in the middle, **S**aaS you manage least. As you go I→P→S, **responsibility slides to the provider.**

> ⚠️ **Exam trap — classify the service:**
> - Azure **Virtual Machines** → **IaaS**
> - Azure **App Service / SQL Database / Functions** → **PaaS**
> - **Microsoft 365 / Outlook.com / Dynamics 365** → **SaaS**

---

## 1.5 🌍 Cloud Deployment Models

| Model | What it is | Pros | Cons | Use when |
|---|---|---|---|---|
| **Public cloud** | Services owned & run by a 3rd-party provider (Azure), shared multi-tenant infra, delivered over the internet | No CapEx, high scalability, no maintenance, pay-as-you-go | Less control, may not meet strict data-residency rules | Startups, web apps, variable demand |
| **Private cloud** | Cloud infra used by **one** organization; can be on-prem or hosted | Full control, meets strict compliance/legal needs | High CapEx, you maintain it, limited scalability | Banks, government, sensitive data |
| **Hybrid cloud** | **Combines** public + private; workloads move between them | Flexibility, keep sensitive data private + burst to public, gradual migration | More complex to manage & secure | Migrations, "cloud bursting", regulated + scalable needs |
| **Multi-cloud** | Using **two or more** public providers (e.g., Azure + AWS) | Avoid vendor lock-in, best-of-breed | Complex, needs multi-platform skills | Redundancy, specific provider features |

> 💡 **Azure Arc** and **Azure VMware Solution** help manage **hybrid/multi-cloud** environments — you can govern on-prem, multi-cloud, and edge resources from Azure.

> 🧠 **Trick:** **Public** = shared apartment building (cheap, someone else maintains). **Private** = your own house (control + cost). **Hybrid** = house + rented storage unit when you need more space.

> ⚠️ **Exam trap:** "An organization wants to keep sensitive data on-premises but run its public website in Azure." → **Hybrid cloud.**

---

## 1.6 📈 Benefits of Cloud Computing ⭐ (definitions matter)

The exam loves testing you on the *precise definition* of each benefit. Learn the one-line distinction for each.

### High availability (HA)
Keeping services **running and accessible** with **minimal downtime**. Azure backs this with **Service Level Agreements (SLAs)** (e.g., 99.9%, 99.99%). Achieved via redundancy (availability zones, region pairs).

### Scalability
The ability to **add resources** to handle increased demand.
| Type | Meaning | Example |
|---|---|---|
| **Vertical scaling** (scale **up/down**) | Add power to an *existing* resource | Bigger VM: more CPU/RAM |
| **Horizontal scaling** (scale **out/in**) | Add *more* instances of a resource | More VMs behind a load balancer |

> 🧠 **Trick:** Vertical = **up** = a **bigger** machine. Horizontal = **out** = **more** machines.

### Elasticity
**Automatically** add/remove resources to match demand **in real time** (autoscaling). *Scalability is the capability; elasticity is doing it automatically & dynamically.*

### Reliability
The ability to **recover from failures** and keep functioning. Underpinned by Azure's **decentralized, global** design (multiple regions/zones). Part of the *Azure Well-Architected Framework*.

### Predictability
You can **forecast performance and cost**.
- **Performance predictability**: autoscaling, load balancing, HA keep experience consistent.
- **Cost predictability**: track/forecast spend with **Cost Management**, **Pricing Calculator**, **TCO Calculator**.

### Security
Cloud offers a set of policies, controls, and technologies to protect data/apps. You can choose **IaaS** (more of your own security responsibility) or **PaaS/SaaS** (provider handles more). Providers offer built-in DDoS protection, encryption, and expertise most companies can't match alone.

### Governance
Easier to **enforce standards & compliance** across the estate — e.g., **Azure Policy**, templates, and blueprints ensure resources meet corporate/legal requirements automatically.

### Manageability
Two flavors, both easier in the cloud:
- **Management *of* the cloud**: autoscale, monitoring, alerts, self-healing based on rules.
- **Management *through* code**: web portal, CLI, APIs, ARM templates / IaC — deploy & manage consistently.

> 🧠 **Mnemonic for the benefit list — "SHARP MG"**: **S**calability, **H**igh availability, **A**gility/elasticity, **R**eliability, **P**redictability, **M**anageability, **G**overnance (+ **Security**). If you can define each in one line, you'll nail these questions.

> ⚠️ **Exam trap — distinguish look-alikes:**
> - **Reliability** = recover from **failure**. **High availability** = minimize **downtime**. (Related but different.)
> - **Scalability** = *can* add resources. **Elasticity** = adds/removes them **automatically**.
> - **Scale up** (vertical, bigger) vs **scale out** (horizontal, more).

---

## ✅ Module 1 Key Takeaways

1. **Cloud = OpEx, consumption-based, pay-as-you-go.** No CapEx hardware.
2. **Shared responsibility:** you always own **data + identities**; provider always owns **physical**; the middle shifts IaaS→PaaS→SaaS.
3. **IaaS** = most control (VMs) · **PaaS** = build apps (App Service) · **SaaS** = just use it (M365).
4. **Public / Private / Hybrid / Multi-cloud** — match the scenario keywords.
5. **Benefits:** HA (downtime), reliability (failure recovery), scalability (add), elasticity (auto), plus predictability, security, governance, manageability.
6. **Vertical = up (bigger)**, **Horizontal = out (more)**.

➡️ **Next:** [Module 2 — Azure Architecture & Services](02-azure-architecture-services.md)

📝 **Practice:** [Quiz 1 — Cloud Concepts](../quizzes/quiz-01-cloud-concepts.md)
