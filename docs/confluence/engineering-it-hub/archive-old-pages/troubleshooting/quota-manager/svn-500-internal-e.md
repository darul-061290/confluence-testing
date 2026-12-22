# [svn] 500 Internal Error - Quota Manager

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011829">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011829</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011829</td></tr><tr><th>Sys ID</th><td>fbe4db6f83a6b25002cb9ff16daad3d9</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Quota Manager</td></tr><tr><th>Service</th><td>Automation Environment &amp; Services</td></tr><tr><th>Service offering</th><td>Quota Manager</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-01-30T00:00:00</td></tr><tr><th>Valid to</th><td>2027-01-26T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>0.0 / 27.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Quota Manager, Automation Environment &amp; Services, Quota Manager, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**500 Internal Error - Quota Manager**

This outlines the procedure to deal with 500 Internal Error with Quota Manager, we generally see the 500 internal error when an user with LDAP location (l)  set to a non SDC location and site\_variables.yaml  file which QM refers ( "/cad/adi/etc/yaml/site\_variables.yaml") doesn't have pointer which maps non SDC lcoation of the LDAP attribute to a SDC location

![37e493af-Pasted-image.png](../../../../assets/337281352/37e493af-Pasted-image.png)

Procedure - In case user encounters "500 Inetrenal error while trying to access the QM manager.

1. Please execute script "/cad/local/admin/bin/check\_loc\_attri" at ADBL location , its a simple shell script which fetches the location attributes of the user with a ldapsearch and tries to check there is an entry for the location in question on site\_variables.yaml file .

**Case 1**:

The script execution fails ( as illustrated below ) with " [ failed ]: Entry for the location 'Antony' is not found in site\_variable.yml file, please let Dev Endpoint or Automation team know" message.

In such cases we need to engage "Engineering Development Environment Support" to set up an entry for the site in question

![bbe493af-Pasted-image.png](../../../../assets/337281352/bbe493af-Pasted-image.png)

**Case 2**:

Script execution pass with " **[ passed ]:Entry for the location attribute for 'Bangalore' found in site\_variable.yml**" message

Still user sees as "500 Internal Error"

In such cases we engage "Automation team" to troubleshoot further.

![7fe493af-Pasted-image.png](../../../../assets/337281352/7fe493af-Pasted-image.png)
