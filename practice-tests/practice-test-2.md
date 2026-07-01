# 📝 Practice Test 2 — AZ-900 (Full Mock Exam)

> ⏱️ **45 questions · 45 minutes.** Simulate the real exam: no notes, time yourself, answer everything (no penalty for guessing). Passing target here: **80%+**.

**Domain mix:** Cloud Concepts: 12 · Architecture & Services: 17 · Management & Governance: 16

---

**Q1. Which of the following is one of the three guiding principles of the Zero Trust model?**

- A. Use least-privilege access
- B. Trust all traffic inside the corporate network
- C. Disable multi-factor authentication for convenience
- D. Allow unlimited access after the first sign-in

**Q2. Which cost-saving option offers a significant discount in exchange for committing to use certain resources for a one- or three-year term?**

- A. Pay-as-you-go pricing
- B. Azure Reservations
- C. Spot pricing for interruptible workloads
- D. Data egress charges

**Q3. Which cloud benefit is primarily concerned with keeping applications running with minimal downtime and is often expressed as a percentage in an SLA?**

- A. Elasticity
- B. High availability
- C. Governance
- D. Manageability

**Q4. To handle more concurrent users, an application adds additional identical virtual machine instances behind a load balancer. This is an example of:**

- A. Horizontal scaling (scaling out)
- B. Vertical scaling (scaling up)
- C. Disaster recovery
- D. Defense in depth

**Q5. A development team wants to deploy a web application and its database without managing operating systems, patching, or the underlying servers. Which service type should they choose?**

- A. Infrastructure as a Service (IaaS)
- B. Platform as a Service (PaaS)
- C. On-premises hosting
- D. Colocation hosting

**Q6. Which of the following are isolated, sovereign instances of Azure created for specific compliance or legal requirements?**

- A. Azure Government and Azure operated by 21Vianet (China)
- B. Azure Hot and Azure Cool
- C. Azure East and Azure West
- D. Azure Free and Azure Paid

**Q7. A team wants to automate the repeatable deployment of an identical environment across dev, test, and production. Which approach is most appropriate?**

- A. Manually recreate resources in the portal for each environment
- B. Email a checklist to each administrator
- C. Use Infrastructure as Code with ARM templates or Bicep
- D. Use Azure Service Health

**Q8. A company deliberately runs workloads across both Microsoft Azure and Amazon Web Services to avoid depending on a single vendor. What is this approach called?**

- A. Hybrid cloud
- B. Private cloud
- C. Edge cloud
- D. Multi-cloud

**Q9. Under the shared responsibility model, which item remains the customer's responsibility no matter whether they use IaaS, PaaS, or SaaS?**

- A. Physical security of the datacenter
- B. The physical network hardware
- C. The data and the identities/accounts that access it
- D. The hypervisor and physical hosts

**Q10. Who is responsible for the physical security of the buildings that host Azure services?**

- A. The customer, in all service models
- B. The customer for IaaS, Microsoft for PaaS and SaaS
- C. It is shared equally in every model
- D. Microsoft (the cloud provider), in all service models

**Q11. Which service provides fully managed file shares that can be mounted by cloud or on-premises machines using SMB or NFS protocols?**

- A. Azure Blob Storage
- B. Azure Queue Storage
- C. Azure Files
- D. Azure Disk Storage

**Q12. You want to be automatically notified when a virtual machine's CPU usage stays above 90 percent for ten minutes. Which capability should you configure?**

- A. A resource lock
- B. A network security group rule
- C. An availability zone
- D. An Azure Monitor alert

**Q13. What does the 'RA' in RA-GRS (read-access geo-redundant storage) provide compared with standard GRS?**

- A. A third copy in the primary region
- B. Automatic archiving of old blobs
- C. Read access to the data in the secondary region at any time
- D. A dedicated private network connection

**Q14. Which command-line utility is designed to copy blobs and files to or from Azure Storage accounts?**

- A. Azure Data Box
- B. Azure File Sync
- C. AzCopy
- D. Azure Bastion

**Q15. Which Azure Storage service is designed to store large amounts of unstructured object data such as images, videos, and backups?**

- A. Azure Files
- B. Azure Blob Storage
- C. Azure Table Storage
- D. Azure Queue Storage

