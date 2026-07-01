# ❓ Quiz 2 — Azure Architecture Core

> 16 questions. Answer all, then check the **Answer Key** at the bottom. Aim for **85%+** before moving on. No peeking! 🙈

---

**Q1. In Azure, what does the term 'region' refer to?** _(#AC-001)_

- A. A geographical area containing one or more datacenters networked together
- B. A single physical server rack
- C. A logical container that groups related resources for billing
- D. A pair of virtual machines behind a load balancer

**Q2. You must protect a workload against the failure of a single datacenter while keeping all data within one region. Which Azure feature should you use?** _(#AC-002)_

- A. Region pairs
- B. Availability zones
- C. Management groups
- D. Resource locks

**Q3. What is the primary purpose of an Azure region pair?** _(#AC-003)_

- A. To reduce latency between two subnets in the same VNet
- B. To group multiple subscriptions for policy inheritance
- C. To provide disaster recovery by pairing a region with another region in the same geography, typically hundreds of miles apart
- D. To automatically scale virtual machines up and down

**Q4. Availability zones protect against one type of failure and region pairs protect against another. Which pairing is correct?** _(#AC-004)_

- A. Availability zones protect against region failure; region pairs protect against datacenter failure
- B. Both protect only against individual VM failure
- C. Both are used only to reduce cost
- D. Availability zones protect against datacenter failure; region pairs protect against region failure

**Q5. Which of the following are isolated, sovereign instances of Azure created for specific compliance or legal requirements?** _(#AC-005)_

- A. Azure Government and Azure operated by 21Vianet (China)
- B. Azure Hot and Azure Cool
- C. Azure East and Azure West
- D. Azure Free and Azure Paid

**Q6. What best describes an Azure resource group?** _(#AC-006)_

- A. A physical datacenter that hosts resources
- B. A logical container that holds related Azure resources for management and lifecycle
- C. A billing account for an entire organization
- D. A network firewall applied to a subnet

**Q7. Which statement about Azure resource groups is TRUE?** _(#AC-007)_

- A. A resource group can be nested inside another resource group
- B. A single resource can belong to multiple resource groups at once
- C. Deleting a resource group deletes all resources contained within it
- D. Resources cannot be moved between resource groups

**Q8. An organization wants to separate the billing and access boundaries between its Development and Production environments. Which Azure construct is designed for this?** _(#AC-008)_

- A. Using two availability zones
- B. Using two resource locks
- C. Using two network security groups
- D. Using two separate subscriptions

**Q9. A company has 20 Azure subscriptions and wants to apply a single governance policy to all of them at once. What should they use?** _(#AC-009)_

- A. A management group containing all the subscriptions
- B. A resource group spanning all subscriptions
- C. A network security group
- D. A separate policy pasted into each subscription manually

**Q10. What is the correct top-to-bottom order of the Azure management hierarchy?** _(#AC-010)_

- A. Subscription > Management group > Resource group > Resource
- B. Management group > Subscription > Resource group > Resource
- C. Resource group > Subscription > Management group > Resource
- D. Management group > Resource group > Subscription > Resource

**Q11. An Azure Policy is assigned at the management group level. Which resources does it affect?** _(#AC-011)_

- A. Only resources created after the policy, in that management group only
- B. Only the management group object itself
- C. All subscriptions, resource groups, and resources beneath that management group, through inheritance
- D. Only resources in the same region as the management group

**Q12. Which statement correctly contrasts management groups and resource groups?** _(#AC-012)_

- A. Both can be nested within themselves
- B. Neither can be nested
- C. Resource groups can be nested; management groups cannot
- D. Management groups can be nested; resource groups cannot

**Q13. Which of the following is an example of an Azure resource?** _(#AC-013)_

- A. A virtual machine
- B. A subscription
- C. A management group
- D. A region pair

**Q14. Your users are concentrated in Tokyo and you want the lowest possible latency for them. What is the most important deployment decision?** _(#AC-014)_

- A. Deploy to the cheapest region regardless of location
- B. Deploy resources to a region geographically close to the users
- C. Deploy to as many management groups as possible
- D. Deploy only to a sovereign region

**Q15. Which of the following Azure services is global and not tied to a specific region?** _(#AC-015)_

- A. An Azure virtual machine
- B. A managed disk
- C. Microsoft Entra ID
- D. A resource group

**Q16. A service that automatically replicates itself across multiple availability zones without you pinning it to a specific zone is described as:** _(#AC-016)_

- A. Zonal
- B. Regionally paired
- C. Locally redundant
- D. Zone-redundant

---

<details>
<summary>🔑 <b>Click to reveal the Answer Key & explanations</b></summary>

**Q1. Answer: A**  
An Azure region is a geographical area that contains one or more datacenters connected with low-latency networking. A resource group is the logical billing/management container, and a rack is a physical datacenter component.

**Q2. Answer: B**  
Availability zones are physically separate datacenters within one region, each with independent power, cooling, and networking, protecting against a single datacenter failure. Region pairs protect against a whole-region failure.

**Q3. Answer: C**  
Region pairs link a region with another in the same geography (usually 300+ miles apart) for disaster recovery and prioritized recovery during broad outages. They are not about subnets, scaling, or subscriptions.

**Q4. Answer: D**  
Availability zones guard against a single datacenter failing within a region; region pairs guard against an entire region failing. This distinction is a very common exam point.

**Q5. Answer: A**  
Azure Government (US) and Azure operated by 21Vianet (China) are physically isolated sovereign clouds for compliance. The other options are not real region categories (Hot/Cool are storage tiers).

**Q6. Answer: B**  
A resource group is a logical container for related resources, used to manage them as a unit (including deletion). It is not physical, not the billing account (that is a subscription), and not a firewall.

**Q7. Answer: C**  
Deleting a resource group deletes everything inside it. Resource groups cannot be nested, a resource belongs to exactly one resource group at a time, and resources can be moved between groups.

**Q8. Answer: D**  
A subscription is a unit of billing and access management, so separate subscriptions cleanly divide billing and access for Dev vs Prod. Zones, locks, and NSGs do not provide a billing boundary.

**Q9. Answer: A**  
Management groups sit above subscriptions and let you apply policy and RBAC across many subscriptions at once through inheritance. Resource groups cannot span subscriptions, and NSGs are network controls.

**Q10. Answer: B**  
From broadest to narrowest: Management group > Subscription > Resource group > Resource. Policies and role assignments applied higher up are inherited by everything beneath.

**Q11. Answer: C**  
Governance settings applied at a management group are inherited downward by all subscriptions, resource groups, and resources under it. Management groups are not tied to a region.

**Q12. Answer: D**  
Management groups can contain other management groups (nesting, up to six levels). Resource groups cannot be nested. This difference is frequently tested.

**Q13. Answer: A**  
A resource is a single manageable service instance such as a virtual machine, storage account, or database. Subscriptions, management groups, and region pairs are organizational/geographic constructs, not resources.

**Q14. Answer: B**  
Latency is largely driven by physical distance, so choosing a region near your users (e.g., Japan East) minimizes it. Cost, management groups, and sovereign regions do not directly reduce user latency.

**Q15. Answer: C**  
Microsoft Entra ID (identity) is a global service. Virtual machines and managed disks are deployed to a specific region, and a resource group is created in a region for metadata (though it can hold resources from other regions).

**Q16. Answer: D**  
Zone-redundant services spread automatically across zones. A zonal service is deployed to a single, specific zone that you choose. Region pairing and local redundancy are different concepts.

</details>
