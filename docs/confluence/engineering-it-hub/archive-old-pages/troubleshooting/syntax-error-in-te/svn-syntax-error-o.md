# [svn] "Syntax Error" on prompt post install of new VM

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012094">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012094</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0012094</td></tr><tr><th>Sys ID</th><td>a19b8d789324f290f669377efaba1046</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Syntax error in terminal</td></tr><tr><th>Service</th><td>Engineering Infrastructure</td></tr><tr><th>Service offering</th><td>ETX</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2025-10-27T00:00:00</td></tr><tr><th>Valid to</th><td>2026-10-10T00:00:00</td></tr><tr><th>Author</th><td>Sagar Gharge</td></tr><tr><th>Views / uses</th><td>1.0 / 0.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Syntax error in terminal, Engineering Infrastructure, ETX, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

***Problem** - I have encountered this error on couple of occassion on a newly installed user VDI at caidesign (Cairo), the most evident symptom of the issue is user SSH'ing on the machine will notice a "syntax error" on the prompt and user will not be able to load CSCD modules using module load command.*

***Cause** - System is not loading the required default environment variable which evident on the way the prompt appears (controlled by PS1) env variable and inability of the user to load CSCD modules.*

*Duplicate host entries causes some sort issue with puppet run due to which the default config is not applied to the system.*

***Fix - Please check /etc/hosts file for duplicate host entries***

***- Remove the duplicate entry from the hosts file***

***- Execute 'puppet agent -t ' to apply the default configs.***

***- Should prompt changing to default 'caidesign' style and module load being available again.***

**-: Error & Result Images -:**

**1)**

***![ed9b8d78-error-1.jpg](../../../../assets/337281219/ed9b8d78-error-1.jpg)***

**2)**

***![ed9bcd78-error-2.jpg](../../../../assets/337281219/ed9bcd78-error-2.jpg)***

**3)**

***![a19bcd78-result-1.jpg](../../../../assets/337281219/a19bcd78-result-1.jpg)***

**4)**

***![259bcd78-result-2.jpg](../../../../assets/337281219/259bcd78-result-2.jpg)***

***===>>> After Delete duplicate entries from /etc/hosts file. issue was fixed.***
