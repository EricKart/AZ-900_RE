# 🃏 AZ-900 Q&A Flashcards

> 124 quick recall cards built from the whole question bank. Cover the answer, quiz yourself, reveal.

## Cloud Concepts

<details><summary><b>A company replaces its on-premises servers with Azure virtual machines billed monthly by usage. In accounting terms, how does this change the company's spending?</b></summary>

**Answer:** It converts a capital expenditure into an operational expenditure

Buying servers is CapEx (upfront asset purchase). Paying monthly for cloud usage is OpEx (ongoing operational cost). Moving to the cloud shifts CapEx to OpEx; it does not eliminate OpEx or add hardware CapEx.
</details>

<details><summary><b>Which statement best describes the consumption-based (pay-as-you-go) pricing model of cloud computing?</b></summary>

**Answer:** You pay only for the resources you actually use and stop paying when you deprovision them

The consumption model means paying only for resources used, with no upfront hardware cost, and you stop paying when resources are turned off. Flat fees, pre-buying capacity, and buying for peak are the on-premises pattern the cloud avoids.
</details>

<details><summary><b>Under the shared responsibility model, which item remains the customer's responsibility no matter whether they use IaaS, PaaS, or SaaS?</b></summary>

**Answer:** The data and the identities/accounts that access it

Data and identity/account management are always the customer's responsibility across every cloud model. Physical datacenter, network hardware, and hosts/hypervisor are always the provider's responsibility.
</details>

<details><summary><b>Who is responsible for the physical security of the buildings that host Azure services?</b></summary>

**Answer:** Microsoft (the cloud provider), in all service models

Physical security of datacenters is always the cloud provider's responsibility regardless of IaaS/PaaS/SaaS. The service model only changes who manages the layers between physical and data.
</details>

<details><summary><b>An administrator needs complete control over the operating system, including installing custom drivers and choosing when to apply OS patches. Which cloud service type fits this requirement?</b></summary>

**Answer:** Infrastructure as a Service (IaaS)

IaaS (e.g., Azure Virtual Machines) gives the customer control of the OS, including patching and drivers. PaaS abstracts the OS away; SaaS provides only the finished application.
</details>

<details><summary><b>A development team wants to deploy a web application and its database without managing operating systems, patching, or the underlying servers. Which service type should they choose?</b></summary>

**Answer:** Platform as a Service (PaaS)

PaaS (e.g., Azure App Service, Azure SQL Database) lets developers deploy apps while Microsoft manages the OS, patching, and infrastructure. IaaS would still require the team to manage the OS.
</details>

<details><summary><b>Which of the following is an example of Software as a Service (SaaS)?</b></summary>

**Answer:** Microsoft 365 (Outlook, Word, Excel online)

Microsoft 365 is ready-to-use software delivered over the internet, the definition of SaaS. A VM is IaaS, App Service is PaaS, and a virtual network is an IaaS networking building block.
</details>

<details><summary><b>As you move from IaaS to PaaS to SaaS, how does the division of management responsibility change?</b></summary>

**Answer:** The provider manages progressively more of the stack

Moving IaaS to PaaS to SaaS shifts responsibility toward the provider, so the customer manages less each step. Data and identity, however, always remain the customer's.
</details>

<details><summary><b>Which characteristic is unique to the public cloud deployment model?</b></summary>

**Answer:** Resources are owned and operated by a third-party provider and shared across many customers over the internet

Public cloud uses multi-tenant infrastructure owned and run by a provider (like Azure) and delivered over the internet, with no CapEx for the customer. Exclusive single-tenant ownership describes private cloud.
</details>

<details><summary><b>An organization with strict regulatory requirements needs total control over its infrastructure and wants it dedicated to only their use. Which deployment model best fits?</b></summary>

**Answer:** Private cloud

A private cloud is dedicated to a single organization, offering maximum control and helping meet strict compliance needs, at the cost of higher CapEx and self-maintenance. Public cloud is shared/multi-tenant.
</details>

<details><summary><b>A business must keep sensitive customer records in its own datacenter for legal reasons but wants to run its public-facing website in Azure to handle traffic spikes. Which deployment model does this describe?</b></summary>

**Answer:** Hybrid cloud

Combining an on-premises/private environment with public cloud resources is the hybrid cloud model, allowing sensitive data to stay private while bursting scalable workloads to the public cloud.
</details>

<details><summary><b>A company deliberately runs workloads across both Microsoft Azure and Amazon Web Services to avoid depending on a single vendor. What is this approach called?</b></summary>

**Answer:** Multi-cloud

Using two or more public cloud providers is a multi-cloud strategy, often chosen to avoid vendor lock-in or use best-of-breed services. Hybrid specifically mixes private/on-prem with public cloud.
</details>

<details><summary><b>Which Azure capability helps manage and govern servers and Kubernetes clusters that run on-premises and in other clouds as if they were in Azure?</b></summary>

**Answer:** Azure Arc

Azure Arc extends Azure management and governance (Policy, RBAC, Monitor) to resources outside Azure, supporting hybrid and multi-cloud scenarios. The others are unrelated networking/management features.
</details>

<details><summary><b>Which cloud benefit is primarily concerned with keeping applications running with minimal downtime and is often expressed as a percentage in an SLA?</b></summary>

**Answer:** High availability

High availability focuses on minimizing downtime and keeping services accessible, and is commonly backed by SLAs such as 99.9%. Elasticity is about auto-scaling, not uptime guarantees.
</details>

