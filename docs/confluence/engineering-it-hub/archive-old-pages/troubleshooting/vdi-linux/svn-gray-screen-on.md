# [svn] Gray screen on ETX ( VDI )

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012031>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0012031 |
| Sys ID | bf8fc2070f6c8bd0f6e733d300d1b226 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | VDI/Linux |
| Service | Engineering Infrastructure |
| Service offering | VDI/Linux |
| Workflow state | Published |
| Published | 2026-05-19T00:00:00 |
| Valid to | 2027-05-04T00:00:00 |
| Author | Govardhan Mallangi |
| Views / uses | 10.0 / 97.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, VDI/Linux, Engineering Infrastructure, VDI/Linux, Published |

*This page is a read-only copy. Edits belong on the original.*

**Gray screen on ETX ( VDI )**

**Proccess:**

When a user launches the ETX profile, the caller may see a blank, grayed screen. To fix this issue, follow the steps below.

![f38f0a07-Pasted-image.png](../../../../assets/337281091/f38f0a07-Pasted-image.png)

**Root Cause:**

There are multiple ways this issue can occur:

1. The problem might be caused by a corrupt ".KDE" directory in the user's home directory.
2. There could be a Kerberos issue on the machine.

**Resolution:**

**Case-1: End-User Resolution:**

If you encounter this issue due to a corrupt .KDE directory, you can follow the steps below to resolve it:

1. Close all your active & suspended ETX sessions.

2. Open File Explorer and enter "  \\cifs.adbldesign.analog.com\<Username> " in the Quick Access window.  (For the complete "CIFS Server list," scroll to the bottom of the page.)

3. Rename .kde folder to .kde\_old

4. Start a new ETX session

Please note that these steps should help resolve the issue caused by a corrupt .KDE directory on your home directory.

**Case-2:** Due to Kerberos issue

**Resolution from Support Admin:**

Jump on the user's machine via SSH and check if we encounter any 'Permission denied' errors.                                            # ssh                                       

                                                                  # ssh username-lx01.adbldesign.analog.com

![bf8f0a07-Pasted-image.png](../../../../assets/337281091/bf8f0a07-Pasted-image.png)

Give it a try with 'kdestroy; kinit'. If the issue still persists, reach out to senior support to reinstall 'Kerberos' on the machine.

**Note: Why Gray screen error due to Kerberos?**

Due to a Kerberos issue on the machine, the home directory cannot be mounted, resulting in a gray screen error. Deleting/renaming .kde via CIFS will not resolve the issue in this case.

**CIFS Servers List:**

<span id="site"></span><span id="cifs-hostname"></span>

|  |  |
| --- | --- |
| **Site** | **CIFS hostname** |
| Ashburn | \\cifs.engus1.analog.com\ |
| Bangalore | \\cifs.adbldesign.analog.com\ |
| Beijing | \\cifs.bdcdesign.analog.com\ |
| Cairo | \\cifs.caidesign.analog.com\ |
| Cavite | \\cifs.adgtdesign.analog.com\ |
| Colorado | \\cifs.csdesign.analog.com\ |
| Limerick | \\cifs.adbvdesign.analog.com\ |
| Munich | \\cifs.mundesign.analog.com\ |
| Milan | \\cifs.engeu1.analog.com\ |
| Santa Clara | \\cifs.adsiv.analog.com\ |
| Valencia | \\cifs.valdesign.analog.com\ |
| Wilmington | \\cifs.adsdesign.analog.com\ |
