# 📝 Practice Test 1 — AZ-900 (Full Mock Exam)

> ⏱️ **45 questions · 45 minutes.** Simulate the real exam: no notes, time yourself, answer everything (no penalty for guessing). Passing target here: **80%+**.

**Domain mix:** Cloud Concepts: 12 · Architecture & Services: 17 · Management & Governance: 16

---

**Q1. Which cost-saving program lets you reuse existing on-premises Windows Server or SQL Server licenses to reduce the cost of running those workloads in Azure?**

- A. Azure Spot Virtual Machines
- B. Azure Reservations
- C. Azure Advisor
- D. Azure Hybrid Benefit

**Q2. Which service lets you run a single container quickly in a serverless way, without setting up any orchestration?**

- A. Azure Container Instances (ACI)
- B. Azure Kubernetes Service
- C. Azure App Service
- D. Azure Virtual Machine Scale Sets

**Q3. Cloud providers can offer services at lower per-unit prices than most companies could achieve alone because they buy and operate hardware at massive volume. What is this principle called?**

- A. Vendor lock-in
- B. Consumption metering
- C. Economies of scale
- D. Fault tolerance

**Q4. Which cloud benefit refers to the ability to easily enforce corporate standards and regulatory compliance across all deployed resources?**

- A. Governance
- B. Manageability
- C. Elasticity
- D. Scalability

**Q5. What is the key difference between Azure Advisor and Azure Service Health?**

- A. Advisor recommends improvements to your resources; Service Health reports the status of Azure services affecting you
- B. Advisor reports Azure platform outages; Service Health gives optimization tips
- C. They are the same service with different names
- D. Both only manage billing

**Q6. Which statement best describes the consumption-based (pay-as-you-go) pricing model of cloud computing?**

- A. You pre-purchase a fixed block of compute capacity for three years
- B. You pay only for the resources you actually use and stop paying when you deprovision them
- C. You pay a flat annual fee regardless of how much you use
- D. You must estimate peak demand and buy hardware to match it in advance

**Q7. A team wants the maximum convenience and the least administrative overhead, accepting the least control over the underlying platform. Which service type matches this preference?**

- A. IaaS
- B. PaaS
- C. On-premises
- D. SaaS

**Q8. Which service lets you create and enforce rules so that only compliant resources can be created, for example allowing deployments only in approved regions?**

- A. Azure Policy
- B. Resource locks
- C. Azure Monitor
- D. Microsoft Entra ID

**Q9. Which of the following is an example of Software as a Service (SaaS)?**

- A. An Azure virtual machine running Windows Server
- B. Azure App Service hosting a custom API
- C. Microsoft 365 (Outlook, Word, Excel online)
- D. An Azure virtual network

**Q10. A design goal states that the system must be able to recover from a component or datacenter failure and continue functioning. Which cloud benefit does this describe?**

- A. Predictability
- B. Scalability
- C. Reliability
- D. Elasticity

**Q11. Which language is a simpler, more readable alternative to ARM JSON templates that compiles down to ARM for deployment?**

- A. Kusto Query Language (KQL)
- B. Bicep
- C. YAML pipelines
- D. T-SQL

**Q12. Which service provides unified data governance, letting you discover, classify, and manage data across on-premises, multicloud, and SaaS sources?**

- A. Microsoft Purview
- B. Azure Policy
- C. Azure Monitor
- D. Azure Bastion

**Q13. Which two tools are cross-platform command-line options for managing Azure through scripts?**

- A. Azure portal and Azure Monitor
- B. ARM templates and Bicep only
- C. Azure CLI and Azure PowerShell
- D. Azure Advisor and Service Health

**Q14. Which storage redundancy option keeps three copies of your data within a single datacenter in the primary region and is the lowest-cost choice?**

- A. Zone-redundant storage (ZRS)
- B. Geo-redundant storage (GRS)
- C. Geo-zone-redundant storage (GZRS)
- D. Locally-redundant storage (LRS)

**Q15. After deploying resources, which service lets you analyze current spending and set budgets that trigger alerts when costs approach a threshold?**

- A. Microsoft Cost Management
- B. Azure Pricing Calculator
- C. Total Cost of Ownership Calculator
- D. Azure Blueprints