<details><summary><b>A design goal states that the system must be able to recover from a component or datacenter failure and continue functioning. Which cloud benefit does this describe?</b></summary>

**Answer:** Reliability

Reliability is the ability to recover from failures and keep working, enabled by Azure's distributed global design. High availability (minimizing downtime) is related but specifically about uptime rather than failure recovery.
</details>

<details><summary><b>An application is slow, so the team increases the CPU and RAM on the existing virtual machine. What type of scaling is this?</b></summary>

**Answer:** Vertical scaling (scaling up)

Adding power (CPU/RAM) to an existing resource is vertical scaling, also called scaling up. Adding more instances would be horizontal scaling (scaling out).
</details>

<details><summary><b>To handle more concurrent users, an application adds additional identical virtual machine instances behind a load balancer. This is an example of:</b></summary>

**Answer:** Horizontal scaling (scaling out)

Adding more instances of a resource is horizontal scaling (scaling out). Increasing the size of a single instance would be vertical scaling (scaling up).
</details>

<details><summary><b>Which term best describes the cloud's ability to automatically add resources during a demand spike and remove them when demand drops, without manual intervention?</b></summary>

**Answer:** Elasticity

Elasticity is the automatic, dynamic addition and removal of resources to match demand in real time. Scalability is the broader capability to add resources; elasticity is doing so automatically.
</details>

<details><summary><b>What is the key difference between scalability and elasticity in cloud computing?</b></summary>

**Answer:** Scalability is the capability to add/remove resources; elasticity is doing so automatically to match demand

Scalability is the general ability to increase or decrease resources, while elasticity refers to automatically adjusting them in response to demand. They are related but not identical, and neither is limited to one resource type.
</details>

<details><summary><b>The cloud lets you forecast both future performance and future spend so there are no surprises. Which benefit does this describe?</b></summary>

**Answer:** Predictability

Predictability covers both performance predictability (consistent experience via autoscale/HA) and cost predictability (forecasting spend with tools like Cost Management and the Pricing Calculator).
</details>

<details><summary><b>Which cloud benefit refers to the ability to easily enforce corporate standards and regulatory compliance across all deployed resources?</b></summary>

**Answer:** Governance

Governance is about enforcing standards and compliance (using tools such as Azure Policy and templates) across the environment. Manageability is about how you operate and deploy resources.
</details>

<details><summary><b>Deploying resources repeatedly through templates and code, and automatically monitoring and self-healing them based on rules, are examples of which cloud benefit?</b></summary>

**Answer:** Manageability

Manageability covers management of the cloud (autoscale, monitoring, alerts, self-healing) and management through code (templates, CLI, APIs). It is about how efficiently you operate the environment.
</details>

<details><summary><b>Cloud providers can offer services at lower per-unit prices than most companies could achieve alone because they buy and operate hardware at massive volume. What is this principle called?</b></summary>

**Answer:** Economies of scale

Economies of scale means the cost advantage gained from operating at very large volume, which providers pass on as lower prices. It is a core economic reason the cloud can be cost-effective.
</details>

<details><summary><b>A team wants the maximum convenience and the least administrative overhead, accepting the least control over the underlying platform. Which service type matches this preference?</b></summary>

**Answer:** SaaS

SaaS offers the most convenience and least management burden, but the least control, because the provider manages essentially everything except your data and settings. IaaS gives the most control but the most responsibility.
</details>

---

## Azure Architecture Core

<details><summary><b>In Azure, what does the term 'region' refer to?</b></summary>

**Answer:** A geographical area containing one or more datacenters networked together

An Azure region is a geographical area that contains one or more datacenters connected with low-latency networking. A resource group is the logical billing/management container, and a rack is a physical datacenter component.
</details>

<details><summary><b>You must protect a workload against the failure of a single datacenter while keeping all data within one region. Which Azure feature should you use?</b></summary>

**Answer:** Availability zones

Availability zones are physically separate datacenters within one region, each with independent power, cooling, and networking, protecting against a single datacenter failure. Region pairs protect against a whole-region failure.
</details>

<details><summary><b>What is the primary purpose of an Azure region pair?</b></summary>

**Answer:** To provide disaster recovery by pairing a region with another region in the same geography, typically hundreds of miles apart

Region pairs link a region with another in the same geography (usually 300+ miles apart) for disaster recovery and prioritized recovery during broad outages. They are not about subnets, scaling, or subscriptions.
</details>

<details><summary><b>Availability zones protect against one type of failure and region pairs protect against another. Which pairing is correct?</b></summary>

**Answer:** Availability zones protect against datacenter failure; region pairs protect against region failure

Availability zones guard against a single datacenter failing within a region; region pairs guard against an entire region failing. This distinction is a very common exam point.
</details>

<details><summary><b>Which of the following are isolated, sovereign instances of Azure created for specific compliance or legal requirements?</b></summary>

**Answer:** Azure Government and Azure operated by 21Vianet (China)

Azure Government (US) and Azure operated by 21Vianet (China) are physically isolated sovereign clouds for compliance. The other options are not real region categories (Hot/Cool are storage tiers).
</details>

<details><summary><b>What best describes an Azure resource group?</b></summary>

**Answer:** A logical container that holds related Azure resources for management and lifecycle

A resource group is a logical container for related resources, used to manage them as a unit (including deletion). It is not physical, not the billing account (that is a subscription), and not a firewall.
</details>

<details><summary><b>Which statement about Azure resource groups is TRUE?</b></summary>

