# 🏗️ Module 2 — Describe Azure Architecture & Services (35–40%)

> **The biggest domain.** Two big themes: (A) the **architecture/hierarchy** that organizes Azure, and (B) the **core services** (compute, networking, storage, identity/security). Expect lots of *"which service should you use?"* questions.

**Contents:** Core architecture (regions, zones, resource groups, subscriptions, management groups) · Compute · Networking · Storage · Identity, access & security.

---

# Part A — Core Architectural Components

## 2.1 🌍 Regions, Availability Zones & Datacenters ⭐

### Datacenter
A **physical facility** with servers, storage, networking, power, and cooling. The smallest physical building block. You don't pick a datacenter directly — you pick a **region**.

### Region
A **geographical area** containing **one or more datacenters** that are networked together with low latency. When you deploy a resource you choose a **region** (e.g., *East US*, *West Europe*, *Central India*). Azure has **60+ regions** worldwide — more than any other cloud provider.

> 💡 Some services are **global** (not tied to a region): Microsoft Entra ID, Azure DNS, Traffic Manager, Content Delivery Network.

### Availability Zone (AZ) ⭐
**Physically separate datacenters *within* a single region**, each with independent power, cooling, and networking. There are **≥3 zones** in enabled regions.
- 🎯 **Purpose:** protect against **datacenter-level failure**. If one zone goes down, others keep running.
- **Zonal service:** you pin a resource to a specific zone (e.g., a VM in Zone 1).
- **Zone-redundant service:** Azure automatically replicates across zones (e.g., zone-redundant storage).

```
                REGION (e.g., East US)
   ┌──────────────────────────────────────────────┐
   │   Zone 1          Zone 2          Zone 3       │
   │  ┌───────┐       ┌───────┐       ┌───────┐     │
   │  │ 🏢 DC │       │ 🏢 DC │       │ 🏢 DC │     │
   │  └───────┘       └───────┘       └───────┘     │
   │  independent power / cooling / network         │
   └──────────────────────────────────────────────┘
   High-speed private fiber connects the zones
```

> 🧠 **Trick:** **Region** = the *city*. **Availability Zone** = separate *buildings* in that city. **Datacenter** = the actual *building*.

### Region pairs
Each region is paired with **another region in the same geography** (usually **≥300 miles apart**) for disaster recovery.
- Azure replicates some services across the pair automatically.
- During a broad outage, **one region in each pair is prioritized** for recovery.
- Planned platform updates roll out to **one region at a time** in a pair.
- Example pairs: *East US ↔ West US*, *North Europe ↔ West Europe*.

> 🧠 **Trick:** Availability Zone = protects against a **building** failing (within a city). Region pair = protects against a whole **city/region** failing.

### Sovereign / specialized regions
Isolated instances of Azure for compliance/legal reasons, separate from public Azure:
- **Azure Government** (US Gov)
- **Azure operated by 21Vianet** (China)

> ⚠️ **Exam traps:**
> - "Protect against a single datacenter failure within a region" → **Availability Zones**.
> - "Protect against an entire region outage / for disaster recovery" → **Region pairs** (or deploy to a second region).
> - "You need lowest latency to users in Tokyo" → choose the **region** nearest them.

---

## 2.2 🗂️ Management Hierarchy: the 4 scopes ⭐

Azure organizes resources in a strict **4-level hierarchy**. Governance (Policy, RBAC) applied at a higher level **flows down** (is inherited) to everything below.

```
   ┌─────────────────────────────────────┐
   │        MANAGEMENT GROUPS            │  ← organize many subscriptions
   │   (apply policy/RBAC across subs)   │
   └───────────────┬─────────────────────┘
                   ▼
   ┌─────────────────────────────────────┐
   │           SUBSCRIPTIONS             │  ← billing + access boundary
   └───────────────┬─────────────────────┘
                   ▼
   ┌─────────────────────────────────────┐
   │          RESOURCE GROUPS           │  ← logical container for resources
   └───────────────┬─────────────────────┘
                   ▼
   ┌─────────────────────────────────────┐
   │             RESOURCES              │  ← VMs, storage, DBs, etc.
   └─────────────────────────────────────┘
```