**Q16. An organization wants to deploy and orchestrate hundreds of containers using Kubernetes, with Azure managing the control plane. Which service should they choose?**

- A. Azure Container Instances
- B. Azure Functions
- C. Azure Virtual Desktop
- D. Azure Kubernetes Service (AKS)

**Q17. Which Azure Storage service provides block-level storage volumes (managed disks) that are attached to virtual machines like physical hard drives?**

- A. Azure Blob Storage
- B. Azure Queue Storage
- C. Azure Table Storage
- D. Azure Disk Storage

**Q18. Availability zones protect against one type of failure and region pairs protect against another. Which pairing is correct?**

- A. Availability zones protect against region failure; region pairs protect against datacenter failure
- B. Both protect only against individual VM failure
- C. Both are used only to reduce cost
- D. Availability zones protect against datacenter failure; region pairs protect against region failure

**Q19. In Azure compute, 'scaling out' refers to which action?**

- A. Increasing the CPU and memory of an existing VM
- B. Moving a VM to a different region
- C. Reducing the size of a managed disk
- D. Adding more VM instances to share the load

**Q20. As you move from IaaS to PaaS to SaaS, how does the division of management responsibility change?**

- A. The customer manages progressively more of the stack
- B. Responsibility stays exactly the same in all three
- C. Only the data ownership changes between the models
- D. The provider manages progressively more of the stack

**Q21. Which service extends Azure management and governance (such as Azure Policy and RBAC) to servers and Kubernetes clusters running on-premises or in other clouds?**

- A. Azure Cloud Shell
- B. Azure Blueprints
- C. Azure Arc
- D. Azure Bastion

**Q22. Which service lets you package artifacts such as role assignments, policies, and ARM templates into a repeatable, governed environment definition?**

- A. Azure Advisor
- B. Azure DNS
- C. Azure Blueprints
- D. Azure Queue Storage

**Q23. Which pairing of governance tool to its purpose is correct?**

- A. Azure Policy prevents deletion of a specific resource
- B. Azure Policy enforces configuration/compliance rules; a resource lock prevents deletion or modification
- C. A resource lock enforces which resource types are allowed to be created
- D. RBAC estimates the cost of resources

**Q24. A developer needs to run a small piece of code in response to an HTTP request or a timer, pay only while it executes, and have it scale to zero when idle. Which service fits best?**

- A. Azure Virtual Machines
- B. Azure Functions
- C. Azure App Service (always-on plan)
- D. Azure Kubernetes Service

**Q25. How can an organization categorize resources so that costs can be reported by department or project?**

- A. Place all resources in the same availability zone
- B. Enable geo-redundant storage
- C. Use a single management group
- D. Apply resource tags (name/value pairs) to the resources

**Q26. A security strategy uses multiple independent layers (physical, identity, network, application, data) so that if one layer is breached, others still protect the asset. What is this approach called?**

- A. Zero Trust
- B. Defense in depth
- C. Single sign-on
- D. Consumption model

**Q27. Which security model is summarized by the principle 'never trust, always verify' and assumes breach by default?**

- A. Perimeter security
- B. Defense in depth
- C. Shared responsibility
- D. Zero Trust

**Q28. A business must keep sensitive customer records in its own datacenter for legal reasons but wants to run its public-facing website in Azure to handle traffic spikes. Which deployment model does this describe?**

- A. Public cloud only
- B. Private cloud only
- C. Hybrid cloud
- D. Community cloud

**Q29. A company replaces its on-premises servers with Azure virtual machines billed monthly by usage. In accounting terms, how does this change the company's spending?**

- A. It converts a capital expenditure into an operational expenditure
- B. It converts an operational expenditure into a capital expenditure
- C. It eliminates all operational expenditure
- D. It increases capital expenditure on physical hardware

**Q30. Which service analyzes your deployed resources and provides personalized recommendations across cost, security, reliability, operational excellence, and performance?**

- A. Azure Service Health
- B. Azure Monitor
- C. Azure Policy
- D. Azure Advisor

**Q31. Requiring a user to enter a password AND approve a prompt on their phone before signing in is an example of:**

- A. Single sign-on (SSO)
- B. Multi-factor authentication (MFA)
- C. Role-based access control (RBAC)
- D. Conditional Access only