**Answer:** Deleting a resource group deletes all resources contained within it

Deleting a resource group deletes everything inside it. Resource groups cannot be nested, a resource belongs to exactly one resource group at a time, and resources can be moved between groups.
</details>

<details><summary><b>An organization wants to separate the billing and access boundaries between its Development and Production environments. Which Azure construct is designed for this?</b></summary>

**Answer:** Using two separate subscriptions

A subscription is a unit of billing and access management, so separate subscriptions cleanly divide billing and access for Dev vs Prod. Zones, locks, and NSGs do not provide a billing boundary.
</details>

<details><summary><b>A company has 20 Azure subscriptions and wants to apply a single governance policy to all of them at once. What should they use?</b></summary>

**Answer:** A management group containing all the subscriptions

Management groups sit above subscriptions and let you apply policy and RBAC across many subscriptions at once through inheritance. Resource groups cannot span subscriptions, and NSGs are network controls.
</details>

<details><summary><b>What is the correct top-to-bottom order of the Azure management hierarchy?</b></summary>

**Answer:** Management group > Subscription > Resource group > Resource

From broadest to narrowest: Management group > Subscription > Resource group > Resource. Policies and role assignments applied higher up are inherited by everything beneath.
</details>

<details><summary><b>An Azure Policy is assigned at the management group level. Which resources does it affect?</b></summary>

**Answer:** All subscriptions, resource groups, and resources beneath that management group, through inheritance

Governance settings applied at a management group are inherited downward by all subscriptions, resource groups, and resources under it. Management groups are not tied to a region.
</details>

<details><summary><b>Which statement correctly contrasts management groups and resource groups?</b></summary>

**Answer:** Management groups can be nested; resource groups cannot

Management groups can contain other management groups (nesting, up to six levels). Resource groups cannot be nested. This difference is frequently tested.
</details>

<details><summary><b>Which of the following is an example of an Azure resource?</b></summary>

**Answer:** A virtual machine

A resource is a single manageable service instance such as a virtual machine, storage account, or database. Subscriptions, management groups, and region pairs are organizational/geographic constructs, not resources.
</details>

<details><summary><b>Your users are concentrated in Tokyo and you want the lowest possible latency for them. What is the most important deployment decision?</b></summary>

**Answer:** Deploy resources to a region geographically close to the users

Latency is largely driven by physical distance, so choosing a region near your users (e.g., Japan East) minimizes it. Cost, management groups, and sovereign regions do not directly reduce user latency.
</details>

<details><summary><b>Which of the following Azure services is global and not tied to a specific region?</b></summary>

**Answer:** Microsoft Entra ID

Microsoft Entra ID (identity) is a global service. Virtual machines and managed disks are deployed to a specific region, and a resource group is created in a region for metadata (though it can hold resources from other regions).
</details>

<details><summary><b>A service that automatically replicates itself across multiple availability zones without you pinning it to a specific zone is described as:</b></summary>

**Answer:** Zone-redundant

Zone-redundant services spread automatically across zones. A zonal service is deployed to a single, specific zone that you choose. Region pairing and local redundancy are different concepts.
</details>

---

## Compute & Networking

<details><summary><b>Which Azure compute option provides an Infrastructure-as-a-Service virtualized computer where you control the operating system?</b></summary>

**Answer:** Azure Virtual Machines

Azure Virtual Machines are IaaS, giving you full control of the OS. Functions is serverless, App Service is PaaS web hosting, and Container Instances run containers without OS-level control.
</details>

<details><summary><b>A developer needs to run a small piece of code in response to an HTTP request or a timer, pay only while it executes, and have it scale to zero when idle. Which service fits best?</b></summary>

**Answer:** Azure Functions

Azure Functions is a serverless, event-driven service that runs code on triggers, bills per execution, and can scale to zero. VMs and always-on App Service keep running (and billing) when idle.
</details>

<details><summary><b>Which service is a fully managed platform specifically designed to host web applications, REST APIs, and mobile back ends without managing the underlying servers?</b></summary>

**Answer:** Azure App Service

Azure App Service is a PaaS offering for hosting web apps, APIs, and mobile backends with the platform managed for you. Blob Storage and Virtual Network are storage/networking services, and VMs require you to manage the OS.
</details>

<details><summary><b>An organization wants to deploy and orchestrate hundreds of containers using Kubernetes, with Azure managing the control plane. Which service should they choose?</b></summary>

**Answer:** Azure Kubernetes Service (AKS)

AKS is Azure's managed Kubernetes service for orchestrating containers at scale. Container Instances runs individual containers without full orchestration, and the others are unrelated compute options.
</details>

<details><summary><b>Which service lets you run a single container quickly in a serverless way, without setting up any orchestration?</b></summary>

**Answer:** Azure Container Instances (ACI)

Azure Container Instances runs individual containers fast and serverless with no orchestration to manage. AKS is for full orchestration, and Scale Sets manage groups of VMs.
</details>

<details><summary><b>Which service automatically increases or decreases the number of identical, load-balanced virtual machines based on demand?</b></summary>

**Answer:** Virtual Machine Scale Sets

Virtual Machine Scale Sets let you deploy and autoscale a group of identical, load-balanced VMs. Availability sets improve resiliency but do not autoscale, and Bastion provides secure RDP/SSH access.
</details>

<details><summary><b>A company wants employees to access a full Windows desktop and applications from any device over the internet, hosted in Azure. Which service provides this?</b></summary>

**Answer:** Azure Virtual Desktop

