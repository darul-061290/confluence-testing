# [svn] Quota Manager - 500 Internal error

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012470>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0012470 |
| Sys ID | 73dd32d1835a861002cb9ff16daad330 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | VDI/Linux |
| Service | Automation Environment & Services |
| Service offering | Quota Manager |
| Workflow state | Published |
| Published | 2024-05-20T00:00:00 |
| Valid to | 2025-05-20T00:00:00 |
| Author | Govardhan Mallangi |
| Views / uses | 0.0 / 6.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, VDI/Linux, Automation Environment & Services, Quota Manager, Published |

*This page is a read-only copy. Edits belong on the original.*

This outlines the procedure to deal with 500 Internal Error with Quota Manager, we generally see the 500 internal error when an user with LDAP location (l) set to a non SDC location and site\_variables.yaml file which QM refers ( "/cad/adi/etc/yaml/site\_variables.yaml") doesn't have pointer which maps the non SDC location of the LDAP attribute (l:) to a known SDC location or there is an outage at Netapp end.

**Procedure - In case user encounters "500 Internal error" while trying to access the QM manager.**

1. Please execute script "/cad/local/admin/bin/check\_loc\_attri" at ADBL location and key in userid when prompted, its a simple shell script which fetches the location attributes of the user with a ldapsearch and tries to check if there is an entry for the location in question in site\_variables.yaml file .

**Case 1:**

The script execution fails ( as illustrated below ) with " [failed ]: Entry for the location 'Antony' is not found in site\_variable.yml file, escalate to Engineering Development Environment Support" message.

In such cases we need to engage "Engineering Development Environment Support" to set up an entry for the site in question.  
  
![146e3615-Pasted-image.png](../../../../assets/337281146/146e3615-Pasted-image.png)

**Case 2:**

Script execution pass with " [ passed ]:Entry for the location attribute for 'Bangalore' found in site\_variable.yml" message

Still user sees as "500 Internal Error"

In such cases we engage "Automation team" to troubleshoot further.  
  
![088e3e15-Pasted-image.png](../../../../assets/337281146/088e3e15-Pasted-image.png)
