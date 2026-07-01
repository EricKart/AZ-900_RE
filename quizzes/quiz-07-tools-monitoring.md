# ❓ Quiz 7 — Tools & Monitoring

> 16 questions. Answer all, then check the **Answer Key** at the bottom. Aim for **85%+** before moving on. No peeking! 🙈

---

**Q1. Which tool provides a web-based graphical interface for creating and managing Azure resources with customizable dashboards?** _(#TM-001)_

- A. Azure portal
- B. Azure CLI
- C. Azure PowerShell
- D. ARM templates

**Q2. Which Azure feature lets you run Bash or PowerShell commands directly from a browser without installing anything locally?** _(#TM-002)_

- A. Azure Arc
- B. Azure Cloud Shell
- C. Azure Bastion
- D. Azure Advisor

**Q3. Which two tools are cross-platform command-line options for managing Azure through scripts?** _(#TM-003)_

- A. Azure portal and Azure Monitor
- B. ARM templates and Bicep only
- C. Azure CLI and Azure PowerShell
- D. Azure Advisor and Service Health

**Q4. Which approach uses declarative JSON files to deploy Azure resources consistently and repeatedly (Infrastructure as Code)?** _(#TM-004)_

- A. Clicking through the Azure portal manually each time
- B. Sending an email request to Microsoft
- C. Azure Advisor
- D. ARM templates

**Q5. Every request to create, update, or delete Azure resources, whether from the portal, CLI, or PowerShell, is processed by which underlying layer?** _(#TM-005)_

- A. Azure Resource Manager (ARM)
- B. Azure Monitor
- C. Microsoft Entra ID
- D. Azure Front Door

**Q6. Which language is a simpler, more readable alternative to ARM JSON templates that compiles down to ARM for deployment?** _(#TM-006)_

- A. Kusto Query Language (KQL)
- B. Bicep
- C. YAML pipelines
- D. T-SQL

**Q7. Which service extends Azure management and governance (such as Azure Policy and RBAC) to servers and Kubernetes clusters running on-premises or in other clouds?** _(#TM-007)_

- A. Azure Cloud Shell
- B. Azure Blueprints
- C. Azure Arc
- D. Azure Bastion

**Q8. Which service analyzes your deployed resources and provides personalized recommendations across cost, security, reliability, operational excellence, and performance?** _(#TM-008)_

- A. Azure Service Health
- B. Azure Monitor
- C. Azure Policy
- D. Azure Advisor

**Q9. You want to know whether an active Azure outage or planned maintenance is affecting the specific services and regions your organization uses. Which service should you check?** _(#TM-009)_

- A. Azure Service Health
- B. Azure Advisor
- C. Azure Cost Management
- D. Azure Policy

**Q10. Which service is the umbrella platform that collects, analyzes, and acts on metrics and logs from Azure and other environments, and can trigger alerts?** _(#TM-010)_

- A. Azure Advisor
- B. Azure Monitor
- C. Azure Blueprints
- D. Azure DNS

**Q11. Which component of Azure Monitor is specifically used to monitor the availability, performance, and failures of a live web application (application performance monitoring)?** _(#TM-011)_

- A. Log Analytics
- B. Azure Advisor
- C. Application Insights
- D. Azure Service Health

**Q12. Which component of Azure Monitor lets you write and run queries using Kusto Query Language (KQL) against collected log data?** _(#TM-012)_

- A. Application Insights
- B. Azure Advisor
- C. Azure Policy
- D. Log Analytics

**Q13. What is the key difference between Azure Advisor and Azure Service Health?** _(#TM-013)_

- A. Advisor recommends improvements to your resources; Service Health reports the status of Azure services affecting you
- B. Advisor reports Azure platform outages; Service Health gives optimization tips
- C. They are the same service with different names
- D. Both only manage billing

**Q14. Which of the following Azure services is free to use (you pay only for the resources it acts upon)?** _(#TM-014)_

- A. Azure ExpressRoute circuits
- B. Azure Advisor
- C. Premium managed disks
- D. Outbound data egress

**Q15. A team wants to automate the repeatable deployment of an identical environment across dev, test, and production. Which approach is most appropriate?** _(#TM-015)_

- A. Manually recreate resources in the portal for each environment
- B. Email a checklist to each administrator
- C. Use Infrastructure as Code with ARM templates or Bicep
- D. Use Azure Service Health

**Q16. You want to be automatically notified when a virtual machine's CPU usage stays above 90 percent for ten minutes. Which capability should you configure?** _(#TM-016)_

- A. A resource lock
- B. A network security group rule
- C. An availability zone
- D. An Azure Monitor alert

---

<details>
<summary>🔑 <b>Click to reveal the Answer Key & explanations</b></summary>

**Q1. Answer: A**  
The Azure portal is the web-based GUI for managing Azure resources visually. The CLI and PowerShell are command-line tools, and ARM templates are declarative code files.

**Q2. Answer: B**  
Azure Cloud Shell is a browser-based shell offering Bash or PowerShell with no local install and automatic authentication. Arc extends management to hybrid resources, and Bastion provides secure VM access.

**Q3. Answer: C**  
Azure CLI (az commands) and Azure PowerShell (Az module) are both command-line tools for scripting Azure management, and both run in Cloud Shell. The portal is graphical, and the other options are not command-line scripting tools.

**Q4. Answer: D**  
ARM templates are declarative JSON files that define resources for repeatable, consistent deployments (Infrastructure as Code). Manual portal clicks are not repeatable code, and Advisor only gives recommendations.

**Q5. Answer: A**  
Azure Resource Manager is the deployment and management layer that all requests pass through, providing consistency, RBAC, tags, and locks. Monitor is telemetry, Entra ID is identity, and Front Door is networking.

**Q6. Answer: B**  
Bicep is a domain-specific language that offers cleaner syntax than ARM JSON and transpiles to ARM templates. KQL queries logs, and the others are unrelated to declarative Azure deployment.

**Q7. Answer: C**  
Azure Arc projects non-Azure resources into Azure so you can manage and govern them with Azure tools. Cloud Shell is a browser shell, Blueprints package environments, and Bastion secures VM access.

**Q8. Answer: D**  
Azure Advisor gives tailored best-practice recommendations across five categories. Service Health reports Azure platform issues, Monitor collects telemetry, and Policy enforces rules.

**Q9. Answer: A**  
Azure Service Health provides personalized information about Azure service issues, planned maintenance, and health advisories for the services and regions you use. Advisor is for optimization recommendations, not platform status.

**Q10. Answer: B**  
Azure Monitor is the comprehensive platform for collecting and analyzing telemetry (metrics and logs) and firing alerts. Advisor gives recommendations, Blueprints package environments, and DNS resolves names.

**Q11. Answer: C**  
Application Insights provides application performance monitoring (APM) for live web apps, tracking availability, performance, and failures. Log Analytics is for querying logs, and the others are not APM tools.

**Q12. Answer: D**  
Log Analytics is the tool for querying collected log data with KQL. Application Insights focuses on application performance, and Advisor/Policy serve recommendations and governance.

**Q13. Answer: A**  
Azure Advisor recommends best-practice improvements to your resources, while Azure Service Health tells you about Azure platform issues and maintenance that affect you. They serve different purposes.

**Q14. Answer: B**  
Azure Advisor is free to use. ExpressRoute, premium disks, and data egress all incur charges. Other free items include Azure Policy, Cost Management, resource groups, and management groups.

**Q15. Answer: C**  
Infrastructure as Code (ARM templates or Bicep) enables consistent, repeatable, automated deployments across environments. Manual portal steps and checklists are error-prone and not repeatable, and Service Health is unrelated.

**Q16. Answer: D**  
Azure Monitor alerts notify you or trigger actions when a metric or log condition is met, such as sustained high CPU. Locks protect resources, NSGs filter traffic, and zones provide resiliency.

</details>
