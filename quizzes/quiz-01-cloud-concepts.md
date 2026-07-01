# ❓ Quiz 1 — Cloud Concepts

> 24 questions. Answer all, then check the **Answer Key** at the bottom. Aim for **85%+** before moving on. No peeking! 🙈

---

**Q1. A company replaces its on-premises servers with Azure virtual machines billed monthly by usage. In accounting terms, how does this change the company's spending?** _(#CC-001)_

- A. It converts a capital expenditure into an operational expenditure
- B. It converts an operational expenditure into a capital expenditure
- C. It eliminates all operational expenditure
- D. It increases capital expenditure on physical hardware

**Q2. Which statement best describes the consumption-based (pay-as-you-go) pricing model of cloud computing?** _(#CC-002)_

- A. You pre-purchase a fixed block of compute capacity for three years
- B. You pay only for the resources you actually use and stop paying when you deprovision them
- C. You pay a flat annual fee regardless of how much you use
- D. You must estimate peak demand and buy hardware to match it in advance

**Q3. Under the shared responsibility model, which item remains the customer's responsibility no matter whether they use IaaS, PaaS, or SaaS?** _(#CC-003)_

- A. Physical security of the datacenter
- B. The physical network hardware
- C. The data and the identities/accounts that access it
- D. The hypervisor and physical hosts

**Q4. Who is responsible for the physical security of the buildings that host Azure services?** _(#CC-004)_

- A. The customer, in all service models
- B. The customer for IaaS, Microsoft for PaaS and SaaS
- C. It is shared equally in every model
- D. Microsoft (the cloud provider), in all service models

**Q5. An administrator needs complete control over the operating system, including installing custom drivers and choosing when to apply OS patches. Which cloud service type fits this requirement?** _(#CC-005)_

- A. Infrastructure as a Service (IaaS)
- B. Software as a Service (SaaS)
- C. Platform as a Service (PaaS)
- D. Function as a Service only

**Q6. A development team wants to deploy a web application and its database without managing operating systems, patching, or the underlying servers. Which service type should they choose?** _(#CC-006)_

- A. Infrastructure as a Service (IaaS)
- B. Platform as a Service (PaaS)
- C. On-premises hosting
- D. Colocation hosting

**Q7. Which of the following is an example of Software as a Service (SaaS)?** _(#CC-007)_

- A. An Azure virtual machine running Windows Server
- B. Azure App Service hosting a custom API
- C. Microsoft 365 (Outlook, Word, Excel online)
- D. An Azure virtual network

**Q8. As you move from IaaS to PaaS to SaaS, how does the division of management responsibility change?** _(#CC-008)_

- A. The customer manages progressively more of the stack
- B. Responsibility stays exactly the same in all three
- C. Only the data ownership changes between the models
- D. The provider manages progressively more of the stack

**Q9. Which characteristic is unique to the public cloud deployment model?** _(#CC-009)_

- A. Resources are owned and operated by a third-party provider and shared across many customers over the internet
- B. Hardware is owned and operated exclusively by a single customer organization
- C. It always requires an on-premises datacenter
- D. It cannot scale beyond a fixed capacity

**Q10. An organization with strict regulatory requirements needs total control over its infrastructure and wants it dedicated to only their use. Which deployment model best fits?** _(#CC-010)_

- A. Public cloud
- B. Private cloud
- C. Serverless cloud
- D. Consumption cloud

**Q11. A business must keep sensitive customer records in its own datacenter for legal reasons but wants to run its public-facing website in Azure to handle traffic spikes. Which deployment model does this describe?** _(#CC-011)_

- A. Public cloud only
- B. Private cloud only
- C. Hybrid cloud
- D. Community cloud

**Q12. A company deliberately runs workloads across both Microsoft Azure and Amazon Web Services to avoid depending on a single vendor. What is this approach called?** _(#CC-012)_

- A. Hybrid cloud
- B. Private cloud
- C. Edge cloud
- D. Multi-cloud

**Q13. Which Azure capability helps manage and govern servers and Kubernetes clusters that run on-premises and in other clouds as if they were in Azure?** _(#CC-013)_

- A. Azure Arc
- B. Azure Bastion
- C. Azure Front Door
- D. Azure Lighthouse Marketplace

**Q14. Which cloud benefit is primarily concerned with keeping applications running with minimal downtime and is often expressed as a percentage in an SLA?** _(#CC-014)_

- A. Elasticity
- B. High availability
- C. Governance
- D. Manageability

**Q15. A design goal states that the system must be able to recover from a component or datacenter failure and continue functioning. Which cloud benefit does this describe?** _(#CC-015)_

- A. Predictability
- B. Scalability
- C. Reliability
- D. Elasticity

**Q16. An application is slow, so the team increases the CPU and RAM on the existing virtual machine. What type of scaling is this?** _(#CC-016)_

- A. Horizontal scaling (scaling out)
- B. Geo-scaling
- C. Elastic bursting
- D. Vertical scaling (scaling up)

**Q17. To handle more concurrent users, an application adds additional identical virtual machine instances behind a load balancer. This is an example of:** _(#CC-017)_

- A. Horizontal scaling (scaling out)
- B. Vertical scaling (scaling up)
- C. Disaster recovery
- D. Defense in depth

**Q18. Which term best describes the cloud's ability to automatically add resources during a demand spike and remove them when demand drops, without manual intervention?** _(#CC-018)_

- A. Scalability
- B. Elasticity
- C. Reliability
- D. Redundancy

**Q19. What is the key difference between scalability and elasticity in cloud computing?** _(#CC-019)_

- A. Scalability is automatic; elasticity is manual
- B. They are identical terms with no difference
- C. Scalability is the capability to add/remove resources; elasticity is doing so automatically to match demand
- D. Scalability applies only to storage; elasticity applies only to compute

**Q20. The cloud lets you forecast both future performance and future spend so there are no surprises. Which benefit does this describe?** _(#CC-020)_

- A. Elasticity
- B. Governance
- C. High availability
- D. Predictability

**Q21. Which cloud benefit refers to the ability to easily enforce corporate standards and regulatory compliance across all deployed resources?** _(#CC-021)_

- A. Governance
- B. Manageability
- C. Elasticity
- D. Scalability

**Q22. Deploying resources repeatedly through templates and code, and automatically monitoring and self-healing them based on rules, are examples of which cloud benefit?** _(#CC-022)_

- A. Security
- B. Manageability
- C. Predictability
- D. Reliability

**Q23. Cloud providers can offer services at lower per-unit prices than most companies could achieve alone because they buy and operate hardware at massive volume. What is this principle called?** _(#CC-023)_

- A. Vendor lock-in
- B. Consumption metering
- C. Economies of scale
- D. Fault tolerance

**Q24. A team wants the maximum convenience and the least administrative overhead, accepting the least control over the underlying platform. Which service type matches this preference?** _(#CC-024)_

- A. IaaS
- B. PaaS
- C. On-premises
- D. SaaS

---

<details>
<summary>🔑 <b>Click to reveal the Answer Key & explanations</b></summary>

**Q1. Answer: A**  
Buying servers is CapEx (upfront asset purchase). Paying monthly for cloud usage is OpEx (ongoing operational cost). Moving to the cloud shifts CapEx to OpEx; it does not eliminate OpEx or add hardware CapEx.

**Q2. Answer: B**  
The consumption model means paying only for resources used, with no upfront hardware cost, and you stop paying when resources are turned off. Flat fees, pre-buying capacity, and buying for peak are the on-premises pattern the cloud avoids.

**Q3. Answer: C**  
Data and identity/account management are always the customer's responsibility across every cloud model. Physical datacenter, network hardware, and hosts/hypervisor are always the provider's responsibility.

**Q4. Answer: D**  
Physical security of datacenters is always the cloud provider's responsibility regardless of IaaS/PaaS/SaaS. The service model only changes who manages the layers between physical and data.

**Q5. Answer: A**  
IaaS (e.g., Azure Virtual Machines) gives the customer control of the OS, including patching and drivers. PaaS abstracts the OS away; SaaS provides only the finished application.

**Q6. Answer: B**  
PaaS (e.g., Azure App Service, Azure SQL Database) lets developers deploy apps while Microsoft manages the OS, patching, and infrastructure. IaaS would still require the team to manage the OS.

**Q7. Answer: C**  
Microsoft 365 is ready-to-use software delivered over the internet, the definition of SaaS. A VM is IaaS, App Service is PaaS, and a virtual network is an IaaS networking building block.

**Q8. Answer: D**  
Moving IaaS to PaaS to SaaS shifts responsibility toward the provider, so the customer manages less each step. Data and identity, however, always remain the customer's.

**Q9. Answer: A**  
Public cloud uses multi-tenant infrastructure owned and run by a provider (like Azure) and delivered over the internet, with no CapEx for the customer. Exclusive single-tenant ownership describes private cloud.

**Q10. Answer: B**  
A private cloud is dedicated to a single organization, offering maximum control and helping meet strict compliance needs, at the cost of higher CapEx and self-maintenance. Public cloud is shared/multi-tenant.

**Q11. Answer: C**  
Combining an on-premises/private environment with public cloud resources is the hybrid cloud model, allowing sensitive data to stay private while bursting scalable workloads to the public cloud.

**Q12. Answer: D**  
Using two or more public cloud providers is a multi-cloud strategy, often chosen to avoid vendor lock-in or use best-of-breed services. Hybrid specifically mixes private/on-prem with public cloud.

**Q13. Answer: A**  
Azure Arc extends Azure management and governance (Policy, RBAC, Monitor) to resources outside Azure, supporting hybrid and multi-cloud scenarios. The others are unrelated networking/management features.

**Q14. Answer: B**  
High availability focuses on minimizing downtime and keeping services accessible, and is commonly backed by SLAs such as 99.9%. Elasticity is about auto-scaling, not uptime guarantees.

**Q15. Answer: C**  
Reliability is the ability to recover from failures and keep working, enabled by Azure's distributed global design. High availability (minimizing downtime) is related but specifically about uptime rather than failure recovery.

**Q16. Answer: D**  
Adding power (CPU/RAM) to an existing resource is vertical scaling, also called scaling up. Adding more instances would be horizontal scaling (scaling out).

**Q17. Answer: A**  
Adding more instances of a resource is horizontal scaling (scaling out). Increasing the size of a single instance would be vertical scaling (scaling up).

**Q18. Answer: B**  
Elasticity is the automatic, dynamic addition and removal of resources to match demand in real time. Scalability is the broader capability to add resources; elasticity is doing so automatically.

**Q19. Answer: C**  
Scalability is the general ability to increase or decrease resources, while elasticity refers to automatically adjusting them in response to demand. They are related but not identical, and neither is limited to one resource type.

**Q20. Answer: D**  
Predictability covers both performance predictability (consistent experience via autoscale/HA) and cost predictability (forecasting spend with tools like Cost Management and the Pricing Calculator).

**Q21. Answer: A**  
Governance is about enforcing standards and compliance (using tools such as Azure Policy and templates) across the environment. Manageability is about how you operate and deploy resources.

**Q22. Answer: B**  
Manageability covers management of the cloud (autoscale, monitoring, alerts, self-healing) and management through code (templates, CLI, APIs). It is about how efficiently you operate the environment.

**Q23. Answer: C**  
Economies of scale means the cost advantage gained from operating at very large volume, which providers pass on as lower prices. It is a core economic reason the cloud can be cost-effective.

**Q24. Answer: D**  
SaaS offers the most convenience and least management burden, but the least control, because the provider manages essentially everything except your data and settings. IaaS gives the most control but the most responsibility.

</details>