Azure Virtual Desktop provides desktop and application virtualization in the cloud, delivering Windows desktops to any device. The others host apps or code, not full remote desktops.
</details>

<details><summary><b>In Azure compute, 'scaling out' refers to which action?</b></summary>

**Answer:** Adding more VM instances to share the load

Scaling out (horizontal scaling) adds more instances. Increasing the size of an existing VM is scaling up (vertical scaling). Region moves and disk resizing are unrelated to the scale-out concept.
</details>

<details><summary><b>Compared with virtual machines, containers are generally:</b></summary>

**Answer:** Lightweight and fast to start, because they share the host operating system kernel

Containers share the host OS kernel, making them lightweight and quick to start compared to VMs, which each run a full guest OS. Containers run well in the cloud and can be orchestrated (for example with AKS).
</details>

<details><summary><b>Which Azure service is the fundamental building block for your private network, enabling resources like VMs to communicate securely with each other, the internet, and on-premises networks?</b></summary>

**Answer:** Azure Virtual Network (VNet)

A Virtual Network (VNet) is the core building block of private networking in Azure. Azure DNS provides name resolution, Monitor is for telemetry, and Policy is for governance.
</details>

<details><summary><b>An enterprise needs a private, dedicated connection from its datacenter to Azure that does NOT traverse the public internet. Which service should it use?</b></summary>

**Answer:** Azure ExpressRoute

ExpressRoute provides a private, dedicated connection to Azure that bypasses the public internet, offering higher reliability and consistent latency. A VPN Gateway also connects on-prem to Azure but goes over the public internet.
</details>

<details><summary><b>Which service creates an encrypted tunnel between an on-premises network and Azure over the public internet?</b></summary>

**Answer:** VPN Gateway

A VPN Gateway establishes an encrypted (IPsec) tunnel across the public internet between on-premises and Azure. ExpressRoute is private and does not use the internet; Bastion and NSGs serve other purposes.
</details>

<details><summary><b>Which statement correctly distinguishes ExpressRoute from a VPN Gateway connection?</b></summary>

**Answer:** ExpressRoute uses a private dedicated circuit; VPN Gateway uses an encrypted tunnel over the public internet

ExpressRoute is a private, dedicated circuit that bypasses the internet, while a VPN Gateway sends encrypted traffic over the public internet. Neither requires a shipped appliance (that is Azure Data Box).
</details>

<details><summary><b>Which Azure service hosts DNS domains and provides name resolution using Microsoft's infrastructure?</b></summary>

**Answer:** Azure DNS

Azure DNS hosts your DNS domains and resolves names using Azure's global infrastructure. ExpressRoute is connectivity, Load Balancer distributes traffic, and Firewall filters it.
</details>

<details><summary><b>Which Azure networking feature is used to allow or deny inbound and outbound traffic to resources based on rules such as source, destination, port, and protocol?</b></summary>

**Answer:** Network security group (NSG)

A network security group contains allow/deny rules that filter traffic to subnets or network interfaces. VNet peering connects networks, DNS resolves names, and availability sets improve VM resiliency.
</details>

<details><summary><b>You need two Azure virtual networks to communicate privately with each other using the Microsoft backbone. What should you configure?</b></summary>

**Answer:** VNet peering

VNet peering connects two virtual networks so they can communicate privately over Microsoft's backbone network. The other options are unrelated to inter-VNet connectivity.
</details>

<details><summary><b>Which capability groups virtual machines across fault domains and update domains within a datacenter to protect them from hardware failures and planned maintenance?</b></summary>

**Answer:** Availability set

An availability set distributes VMs across fault domains (hardware failure boundaries) and update domains (maintenance reboot groups) to keep some VMs running during failures or updates. It operates within a datacenter, unlike region pairs.
</details>

<details><summary><b>A team wants to run microservices in containers with automatic scaling but does NOT want to manage a Kubernetes cluster. Which service is the best fit?</b></summary>

**Answer:** Azure Container Apps

Azure Container Apps runs containerized microservices serverlessly with built-in scaling and without requiring you to manage Kubernetes. AKS would require managing the cluster, and the others are not container microservice platforms.
</details>

---

## Storage

<details><summary><b>Before you can store blobs, files, queues, or tables in Azure, what must you create first?</b></summary>

**Answer:** A storage account

A storage account is the top-level container that provides a unique namespace for all your Azure Storage data services (blobs, files, queues, tables, disks). The others are unrelated to storing this data.
</details>

<details><summary><b>Which Azure Storage service is designed to store large amounts of unstructured object data such as images, videos, and backups?</b></summary>

**Answer:** Azure Blob Storage

Blob Storage holds unstructured object data like media and backups. Files provides file shares, Table stores NoSQL key-value data, and Queue stores messages.
</details>

<details><summary><b>Which service provides fully managed file shares that can be mounted by cloud or on-premises machines using SMB or NFS protocols?</b></summary>

**Answer:** Azure Files

Azure Files offers managed SMB/NFS file shares that can be mounted like a network drive. Blob is object storage, Queue holds messages, and Disk provides VM-attached disks.
</details>

<details><summary><b>An application needs to decouple its components by passing messages asynchronously between them. Which storage service is designed for this?</b></summary>

**Answer:** Azure Queue Storage

Azure Queue Storage stores messages for asynchronous communication between application components, helping decouple them. Table is for NoSQL data, Blob for objects, and Disk for VM disks.
</details>

