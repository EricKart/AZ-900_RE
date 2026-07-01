# 🃏 Cheat Sheet — Domain 1: Cloud Concepts (25–30%)

## 💰 CapEx vs OpEx
| CapEx | OpEx |
|---|---|
| Buy hardware upfront | Pay-as-you-go |
| On-premises | **Cloud** |
| Depreciate over years | Expense now |

**Consumption model:** no upfront cost · pay for what you use · scale up/down · stop = stop paying.

## 🤝 Shared Responsibility
```
Data + Identities  → ALWAYS customer
Physical (host/network/DC) → ALWAYS provider
In between → shifts to provider as IaaS→PaaS→SaaS
```
| Responsibility | IaaS | PaaS | SaaS |
|---|---|---|---|
| Physical | Provider | Provider | Provider |
| OS | **You** | Provider | Provider |
| App/runtime | **You** | Provider | Provider |
| Data/identity | **You** | **You** | **You** |

## 🏗️ IaaS / PaaS / SaaS
| Model | You manage | Azure example | Pizza 🍕 |
|---|---|---|---|
| **IaaS** | OS, runtime, app, data | Virtual Machines | Take & bake |
| **PaaS** | App + data | App Service, SQL DB, Functions | Delivery |
| **SaaS** | Data/config only | Microsoft 365 | Dining out |

> Mnemonic: **I P S** = responsibility slides to provider left→right.

## 🌍 Deployment models
| Model | Key phrase |
|---|---|
| **Public** | Shared, 3rd-party, no CapEx, scalable |
| **Private** | One org, full control, compliance, high CapEx |
| **Hybrid** | Public + private together (burst, migrate, keep sensitive on-prem) |
| **Multi-cloud** | 2+ providers (avoid lock-in) |

## 📈 Benefits — one-liners
| Benefit | Definition |
|---|---|
| High availability | Minimize **downtime** (SLAs) |
| Reliability | Recover from **failure** |
| Scalability | Add resources: **up**=vertical(bigger) / **out**=horizontal(more) |
| Elasticity | Auto add/remove to match demand |
| Predictability | Forecast **performance & cost** |
| Security | Layered protection, choose responsibility level |
| Governance | Enforce standards (Policy/templates) |
| Manageability | Manage *of* cloud (autoscale/monitor) & *through* code (IaC/portal/CLI) |

## ⚠️ Trap busters
- Physical security = **provider** (always). Data = **you** (always).
- Reliability = failure recovery; HA = downtime minimization.
- Scalability = capability; elasticity = automatic.
- Scale **up** = bigger; scale **out** = more.
- Hybrid = keep some on-prem + use public cloud.
