# ❓ Quiz 4 — Storage

> 16 questions. Answer all, then check the **Answer Key** at the bottom. Aim for **85%+** before moving on. No peeking! 🙈

---

**Q1. Before you can store blobs, files, queues, or tables in Azure, what must you create first?** _(#ST-001)_

- A. A storage account
- B. A management group
- C. A network security group
- D. A virtual machine

**Q2. Which Azure Storage service is designed to store large amounts of unstructured object data such as images, videos, and backups?** _(#ST-002)_

- A. Azure Files
- B. Azure Blob Storage
- C. Azure Table Storage
- D. Azure Queue Storage

**Q3. Which service provides fully managed file shares that can be mounted by cloud or on-premises machines using SMB or NFS protocols?** _(#ST-003)_

- A. Azure Blob Storage
- B. Azure Queue Storage
- C. Azure Files
- D. Azure Disk Storage

**Q4. An application needs to decouple its components by passing messages asynchronously between them. Which storage service is designed for this?** _(#ST-004)_

- A. Azure Table Storage
- B. Azure Blob Storage
- C. Azure Disk Storage
- D. Azure Queue Storage

**Q5. Which Azure Storage service stores large amounts of structured, non-relational (NoSQL) key-value data?** _(#ST-005)_

- A. Azure Table Storage
- B. Azure Files
- C. Azure Blob Storage
- D. Azure Queue Storage

**Q6. Data must be retained for legal reasons for several years and is almost never accessed; retrieval can take hours. Which blob access tier is the most cost-effective?** _(#ST-006)_

- A. Hot
- B. Archive
- C. Cool
- D. Premium

**Q7. Which blob access tier is optimized for data that is accessed frequently, offering the lowest access cost but the highest storage cost?** _(#ST-007)_

- A. Archive
- B. Cool
- C. Hot
- D. Cold

**Q8. Which storage redundancy option keeps three copies of your data within a single datacenter in the primary region and is the lowest-cost choice?** _(#ST-008)_

- A. Zone-redundant storage (ZRS)
- B. Geo-redundant storage (GRS)
- C. Geo-zone-redundant storage (GZRS)
- D. Locally-redundant storage (LRS)

**Q9. You need your storage to survive the loss of an entire datacenter but you must keep all copies within a single region. Which redundancy option meets this?** _(#ST-009)_

- A. Zone-redundant storage (ZRS)
- B. Locally-redundant storage (LRS)
- C. Geo-redundant storage (GRS)
- D. Read-access geo-redundant storage (RA-GRS)

**Q10. Which redundancy option protects your data against a complete regional outage by copying it to a second, paired region?** _(#ST-010)_

- A. Locally-redundant storage (LRS)
- B. Geo-redundant storage (GRS)
- C. Zone-redundant storage (ZRS)
- D. Premium storage

**Q11. What does the 'RA' in RA-GRS (read-access geo-redundant storage) provide compared with standard GRS?** _(#ST-011)_

- A. A third copy in the primary region
- B. Automatic archiving of old blobs
- C. Read access to the data in the secondary region at any time
- D. A dedicated private network connection

**Q12. Which redundancy option combines protection against both a single-zone failure AND a full regional outage?** _(#ST-012)_

- A. Locally-redundant storage (LRS)
- B. Zone-redundant storage (ZRS)
- C. Geo-redundant storage (GRS)
- D. Geo-zone-redundant storage (GZRS)

**Q13. A company must move 500 TB of data to Azure but its internet connection would take months to upload that much. What is the most appropriate option?** _(#ST-013)_

- A. Azure Data Box (a physical appliance shipped to and from Microsoft)
- B. AzCopy over the existing internet connection
- C. Azure File Sync
- D. A VPN Gateway

**Q14. Which Azure service provides a central hub to discover, assess, and migrate on-premises servers, databases, and applications to Azure?** _(#ST-014)_

- A. Azure Monitor
- B. Azure Migrate
- C. Azure Advisor
- D. Azure Data Box

**Q15. Which command-line utility is designed to copy blobs and files to or from Azure Storage accounts?** _(#ST-015)_

- A. Azure Data Box
- B. Azure File Sync
- C. AzCopy
- D. Azure Bastion

**Q16. Which Azure Storage service provides block-level storage volumes (managed disks) that are attached to virtual machines like physical hard drives?** _(#ST-016)_

- A. Azure Blob Storage
- B. Azure Queue Storage
- C. Azure Table Storage
- D. Azure Disk Storage

---

<details>
<summary>🔑 <b>Click to reveal the Answer Key & explanations</b></summary>

**Q1. Answer: A**  
A storage account is the top-level container that provides a unique namespace for all your Azure Storage data services (blobs, files, queues, tables, disks). The others are unrelated to storing this data.

**Q2. Answer: B**  
Blob Storage holds unstructured object data like media and backups. Files provides file shares, Table stores NoSQL key-value data, and Queue stores messages.

**Q3. Answer: C**  
Azure Files offers managed SMB/NFS file shares that can be mounted like a network drive. Blob is object storage, Queue holds messages, and Disk provides VM-attached disks.

**Q4. Answer: D**  
Azure Queue Storage stores messages for asynchronous communication between application components, helping decouple them. Table is for NoSQL data, Blob for objects, and Disk for VM disks.

**Q5. Answer: A**  
Azure Table Storage is a NoSQL key-value store for structured, non-relational data. Files provides shares, Blob stores objects, and Queue stores messages.

**Q6. Answer: B**  
The Archive tier has the lowest storage cost for rarely accessed data (180+ days) but requires rehydration that can take hours before the data is readable. Hot and Cool are for more frequent access.

**Q7. Answer: C**  
The Hot tier is designed for frequently accessed data: lowest access cost but highest storage cost. Cool, Cold, and Archive progressively lower storage cost while raising access cost and latency.

**Q8. Answer: D**  
LRS stores three copies within one datacenter, making it the cheapest but least resilient option. ZRS spreads across zones, and GRS/GZRS add a second region for greater durability.

**Q9. Answer: A**  
ZRS replicates data across availability zones within one region, surviving a datacenter/zone failure while staying in-region. LRS is single-datacenter, and GRS/RA-GRS copy to a second region.

**Q10. Answer: B**  
GRS copies data to a paired secondary region (six total copies), protecting against a full regional outage. LRS and ZRS keep all copies within the primary region.

**Q11. Answer: C**  
RA (read-access) means you can read from the secondary region at any time, not only during a failover. Standard GRS keeps the secondary copy for recovery but does not allow read access to it under normal conditions.

**Q12. Answer: D**  
GZRS uses zone-redundant storage in the primary region plus a copy in a paired region, protecting against both zone and regional failures. GRS protects against regional but not intra-region zone loss, and ZRS protects only within one region.

**Q13. Answer: A**  
Azure Data Box is a physical appliance you load with data and ship to Microsoft, ideal for very large (TB-PB) offline transfers when network upload is impractical. AzCopy and VPN still depend on the slow internet link.

**Q14. Answer: B**  
Azure Migrate is the central hub for discovering, assessing, and migrating on-premises workloads to Azure. Monitor and Advisor are for telemetry and recommendations, while Data Box is specifically for bulk offline data transfer.

**Q15. Answer: C**  
AzCopy is a command-line tool for copying data to and from Azure Storage. Data Box is a physical appliance, File Sync synchronizes on-prem file servers with Azure Files, and Bastion provides secure VM access.

**Q16. Answer: D**  
Azure Disk Storage provides managed disks that act as hard drives for VMs (OS and data disks). Blob is object storage, Queue is messaging, and Table is NoSQL key-value storage.

</details>