| Level | What it is | Key facts |
|---|---|---|
| **Resource** | A single manageable Azure service instance (VM, DB, storage account, IP) | Created inside exactly **one** resource group |
| **Resource group (RG)** | A **logical container** for related resources | A resource lives in **one** RG; deleting the RG deletes everything in it; resources can be moved between RGs; RGs **can't** be nested; RGs are **free** |
| **Subscription** | A **unit of billing + access management**; a logical boundary of resources | Has **spending limits/quotas**; you can use multiple subs to separate billing (e.g., Dev vs Prod), or by department |
| **Management group** | A container **above subscriptions** to manage access/policy/compliance at scale | Can contain subscriptions **and** other management groups (nested); all subs in a group inherit its conditions; up to **10,000** MGs, **6 levels** deep |

### Key inheritance rule
Apply an **Azure Policy** or **RBAC role** at a **management group** → it's inherited by **all subscriptions, resource groups, and resources** beneath it. This is how large orgs enforce standards consistently.

> 🧠 **Mnemonic — "My Super Rich Roommate"**: **M**anagement group → **S**ubscription → **R**esource group → **R**esource (top to bottom).

> ⚠️ **Exam traps:**
> - "Container that holds related resources and can be deleted to remove them all" → **Resource group**.
> - "Manage governance across *multiple subscriptions*" → **Management group**.
> - "Unit of billing" → **Subscription**.
> - RGs **cannot be nested**; management groups **can**.

---

# Part B — Compute Services

## 2.3 🖥️ Azure Compute ⭐ (major "which service?" area)

| Service | What it is | Model | Use when |
|---|---|---|---|
| **Virtual Machines (VMs)** | A software computer (IaaS) — full OS control | **IaaS** | You need full control, custom software, lift-and-shift, legacy apps |
| **VM Scale Sets (VMSS)** | Group of identical, load-balanced VMs that **autoscale** | IaaS | Scale VM workloads out/in automatically |
| **Availability Sets** | Spread VMs across fault/update domains in a datacenter for HA | IaaS | Protect VMs from hardware failure & maintenance |
| **Azure App Service** | Fully managed hosting for **web apps, APIs, mobile backends** | **PaaS** | Host a website/API without managing the OS |
| **Azure Container Instances (ACI)** | Run a **single container** fast, serverless, no orchestration | PaaS | Simple, short-lived container tasks |
| **Azure Kubernetes Service (AKS)** | Managed **Kubernetes** for orchestrating many containers | PaaS | Complex, scalable microservices/container apps |
| **Azure Container Apps** | Serverless containers with built-in scaling (no K8s to manage) | PaaS | Microservices without managing Kubernetes |
| **Azure Functions** | **Serverless**, event-driven code; pay per execution | **Serverless/PaaS** | Run small code on a trigger; scale to zero |
| **Azure Virtual Desktop** | Desktop & app **virtualization** in the cloud (Windows in the cloud) | PaaS | Remote desktops, secure BYOD access |

### VM sizing basics
- **Scale up** = bigger VM (more vCPU/RAM). **Scale out** = more VMs (use VMSS).
- **Fault domain** = group of hardware sharing power/network (physical failure boundary).
- **Update domain** = group rebooted together during maintenance.
- **Availability Set** combines both to keep some VMs up during failures/updates.

### Containers vs VMs
| | VM | Container |
|---|---|---|
| Virtualizes | Hardware (full OS each) | OS (shares host kernel) |
| Size/startup | Large, slower | Lightweight, fast |
| Isolation | Strong | Process-level |
| Use | Full OS control | Portable, microservices |

### Serverless (Azure Functions)
- **Event-driven**: runs in response to a trigger (HTTP, timer, queue, blob).
- **No infrastructure to manage**; **auto-scales**; can **scale to zero** (pay nothing when idle).
- **Pay per execution** (consumption plan).

> 🧠 **"Which compute?" decision hooks:**
> - Need **full OS / total control** → **Virtual Machines**
> - Just host a **web app/API** → **App Service**
> - **A few containers**, quick → **Container Instances (ACI)**
> - **Lots of containers / Kubernetes** → **AKS**
> - **Serverless containers**, no K8s → **Container Apps**
> - **Small event-triggered code**, pay-per-run, scale to zero → **Functions**
> - **Cloud desktops** → **Azure Virtual Desktop**

> ⚠️ **Exam traps:**
> - "Run code without managing infrastructure, only pay when it runs" → **Azure Functions**.
> - "Orchestrate/manage many containers at scale" → **AKS**.
> - "Full control over the operating system" → **Virtual Machines**.

