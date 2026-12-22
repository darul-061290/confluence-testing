# [svn] Unable to MAP the Network drive

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012064">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012064</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0012064</td></tr><tr><th>Sys ID</th><td>9d5ce0b12f8f4f1021feb86e8ea4e36f</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>ENG IS Technical KBs</td></tr><tr><th>Service</th><td>Engineering Infrastructure</td></tr><tr><th>Service offering</th><td>Samba/CIFS</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-09-01T00:00:00</td></tr><tr><th>Valid to</th><td>2027-09-01T00:00:00</td></tr><tr><th>Author</th><td>Satyanarayana Nalla</td></tr><tr><th>Views / uses</th><td>3.0 / 62.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, ENG IS Technical KBs, Engineering Infrastructure, Samba/CIFS, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

****MAP Network Drive using CIFS Path****

<span id="escalation"></span><span id="categorization"></span>

<table border="1" cellpadding="10" style="height: 99.184px;width: 1117.34px;"><thead><tr style="height: 25.0px;"><td colspan="2" style="height: 25.0px;width: 441.875px;text-align: center;"><span style="color: rgb(0,0,0);font-size: 14.0pt;"><strong>Escalation</strong></span></td><td colspan="2" style="height: 25.0px;width: 589.896px;text-align: center;"><span style="color: rgb(0,0,0);font-size: 14.0pt;"><strong>Categorization</strong></span></td></tr></thead><tbody><tr style="height: 27.9861px;"><td style="width: 73.7153px;height: 27.9861px;"><span style="font-size: 14.0pt;color: rgb(0,0,0);"><strong>L1</strong></span></td><td style="width: 368.16px;height: 27.9861px;"><span style="font-size: 14.0pt;color: rgb(0,0,0);">IT Service Desk</span></td><td style="width: 221.667px;height: 27.9861px;"><span style="font-size: 14.0pt;color: rgb(0,0,0);"><strong>Service</strong></span></td><td style="width: 368.229px;height: 27.9861px;"><span style="font-size: 14.0pt;color: rgb(0,0,0);">Engineering Development Environment</span></td></tr><tr style="height: 46.1979px;"><td style="height: 46.1979px;width: 73.7153px;"><span style="font-size: 14.0pt;color: rgb(0,0,0);"><strong>L2</strong></span></td><td style="width: 368.16px;height: 46.1979px;"><span style="font-size: 14.0pt;color: rgb(0,0,0);">ENG IS</span></td><td style="height: 46.1979px;width: 221.667px;"><span style="color: rgb(0,0,0);font-size: 14.0pt;"><strong>Service Offering</strong></span></td><td style="width: 368.229px;height: 46.1979px;"><span style="font-size: 14.0pt;color: rgb(0,0,0);">Samba/CIFS</span></td></tr></tbody></table>

**I****ssue: Unable to MAP Network drive using CIFS path.**

**![555ce0b1-Network-drive.png](../../../../assets/337281221/555ce0b1-Network-drive.png)**

**Reason**: Sometimes issue due to user member of too many **Linux** groups more than **1024** then user not able to access CIFS shares. 

**Command to check number of groups:**

ldap search -xLLLb ou=engus1, ou=nis,dc=analog,dc=com member Uid=rglenn cn | grep ^cn | wc -l

or 

groups username | wc -w

**Troubleshooting Pathway and Process / Resolution:**

User will need to remove himself from some of groups using below steps.

User can use the Advantage web portal tool to manage their groups membership.

Go to the ADDM web page: <https://addm.web.analog.com/>

Navigate to user profile and click "Manage Unix Groups"

If user click on a project group, all associated components will be selected.

Users could remove themself from all ADDM groups and then submit a member management job to restore access to the project that you want access to.

![dd5ce0b1-Profile.png](../../../../assets/337281221/dd5ce0b1-Profile.png)

After removed unwanted groups then user able to access CIFS paths and able to Map the network drive.