<details><summary><b>Which Azure Storage service stores large amounts of structured, non-relational (NoSQL) key-value data?</b></summary>

**Answer:** Azure Table Storage

Azure Table Storage is a NoSQL key-value store for structured, non-relational data. Files provides shares, Blob stores objects, and Queue stores messages.
</details>

<details><summary><b>Data must be retained for legal reasons for several years and is almost never accessed; retrieval can take hours. Which blob access tier is the most cost-effective?</b></summary>

**Answer:** Archive

The Archive tier has the lowest storage cost for rarely accessed data (180+ days) but requires rehydration that can take hours before the data is readable. Hot and Cool are for more frequent access.
</details>

<details><summary><b>Which blob access tier is optimized for data that is accessed frequently, offering the lowest access cost but the highest storage cost?</b></summary>

**Answer:** Hot

The Hot tier is designed for frequently accessed data: lowest access cost but highest storage cost. Cool, Cold, and Archive progressively lower storage cost while raising access cost and latency.
</details>

<details><summary><b>Which storage redundancy option keeps three copies of your data within a single datacenter in the primary region and is the lowest-cost choice?</b></summary>

**Answer:** Locally-redundant storage (LRS)

LRS stores three copies within one datacenter, making it the cheapest but least resilient option. ZRS spreads across zones, and GRS/GZRS add a second region for greater durability.
</details>

<details><summary><b>You need your storage to survive the loss of an entire datacenter but you must keep all copies within a single region. Which redundancy option meets this?</b></summary>

**Answer:** Zone-redundant storage (ZRS)

ZRS replicates data across availability zones within one region, surviving a datacenter/zone failure while staying in-region. LRS is single-datacenter, and GRS/RA-GRS copy to a second region.
</details>

<details><summary><b>Which redundancy option protects your data against a complete regional outage by copying it to a second, paired region?</b></summary>

**Answer:** Geo-redundant storage (GRS)

GRS copies data to a paired secondary region (six total copies), protecting against a full regional outage. LRS and ZRS keep all copies within the primary region.
</details>

<details><summary><b>What does the 'RA' in RA-GRS (read-access geo-redundant storage) provide compared with standard GRS?</b></summary>

**Answer:** Read access to the data in the secondary region at any time

RA (read-access) means you can read from the secondary region at any time, not only during a failover. Standard GRS keeps the secondary copy for recovery but does not allow read access to it under normal conditions.
</details>

<details><summary><b>Which redundancy option combines protection against both a single-zone failure AND a full regional outage?</b></summary>

**Answer:** Geo-zone-redundant storage (GZRS)

GZRS uses zone-redundant storage in the primary region plus a copy in a paired region, protecting against both zone and regional failures. GRS protects against regional but not intra-region zone loss, and ZRS protects only within one region.
</details>

<details><summary><b>A company must move 500 TB of data to Azure but its internet connection would take months to upload that much. What is the most appropriate option?</b></summary>

**Answer:** Azure Data Box (a physical appliance shipped to and from Microsoft)

Azure Data Box is a physical appliance you load with data and ship to Microsoft, ideal for very large (TB-PB) offline transfers when network upload is impractical. AzCopy and VPN still depend on the slow internet link.
</details>

<details><summary><b>Which Azure service provides a central hub to discover, assess, and migrate on-premises servers, databases, and applications to Azure?</b></summary>

**Answer:** Azure Migrate

Azure Migrate is the central hub for discovering, assessing, and migrating on-premises workloads to Azure. Monitor and Advisor are for telemetry and recommendations, while Data Box is specifically for bulk offline data transfer.
</details>

<details><summary><b>Which command-line utility is designed to copy blobs and files to or from Azure Storage accounts?</b></summary>

**Answer:** AzCopy

AzCopy is a command-line tool for copying data to and from Azure Storage. Data Box is a physical appliance, File Sync synchronizes on-prem file servers with Azure Files, and Bastion provides secure VM access.
</details>

<details><summary><b>Which Azure Storage service provides block-level storage volumes (managed disks) that are attached to virtual machines like physical hard drives?</b></summary>

**Answer:** Azure Disk Storage

Azure Disk Storage provides managed disks that act as hard drives for VMs (OS and data disks). Blob is object storage, Queue is messaging, and Table is NoSQL key-value storage.
</details>

---

## Identity & Security

<details><summary><b>Which Azure service is the cloud-based identity and access management service, formerly known as Azure Active Directory?</b></summary>

**Answer:** Microsoft Entra ID

Microsoft Entra ID (formerly Azure Active Directory) is Azure's cloud identity and access management service. Defender for Cloud is security posture, Policy is governance, and Monitor is telemetry.
</details>

<details><summary><b>In identity terms, the process of verifying WHO a user is (for example by validating a password) is called:</b></summary>

**Answer:** Authentication

Authentication verifies identity (who you are). Authorization determines what an authenticated user is allowed to do. They are distinct steps, with authentication happening first.
</details>

<details><summary><b>A user has already proven their identity. The system now decides which resources they may access and what actions they may perform. This step is called:</b></summary>

**Answer:** Authorization

Authorization determines what an authenticated user can do and access. Authentication (proving identity) happens first; encryption and MFA are separate security mechanisms.
</details>

<details><summary><b>Requiring a user to enter a password AND approve a prompt on their phone before signing in is an example of:</b></summary>

**Answer:** Multi-factor authentication (MFA)

MFA requires two or more different verification factors (something you know, have, or are), such as a password plus a phone approval. SSO reduces sign-ins; RBAC governs permissions.
</details>

