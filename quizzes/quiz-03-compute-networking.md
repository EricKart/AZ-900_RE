# ❓ Quiz 3 — Compute & Networking

> 18 questions. Answer all, then check the **Answer Key** at the bottom. Aim for **85%+** before moving on. No peeking! 🙈

---

**Q1. Which Azure compute option provides an Infrastructure-as-a-Service virtualized computer where you control the operating system?** _(#CN-001)_

- A. Azure Virtual Machines
- B. Azure Functions
- C. Azure App Service
- D. Azure Container Instances

**Q2. A developer needs to run a small piece of code in response to an HTTP request or a timer, pay only while it executes, and have it scale to zero when idle. Which service fits best?** _(#CN-002)_

- A. Azure Virtual Machines
- B. Azure Functions
- C. Azure App Service (always-on plan)
- D. Azure Kubernetes Service

**Q3. Which service is a fully managed platform specifically designed to host web applications, REST APIs, and mobile back ends without managing the underlying servers?** _(#CN-003)_

- A. Azure Virtual Machines
- B. Azure Blob Storage
- C. Azure App Service
- D. Azure Virtual Network

**Q4. An organization wants to deploy and orchestrate hundreds of containers using Kubernetes, with Azure managing the control plane. Which service should they choose?** _(#CN-004)_

- A. Azure Container Instances
- B. Azure Functions
- C. Azure Virtual Desktop
- D. Azure Kubernetes Service (AKS)

**Q5. Which service lets you run a single container quickly in a serverless way, without setting up any orchestration?** _(#CN-005)_

- A. Azure Container Instances (ACI)
- B. Azure Kubernetes Service
- C. Azure App Service
- D. Azure Virtual Machine Scale Sets

**Q6. Which service automatically increases or decreases the number of identical, load-balanced virtual machines based on demand?** _(#CN-006)_

- A. Availability sets
- B. Virtual Machine Scale Sets
- C. Azure Functions
- D. Azure Bastion

**Q7. A company wants employees to access a full Windows desktop and applications from any device over the internet, hosted in Azure. Which service provides this?** _(#CN-007)_

- A. Azure App Service
- B. Azure Functions
- C. Azure Virtual Desktop
- D. Azure Container Apps

**Q8. In Azure compute, 'scaling out' refers to which action?** _(#CN-008)_

- A. Increasing the CPU and memory of an existing VM
- B. Moving a VM to a different region
- C. Reducing the size of a managed disk
- D. Adding more VM instances to share the load

**Q9. Compared with virtual machines, containers are generally:** _(#CN-009)_

- A. Lightweight and fast to start, because they share the host operating system kernel
- B. Heavier, because each container includes a full guest operating system
- C. Only able to run on physical hardware, never in the cloud
- D. Incapable of being orchestrated at scale

**Q10. Which Azure service is the fundamental building block for your private network, enabling resources like VMs to communicate securely with each other, the internet, and on-premises networks?** _(#CN-010)_

- A. Azure DNS
- B. Azure Virtual Network (VNet)
- C. Azure Monitor
- D. Azure Policy

**Q11. An enterprise needs a private, dedicated connection from its datacenter to Azure that does NOT traverse the public internet. Which service should it use?** _(#CN-011)_

- A. VPN Gateway
- B. Azure DNS
- C. Azure ExpressRoute
- D. Azure Front Door

**Q12. Which service creates an encrypted tunnel between an on-premises network and Azure over the public internet?** _(#CN-012)_

- A. Azure ExpressRoute
- B. Azure Bastion
- C. Network security group
- D. VPN Gateway

**Q13. Which statement correctly distinguishes ExpressRoute from a VPN Gateway connection?** _(#CN-013)_

- A. ExpressRoute uses a private dedicated circuit; VPN Gateway uses an encrypted tunnel over the public internet
- B. ExpressRoute uses the public internet; VPN Gateway uses a private circuit
- C. Both send traffic over the public internet with no encryption
- D. Both require a physical appliance shipped from Microsoft

**Q14. Which Azure service hosts DNS domains and provides name resolution using Microsoft's infrastructure?** _(#CN-014)_

- A. Azure ExpressRoute
- B. Azure DNS
- C. Azure Load Balancer
- D. Azure Firewall

**Q15. Which Azure networking feature is used to allow or deny inbound and outbound traffic to resources based on rules such as source, destination, port, and protocol?** _(#CN-015)_

- A. Azure DNS
- B. VNet peering
- C. Network security group (NSG)
- D. Availability set

**Q16. You need two Azure virtual networks to communicate privately with each other using the Microsoft backbone. What should you configure?** _(#CN-016)_

- A. A resource lock
- B. An availability zone
- C. A storage account
- D. VNet peering

**Q17. Which capability groups virtual machines across fault domains and update domains within a datacenter to protect them from hardware failures and planned maintenance?** _(#CN-017)_

- A. Availability set
- B. Region pair
- C. Resource group
- D. Content delivery network

**Q18. A team wants to run microservices in containers with automatic scaling but does NOT want to manage a Kubernetes cluster. Which service is the best fit?** _(#CN-018)_

- A. Azure Kubernetes Service
- B. Azure Container Apps
- C. Azure Virtual Machines
- D. Azure Blob Storage

---

<details>
<summary>🔑 <b>Click to reveal the Answer Key & explanations</b></summary>

**Q1. Answer: A**  
Azure Virtual Machines are IaaS, giving you full control of the OS. Functions is serverless, App Service is PaaS web hosting, and Container Instances run containers without OS-level control.

**Q2. Answer: B**  
Azure Functions is a serverless, event-driven service that runs code on triggers, bills per execution, and can scale to zero. VMs and always-on App Service keep running (and billing) when idle.

**Q3. Answer: C**  
Azure App Service is a PaaS offering for hosting web apps, APIs, and mobile backends with the platform managed for you. Blob Storage and Virtual Network are storage/networking services, and VMs require you to manage the OS.

**Q4. Answer: D**  
AKS is Azure's managed Kubernetes service for orchestrating containers at scale. Container Instances runs individual containers without full orchestration, and the others are unrelated compute options.

**Q5. Answer: A**  
Azure Container Instances runs individual containers fast and serverless with no orchestration to manage. AKS is for full orchestration, and Scale Sets manage groups of VMs.

**Q6. Answer: B**  
Virtual Machine Scale Sets let you deploy and autoscale a group of identical, load-balanced VMs. Availability sets improve resiliency but do not autoscale, and Bastion provides secure RDP/SSH access.

**Q7. Answer: C**  
Azure Virtual Desktop provides desktop and application virtualization in the cloud, delivering Windows desktops to any device. The others host apps or code, not full remote desktops.

**Q8. Answer: D**  
Scaling out (horizontal scaling) adds more instances. Increasing the size of an existing VM is scaling up (vertical scaling). Region moves and disk resizing are unrelated to the scale-out concept.

**Q9. Answer: A**  
Containers share the host OS kernel, making them lightweight and quick to start compared to VMs, which each run a full guest OS. Containers run well in the cloud and can be orchestrated (for example with AKS).

**Q10. Answer: B**  
A Virtual Network (VNet) is the core building block of private networking in Azure. Azure DNS provides name resolution, Monitor is for telemetry, and Policy is for governance.

**Q11. Answer: C**  
ExpressRoute provides a private, dedicated connection to Azure that bypasses the public internet, offering higher reliability and consistent latency. A VPN Gateway also connects on-prem to Azure but goes over the public internet.

**Q12. Answer: D**  
A VPN Gateway establishes an encrypted (IPsec) tunnel across the public internet between on-premises and Azure. ExpressRoute is private and does not use the internet; Bastion and NSGs serve other purposes.

**Q13. Answer: A**  
ExpressRoute is a private, dedicated circuit that bypasses the internet, while a VPN Gateway sends encrypted traffic over the public internet. Neither requires a shipped appliance (that is Azure Data Box).

**Q14. Answer: B**  
Azure DNS hosts your DNS domains and resolves names using Azure's global infrastructure. ExpressRoute is connectivity, Load Balancer distributes traffic, and Firewall filters it.

**Q15. Answer: C**  
A network security group contains allow/deny rules that filter traffic to subnets or network interfaces. VNet peering connects networks, DNS resolves names, and availability sets improve VM resiliency.

**Q16. Answer: D**  
VNet peering connects two virtual networks so they can communicate privately over Microsoft's backbone network. The other options are unrelated to inter-VNet connectivity.

**Q17. Answer: A**  
An availability set distributes VMs across fault domains (hardware failure boundaries) and update domains (maintenance reboot groups) to keep some VMs running during failures or updates. It operates within a datacenter, unlike region pairs.

**Q18. Answer: B**  
Azure Container Apps runs containerized microservices serverlessly with built-in scaling and without requiring you to manage Kubernetes. AKS would require managing the cluster, and the others are not container microservice platforms.

</details>