**Q16. You need two Azure virtual networks to communicate privately with each other using the Microsoft backbone. What should you configure?**

- A. A resource lock
- B. An availability zone
- C. A storage account
- D. VNet peering

**Q17. Which statement about Microsoft Entra ID versus on-premises Active Directory Domain Services (AD DS) is correct?**

- A. They are identical products with different names
- B. AD DS is cloud-based and Entra ID is on-premises
- C. Entra ID is a cloud-based identity service, while AD DS is the traditional on-premises directory service
- D. Neither can manage user identities

**Q18. Data must be retained for legal reasons for several years and is almost never accessed; retrieval can take hours. Which blob access tier is the most cost-effective?**

- A. Hot
- B. Archive
- C. Cool
- D. Premium

**Q19. What is the effect of applying a ReadOnly resource lock?**

- A. Resources can be deleted but not modified
- B. Resources can be modified but not read
- C. Authorized users can view the resource but cannot modify or delete it
- D. The lock only affects billing, not operations

**Q20. An enterprise needs a private, dedicated connection from its datacenter to Azure that does NOT traverse the public internet. Which service should it use?**

- A. VPN Gateway
- B. Azure DNS
- C. Azure ExpressRoute
- D. Azure Front Door

**Q21. Which term best describes the cloud's ability to automatically add resources during a demand spike and remove them when demand drops, without manual intervention?**

- A. Scalability
- B. Elasticity
- C. Reliability
- D. Redundancy

**Q22. Where can you obtain Microsoft's independent audit reports and compliance certifications (such as ISO and SOC) for Azure?**

- A. Azure Advisor
- B. The Azure Pricing Calculator
- C. A network security group
- D. The Service Trust Portal

**Q23. A user has already proven their identity. The system now decides which resources they may access and what actions they may perform. This step is called:**

- A. Authorization
- B. Authentication
- C. Encryption
- D. Multi-factor authentication

**Q24. Which built-in RBAC role allows full management of resources but does NOT allow granting access to others?**

- A. Reader
- B. Owner
- C. Contributor
- D. User Access Administrator

**Q25. An Azure Policy is assigned at the management group level. Which resources does it affect?**

- A. Only resources created after the policy, in that management group only
- B. Only the management group object itself
- C. All subscriptions, resource groups, and resources beneath that management group, through inheritance
- D. Only resources in the same region as the management group

**Q26. Which characteristic is unique to the public cloud deployment model?**

- A. Resources are owned and operated by a third-party provider and shared across many customers over the internet
- B. Hardware is owned and operated exclusively by a single customer organization
- C. It always requires an on-premises datacenter
- D. It cannot scale beyond a fixed capacity

**Q27. You want to know whether an active Azure outage or planned maintenance is affecting the specific services and regions your organization uses. Which service should you check?**

- A. Azure Service Health
- B. Azure Advisor
- C. Azure Cost Management
- D. Azure Policy

**Q28. Every request to create, update, or delete Azure resources, whether from the portal, CLI, or PowerShell, is processed by which underlying layer?**

- A. Azure Resource Manager (ARM)
- B. Azure Monitor
- C. Microsoft Entra ID
- D. Azure Front Door

**Q29. What is the primary purpose of an Azure region pair?**

- A. To reduce latency between two subnets in the same VNet
- B. To group multiple subscriptions for policy inheritance
- C. To provide disaster recovery by pairing a region with another region in the same geography, typically hundreds of miles apart
- D. To automatically scale virtual machines up and down

**Q30. Which tool provides a web-based graphical interface for creating and managing Azure resources with customizable dashboards?**

- A. Azure portal
- B. Azure CLI
- C. Azure PowerShell
- D. ARM templates

**Q31. Which Azure service hosts DNS domains and provides name resolution using Microsoft's infrastructure?**

- A. Azure ExpressRoute
- B. Azure DNS
- C. Azure Load Balancer
- D. Azure Firewall

**Q32. Which tool is designed to compare the cost of running workloads in your on-premises datacenter versus running them in Azure?**

- A. Azure Pricing Calculator
- B. Microsoft Cost Management
- C. Azure Monitor
- D. Total Cost of Ownership (TCO) Calculator