<details><summary><b>Which set correctly lists the three categories of authentication factors used by multi-factor authentication?</b></summary>

**Answer:** Something you know, something you have, something you are

The three factor categories are knowledge (something you know, like a password), possession (something you have, like a phone), and inherence (something you are, like a fingerprint). A username/password pair is only one factor category (knowledge).
</details>

<details><summary><b>Which capability allows a user to authenticate once and then access many different applications without being prompted to sign in again for each one?</b></summary>

**Answer:** Single sign-on (SSO)

Single sign-on lets a user sign in once and reach multiple applications without re-entering credentials, improving both usability and security. MFA adds verification factors rather than reducing sign-in prompts.
</details>

<details><summary><b>Which Microsoft Entra feature can automatically require MFA or block a sign-in based on signals such as the user's location, device state, or detected risk?</b></summary>

**Answer:** Conditional Access

Conditional Access evaluates signals (user, location, device, risk, application) and enforces controls like requiring MFA or blocking access. Azure Policy governs resource configuration, not sign-in decisions.
</details>

<details><summary><b>Which Azure feature grants users only the permissions they need by assigning roles at a specific scope such as a subscription or resource group?</b></summary>

**Answer:** Role-based access control (RBAC)

RBAC assigns roles (sets of permissions) to users, groups, or apps at a scope, enforcing least privilege. MFA verifies identity, NSGs filter network traffic, and Blueprints package governed environments.
</details>

<details><summary><b>Which built-in RBAC role allows full management of resources but does NOT allow granting access to others?</b></summary>

**Answer:** Contributor

The Contributor role can fully manage resources but cannot assign roles (grant access). Owner can do both, Reader can only view, and User Access Administrator manages access but not the resources themselves.
</details>

<details><summary><b>Which security model is summarized by the principle 'never trust, always verify' and assumes breach by default?</b></summary>

**Answer:** Zero Trust

Zero Trust treats every request as though it originates from an untrusted network, verifying explicitly and assuming breach. Defense in depth is about layered controls, and the shared responsibility model divides duties between customer and provider.
</details>

<details><summary><b>Which of the following is one of the three guiding principles of the Zero Trust model?</b></summary>

**Answer:** Use least-privilege access

Zero Trust principles are: verify explicitly, use least-privilege access, and assume breach. Trusting internal traffic or granting unlimited access directly contradicts Zero Trust.
</details>

<details><summary><b>A security strategy uses multiple independent layers (physical, identity, network, application, data) so that if one layer is breached, others still protect the asset. What is this approach called?</b></summary>

**Answer:** Defense in depth

Defense in depth applies layered security controls so no single point of failure exposes the asset. Zero Trust is a related philosophy but is specifically about verifying every request rather than layering.
</details>

<details><summary><b>In the defense-in-depth layered model, which layer sits at the center as the ultimate asset to protect?</b></summary>

**Answer:** The data layer

Data is the innermost layer and the ultimate target attackers seek, so it sits at the center of the defense-in-depth model with all other layers protecting it. Physical is the outermost layer.
</details>

<details><summary><b>Which service assesses your security posture with a Secure Score and provides threat protection across Azure, on-premises, and other cloud providers?</b></summary>

**Answer:** Microsoft Defender for Cloud

Microsoft Defender for Cloud provides cloud security posture management (Secure Score) and workload protection across Azure, on-prem, and multicloud. Entra ID is identity, Advisor gives recommendations, and Blueprints package governed environments.
</details>

<details><summary><b>Your company wants external partner users to sign in with their own credentials and collaborate on shared resources. Which Microsoft Entra capability supports this?</b></summary>

**Answer:** Entra External ID / B2B collaboration

Microsoft Entra External ID (B2B collaboration) lets external guest users access resources using their own identities. The other options are unrelated to external identity collaboration.
</details>

<details><summary><b>An organization wants users to have a single identity that works both with on-premises Active Directory and Microsoft Entra ID. Which approach enables this?</b></summary>

**Answer:** Hybrid identity by synchronizing on-premises AD with Entra ID (for example, using Entra Connect)

Hybrid identity synchronizes on-premises Active Directory with Microsoft Entra ID (via Entra Connect) so users have one identity across both. Separate accounts, NSGs, and storage redundancy do not provide unified identity.
</details>

<details><summary><b>Which statement about Microsoft Entra ID versus on-premises Active Directory Domain Services (AD DS) is correct?</b></summary>

**Answer:** Entra ID is a cloud-based identity service, while AD DS is the traditional on-premises directory service

Microsoft Entra ID is a cloud-based, internet-scale identity service, whereas AD DS is the traditional on-premises directory. They are related but not the same product, and both manage identities in their respective environments.
</details>

<details><summary><b>Which of the following is an example of passwordless authentication supported by Microsoft Entra ID?</b></summary>

**Answer:** Signing in with Windows Hello, a FIDO2 security key, or the Microsoft Authenticator app

Passwordless methods include Windows Hello, FIDO2 keys, and the Microsoft Authenticator app, which replace passwords with more secure factors. Typing a password is, by definition, not passwordless.
</details>

---

## Cost & Governance

<details><summary><b>Which type of network traffic is typically charged in Azure?</b></summary>

**Answer:** Outbound data (egress) leaving an Azure region

Data egress (outbound, leaving a region) is generally billed, while ingress (inbound) is usually free. This is a common cost consideration when designing solutions.
</details>

<details><summary><b>Why can the same virtual machine size cost different amounts depending on where it is deployed?</b></summary>

