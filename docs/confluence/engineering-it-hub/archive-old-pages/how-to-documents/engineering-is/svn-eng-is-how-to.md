# [svn] Eng IS - How to Access CIFS Shares from Windows Machine

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010319">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010319</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0010319</td></tr><tr><th>Sys ID</th><td>9da4a6000fc14bd8f6e733d300d1b2eb</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Engineering IS</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-05-20T00:00:00</td></tr><tr><th>Valid to</th><td>2027-05-19T00:00:00</td></tr><tr><th>Author</th><td>Howard Motley</td></tr><tr><th>Views / uses</th><td>5.0 / 145.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Engineering IS, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**How to Access CIFS Shares from Windows Machine**

<span id="escalation"></span><span id="categorization"></span>

<table border="1" cellpadding="0" cellspacing="0" style="border-collapse: collapse;width: 98.0%;border-spacing: 0.0px;border: 0.0px solid rgb(0,0,0);height: 186.875px;"><colgroup><col style="width: 56.75px;"/><col style="width: 479.75px;"/><col style="width: 201.75px;"/><col style="width: 327.75px;"/></colgroup><tbody><tr style="height: 42.6111px;"><td colspan="2" style="border: 1.0pt solid rgb(0,0,0);width: 522.0pt;color: white;font-size: 18.0pt;font-weight: bold;font-family: Verdana , sans-serif;vertical-align: middle;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-style: normal;white-space: nowrap;height: 42.6111px;text-align: center;"><span style="color: rgb(0,0,0);">Escalation</span></td><td colspan="2" style="border: 1.0pt solid rgb(0,0,0);width: 693.0pt;color: white;font-size: 18.0pt;font-weight: bold;font-family: Verdana , sans-serif;vertical-align: middle;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-style: normal;white-space: nowrap;height: 42.6111px;text-align: center;"><span style="color: rgb(0,0,0);">Categorization</span></td></tr><tr style="height: 57.1667px;"><td style="width: 95.0pt;font-size: 14.0pt;font-weight: bold;font-family: Verdana , sans-serif;vertical-align: middle;border-width: 1.0pt;border-color: rgb(0,0,0);padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-style: normal;white-space: nowrap;height: 57.1667px;text-align: center;"><span style="color: rgb(0,0,0);">L1</span></td><td style="width: 427.0pt;font-size: 14.0pt;font-family: Verdana , sans-serif;vertical-align: middle;border-width: 1.0pt;border-color: rgb(0,0,0);padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-weight: 400;font-style: normal;white-space: nowrap;height: 57.1667px;text-align: center;"><span style="color: rgb(0,0,0);">For Windows Machine related issues</span><br/><span style="color: rgb(0,0,0);">IT Service Desk </span></td><td style="width: 209.0pt;font-size: 14.0pt;font-weight: bold;font-family: Verdana , sans-serif;vertical-align: middle;border-width: 1.0pt;border-style: none solid solid none;border-color: rgb(0,0,0);padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-style: normal;white-space: nowrap;height: 57.1667px;text-align: center;"><span style="color: rgb(0,0,0);">Service</span></td><td style="width: 484.0pt;font-size: 14.0pt;font-family: Verdana , sans-serif;vertical-align: middle;border-width: 1.0pt;border-style: none solid solid none;border-color: rgb(0,0,0);padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-weight: 400;font-style: normal;white-space: nowrap;height: 57.1667px;text-align: center;"><span style="color: rgb(0,0,0);">Endpoint Productivity Devices</span></td></tr><tr style="height: 56.7222px;"><td style="width: 95.0pt;font-size: 14.0pt;font-weight: bold;font-family: Verdana , sans-serif;vertical-align: middle;border-width: 1.0pt;border-style: none solid solid;border-color: rgb(0,0,0);padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-style: normal;white-space: nowrap;height: 56.7222px;text-align: center;"><span style="color: rgb(0,0,0);">L1</span></td><td style="width: 427.0pt;font-size: 14.0pt;font-family: Verdana , sans-serif;vertical-align: middle;border-width: 1.0pt;border-style: none solid solid none;border-color: rgb(0,0,0);padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-weight: 400;font-style: normal;white-space: nowrap;height: 56.7222px;text-align: center;"><span style="color: rgb(0,0,0);">For CIFS Shared related issues</span><br/><span style="color: rgb(0,0,0);">Eng IS</span></td><td rowspan="2" style="border-width: 1.0pt;border-style: none solid solid;border-color: rgb(0,0,0);width: 209.0pt;font-size: 14.0pt;font-weight: bold;font-family: Verdana , sans-serif;vertical-align: middle;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-style: normal;white-space: nowrap;height: 87.0972px;text-align: center;"><span style="color: rgb(0,0,0);">Service Offering</span></td><td rowspan="2" style="border-width: 1.0pt;border-style: none solid solid;border-color: rgb(0,0,0);width: 484.0pt;font-size: 14.0pt;font-family: Verdana , sans-serif;vertical-align: middle;padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-weight: 400;font-style: normal;white-space: nowrap;height: 87.0972px;text-align: center;"><span style="color: rgb(0,0,0);">Windows OS</span></td></tr><tr style="height: 30.375px;"><td style="width: 95.0pt;font-size: 14.0pt;font-weight: bold;font-family: Verdana , sans-serif;vertical-align: middle;border-width: 1.0pt;border-style: none solid solid;border-color: rgb(0,0,0);padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-style: normal;white-space: nowrap;height: 30.375px;text-align: center;">L2</td><td style="width: 427.0pt;font-size: 14.0pt;font-family: Verdana , sans-serif;vertical-align: middle;border-width: 1.0pt;border-style: none solid solid none;border-color: rgb(0,0,0);padding-top: 1.0px;padding-right: 1.0px;padding-left: 1.0px;font-weight: 400;font-style: normal;white-space: nowrap;height: 30.375px;text-align: center;">Regional Endpoint Productivity Devices Support</td></tr></tbody></table>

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
