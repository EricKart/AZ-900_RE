# 🃏 Cheat Sheet — Domain 3: Management & Governance (30–35%)

## 💵 Cost management
**Factors:** resource type/size · consumption · **region** · **network egress** · billing zone · subscription type.
**Ingress (in) = free · Egress (out) = paid.**

| Tool | Purpose |
|---|---|
| **Pricing Calculator** | Estimate cost **before** deploying |
| **TCO Calculator** | Compare **on-prem vs Azure** |
| **Cost Management** | Monitor/optimize spend + **budgets & alerts** |
| **Cost Management + Billing** | Invoices, payment methods |

**Save money:** reservations (1/3-yr) · Hybrid Benefit · Spot VMs · right-size · shut down unused · tags · budgets.

## 📐 Governance & compliance
| Tool | Does what |
|---|---|
| **Azure Policy** | Enforce rules/compliance (audit or **deny**), remediate. Free |
| **Resource locks** | **CanNotDelete** / **ReadOnly** — prevent accidents |
| **Blueprints** | Package policies+RBAC+templates into repeatable env (deprecating) |
| **Tags** | Name/value metadata (cost tracking, org) |
| **Microsoft Purview** | Data governance/classification |
| **Service Trust Portal** | Compliance reports/audit docs (ISO, SOC, GDPR) |

**Policy = what/how resources · Lock = prevent delete/change · RBAC = who.**

## 🧰 Deploy & manage tools
| Tool | Purpose |
|---|---|
| **Azure portal** | Web GUI |
| **Cloud Shell** | Browser Bash/PowerShell (no install) |
| **Azure CLI** (`az`) | Cross-platform command line |
| **Azure PowerShell** (`Az`) | PowerShell cmdlets |
| **ARM** | Layer ALL requests pass through |
| **ARM templates / Bicep** | Declarative **IaC** (JSON / DSL) |
| **Azure Arc** | Manage on-prem + multicloud with Azure tools |

CLI vs PowerShell = same job, pick by preference. Both in Cloud Shell.

## 📡 Monitoring
| Tool | Answers |
|---|---|
| **Azure Advisor** | Recommendations: Cost, Security, Reliability, Operational, Performance |
| **Azure Service Health** | Is **Azure** having issues / maintenance affecting me? |
| **Azure Monitor** | Collect metrics+logs, alerts, dashboards, autoscale |
| ↳ **Log Analytics** | Query logs with **KQL** |
| ↳ **Application Insights** | App performance monitoring (APM) |

**Advisor = advice · Service Health = Azure status · Monitor = metrics/logs.**

## 🆓 Free (trap)
Advisor · Policy · Cost Management · Pricing/TCO Calc · Portal · Cloud Shell · RGs · Management groups · VNets · Service Health · Locks · Tags · Entra ID Free.

## ⚠️ Trap busters
- Estimate before → **Pricing Calc**; on-prem vs cloud → **TCO**; budgets after → **Cost Management**.
- Enforce config rules → **Policy**; stop deletion → **Lock**; compliance docs → **Service Trust Portal**.
- Repeatable JSON deploy → **ARM templates**; hybrid mgmt → **Azure Arc**.
- Recommendations → **Advisor**; outage/maintenance → **Service Health**; metrics/logs/alerts → **Monitor**.