**Q33. Which free tool lets you estimate the monthly cost of Azure services BEFORE you deploy them?**

- A. Total Cost of Ownership (TCO) Calculator
- B. Microsoft Cost Management
- C. Azure Pricing Calculator
- D. Azure Advisor

**Q34. You want to make sure a critical production resource cannot be accidentally deleted, while still allowing it to be read and modified. Which lock type should you apply?**

- A. ReadOnly lock
- B. CanNotDelete lock
- C. No lock is capable of this
- D. A network security group

**Q35. Which Azure compute option provides an Infrastructure-as-a-Service virtualized computer where you control the operating system?**

- A. Azure Virtual Machines
- B. Azure Functions
- C. Azure App Service
- D. Azure Container Instances

**Q36. An organization with strict regulatory requirements needs total control over its infrastructure and wants it dedicated to only their use. Which deployment model best fits?**

- A. Public cloud
- B. Private cloud
- C. Serverless cloud
- D. Consumption cloud

**Q37. Which Azure capability helps manage and govern servers and Kubernetes clusters that run on-premises and in other clouds as if they were in Azure?**

- A. Azure Arc
- B. Azure Bastion
- C. Azure Front Door
- D. Azure Lighthouse Marketplace

**Q38. Which type of network traffic is typically charged in Azure?**

- A. Outbound data (egress) leaving an Azure region
- B. Inbound data (ingress) into an Azure region
- C. Traffic between two VMs on the same subnet
- D. All traffic is always free

**Q39. Which Azure feature lets you run Bash or PowerShell commands directly from a browser without installing anything locally?**

- A. Azure Arc
- B. Azure Cloud Shell
- C. Azure Bastion
- D. Azure Advisor

**Q40. An application is slow, so the team increases the CPU and RAM on the existing virtual machine. What type of scaling is this?**

- A. Horizontal scaling (scaling out)
- B. Geo-scaling
- C. Elastic bursting
- D. Vertical scaling (scaling up)

**Q41. Why can the same virtual machine size cost different amounts depending on where it is deployed?**

- A. Azure charges more on weekends
- B. Prices vary by region due to differing local costs such as power, labor, and taxes
- C. Prices depend only on the resource group name
- D. Prices are identical in every region worldwide

**Q42. A batch-processing job can tolerate being interrupted and restarted. Which purchasing option offers the deepest discount for such workloads?**

- A. Reserved instances
- B. Standard pay-as-you-go
- C. Azure Spot Virtual Machines
- D. Azure Hybrid Benefit

**Q43. Which of the following Azure services is free to use (you pay only for the resources it acts upon)?**

- A. Azure ExpressRoute circuits
- B. Azure Advisor
- C. Premium managed disks
- D. Outbound data egress

**Q44. An administrator needs complete control over the operating system, including installing custom drivers and choosing when to apply OS patches. Which cloud service type fits this requirement?**

- A. Infrastructure as a Service (IaaS)
- B. Software as a Service (SaaS)
- C. Platform as a Service (PaaS)
- D. Function as a Service only

**Q45. Compared with virtual machines, containers are generally:**

- A. Lightweight and fast to start, because they share the host operating system kernel
- B. Heavier, because each container includes a full guest operating system
- C. Only able to run on physical hardware, never in the cloud
- D. Incapable of being orchestrated at scale

---

<details>
<summary>🔑 <b>Answer Key & explanations (click to reveal)</b></summary>

**Q1. Answer: A**  
Zero Trust principles are: verify explicitly, use least-privilege access, and assume breach. Trusting internal traffic or granting unlimited access directly contradicts Zero Trust.

**Q2. Answer: B**  
Azure Reservations give discounts for committing to a 1- or 3-year term. Spot pricing also discounts but is for interruptible workloads that can be evicted, and pay-as-you-go has no commitment or discount.

**Q3. Answer: B**  
High availability focuses on minimizing downtime and keeping services accessible, and is commonly backed by SLAs such as 99.9%. Elasticity is about auto-scaling, not uptime guarantees.

**Q4. Answer: A**  
Adding more instances of a resource is horizontal scaling (scaling out). Increasing the size of a single instance would be vertical scaling (scaling up).

