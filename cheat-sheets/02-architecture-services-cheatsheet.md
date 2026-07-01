# 🃏 Cheat Sheet — Domain 2: Architecture & Services (35–40%)

## 🗂️ Hierarchy (policy/RBAC inherit downward)
**Management group → Subscription → Resource group → Resource**
- **RG:** logical container · free · **no nesting** · delete RG = delete contents · move resources allowed
- **Subscription:** billing + access boundary · has quotas/limits
- **Management group:** govern many subs · **can nest** (6 levels, 10k max)

## 🌍 Geography
| Term | Meaning | Protects against |
|---|---|---|
| Datacenter | Physical building | — |
| **Region** | Geo area, 1+ DCs | pick for latency/compliance |
| **Availability Zone** | Separate DCs in a region (≥3) | **datacenter** failure |
| **Region pair** | 2 regions ~300mi+ | **region** failure (DR) |
| Sovereign | Isolated (Gov, 21Vianet China) | compliance |

## 🖥️ Compute — decision table
| Need | Service | Type |
|---|---|---|
| Full OS control | **Virtual Machines** | IaaS |
| Autoscale identical VMs | **VM Scale Sets** | IaaS |
| VM HA (fault/update domains) | **Availability Sets** | IaaS |
| Web app / API hosting | **App Service** | PaaS |
| One/few containers fast | **Container Instances (ACI)** | PaaS |
| Kubernetes at scale | **AKS** | PaaS |
| Serverless containers | **Container Apps** | PaaS |
| Event-driven, pay-per-run, scale-to-0 | **Functions** | Serverless |
| Cloud desktops | **Azure Virtual Desktop** | PaaS |

Scale **up** = bigger VM · scale **out** = more VMs (VMSS).

## 🌐 Networking
| Service | Purpose |
|---|---|
| **VNet** | Private network (subnets) |
| **NSG** | Allow/deny traffic rules |
| **VNet peering** | Connect VNets privately |
| **VPN Gateway** | Encrypted tunnel over **public internet** |
| **ExpressRoute** | **Private** dedicated line, **not** internet |
| **Azure DNS** | Host DNS domains |
| **Load Balancer / App Gateway** | Distribute traffic (L4 / L7+WAF) |

**VPN = highway w/ locked car · ExpressRoute = private road.**

## 💾 Storage
| Service | Use |
|---|---|
| **Blob** | Unstructured objects |
| **Files** | Managed SMB/NFS shares |
| **Queue** | Async messages |
| **Table** | NoSQL key-value |
| **Disk** | VM disks |

**Tiers:** Hot → Cool(30d) → Cold(90d) → Archive(180d, hrs to restore)
**Redundancy:**
| | Copies | Scope |
|---|---|---|
| LRS | 3 | 1 datacenter |
| ZRS | 3 | zones in 1 region |
| GRS | 6 | 2 regions (LRS+LRS) |
| GZRS | 6 | ZRS + 2nd region (best) |
| RA-GRS/RA-GZRS | 6 | + read secondary |

**Move data:** Azure Migrate (assess/migrate) · Data Box (physical TB–PB) · AzCopy (CLI) · File Sync.

## 🔐 Identity & Security
| Term | Meaning |
|---|---|
| **Entra ID** | Cloud IAM (=Azure AD) |
| **AuthN** | Who are you |
| **AuthZ** | What can you do |
| **MFA** | 2+ factors: know / have / are |
| **SSO** | Sign in once → many apps |
| **Conditional Access** | Allow/block/MFA by signals (user, location, device, risk) |
| **RBAC** | Least-privilege roles at a scope (Owner>Contributor>Reader) |
| **Zero Trust** | Never trust, always verify |
| **Defense in depth** | Layers; **data at core** |
| **Defender for Cloud** | Secure Score + threat protection (multicloud) |

## ⚠️ Trap busters
- DC failure → **AZ**; region failure → **region pair/2nd region**.
- Region for **latency**; RG **can't nest**, management groups **can**.
- Private, no internet → **ExpressRoute**; encrypted over internet → **VPN**.
- Petabytes offline → **Data Box**; migrate servers → **Azure Migrate**.
- "Who?" AuthN · "What?" AuthZ · least privilege → RBAC.
