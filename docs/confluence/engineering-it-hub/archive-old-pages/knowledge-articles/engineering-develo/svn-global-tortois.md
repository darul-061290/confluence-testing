# [svn] Global - Tortoise SVN

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010305">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010305</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0010305</td></tr><tr><th>Sys ID</th><td>a71bdd462f02435021feb86e8ea4e36f</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Engineering Development Environment</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-07-15T00:00:00</td></tr><tr><th>Valid to</th><td>2027-07-14T00:00:00</td></tr><tr><th>Author</th><td>Rainier Dumalag</td></tr><tr><th>Views / uses</th><td>82.0 / 1554.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Engineering Development Environment, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Global - Tortoise SVN**

<span id="escalation"></span><span id="categorization"></span>

<table border="1" style="height: 458.703px;width: 100.0%;border-collapse: collapse;margin-left: auto;margin-right: auto;"><thead><tr style="text-align: center;height: 26.1406px;"><td colspan="2" style="background-color: rgb(255,255,255);height: 26.1406px;width: 46.6991%;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Escalation</strong><strong><br/></strong></span></td><td colspan="2" style="background-color: rgb(255,255,255);height: 26.1406px;width: 53.3231%;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Categorization</strong><strong><br/></strong></span></td></tr></thead><tbody><tr style="height: 115.562px;"><td style="width: 13.3584%;text-align: center;height: 115.562px;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>L1</strong><strong><br/></strong></span></td><td style="width: 33.3407%;text-align: center;height: 115.562px;">
<p><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>IT Service Desk</strong></span></p>
<p><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong> </strong><br/><strong>L1.5: ENG IS Support for other SVN related issues</strong></span></p>
</td><td style="text-align: center;width: 19.9824%;height: 115.562px;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Service</strong><strong><br/></strong></span></td><td style="width: 33.3407%;text-align: center;height: 115.562px;">
<p><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Engineering Design Infrastructure &amp; HPC<br/><br/>Shared Services </strong>(For Maxim SVN)<strong><br/></strong></span></p>
</td></tr><tr style="height: 205.328px;text-align: center;"><td style="height: 205.328px;text-align: center;width: 13.3584%;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>L2</strong><strong><br/></strong></span></td><td style="width: 33.3407%;height: 205.328px;">
<p style="font-size: 14.0pt;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Regional Computing Devices if device related</strong></span></p>
<p style="font-size: 14.0pt;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Manufacturing NA for Wilmington SVN issues only<br/><br/><br/> IT_BRC </strong>(For Maxim SVN)<strong><br/></strong></span></p>
</td><td style="height: 205.328px;text-align: center;width: 19.9824%;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Service Offering</strong><strong><br/></strong></span></td><td style="width: 33.3407%;height: 205.328px;">
<p><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Subversion (SVN)<br/><br/>Subversion - Maxim </strong>(For Maxim SVN)<strong><br/></strong></span></p>
</td></tr></tbody></table>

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

<table border="0" cellpadding="0" cellspacing="3" class="MsoNormalTable"><tbody><tr><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong><span style="color: black;">Validation Item</span></strong></span></p>
</td><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong><span style="color: black;">Required</span></strong></span></p>
</td></tr><tr><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Repository URL collected</span></p>
</td><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Yes</span></p>
</td></tr><tr><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Repository name provided</span></p>
</td><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Yes</span></p>
</td></tr><tr><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Error screenshot collected</span></p>
</td><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Yes (for incidents)</span></p>
</td></tr><tr><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">User identity verified</span></p>
</td><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Yes</span></p>
</td></tr><tr><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">VPN connected (remote users)</span></p>
</td><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Yes</span></p>
</td></tr><tr><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Tortoise SVN version validated</span></p>
</td><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Yes</span></p>
</td></tr><tr><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Manager approval attached (if required)</span></p>
</td><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Yes</span></p>
</td></tr><tr><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Existing access checked</span></p>
</td><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Yes</span></p>
</td></tr><tr><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">SSH key configuration reviewed</span></p>
</td><td style="border: solid rgb(230,230,230) 1.0pt;padding: 0.75pt 0.75pt 0.75pt 0.75pt;">
<p style="margin: 0.0in 0.0in 8.0pt;line-height: 115.0%;font-size: 12.0pt;font-family: Aptos , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Yes</span></p>
</td></tr></tbody></table>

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