**Q5. Answer: B**  
PaaS (e.g., Azure App Service, Azure SQL Database) lets developers deploy apps while Microsoft manages the OS, patching, and infrastructure. IaaS would still require the team to manage the OS.

**Q6. Answer: A**  
Azure Government (US) and Azure operated by 21Vianet (China) are physically isolated sovereign clouds for compliance. The other options are not real region categories (Hot/Cool are storage tiers).

**Q7. Answer: C**  
Infrastructure as Code (ARM templates or Bicep) enables consistent, repeatable, automated deployments across environments. Manual portal steps and checklists are error-prone and not repeatable, and Service Health is unrelated.

**Q8. Answer: D**  
Using two or more public cloud providers is a multi-cloud strategy, often chosen to avoid vendor lock-in or use best-of-breed services. Hybrid specifically mixes private/on-prem with public cloud.

**Q9. Answer: C**  
Data and identity/account management are always the customer's responsibility across every cloud model. Physical datacenter, network hardware, and hosts/hypervisor are always the provider's responsibility.

**Q10. Answer: D**  
Physical security of datacenters is always the cloud provider's responsibility regardless of IaaS/PaaS/SaaS. The service model only changes who manages the layers between physical and data.

**Q11. Answer: C**  
Azure Files offers managed SMB/NFS file shares that can be mounted like a network drive. Blob is object storage, Queue holds messages, and Disk provides VM-attached disks.

**Q12. Answer: D**  
Azure Monitor alerts notify you or trigger actions when a metric or log condition is met, such as sustained high CPU. Locks protect resources, NSGs filter traffic, and zones provide resiliency.

**Q13. Answer: C**  
RA (read-access) means you can read from the secondary region at any time, not only during a failover. Standard GRS keeps the secondary copy for recovery but does not allow read access to it under normal conditions.

**Q14. Answer: C**  
AzCopy is a command-line tool for copying data to and from Azure Storage. Data Box is a physical appliance, File Sync synchronizes on-prem file servers with Azure Files, and Bastion provides secure VM access.

**Q15. Answer: B**  
Blob Storage holds unstructured object data like media and backups. Files provides file shares, Table stores NoSQL key-value data, and Queue stores messages.

**Q16. Answer: D**  
VNet peering connects two virtual networks so they can communicate privately over Microsoft's backbone network. The other options are unrelated to inter-VNet connectivity.

**Q17. Answer: C**  
Microsoft Entra ID is a cloud-based, internet-scale identity service, whereas AD DS is the traditional on-premises directory. They are related but not the same product, and both manage identities in their respective environments.

**Q18. Answer: B**  
The Archive tier has the lowest storage cost for rarely accessed data (180+ days) but requires rehydration that can take hours before the data is readable. Hot and Cool are for more frequent access.

**Q19. Answer: C**  
A ReadOnly lock permits viewing but blocks both modification and deletion. CanNotDelete is the less restrictive option that blocks deletion only.

**Q20. Answer: C**  
ExpressRoute provides a private, dedicated connection to Azure that bypasses the public internet, offering higher reliability and consistent latency. A VPN Gateway also connects on-prem to Azure but goes over the public internet.

**Q21. Answer: B**  
Elasticity is the automatic, dynamic addition and removal of resources to match demand in real time. Scalability is the broader capability to add resources; elasticity is doing so automatically.

**Q22. Answer: D**  
The Service Trust Portal is Microsoft's hub for compliance reports, audit documents, and certifications. Advisor gives recommendations, and the Pricing Calculator estimates costs.

**Q23. Answer: A**  
Authorization determines what an authenticated user can do and access. Authentication (proving identity) happens first; encryption and MFA are separate security mechanisms.

**Q24. Answer: C**  
The Contributor role can fully manage resources but cannot assign roles (grant access). Owner can do both, Reader can only view, and User Access Administrator manages access but not the resources themselves.

**Q25. Answer: C**  
Governance settings applied at a management group are inherited downward by all subscriptions, resource groups, and resources under it. Management groups are not tied to a region.

