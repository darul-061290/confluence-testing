# [svn] Eng IS - How to Access CIFS Shares from Windows Machine

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010319>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0010319 |
| Sys ID | 9da4a6000fc14bd8f6e733d300d1b2eb |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering IS |
| Workflow state | Published |
| Published | 2026-05-20T00:00:00 |
| Valid to | 2027-05-19T00:00:00 |
| Author | Howard Motley |
| Views / uses | 5.0 / 145.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering IS, Published |

*This page is a read-only copy. Edits belong on the original.*

**How to Access CIFS Shares from Windows Machine**

<span id="escalation"></span><span id="categorization"></span>

|  |  |  |  |
| --- | --- | --- | --- |
| Escalation | | Categorization | |
| L1 | For Windows Machine related issues IT Service Desk | Service | Endpoint Productivity Devices |
| L1 | For CIFS Shared related issues Eng IS | Service Offering | Windows OS |
| L2 | Regional Endpoint Productivity Devices Support |

## 

## Table of Contents

- [Purpose:](#purpose)
- [Scope:](#scope)
- [Audience:](#audience)
- [Applies To:](#applies-to)
- [Troubleshooting Pathway:](#troubleshooting-pathway)
  - [Resource Links:](#resource-links)
- [FAQs:](#faqs)
- [Escalation:](#escalation)

# **Purpose:**

To provide guidance on making CIFS shares available on Windows 10

# **Scope:**

Covers basic access to shared network folders using Windows File Explorer. Does not include advanced network or server configurations.

# **Audience:**

End users and IT staff who need to access shared network drives

# **Applies To:**

- Windows 10 / 11
- CIFS/SMB network shares
- Domain or workgroup environments

# **Troubleshooting Pathway:**

1. Open Start Menu   
2. Type “power shell”

![d1a4e600-image1.png](../../../../assets/337281149/d1a4e600-image1.png)

3. Right click on it and select Run as administrator.

![9da4e600-image2.png](../../../../assets/337281149/9da4e600-image2.png)

4. Type **CD** **C:\WINDOWS\system32>** and then press **Enter**

 ![d1a4e600-image3.png](../../../../assets/337281149/d1a4e600-image3.png)

5. Enter the following commands line at prompt:

![a5a4e600-image4.png](../../../../assets/337281149/a5a4e600-image4.png)

6. Go to the Start Menu and Type *regedit* (It will ask for administrator permission)

\*Note to Remote Techs\* If you are performing this remotely for a user and they do not have admin credentials, you can use your own by Remote Accessing their PC via SCCM or Remote Control Viewer. If even this doesn’t work, please escalate the Ticket to a Local Technician or the closest Technician to the User

![e9a4e600-image5.png](../../../../assets/337281149/e9a4e600-image5.png)

7. In the File Explorer on the Left, navigate to:

HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Services\LanmanWorkstation\Parameters

**![21a4e600-image6.png](../../../../assets/337281149/21a4e600-image6.png)**

8. Make sure the Dword values (The number in bold) that are highlighted in grey below are matching the data values in your **Registry List**,

**![65a4e600-image7.png](../../../../assets/337281149/65a4e600-image7.png)**

If they aren’t matching, then you can double click to change them to the properly set the Data Values, then select OK. (As seen in screenshot below)

**![a9a4e600-image8.png](../../../../assets/337281149/a9a4e600-image8.png)**

## **Resource Links:**

[Access Linux Shares via CIFS - EE Learning and Support - ADI Confluence](../../../engineering-infras/access-linux-share.md)  
  
**Validation:**

- Confirm the shared folder opens successfully.
- Verify files can be accessed or modified (based on permissions).

# **FAQs:**

1. What is a CIFS share?  
A network folder shared over SMB/CIFS protocol.

2. What if I can’t access the share?  
Check the path, credentials, and permissions.

3. Can I map the share as a drive?  
Yes, use “Map Network Drive” in File Explorer.

4. Do I need VPN access?  
Yes, if accessing from outside the network.

# **Escalation:**

- Escalate if the share path is inaccessible or permissions fail.
- Provide error messages, path, and screenshots.
- Contact **Engineering IS** for CIFS share-related issues; otherwise, reach out to the **Regional Endpoint Productivity Devices** Support team for assistance.