**Answer:** Prices vary by region due to differing local costs such as power, labor, and taxes

Pricing varies by region because operating costs (power, labor, taxes, real estate) differ geographically. Region is therefore an important factor in cost optimization.
</details>

<details><summary><b>Which free tool lets you estimate the monthly cost of Azure services BEFORE you deploy them?</b></summary>

**Answer:** Azure Pricing Calculator

The Azure Pricing Calculator estimates the cost of a planned deployment before you build it. The TCO Calculator compares on-prem vs Azure, and Cost Management analyzes spend after deployment.
</details>

<details><summary><b>Which tool is designed to compare the cost of running workloads in your on-premises datacenter versus running them in Azure?</b></summary>

**Answer:** Total Cost of Ownership (TCO) Calculator

The TCO Calculator estimates the savings of moving from on-premises to Azure by comparing both. The Pricing Calculator estimates Azure-only costs, and Cost Management tracks actual spend.
</details>

<details><summary><b>After deploying resources, which service lets you analyze current spending and set budgets that trigger alerts when costs approach a threshold?</b></summary>

**Answer:** Microsoft Cost Management

Microsoft Cost Management analyzes and controls actual spend and supports budgets with alerts. The calculators only estimate costs beforehand and do not monitor live spending.
</details>

<details><summary><b>Which cost-saving option offers a significant discount in exchange for committing to use certain resources for a one- or three-year term?</b></summary>

**Answer:** Azure Reservations

Azure Reservations give discounts for committing to a 1- or 3-year term. Spot pricing also discounts but is for interruptible workloads that can be evicted, and pay-as-you-go has no commitment or discount.
</details>

<details><summary><b>A batch-processing job can tolerate being interrupted and restarted. Which purchasing option offers the deepest discount for such workloads?</b></summary>

**Answer:** Azure Spot Virtual Machines

Azure Spot VMs use spare capacity at deep discounts but can be evicted when Azure needs the capacity, making them ideal for interruptible workloads. Reservations suit steady workloads and Hybrid Benefit reuses licenses.
</details>

<details><summary><b>How can an organization categorize resources so that costs can be reported by department or project?</b></summary>

**Answer:** Apply resource tags (name/value pairs) to the resources

Resource tags are name/value metadata (for example, Department=Finance) that enable cost tracking and reporting by category. Zones, storage redundancy, and management groups do not categorize spend.
</details>

<details><summary><b>Which service lets you create and enforce rules so that only compliant resources can be created, for example allowing deployments only in approved regions?</b></summary>

**Answer:** Azure Policy

Azure Policy defines and enforces rules that audit or deny non-compliant resource configurations, such as restricting allowed regions. Resource locks prevent deletion/changes, and Monitor collects telemetry.
</details>

<details><summary><b>You want to make sure a critical production resource cannot be accidentally deleted, while still allowing it to be read and modified. Which lock type should you apply?</b></summary>

**Answer:** CanNotDelete lock

A CanNotDelete lock allows reading and modifying but prevents deletion. A ReadOnly lock would also block modifications, which is more restrictive than required here.
</details>

<details><summary><b>What is the effect of applying a ReadOnly resource lock?</b></summary>

**Answer:** Authorized users can view the resource but cannot modify or delete it

A ReadOnly lock permits viewing but blocks both modification and deletion. CanNotDelete is the less restrictive option that blocks deletion only.
</details>

<details><summary><b>Where can you obtain Microsoft's independent audit reports and compliance certifications (such as ISO and SOC) for Azure?</b></summary>

**Answer:** The Service Trust Portal

The Service Trust Portal is Microsoft's hub for compliance reports, audit documents, and certifications. Advisor gives recommendations, and the Pricing Calculator estimates costs.
</details>

<details><summary><b>Which service provides unified data governance, letting you discover, classify, and manage data across on-premises, multicloud, and SaaS sources?</b></summary>

**Answer:** Microsoft Purview

Microsoft Purview delivers unified data governance and classification across diverse data estates. Azure Policy governs resource configuration, not data classification, and Monitor handles telemetry.
</details>

<details><summary><b>Which pairing of governance tool to its purpose is correct?</b></summary>

**Answer:** Azure Policy enforces configuration/compliance rules; a resource lock prevents deletion or modification

Azure Policy governs how resources are configured and which are compliant, while resource locks protect specific resources from deletion/modification. RBAC controls who can act, and none of these estimate cost.
</details>

<details><summary><b>Which service lets you package artifacts such as role assignments, policies, and ARM templates into a repeatable, governed environment definition?</b></summary>

**Answer:** Azure Blueprints

Azure Blueprints bundle policies, RBAC assignments, resource groups, and templates into a repeatable environment for compliant deployments. The other services are unrelated to environment packaging.
</details>

<details><summary><b>Which cost-saving program lets you reuse existing on-premises Windows Server or SQL Server licenses to reduce the cost of running those workloads in Azure?</b></summary>

**Answer:** Azure Hybrid Benefit

Azure Hybrid Benefit lets you apply existing eligible licenses to lower Azure costs. Spot uses spare capacity, Reservations require term commitments, and Advisor gives recommendations.
</details>

---

## Tools & Monitoring

<details><summary><b>Which tool provides a web-based graphical interface for creating and managing Azure resources with customizable dashboards?</b></summary>

**Answer:** Azure portal

The Azure portal is the web-based GUI for managing Azure resources visually. The CLI and PowerShell are command-line tools, and ARM templates are declarative code files.
</details>