---

# Part C — Networking Services

## 2.4 🌐 Azure Networking ⭐

| Service | Purpose |
|---|---|
| **Virtual Network (VNet)** | The fundamental building block of your **private network** in Azure. Enables Azure resources (VMs, etc.) to communicate securely with each other, the internet, and on-prem. Divided into **subnets**. |
| **Subnet** | A range of IPs within a VNet used to segment and secure resources. |
| **Network Security Group (NSG)** | Firewall rules to **allow/deny** inbound/outbound traffic to subnets/NICs. |
| **VNet peering** | Connects **two VNets** so they communicate privately (even across regions). |
| **VPN Gateway** | Connects on-prem to Azure over the **public internet** via an **encrypted** IPsec tunnel (site-to-site or point-to-site). |
| **Azure ExpressRoute** | A **private, dedicated** connection from on-prem to Azure that **does not go over the public internet**. Higher reliability, speed, lower latency, more secure. |
| **Azure DNS** | Hosting service for **DNS domains** — name resolution using Azure infrastructure. |
| **Azure Load Balancer** | Distributes inbound traffic across backend resources (Layer 4). |
| **Azure Application Gateway** | Web traffic load balancer (Layer 7) with WAF. |
| **Azure Content Delivery Network (CDN)** | Caches content at edge locations near users for speed. |

### VPN Gateway vs ExpressRoute ⭐ (classic comparison)
| | **VPN Gateway** | **ExpressRoute** |
|---|---|---|
| Path | Over the **public internet** (encrypted tunnel) | **Private** dedicated circuit (bypasses internet) |
| Speed/latency | Lower, variable | Higher bandwidth, low, consistent latency |
| Security | Encrypted over internet | Private, does not touch internet |
| Cost | Lower | Higher |
| Use when | Cost-sensitive, moderate needs | Mission-critical, high-bandwidth, compliance |

> 🧠 **Trick:** **VPN** = a secure tunnel *through* the public internet (like a locked car on a public highway). **ExpressRoute** = your own *private road* that never touches the highway.

> ⚠️ **Exam traps:**
> - "Private connection to Azure that does **not** use the public internet" → **ExpressRoute**.
> - "Encrypted site-to-site connection over the internet" → **VPN Gateway**.
> - "Isolated private network for your Azure resources" → **Virtual Network (VNet)**.

---

# Part D — Storage Services

## 2.5 💾 Azure Storage ⭐

Everything starts with a **Storage Account** — the top-level container that holds all your Azure Storage data objects and provides a unique namespace.

### The core storage data services
| Service | Stores | Use for |
|---|---|---|
| **Blob Storage** | Unstructured **objects** (files, images, video, backups, logs) | Massive unstructured data, data lakes, media, backups |
| **Azure Files** | Fully managed **file shares** (SMB/NFS), mountable | Shared drives, lift-and-shift file servers |
| **Queue Storage** | **Messages** for async communication between app components | Decoupling app components, task queues |
| **Table Storage** | **NoSQL** key-value structured data | Semi-structured, non-relational data |
| **Disk Storage** | **Managed disks** attached to VMs (like a hard drive) | OS/data disks for VMs |

### Blob access tiers (cost vs access frequency) ⭐
| Tier | For data that is… | Storage cost | Access cost |
|---|---|---|---|
| **Hot** | Accessed **frequently** | Highest | Lowest |
| **Cool** | Infrequent (≥30 days) | Lower | Higher |
| **Cold** | Rarely (≥90 days) | Lower still | Higher still |
| **Archive** | Rarely (≥180 days), offline; **hours to retrieve** | Lowest | Highest (rehydrate) |

> 🧠 **Trick:** **Hot = hands-on** (use often, cheap to read, pricey to store). **Archive = attic** (cheap to store, painful to retrieve).

### Storage redundancy ⭐⭐ (very high-yield)
Redundancy = how many copies of your data and where. **More copies = more durability = more cost.**