**Q26. Answer: A**  
Public cloud uses multi-tenant infrastructure owned and run by a provider (like Azure) and delivered over the internet, with no CapEx for the customer. Exclusive single-tenant ownership describes private cloud.

**Q27. Answer: A**  
Azure Service Health provides personalized information about Azure service issues, planned maintenance, and health advisories for the services and regions you use. Advisor is for optimization recommendations, not platform status.

**Q28. Answer: A**  
Azure Resource Manager is the deployment and management layer that all requests pass through, providing consistency, RBAC, tags, and locks. Monitor is telemetry, Entra ID is identity, and Front Door is networking.

**Q29. Answer: C**  
Region pairs link a region with another in the same geography (usually 300+ miles apart) for disaster recovery and prioritized recovery during broad outages. They are not about subnets, scaling, or subscriptions.

**Q30. Answer: A**  
The Azure portal is the web-based GUI for managing Azure resources visually. The CLI and PowerShell are command-line tools, and ARM templates are declarative code files.

**Q31. Answer: B**  
Azure DNS hosts your DNS domains and resolves names using Azure's global infrastructure. ExpressRoute is connectivity, Load Balancer distributes traffic, and Firewall filters it.

**Q32. Answer: D**  
The TCO Calculator estimates the savings of moving from on-premises to Azure by comparing both. The Pricing Calculator estimates Azure-only costs, and Cost Management tracks actual spend.

**Q33. Answer: C**  
The Azure Pricing Calculator estimates the cost of a planned deployment before you build it. The TCO Calculator compares on-prem vs Azure, and Cost Management analyzes spend after deployment.

**Q34. Answer: B**  
A CanNotDelete lock allows reading and modifying but prevents deletion. A ReadOnly lock would also block modifications, which is more restrictive than required here.

**Q35. Answer: A**  
Azure Virtual Machines are IaaS, giving you full control of the OS. Functions is serverless, App Service is PaaS web hosting, and Container Instances run containers without OS-level control.

**Q36. Answer: B**  
A private cloud is dedicated to a single organization, offering maximum control and helping meet strict compliance needs, at the cost of higher CapEx and self-maintenance. Public cloud is shared/multi-tenant.

**Q37. Answer: A**  
Azure Arc extends Azure management and governance (Policy, RBAC, Monitor) to resources outside Azure, supporting hybrid and multi-cloud scenarios. The others are unrelated networking/management features.

**Q38. Answer: A**  
Data egress (outbound, leaving a region) is generally billed, while ingress (inbound) is usually free. This is a common cost consideration when designing solutions.

**Q39. Answer: B**  
Azure Cloud Shell is a browser-based shell offering Bash or PowerShell with no local install and automatic authentication. Arc extends management to hybrid resources, and Bastion provides secure VM access.

**Q40. Answer: D**  
Adding power (CPU/RAM) to an existing resource is vertical scaling, also called scaling up. Adding more instances would be horizontal scaling (scaling out).

**Q41. Answer: B**  
Pricing varies by region because operating costs (power, labor, taxes, real estate) differ geographically. Region is therefore an important factor in cost optimization.

**Q42. Answer: C**  
Azure Spot VMs use spare capacity at deep discounts but can be evicted when Azure needs the capacity, making them ideal for interruptible workloads. Reservations suit steady workloads and Hybrid Benefit reuses licenses.

**Q43. Answer: B**  
Azure Advisor is free to use. ExpressRoute, premium disks, and data egress all incur charges. Other free items include Azure Policy, Cost Management, resource groups, and management groups.

**Q44. Answer: A**  
IaaS (e.g., Azure Virtual Machines) gives the customer control of the OS, including patching and drivers. PaaS abstracts the OS away; SaaS provides only the finished application.

**Q45. Answer: A**  
Containers share the host OS kernel, making them lightweight and quick to start compared to VMs, which each run a full guest OS. Containers run well in the cloud and can be orchestrated (for example with AKS).

</details>

### 📊 Score yourself

| Correct | Percentage | Verdict |
|---|---|---|
| 45 | 100% | 🏆 Perfect |
| 36+ | 80%+ | ✅ Exam-ready |
| 31 | 70% | ⚠️ Borderline — revise weak areas |
| < 31 | <70% | ❌ Keep studying |