<details><summary><b>Which Azure feature lets you run Bash or PowerShell commands directly from a browser without installing anything locally?</b></summary>

**Answer:** Azure Cloud Shell

Azure Cloud Shell is a browser-based shell offering Bash or PowerShell with no local install and automatic authentication. Arc extends management to hybrid resources, and Bastion provides secure VM access.
</details>

<details><summary><b>Which two tools are cross-platform command-line options for managing Azure through scripts?</b></summary>

**Answer:** Azure CLI and Azure PowerShell

Azure CLI (az commands) and Azure PowerShell (Az module) are both command-line tools for scripting Azure management, and both run in Cloud Shell. The portal is graphical, and the other options are not command-line scripting tools.
</details>

<details><summary><b>Which approach uses declarative JSON files to deploy Azure resources consistently and repeatedly (Infrastructure as Code)?</b></summary>

**Answer:** ARM templates

ARM templates are declarative JSON files that define resources for repeatable, consistent deployments (Infrastructure as Code). Manual portal clicks are not repeatable code, and Advisor only gives recommendations.
</details>

<details><summary><b>Every request to create, update, or delete Azure resources, whether from the portal, CLI, or PowerShell, is processed by which underlying layer?</b></summary>

**Answer:** Azure Resource Manager (ARM)

Azure Resource Manager is the deployment and management layer that all requests pass through, providing consistency, RBAC, tags, and locks. Monitor is telemetry, Entra ID is identity, and Front Door is networking.
</details>

<details><summary><b>Which language is a simpler, more readable alternative to ARM JSON templates that compiles down to ARM for deployment?</b></summary>

**Answer:** Bicep

Bicep is a domain-specific language that offers cleaner syntax than ARM JSON and transpiles to ARM templates. KQL queries logs, and the others are unrelated to declarative Azure deployment.
</details>

<details><summary><b>Which service extends Azure management and governance (such as Azure Policy and RBAC) to servers and Kubernetes clusters running on-premises or in other clouds?</b></summary>

**Answer:** Azure Arc

Azure Arc projects non-Azure resources into Azure so you can manage and govern them with Azure tools. Cloud Shell is a browser shell, Blueprints package environments, and Bastion secures VM access.
</details>

<details><summary><b>Which service analyzes your deployed resources and provides personalized recommendations across cost, security, reliability, operational excellence, and performance?</b></summary>

**Answer:** Azure Advisor

Azure Advisor gives tailored best-practice recommendations across five categories. Service Health reports Azure platform issues, Monitor collects telemetry, and Policy enforces rules.
</details>

<details><summary><b>You want to know whether an active Azure outage or planned maintenance is affecting the specific services and regions your organization uses. Which service should you check?</b></summary>

**Answer:** Azure Service Health

Azure Service Health provides personalized information about Azure service issues, planned maintenance, and health advisories for the services and regions you use. Advisor is for optimization recommendations, not platform status.
</details>

<details><summary><b>Which service is the umbrella platform that collects, analyzes, and acts on metrics and logs from Azure and other environments, and can trigger alerts?</b></summary>

**Answer:** Azure Monitor

Azure Monitor is the comprehensive platform for collecting and analyzing telemetry (metrics and logs) and firing alerts. Advisor gives recommendations, Blueprints package environments, and DNS resolves names.
</details>

<details><summary><b>Which component of Azure Monitor is specifically used to monitor the availability, performance, and failures of a live web application (application performance monitoring)?</b></summary>

**Answer:** Application Insights

Application Insights provides application performance monitoring (APM) for live web apps, tracking availability, performance, and failures. Log Analytics is for querying logs, and the others are not APM tools.
</details>

<details><summary><b>Which component of Azure Monitor lets you write and run queries using Kusto Query Language (KQL) against collected log data?</b></summary>

**Answer:** Log Analytics

Log Analytics is the tool for querying collected log data with KQL. Application Insights focuses on application performance, and Advisor/Policy serve recommendations and governance.
</details>

<details><summary><b>What is the key difference between Azure Advisor and Azure Service Health?</b></summary>

**Answer:** Advisor recommends improvements to your resources; Service Health reports the status of Azure services affecting you

Azure Advisor recommends best-practice improvements to your resources, while Azure Service Health tells you about Azure platform issues and maintenance that affect you. They serve different purposes.
</details>

<details><summary><b>Which of the following Azure services is free to use (you pay only for the resources it acts upon)?</b></summary>

**Answer:** Azure Advisor

Azure Advisor is free to use. ExpressRoute, premium disks, and data egress all incur charges. Other free items include Azure Policy, Cost Management, resource groups, and management groups.
</details>

<details><summary><b>A team wants to automate the repeatable deployment of an identical environment across dev, test, and production. Which approach is most appropriate?</b></summary>

**Answer:** Use Infrastructure as Code with ARM templates or Bicep

Infrastructure as Code (ARM templates or Bicep) enables consistent, repeatable, automated deployments across environments. Manual portal steps and checklists are error-prone and not repeatable, and Service Health is unrelated.
</details>

<details><summary><b>You want to be automatically notified when a virtual machine's CPU usage stays above 90 percent for ten minutes. Which capability should you configure?</b></summary>

**Answer:** An Azure Monitor alert

Azure Monitor alerts notify you or trigger actions when a metric or log condition is met, such as sustained high CPU. Locks protect resources, NSGs filter traffic, and zones provide resiliency.
</details>

---