| Option | Copies | Where | Protects against |
|---|---|---|---|
| **LRS** — Locally-redundant | 3 | One **datacenter** in the primary region | Disk/rack/server failure |
| **ZRS** — Zone-redundant | 3 | Across **availability zones** in the primary region | A whole **datacenter/zone** failure |
| **GRS** — Geo-redundant | 6 | LRS in primary **+** LRS in a paired **region** | A whole **region** failure |
| **GZRS** — Geo-zone-redundant | 6 | ZRS in primary **+** LRS in a paired region | Zone **and** region failure (best) |
| **RA-GRS / RA-GZRS** | 6 | Same as above **+ read access** to the secondary region | Region failure, with **read** from secondary anytime |

```
  LRS  →  copies in 1 datacenter            (cheapest, least protection)
  ZRS  →  copies across zones in 1 region
  GRS  →  copies in 2 regions (LRS + LRS)
  GZRS →  ZRS in primary + LRS in 2nd region (most protection)
  RA-* →  add read access to the secondary
```

> 🧠 **Mnemonic:** **L**ocal → one room. **Z**one → different buildings, same city. **G**eo → different city. **GZ** → best of both. Prefix **RA-** = "**R**ead **A**nytime" from the copy.

### Data migration & movement tools
| Tool | Purpose |
|---|---|
| **Azure Migrate** | **Central hub** to discover, assess, and migrate on-prem servers, DBs, apps to Azure |
| **Azure Data Box** | A **physical appliance** Microsoft ships you to move **huge (TB–PB)** amounts of data offline (when network transfer is impractical) |
| **AzCopy** | Command-line tool to **copy blobs/files** to/from storage accounts |
| **Azure File Sync** | Sync on-prem Windows file servers with **Azure Files** (cloud tiering) |
| **Azure Storage Explorer** | GUI desktop app to manage storage data |

> ⚠️ **Exam traps:**
> - "Move **petabytes** of data to Azure where the network is too slow" → **Azure Data Box** (physical).
> - "Assess and migrate on-prem VMs/servers to Azure" → **Azure Migrate**.
> - "Protect data against an entire **region** outage" → **GRS/GZRS**.
> - "Protect against a single **datacenter/zone** failure but keep data in one region" → **ZRS**.
> - "Store unstructured files/images/backups" → **Blob Storage**.

---

# Part E — Identity, Access & Security

## 2.6 🔐 Microsoft Entra ID (formerly Azure AD) ⭐

**Microsoft Entra ID** is Azure's **cloud-based identity and access management (IAM)** service. It's how users, apps, and services **sign in** and **get access** to resources (Azure, Microsoft 365, SaaS apps).

> 📝 **Naming note:** *Azure Active Directory (Azure AD)* was **renamed Microsoft Entra ID**. The exam may use either name — they're the same thing.

### Authentication vs Authorization ⭐ (don't mix these up)
| | **Authentication (AuthN)** | **Authorization (AuthZ)** |
|---|---|---|
| Question it answers | **"Who are you?"** | **"What are you allowed to do?"** |
| Process | Proving identity (username/password, MFA) | Granting permissions/access levels |
| Order | Happens **first** | Happens **after** authentication |

> 🧠 **Trick:** Authenticatio**N** = who you are (**N**ame). Authorizatio**N** = what you can do. AuthN before AuthZ (alphabetical N-then-Z... actually just remember: *prove first, permit second*).

### Key Entra ID capabilities
- **Single Sign-On (SSO)** — sign in **once**, access many apps without re-entering credentials. Fewer passwords = better security + UX.
- **Multi-Factor Authentication (MFA)** — require **2+** verification factors:
  - 🧠 something you **know** (password/PIN)
  - 📱 something you **have** (phone/token/authenticator app)
  - 👤 something you **are** (fingerprint/face)
- **Conditional Access** — policies that **evaluate signals** (user, location, device, risk, app) and then **allow / block / require MFA**. *"If a sign-in comes from an unknown location, require MFA."*
- **Passwordless** — Windows Hello, FIDO2 keys, Authenticator app.
- **External identities (B2B & B2C)** — collaborate with guests (B2B) and let customers sign in (B2C).
- **Hybrid identity** — sync on-prem Active Directory with Entra ID (via **Entra Connect**) so users have one identity across both.

> ⚠️ **Note:** On-prem **Active Directory Domain Services (AD DS)** ≠ **Microsoft Entra ID**. Entra ID is cloud-based and internet-scale; AD DS is on-prem domain services. **Azure AD DS** is a managed domain-services offering in Azure.

---

## 2.7 🛡️ Access management: RBAC & Zero Trust ⭐

