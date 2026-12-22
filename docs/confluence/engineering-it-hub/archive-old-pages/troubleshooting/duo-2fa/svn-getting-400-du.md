# [svn] getting "400 Duplicate resource" error in YubiKey

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012083">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012083</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0012083</td></tr><tr><th>Sys ID</th><td>c499cfe78322b25002cb9ff16daad30a</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>DUO 2FA</td></tr><tr><th>Service</th><td>Security</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-01-30T00:00:00</td></tr><tr><th>Valid to</th><td>2027-01-26T00:00:00</td></tr><tr><th>Author</th><td>Lokeshwar Reddy</td></tr><tr><th>Views / uses</th><td>0.0 / 7.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, DUO 2FA, Security, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Getting "400 Duplicate resource" error in YubiKey**

Indication:

When user trying to authenticate with Yubikey receiving following error "400 Duplicate resource"

![8899832b-Pasted-image.png](../../../../assets/337281272/8899832b-Pasted-image.png)

Solution:

1.Please login to DUO admin portal using "[Admin Login - Duo (duosecurity.com)](https://admin-34f965e9.duosecurity.com/login?next=%2F) "  
2.Navigate to 2FA devices and click on Hardware tokens  
3.Search for user-id or Yubikey serial number on the page  
4.Delete the hardware token as shown below

![c899832b-Pasted-image.png](../../../../assets/337281272/c899832b-Pasted-image.png)

5.Once the hardware token is deleted then the user needs the new device then he should be able to authenticate.
