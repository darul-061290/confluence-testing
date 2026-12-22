# [svn] Global - Tortoise SVN

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010305>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0010305 |
| Sys ID | a71bdd462f02435021feb86e8ea4e36f |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Workflow state | Published |
| Published | 2026-07-15T00:00:00 |
| Valid to | 2027-07-14T00:00:00 |
| Author | Rainier Dumalag |
| Views / uses | 82.0 / 1554.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Published |

*This page is a read-only copy. Edits belong on the original.*

**Global - Tortoise SVN**

<span id="escalation"></span><span id="categorization"></span>

| **Escalation** | | **Categorization** | |
| --- | --- | --- | --- |
| **L1** | **IT Service Desk**  **L1.5: ENG IS Support for other SVN related issues** | **Service** | **Engineering Design Infrastructure & HPC  Shared Services** (For Maxim SVN) |
| **L2** | **Regional Computing Devices if device related**  **Manufacturing NA for Wilmington SVN issues only    IT\_BRC** (For Maxim SVN) | **Service Offering** | **Subversion (SVN)  Subversion - Maxim** (For Maxim SVN) |

## Table of Contents

- [Purpose](#purpose)
- [Scope](#scope)
- [Troubleshooting Pathway / Process](#troubleshooting-pathway-process)
  - [Maxim Specific Access/issue related](#maxim-specific-access-issue-related)
  - [ADI Specific Access](#adi-specific-access)
  - [Obtain server Name and Repo](#obtain-server-name-and-repo)
  - [Set-up Instructions](#set-up-instructions)
  - [Wilmington Tortoise SVN issues](#wilmington-tortoise-svn-issues)
- [Validation](#validation)
- [FAQs](#faqs)
- [Escalation](#escalation)
  - - [L1](#l1)
    - [L1.5](#l1-5)
    - [L2](#l2)

# **Purpose**

This Knowledge Base Article (KBA) provides Service Desk agents and support teams with guidance for handling **Tortoise SVN** access requests, setup concerns, repository issues, and escalation procedures within ADI and Maxim environments.

---

# **Scope**

This guide covers:

- Tortoise SVN access requests
- Repository creation requests
- Existing repository access requests
- Repository access issues and troubleshooting
- SSH key configuration support
- ADI and Maxim SVN environments
- Wilmington SVN repository issues
- Escalation paths for Engineering and device-related concerns

---

# **Troubleshooting Pathway / Process**

## **Maxim Specific Access/issue related**

Login credentials: First.Lastname & computer password

Any request/issue access that starts with [https://svn.maxim-ic.com/ + <server name & repository>](https://svn.maxim-ic.com) will need to assign to **IT\_BRC**however the following process will need to be obtained prior to assigning ticket to L2. 

- **For requests to create a new repository and grant access:**
  - Provide the repository name
  - The type of file that will be uploaded on this repo
  - file size
  - Get Manager's approval for staff Engineer and below. Then attach it on the ticket.
  - List of users with details of repo and access level required

- **User's requesting access to existing repo:**
  - Provide the repository name
  - Get Manager's approval for staff Engineer and below. Then attach it on the ticket.
  - If the request is for more than 1 user, list out the name of users and specify the access level required.
  - In case the user doesn't know the repo details then provide reference user details to mimic the access.
  - Check if access already exists before raising a new request.

- **If user is reporting an issue accessing an existing repo:**
  - The users must attach a screenshot of the error.
  - Specify the exact repo/ full path: <https://svn.maxim-ic.com/svn/>
  - User details - ADI ID & Maxim ID
  - If the user is connecting from home, make sure they are connected to VPN.
  - Ensure the user is using the correct SVN URL path.
  - Tortoise SVN version should be the latest 1.14 or more.

- **For SSH Key Configuration Support:**
  - Ensure the user receives the auto-generated mail with keys and documents.
  - Ensure the user follows the steps outlined in the document.
  - Verify if the user inserted the URL path in Putty without any spaces.
  - Tortoise SVN version should be the latest 1.14 or more.

**Note:**

- If the user's title is STAFF ENGINEER or PRINCIPAL ENGINEER & SUPERVISOR/MANAGER, no approval is required. If the user's role is associate engineer, engineer, senior engineer, operator, technician 1-3, etc then this will require supervisor's approval. If none of the specified role above is listed as the user's role (ex: analyst, admin, etc) then seek manager's approval.
- SVN URL path: <https://svn.maxim-ic.com/svn/> should be like this.
- Any other issues related to SVN integration with other tools should be routed to BRC directly.
- Any slowness in SVN can be directly routed to BRC.

**Sample SVN repositories:**

- <https://svn.maxim-ic.com/svn/AFO_Test_Auto>
- <https://svn.maxim-ic.com/svn/catalyst/library_utilities>
- <https://svn.maxim-ic.com/svn/ltx_synchro>
- <https://svn.maxim-ic.com/svn/sz/library_utilities>
- <https://svn.maxim-ic.com/svn/tpc>
- <https://svn.maxim-ic.com/svn/ltx_mx>
- <https://svn.maxim-ic.com/svn/ets>
- <https://svn.maxim-ic.com/svn/flex>
- <https://svn.maxim-ic.com/svn/MPS_HV>
- <https://svn.maxim-ic.com/svn/tmt/library_utilities>
- <https://svn.maxim-ic.com/svn/tmt/library_system>
- <https://svn.maxim-ic.com/svn/kvd/library_utilities>
- <https://svn.maxim-ic.com/svn/kvd/library_system>
- <https://svn.maxim-ic.com/svn/ets/library_system>
- <https://svn.maxim-ic.com/svn/sandbox/MaxDataPush>
- <https://svn.maxim-ic.com/svn/sandbox/TTC-TMS>
- <https://svn.maxim-ic.com/svn/sandbox/MAXTTC>
- <https://svn.maxim-ic.com/svn/sandbox/WinRTYclient>
- <https://svn.maxim-ic.com/svn/sandbox/MMLU>
- <https://svn.maxim-ic.com/svn/sandbox/AllegroPath>

## 

## **ADI Specific Access**

## **Obtain server Name and Repo**

1. If the URL has a **DNS domain** that is associated with **Engineering R&D**: adsdesign, spd, adsiv, adbledesign or adbvdesign, create a ticket and assign to **L1.5 > ENG IS Support** group in Service Now

## **Set-up Instructions**

1. Follow the instructions in:  
   - <https://www.secad.analog.com/tek/version_control/setup/windows>
   - <https://www.secad.analog.com/tek/search/site/tortoise>

## **Wilmington Tortoise SVN issues**

*Navigation of a repository using repo browser freezes or time-out*

1. Obtain the SVN and Repo from user to make sure it is not Jira/Engineering Enablement related.
2. Create and assign the ticket to Manufacturing NA

**Common Error:**

![eb1b5186-Pasted-image.png](../../../../assets/337281255/eb1b5186-Pasted-image.png)

# **Validation**

Prior to escalation, verify:

<span id="validation-item"></span><span id="required"></span>

|  |  |
| --- | --- |
| **Validation Item** | **Required** |
| Repository URL collected | Yes |
| Repository name provided | Yes |
| Error screenshot collected | Yes (for incidents) |
| User identity verified | Yes |
| VPN connected (remote users) | Yes |
| Tortoise SVN version validated | Yes |
| Manager approval attached (if required) | Yes |
| Existing access checked | Yes |
| SSH key configuration reviewed | Yes |

---

# **FAQs**

Q1. What credentials should users use for Maxim SVN?

Answer:  
Users should use their:

First.Lastname

Computer Password

Q2. Which Tortoise SVN version should be used?

Answer:  
Use **Tortoise SVN 1.14 or later** whenever supporting Maxim repositories.

Q3. When is manager approval required?

Answer:  
Manager approval is required for:

- Associate Engineers
- Engineers
- Senior Engineers
- Operators
- Technicians
- Non-engineering roles

Approval is not required for Staff Engineers, Principal Engineers, Supervisors, and Managers.

Q4. What if the user does not know the repository details?

Answer:  
Request a reference user whose access can be copied or reviewed for comparison.

Q5. What should be done for SVN slowness issues?

Answer:  
Route the ticket directly to **IT\_BRC**.

Q6. What should be done for SVN integration issues with other tools?

Answer:  
Route directly to **IT\_BRC**.

Q7. What URL format should Maxim SVN repositories use?

Answer:

https://svn.maxim-ic.com/svn/<repository>

Example:

https://svn.maxim-ic.com/svn/AFO\_Test\_Auto

# Escalation

### L1

IT Service Desk

### L1.5

ENG IS Support

Use for:

- Engineering R&D SVN environments
- URLs under Engineering R&D domains
- Non-device-related SVN support issues

### L2

#### Regional Computing Devices

Use when:

- Device-related issues are identified

#### Manufacturing NA

Use when:

- Wilmington SVN repository browser freezing
- Wilmington-specific SVN incidents

#### IT\_BRC (Maxim SVN)

Use for:

- Maxim SVN access requests
- Repository creation requests
- Existing repository access requests
- SSH key support issues
- SVN slowness
- SVN integration issues
- Any request beginning with: <https://svn.maxim-ic.com/>