### Role-Based Access Control (RBAC)
Grants access by **assigning roles** to users/groups/apps at a **scope** (management group, subscription, RG, or resource). Enforces **least privilege** — give only the access needed.
- Roles are applied at a **scope** and are **inherited** downward (like policy).
- Built-in roles: **Owner** (full + manage access), **Contributor** (full except manage access), **Reader** (view only), **User Access Administrator** (manage access).

> 🧠 **Trick:** RBAC = the **right people**, the **right access**, at the **right scope**. Owner > Contributor > Reader.

### Zero Trust
A security model: **"Never trust, always verify."** Assume breach; verify every request as though it comes from an open network.
Three principles:
1. **Verify explicitly** — always authenticate & authorize on all signals.
2. **Use least-privilege access** — just-enough/just-in-time access.
3. **Assume breach** — minimize blast radius, segment, encrypt, monitor.

### Defense in depth ⭐
Layered security so if one layer fails, the next still protects you ("castle with multiple walls"):
```
🧑 Physical  →  🆔 Identity & Access  →  🌐 Perimeter  →  🔗 Network  →  💻 Compute  →  📦 Application  →  🗄️ Data
   (datacenter)      (MFA, RBAC)          (DDoS)         (segmentation) (patching)     (secure code)   (encryption)
```
- The **innermost, most important layer is DATA** (the thing attackers want).
- Each ring adds protection; no single layer is enough alone.

> 🧠 **Trick:** "Defense in depth" = an **onion** 🧅 — many layers. Center = **data**.

---

## 2.8 🏰 Microsoft Defender for Cloud

**Microsoft Defender for Cloud** = a monitoring/management tool for **cloud security posture management (CSPM)** and **cloud workload protection (CWP)**:
- 🔎 **Assess** your security posture (**Secure Score**) and give recommendations.
- 🛡️ **Protect** workloads across Azure, **on-premises, and other clouds (AWS/GCP)** — hybrid & multicloud.
- 🚨 **Detect & respond** to threats with alerts.
- Enforces **regulatory compliance** standards.

> ⚠️ **Exam traps:**
> - "Who are you?" → **Authentication**; "What can you do?" → **Authorization**.
> - "Require a phone code in addition to a password" → **MFA**.
> - "Sign in once, use many apps" → **SSO**.
> - "Allow/block based on location, device, risk" → **Conditional Access**.
> - "Assign least-privilege permissions to resources at a scope" → **RBAC**.
> - "Never trust, always verify" → **Zero Trust**.
> - "Layered security with data at the core" → **Defense in depth**.
> - "Security posture + threat protection across Azure, on-prem, and other clouds" → **Microsoft Defender for Cloud**.

---

## ✅ Module 2 Key Takeaways

1. **Region** (city) → **Availability Zone** (separate buildings) → **Datacenter** (building). **Region pairs** = DR across regions.
2. **Hierarchy:** Management group → Subscription → Resource group → Resource. Policy/RBAC **inherit downward**. RGs are free & can't nest; management groups can nest.
3. **Compute:** VM (control) · App Service (web apps) · ACI/AKS/Container Apps (containers) · Functions (serverless) · AVD (desktops).
4. **Networking:** VNet (private network) · VPN Gateway (internet, encrypted) · ExpressRoute (private, no internet).
5. **Storage:** Blob (objects) · Files · Queue · Table · Disk. **Tiers:** Hot/Cool/Cold/Archive. **Redundancy:** LRS < ZRS < GRS < GZRS (+RA read access). **Data Box** for huge offline transfer; **Azure Migrate** to migrate.
6. **Identity:** Entra ID (=Azure AD). AuthN (who) vs AuthZ (what). MFA, SSO, Conditional Access. **RBAC** = least privilege at a scope. **Zero Trust** = never trust always verify. **Defense in depth** = layers, data at core. **Defender for Cloud** = posture + protection.

➡️ **Next:** [Module 3 — Management & Governance](03-management-governance.md)

📝 **Practice:** [Quiz 2 — Architecture](../quizzes/quiz-02-architecture-core.md) · [Quiz 3 — Compute & Networking](../quizzes/quiz-03-compute-networking.md) · [Quiz 4 — Storage](../quizzes/quiz-04-storage.md) · [Quiz 5 — Identity & Security](../quizzes/quiz-05-identity-security.md)