**Q32. Deploying resources repeatedly through templates and code, and automatically monitoring and self-healing them based on rules, are examples of which cloud benefit?**

- A. Security
- B. Manageability
- C. Predictability
- D. Reliability

**Q33. Which service is the umbrella platform that collects, analyzes, and acts on metrics and logs from Azure and other environments, and can trigger alerts?**

- A. Azure Advisor
- B. Azure Monitor
- C. Azure Blueprints
- D. Azure DNS

**Q34. An application needs to decouple its components by passing messages asynchronously between them. Which storage service is designed for this?**

- A. Azure Table Storage
- B. Azure Blob Storage
- C. Azure Disk Storage
- D. Azure Queue Storage

**Q35. Which Azure Storage service stores large amounts of structured, non-relational (NoSQL) key-value data?**

- A. Azure Table Storage
- B. Azure Files
- C. Azure Blob Storage
- D. Azure Queue Storage

**Q36. Which statement correctly distinguishes ExpressRoute from a VPN Gateway connection?**

- A. ExpressRoute uses a private dedicated circuit; VPN Gateway uses an encrypted tunnel over the public internet
- B. ExpressRoute uses the public internet; VPN Gateway uses a private circuit
- C. Both send traffic over the public internet with no encryption
- D. Both require a physical appliance shipped from Microsoft

**Q37. What is the key difference between scalability and elasticity in cloud computing?**

- A. Scalability is automatic; elasticity is manual
- B. They are identical terms with no difference
- C. Scalability is the capability to add/remove resources; elasticity is doing so automatically to match demand
- D. Scalability applies only to storage; elasticity applies only to compute

**Q38. Which component of Azure Monitor is specifically used to monitor the availability, performance, and failures of a live web application (application performance monitoring)?**

- A. Log Analytics
- B. Azure Advisor
- C. Application Insights
- D. Azure Service Health

**Q39. Which statement about Azure resource groups is TRUE?**

- A. A resource group can be nested inside another resource group
- B. A single resource can belong to multiple resource groups at once
- C. Deleting a resource group deletes all resources contained within it
- D. Resources cannot be moved between resource groups

**Q40. A company wants employees to access a full Windows desktop and applications from any device over the internet, hosted in Azure. Which service provides this?**

- A. Azure App Service
- B. Azure Functions
- C. Azure Virtual Desktop
- D. Azure Container Apps

**Q41. Which component of Azure Monitor lets you write and run queries using Kusto Query Language (KQL) against collected log data?**

- A. Application Insights
- B. Azure Advisor
- C. Azure Policy
- D. Log Analytics

**Q42. Which Microsoft Entra feature can automatically require MFA or block a sign-in based on signals such as the user's location, device state, or detected risk?**

- A. Conditional Access
- B. Azure Policy
- C. Resource locks
- D. Availability zones

**Q43. Which service creates an encrypted tunnel between an on-premises network and Azure over the public internet?**

- A. Azure ExpressRoute
- B. Azure Bastion
- C. Network security group
- D. VPN Gateway

**Q44. Which approach uses declarative JSON files to deploy Azure resources consistently and repeatedly (Infrastructure as Code)?**

- A. Clicking through the Azure portal manually each time
- B. Sending an email request to Microsoft
- C. Azure Advisor
- D. ARM templates

**Q45. The cloud lets you forecast both future performance and future spend so there are no surprises. Which benefit does this describe?**

- A. Elasticity
- B. Governance
- C. High availability
- D. Predictability

---

<details>
<summary>🔑 <b>Answer Key & explanations (click to reveal)</b></summary>

**Q1. Answer: D**  
Azure Hybrid Benefit lets you apply existing eligible licenses to lower Azure costs. Spot uses spare capacity, Reservations require term commitments, and Advisor gives recommendations.

**Q2. Answer: A**  
Azure Container Instances runs individual containers fast and serverless with no orchestration to manage. AKS is for full orchestration, and Scale Sets manage groups of VMs.

**Q3. Answer: C**  
Economies of scale means the cost advantage gained from operating at very large volume, which providers pass on as lower prices. It is a core economic reason the cloud can be cost-effective.

