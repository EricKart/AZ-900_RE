# 🃏 AZ-900 MASTER CHEAT SHEET (one-page brain dump)

> Print this. Read it the morning of the exam. Everything high-yield in one place.

---

## ☁️ Cloud fundamentals
| Concept | One-liner |
|---|---|
| **Cloud computing** | Rent IT (compute/storage/network) over the internet, pay-as-you-go |
| **CapEx** | Upfront hardware purchase (on-prem) |
| **OpEx** | Ongoing pay-per-use (**cloud**) |
| **Consumption model** | No upfront cost, pay only for what you use, stop paying when off |

## 🤝 Shared responsibility (never changes)
- **Always YOU:** data, information, **identities/accounts** (all models)
- **Always PROVIDER:** physical hosts, network, datacenter (all cloud models)
- Middle shifts to provider as **IaaS → PaaS → SaaS**

## 🏗️ Service types
| | IaaS | PaaS | SaaS |
|---|---|---|---|
| You manage | OS, apps, data | app + data | just data/settings |
| Example | **VMs** | **App Service, SQL DB, Functions** | **Microsoft 365** |
| Control | most | balanced | least |

## 🌍 Deployment models
**Public** (shared, 3rd-party) · **Private** (one org, full control) · **Hybrid** (public+private) · **Multi-cloud** (2+ providers).

## 📈 Benefits (definitions!)
- **High availability** = minimize **downtime** (SLAs)
- **Reliability** = recover from **failure**
- **Scalability** = can add resources — **vertical=up (bigger)** / **horizontal=out (more)**
- **Elasticity** = add/remove **automatically**
- Plus: **predictability, security, governance, manageability**

---

## 🌐 Architecture hierarchy (top→down)
**Management group → Subscription → Resource group → Resource** *(policy & RBAC inherit downward)*
- **Resource group:** logical container, free, can't nest, delete=delete all inside
- **Subscription:** billing + access boundary
- **Management group:** govern many subscriptions (can nest)

## 🗺️ Geography
- **Datacenter** = building · **Region** = geographic area (1+ DCs) · **Availability Zone** = separate DCs in a region (protect vs DC failure) · **Region pair** = 2 regions for DR (~300+ mi apart)

## 🖥️ Compute — which one?
| Need | Service |
|---|---|
| Full OS control / lift-shift | **Virtual Machines (IaaS)** |
| Autoscaling identical VMs | **VM Scale Sets** |
| Host web app/API | **App Service (PaaS)** |
| A few containers, fast | **Container Instances (ACI)** |
| Many containers / Kubernetes | **AKS** |
| Serverless containers, no K8s | **Container Apps** |
| Event code, pay-per-run, scale-to-0 | **Azure Functions** |
| Cloud desktops | **Azure Virtual Desktop** |

## 🌐 Networking
- **VNet** = your private network (subnets, NSGs) · **VNet peering** = connect VNets
- **VPN Gateway** = encrypted tunnel over **public internet**
- **ExpressRoute** = **private** dedicated line, **not** over internet (fast, secure, pricey)
- **Azure DNS** = domain name hosting

## 💾 Storage
| Type | Use |
|---|---|
| **Blob** | unstructured objects (files/images/backups) |
| **Files** | managed SMB/NFS shares |
| **Queue** | async messages |
| **Table** | NoSQL key-value |
| **Disk** | VM disks |

**Tiers:** Hot (frequent) · Cool (30d+) · Cold (90d+) · Archive (180d+, hours to retrieve)
**Redundancy:** LRS (1 DC) < ZRS (zones) < GRS (2 regions) < GZRS (best); **RA-** = read from secondary
**Move data:** **Azure Migrate** (migrate servers) · **Data Box** (physical, TB–PB) · **AzCopy** (CLI) · **File Sync**

## 🔐 Identity & security
- **Microsoft Entra ID** = cloud IAM (was **Azure AD**)
- **AuthN** = who are you · **AuthZ** = what can you do
- **MFA** = 2+ factors (know/have/are) · **SSO** = sign in once · **Conditional Access** = allow/block by signals
- **RBAC** = least-privilege roles at a scope (Owner>Contributor>Reader)
- **Zero Trust** = never trust, always verify · **Defense in depth** = layers, **data at core**
- **Defender for Cloud** = posture (Secure Score) + threat protection (Azure/on-prem/other clouds)

---

## 💵 Cost
- Factors: resource type/size, consumption, **region**, **egress** (out=paid; in=free)
- **Pricing Calculator** = estimate **before** deploy
- **TCO Calculator** = **on-prem vs Azure** comparison
- **Cost Management** = monitor/optimize + **budgets & alerts** after deploy

## 📐 Governance
- **Azure Policy** = enforce rules/compliance on resources (audit/deny)
- **Resource locks** = **CanNotDelete** / **ReadOnly** (prevent accidents)
- **Blueprints** = repeatable governed environment (being deprecated)
- **Tags** = name/value metadata (cost tracking, org)
- **Purview** = data governance/classification
- **Service Trust Portal** = compliance reports/audit docs (ISO, SOC, GDPR)

## 🧰 Deploy & manage
- **Portal** = GUI · **Cloud Shell** = browser Bash/PowerShell · **CLI** (`az`) / **PowerShell** (`Az`)
- **ARM** = layer all requests go through · **ARM templates/Bicep** = declarative **IaC (JSON)**
- **Azure Arc** = manage on-prem + multicloud with Azure tools

## 📡 Monitoring
- **Advisor** = recommendations (Cost, Security, Reliability, Operational, Performance)
- **Service Health** = is **Azure** down / maintenance affecting you
- **Monitor** = collect metrics+logs, alerts, dashboards → **Log Analytics** (KQL) + **App Insights** (APM)

## 🆓 Free things (common trap)
Advisor · Policy · Cost Management · Pricing/TCO Calculators · Portal · Resource groups · Management groups · VNets · Service Health · Locks · Tags · Entra ID Free.

---
**Pass mark = 700/1000 (scaled). No penalty for guessing — answer everything.** 🍀
