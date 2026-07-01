# ❓ Quiz 5 — Identity & Security

> 18 questions. Answer all, then check the **Answer Key** at the bottom. Aim for **85%+** before moving on. No peeking! 🙈

---

**Q1. Which Azure service is the cloud-based identity and access management service, formerly known as Azure Active Directory?** _(#IS-001)_

- A. Microsoft Defender for Cloud
- B. Azure Policy
- C. Microsoft Entra ID
- D. Azure Monitor

**Q2. In identity terms, the process of verifying WHO a user is (for example by validating a password) is called:** _(#IS-002)_

- A. Authorization
- B. Accounting
- C. Federation
- D. Authentication

**Q3. A user has already proven their identity. The system now decides which resources they may access and what actions they may perform. This step is called:** _(#IS-003)_

- A. Authorization
- B. Authentication
- C. Encryption
- D. Multi-factor authentication

**Q4. Requiring a user to enter a password AND approve a prompt on their phone before signing in is an example of:** _(#IS-004)_

- A. Single sign-on (SSO)
- B. Multi-factor authentication (MFA)
- C. Role-based access control (RBAC)
- D. Conditional Access only

**Q5. Which set correctly lists the three categories of authentication factors used by multi-factor authentication?** _(#IS-005)_

- A. Something you buy, something you rent, something you lease
- B. A username, a password, and an email address
- C. Something you know, something you have, something you are
- D. Read access, write access, and delete access

**Q6. Which capability allows a user to authenticate once and then access many different applications without being prompted to sign in again for each one?** _(#IS-006)_

- A. Multi-factor authentication
- B. Resource locking
- C. Defense in depth
- D. Single sign-on (SSO)

**Q7. Which Microsoft Entra feature can automatically require MFA or block a sign-in based on signals such as the user's location, device state, or detected risk?** _(#IS-007)_

- A. Conditional Access
- B. Azure Policy
- C. Resource locks
- D. Availability zones

**Q8. Which Azure feature grants users only the permissions they need by assigning roles at a specific scope such as a subscription or resource group?** _(#IS-008)_

- A. Multi-factor authentication
- B. Role-based access control (RBAC)
- C. Network security groups
- D. Azure Blueprints

**Q9. Which built-in RBAC role allows full management of resources but does NOT allow granting access to others?** _(#IS-009)_

- A. Reader
- B. Owner
- C. Contributor
- D. User Access Administrator

**Q10. Which security model is summarized by the principle 'never trust, always verify' and assumes breach by default?** _(#IS-010)_

- A. Perimeter security
- B. Defense in depth
- C. Shared responsibility
- D. Zero Trust

**Q11. Which of the following is one of the three guiding principles of the Zero Trust model?** _(#IS-011)_

- A. Use least-privilege access
- B. Trust all traffic inside the corporate network
- C. Disable multi-factor authentication for convenience
- D. Allow unlimited access after the first sign-in

**Q12. A security strategy uses multiple independent layers (physical, identity, network, application, data) so that if one layer is breached, others still protect the asset. What is this approach called?** _(#IS-012)_

- A. Zero Trust
- B. Defense in depth
- C. Single sign-on
- D. Consumption model

**Q13. In the defense-in-depth layered model, which layer sits at the center as the ultimate asset to protect?** _(#IS-013)_

- A. The perimeter layer
- B. The physical layer
- C. The data layer
- D. The network layer

**Q14. Which service assesses your security posture with a Secure Score and provides threat protection across Azure, on-premises, and other cloud providers?** _(#IS-014)_

- A. Microsoft Entra ID
- B. Azure Advisor
- C. Azure Blueprints
- D. Microsoft Defender for Cloud

**Q15. Your company wants external partner users to sign in with their own credentials and collaborate on shared resources. Which Microsoft Entra capability supports this?** _(#IS-015)_

- A. Entra External ID / B2B collaboration
- B. Resource locks
- C. Availability zones
- D. Azure Data Box

**Q16. An organization wants users to have a single identity that works both with on-premises Active Directory and Microsoft Entra ID. Which approach enables this?** _(#IS-016)_

- A. Creating completely separate accounts in each system with different passwords
- B. Hybrid identity by synchronizing on-premises AD with Entra ID (for example, using Entra Connect)
- C. Using a network security group
- D. Enabling geo-redundant storage

**Q17. Which statement about Microsoft Entra ID versus on-premises Active Directory Domain Services (AD DS) is correct?** _(#IS-017)_

- A. They are identical products with different names
- B. AD DS is cloud-based and Entra ID is on-premises
- C. Entra ID is a cloud-based identity service, while AD DS is the traditional on-premises directory service
- D. Neither can manage user identities

**Q18. Which of the following is an example of passwordless authentication supported by Microsoft Entra ID?** _(#IS-018)_

- A. Typing a username and password
- B. Emailing the password to yourself
- C. Writing the password on a sticky note
- D. Signing in with Windows Hello, a FIDO2 security key, or the Microsoft Authenticator app

---

<details>
<summary>🔑 <b>Click to reveal the Answer Key & explanations</b></summary>

**Q1. Answer: C**  
Microsoft Entra ID (formerly Azure Active Directory) is Azure's cloud identity and access management service. Defender for Cloud is security posture, Policy is governance, and Monitor is telemetry.

**Q2. Answer: D**  
Authentication verifies identity (who you are). Authorization determines what an authenticated user is allowed to do. They are distinct steps, with authentication happening first.

**Q3. Answer: A**  
Authorization determines what an authenticated user can do and access. Authentication (proving identity) happens first; encryption and MFA are separate security mechanisms.

**Q4. Answer: B**  
MFA requires two or more different verification factors (something you know, have, or are), such as a password plus a phone approval. SSO reduces sign-ins; RBAC governs permissions.

**Q5. Answer: C**  
The three factor categories are knowledge (something you know, like a password), possession (something you have, like a phone), and inherence (something you are, like a fingerprint). A username/password pair is only one factor category (knowledge).

**Q6. Answer: D**  
Single sign-on lets a user sign in once and reach multiple applications without re-entering credentials, improving both usability and security. MFA adds verification factors rather than reducing sign-in prompts.

**Q7. Answer: A**  
Conditional Access evaluates signals (user, location, device, risk, application) and enforces controls like requiring MFA or blocking access. Azure Policy governs resource configuration, not sign-in decisions.

**Q8. Answer: B**  
RBAC assigns roles (sets of permissions) to users, groups, or apps at a scope, enforcing least privilege. MFA verifies identity, NSGs filter network traffic, and Blueprints package governed environments.

**Q9. Answer: C**  
The Contributor role can fully manage resources but cannot assign roles (grant access). Owner can do both, Reader can only view, and User Access Administrator manages access but not the resources themselves.

**Q10. Answer: D**  
Zero Trust treats every request as though it originates from an untrusted network, verifying explicitly and assuming breach. Defense in depth is about layered controls, and the shared responsibility model divides duties between customer and provider.

**Q11. Answer: A**  
Zero Trust principles are: verify explicitly, use least-privilege access, and assume breach. Trusting internal traffic or granting unlimited access directly contradicts Zero Trust.

**Q12. Answer: B**  
Defense in depth applies layered security controls so no single point of failure exposes the asset. Zero Trust is a related philosophy but is specifically about verifying every request rather than layering.

**Q13. Answer: C**  
Data is the innermost layer and the ultimate target attackers seek, so it sits at the center of the defense-in-depth model with all other layers protecting it. Physical is the outermost layer.

**Q14. Answer: D**  
Microsoft Defender for Cloud provides cloud security posture management (Secure Score) and workload protection across Azure, on-prem, and multicloud. Entra ID is identity, Advisor gives recommendations, and Blueprints package governed environments.

**Q15. Answer: A**  
Microsoft Entra External ID (B2B collaboration) lets external guest users access resources using their own identities. The other options are unrelated to external identity collaboration.

**Q16. Answer: B**  
Hybrid identity synchronizes on-premises Active Directory with Microsoft Entra ID (via Entra Connect) so users have one identity across both. Separate accounts, NSGs, and storage redundancy do not provide unified identity.

**Q17. Answer: C**  
Microsoft Entra ID is a cloud-based, internet-scale identity service, whereas AD DS is the traditional on-premises directory. They are related but not the same product, and both manage identities in their respective environments.

**Q18. Answer: D**  
Passwordless methods include Windows Hello, FIDO2 keys, and the Microsoft Authenticator app, which replace passwords with more secure factors. Typing a password is, by definition, not passwordless.

</details>