**Q4. Answer: A**  
Governance is about enforcing standards and compliance (using tools such as Azure Policy and templates) across the environment. Manageability is about how you operate and deploy resources.

**Q5. Answer: A**  
Azure Advisor recommends best-practice improvements to your resources, while Azure Service Health tells you about Azure platform issues and maintenance that affect you. They serve different purposes.

**Q6. Answer: B**  
The consumption model means paying only for resources used, with no upfront hardware cost, and you stop paying when resources are turned off. Flat fees, pre-buying capacity, and buying for peak are the on-premises pattern the cloud avoids.

**Q7. Answer: D**  
SaaS offers the most convenience and least management burden, but the least control, because the provider manages essentially everything except your data and settings. IaaS gives the most control but the most responsibility.

**Q8. Answer: A**  
Azure Policy defines and enforces rules that audit or deny non-compliant resource configurations, such as restricting allowed regions. Resource locks prevent deletion/changes, and Monitor collects telemetry.

**Q9. Answer: C**  
Microsoft 365 is ready-to-use software delivered over the internet, the definition of SaaS. A VM is IaaS, App Service is PaaS, and a virtual network is an IaaS networking building block.

**Q10. Answer: C**  
Reliability is the ability to recover from failures and keep working, enabled by Azure's distributed global design. High availability (minimizing downtime) is related but specifically about uptime rather than failure recovery.

**Q11. Answer: B**  
Bicep is a domain-specific language that offers cleaner syntax than ARM JSON and transpiles to ARM templates. KQL queries logs, and the others are unrelated to declarative Azure deployment.

**Q12. Answer: A**  
Microsoft Purview delivers unified data governance and classification across diverse data estates. Azure Policy governs resource configuration, not data classification, and Monitor handles telemetry.

**Q13. Answer: C**  
Azure CLI (az commands) and Azure PowerShell (Az module) are both command-line tools for scripting Azure management, and both run in Cloud Shell. The portal is graphical, and the other options are not command-line scripting tools.

**Q14. Answer: D**  
LRS stores three copies within one datacenter, making it the cheapest but least resilient option. ZRS spreads across zones, and GRS/GZRS add a second region for greater durability.

**Q15. Answer: A**  
Microsoft Cost Management analyzes and controls actual spend and supports budgets with alerts. The calculators only estimate costs beforehand and do not monitor live spending.

**Q16. Answer: D**  
AKS is Azure's managed Kubernetes service for orchestrating containers at scale. Container Instances runs individual containers without full orchestration, and the others are unrelated compute options.

**Q17. Answer: D**  
Azure Disk Storage provides managed disks that act as hard drives for VMs (OS and data disks). Blob is object storage, Queue is messaging, and Table is NoSQL key-value storage.

**Q18. Answer: D**  
Availability zones guard against a single datacenter failing within a region; region pairs guard against an entire region failing. This distinction is a very common exam point.

**Q19. Answer: D**  
Scaling out (horizontal scaling) adds more instances. Increasing the size of an existing VM is scaling up (vertical scaling). Region moves and disk resizing are unrelated to the scale-out concept.

**Q20. Answer: D**  
Moving IaaS to PaaS to SaaS shifts responsibility toward the provider, so the customer manages less each step. Data and identity, however, always remain the customer's.

**Q21. Answer: C**  
Azure Arc projects non-Azure resources into Azure so you can manage and govern them with Azure tools. Cloud Shell is a browser shell, Blueprints package environments, and Bastion secures VM access.

**Q22. Answer: C**  
Azure Blueprints bundle policies, RBAC assignments, resource groups, and templates into a repeatable environment for compliant deployments. The other services are unrelated to environment packaging.

**Q23. Answer: B**  
Azure Policy governs how resources are configured and which are compliant, while resource locks protect specific resources from deletion/modification. RBAC controls who can act, and none of these estimate cost.

**Q24. Answer: B**  
Azure Functions is a serverless, event-driven service that runs code on triggers, bills per execution, and can scale to zero. VMs and always-on App Service keep running (and billing) when idle.

**Q25. Answer: D**  
Resource tags are name/value metadata (for example, Department=Finance) that enable cost tracking and reporting by category. Zones, storage redundancy, and management groups do not categorize spend.

