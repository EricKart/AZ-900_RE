# ❓ Quiz 6 — Cost & Governance

> 16 questions. Answer all, then check the **Answer Key** at the bottom. Aim for **85%+** before moving on. No peeking! 🙈

---

**Q1. Which type of network traffic is typically charged in Azure?** _(#CG-001)_

- A. Outbound data (egress) leaving an Azure region
- B. Inbound data (ingress) into an Azure region
- C. Traffic between two VMs on the same subnet
- D. All traffic is always free

**Q2. Why can the same virtual machine size cost different amounts depending on where it is deployed?** _(#CG-002)_

- A. Azure charges more on weekends
- B. Prices vary by region due to differing local costs such as power, labor, and taxes
- C. Prices depend only on the resource group name
- D. Prices are identical in every region worldwide

**Q3. Which free tool lets you estimate the monthly cost of Azure services BEFORE you deploy them?** _(#CG-003)_

- A. Total Cost of Ownership (TCO) Calculator
- B. Microsoft Cost Management
- C. Azure Pricing Calculator
- D. Azure Advisor

**Q4. Which tool is designed to compare the cost of running workloads in your on-premises datacenter versus running them in Azure?** _(#CG-004)_

- A. Azure Pricing Calculator
- B. Microsoft Cost Management
- C. Azure Monitor
- D. Total Cost of Ownership (TCO) Calculator

**Q5. After deploying resources, which service lets you analyze current spending and set budgets that trigger alerts when costs approach a threshold?** _(#CG-005)_

- A. Microsoft Cost Management
- B. Azure Pricing Calculator
- C. Total Cost of Ownership Calculator
- D. Azure Blueprints

**Q6. Which cost-saving option offers a significant discount in exchange for committing to use certain resources for a one- or three-year term?** _(#CG-006)_

- A. Pay-as-you-go pricing
- B. Azure Reservations
- C. Spot pricing for interruptible workloads
- D. Data egress charges

**Q7. A batch-processing job can tolerate being interrupted and restarted. Which purchasing option offers the deepest discount for such workloads?** _(#CG-007)_

- A. Reserved instances
- B. Standard pay-as-you-go
- C. Azure Spot Virtual Machines
- D. Azure Hybrid Benefit

**Q8. How can an organization categorize resources so that costs can be reported by department or project?** _(#CG-008)_

- A. Place all resources in the same availability zone
- B. Enable geo-redundant storage
- C. Use a single management group
- D. Apply resource tags (name/value pairs) to the resources

**Q9. Which service lets you create and enforce rules so that only compliant resources can be created, for example allowing deployments only in approved regions?** _(#CG-009)_

- A. Azure Policy
- B. Resource locks
- C. Azure Monitor
- D. Microsoft Entra ID

**Q10. You want to make sure a critical production resource cannot be accidentally deleted, while still allowing it to be read and modified. Which lock type should you apply?** _(#CG-010)_

- A. ReadOnly lock
- B. CanNotDelete lock
- C. No lock is capable of this
- D. A network security group

**Q11. What is the effect of applying a ReadOnly resource lock?** _(#CG-011)_

- A. Resources can be deleted but not modified
- B. Resources can be modified but not read
- C. Authorized users can view the resource but cannot modify or delete it
- D. The lock only affects billing, not operations

**Q12. Where can you obtain Microsoft's independent audit reports and compliance certifications (such as ISO and SOC) for Azure?** _(#CG-012)_

- A. Azure Advisor
- B. The Azure Pricing Calculator
- C. A network security group
- D. The Service Trust Portal

**Q13. Which service provides unified data governance, letting you discover, classify, and manage data across on-premises, multicloud, and SaaS sources?** _(#CG-013)_

- A. Microsoft Purview
- B. Azure Policy
- C. Azure Monitor
- D. Azure Bastion

**Q14. Which pairing of governance tool to its purpose is correct?** _(#CG-014)_

- A. Azure Policy prevents deletion of a specific resource
- B. Azure Policy enforces configuration/compliance rules; a resource lock prevents deletion or modification
- C. A resource lock enforces which resource types are allowed to be created
- D. RBAC estimates the cost of resources

**Q15. Which service lets you package artifacts such as role assignments, policies, and ARM templates into a repeatable, governed environment definition?** _(#CG-015)_

- A. Azure Advisor
- B. Azure DNS
- C. Azure Blueprints
- D. Azure Queue Storage

**Q16. Which cost-saving program lets you reuse existing on-premises Windows Server or SQL Server licenses to reduce the cost of running those workloads in Azure?** _(#CG-016)_

- A. Azure Spot Virtual Machines
- B. Azure Reservations
- C. Azure Advisor
- D. Azure Hybrid Benefit

---

<details>
<summary>🔑 <b>Click to reveal the Answer Key & explanations</b></summary>

**Q1. Answer: A**  
Data egress (outbound, leaving a region) is generally billed, while ingress (inbound) is usually free. This is a common cost consideration when designing solutions.

**Q2. Answer: B**  
Pricing varies by region because operating costs (power, labor, taxes, real estate) differ geographically. Region is therefore an important factor in cost optimization.

**Q3. Answer: C**  
The Azure Pricing Calculator estimates the cost of a planned deployment before you build it. The TCO Calculator compares on-prem vs Azure, and Cost Management analyzes spend after deployment.

**Q4. Answer: D**  
The TCO Calculator estimates the savings of moving from on-premises to Azure by comparing both. The Pricing Calculator estimates Azure-only costs, and Cost Management tracks actual spend.

**Q5. Answer: A**  
Microsoft Cost Management analyzes and controls actual spend and supports budgets with alerts. The calculators only estimate costs beforehand and do not monitor live spending.

**Q6. Answer: B**  
Azure Reservations give discounts for committing to a 1- or 3-year term. Spot pricing also discounts but is for interruptible workloads that can be evicted, and pay-as-you-go has no commitment or discount.

**Q7. Answer: C**  
Azure Spot VMs use spare capacity at deep discounts but can be evicted when Azure needs the capacity, making them ideal for interruptible workloads. Reservations suit steady workloads and Hybrid Benefit reuses licenses.

**Q8. Answer: D**  
Resource tags are name/value metadata (for example, Department=Finance) that enable cost tracking and reporting by category. Zones, storage redundancy, and management groups do not categorize spend.

**Q9. Answer: A**  
Azure Policy defines and enforces rules that audit or deny non-compliant resource configurations, such as restricting allowed regions. Resource locks prevent deletion/changes, and Monitor collects telemetry.

**Q10. Answer: B**  
A CanNotDelete lock allows reading and modifying but prevents deletion. A ReadOnly lock would also block modifications, which is more restrictive than required here.

**Q11. Answer: C**  
A ReadOnly lock permits viewing but blocks both modification and deletion. CanNotDelete is the less restrictive option that blocks deletion only.

**Q12. Answer: D**  
The Service Trust Portal is Microsoft's hub for compliance reports, audit documents, and certifications. Advisor gives recommendations, and the Pricing Calculator estimates costs.

**Q13. Answer: A**  
Microsoft Purview delivers unified data governance and classification across diverse data estates. Azure Policy governs resource configuration, not data classification, and Monitor handles telemetry.

**Q14. Answer: B**  
Azure Policy governs how resources are configured and which are compliant, while resource locks protect specific resources from deletion/modification. RBAC controls who can act, and none of these estimate cost.

**Q15. Answer: C**  
Azure Blueprints bundle policies, RBAC assignments, resource groups, and templates into a repeatable environment for compliant deployments. The other services are unrelated to environment packaging.

**Q16. Answer: D**  
Azure Hybrid Benefit lets you apply existing eligible licenses to lower Azure costs. Spot uses spare capacity, Reservations require term commitments, and Advisor gives recommendations.

</details>
