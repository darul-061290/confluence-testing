# [svn] getting "400 Duplicate resource" error in YubiKey

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012083>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0012083 |
| Sys ID | c499cfe78322b25002cb9ff16daad30a |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | DUO 2FA |
| Service | Security |
| Workflow state | Published |
| Published | 2026-01-30T00:00:00 |
| Valid to | 2027-01-26T00:00:00 |
| Author | Lokeshwar Reddy |
| Views / uses | 0.0 / 7.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, DUO 2FA, Security, Published |

*This page is a read-only copy. Edits belong on the original.*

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
