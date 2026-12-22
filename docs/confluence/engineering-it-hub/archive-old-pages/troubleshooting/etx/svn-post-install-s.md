# [svn] Post install  "syntax error" on newly installed VM

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011681">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011681</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011681</td></tr><tr><th>Sys ID</th><td>168d0f3a2fca0f9021feb86e8ea4e357</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>ETX</td></tr><tr><th>Service</th><td>Engineering Infrastructure</td></tr><tr><th>Service offering</th><td>Linux - CentOS/Redhat/Ubuntu</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-07-17T00:00:00</td></tr><tr><th>Valid to</th><td>2027-07-17T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>4.0 / 2.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, ETX, Engineering Infrastructure, Linux - CentOS/Redhat/Ubuntu, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Post install  "syntax error" on newly installed VM**

**Problem** - I have encountered this error on couple of occassion on a newly installed user VDI at adbvddesign (Limerick) , the most evident symptom of the issue is user SSH'ing on the machine will notice a "syntax error" on the prompt and user will not be able to load CSCD modules using module load command.

**Cause** - System is not loading the required default environment variable which eveident on the way the prompt appears ( controlled by PS1) env variable and inability of the user to load CSCD modules .

Duplicate host entries causes some sort issue with puppet run due to which the default config is not applied to the system.

**Fix** - Please check /etc/hosts file for duplicate host entries 

      - Remove the duplicate entry from the hosts file

       - Execute 'puppet agent -t ' to apply the default configs.

       - Should prompt changing to default 'adbvdesign' style and module load being available again

![de8d4f3a-Pasted-image.png](../../../../assets/337281693/de8d4f3a-Pasted-image.png)