**Q26. Answer: B**  
Defense in depth applies layered security controls so no single point of failure exposes the asset. Zero Trust is a related philosophy but is specifically about verifying every request rather than layering.

**Q27. Answer: D**  
Zero Trust treats every request as though it originates from an untrusted network, verifying explicitly and assuming breach. Defense in depth is about layered controls, and the shared responsibility model divides duties between customer and provider.

**Q28. Answer: C**  
Combining an on-premises/private environment with public cloud resources is the hybrid cloud model, allowing sensitive data to stay private while bursting scalable workloads to the public cloud.

**Q29. Answer: A**  
Buying servers is CapEx (upfront asset purchase). Paying monthly for cloud usage is OpEx (ongoing operational cost). Moving to the cloud shifts CapEx to OpEx; it does not eliminate OpEx or add hardware CapEx.

**Q30. Answer: D**  
Azure Advisor gives tailored best-practice recommendations across five categories. Service Health reports Azure platform issues, Monitor collects telemetry, and Policy enforces rules.

**Q31. Answer: B**  
MFA requires two or more different verification factors (something you know, have, or are), such as a password plus a phone approval. SSO reduces sign-ins; RBAC governs permissions.

**Q32. Answer: B**  
Manageability covers management of the cloud (autoscale, monitoring, alerts, self-healing) and management through code (templates, CLI, APIs). It is about how efficiently you operate the environment.

**Q33. Answer: B**  
Azure Monitor is the comprehensive platform for collecting and analyzing telemetry (metrics and logs) and firing alerts. Advisor gives recommendations, Blueprints package environments, and DNS resolves names.

**Q34. Answer: D**  
Azure Queue Storage stores messages for asynchronous communication between application components, helping decouple them. Table is for NoSQL data, Blob for objects, and Disk for VM disks.

**Q35. Answer: A**  
Azure Table Storage is a NoSQL key-value store for structured, non-relational data. Files provides shares, Blob stores objects, and Queue stores messages.

**Q36. Answer: A**  
ExpressRoute is a private, dedicated circuit that bypasses the internet, while a VPN Gateway sends encrypted traffic over the public internet. Neither requires a shipped appliance (that is Azure Data Box).

**Q37. Answer: C**  
Scalability is the general ability to increase or decrease resources, while elasticity refers to automatically adjusting them in response to demand. They are related but not identical, and neither is limited to one resource type.

**Q38. Answer: C**  
Application Insights provides application performance monitoring (APM) for live web apps, tracking availability, performance, and failures. Log Analytics is for querying logs, and the others are not APM tools.

**Q39. Answer: C**  
Deleting a resource group deletes everything inside it. Resource groups cannot be nested, a resource belongs to exactly one resource group at a time, and resources can be moved between groups.

**Q40. Answer: C**  
Azure Virtual Desktop provides desktop and application virtualization in the cloud, delivering Windows desktops to any device. The others host apps or code, not full remote desktops.

**Q41. Answer: D**  
Log Analytics is the tool for querying collected log data with KQL. Application Insights focuses on application performance, and Advisor/Policy serve recommendations and governance.

**Q42. Answer: A**  
Conditional Access evaluates signals (user, location, device, risk, application) and enforces controls like requiring MFA or blocking access. Azure Policy governs resource configuration, not sign-in decisions.

**Q43. Answer: D**  
A VPN Gateway establishes an encrypted (IPsec) tunnel across the public internet between on-premises and Azure. ExpressRoute is private and does not use the internet; Bastion and NSGs serve other purposes.

**Q44. Answer: D**  
ARM templates are declarative JSON files that define resources for repeatable, consistent deployments (Infrastructure as Code). Manual portal clicks are not repeatable code, and Advisor only gives recommendations.

**Q45. Answer: D**  
Predictability covers both performance predictability (consistent experience via autoscale/HA) and cost predictability (forecasting spend with tools like Cost Management and the Pricing Calculator).

</details>

### 📊 Score yourself

| Correct | Percentage | Verdict |
|---|---|---|
| 45 | 100% | 🏆 Perfect |
| 36+ | 80%+ | ✅ Exam-ready |
| 31 | 70% | ⚠️ Borderline — revise weak areas |
| < 31 | <70% | ❌ Keep studying |
