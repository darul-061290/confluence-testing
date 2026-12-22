# [svn] Gvim - E233 : Cannot open Display

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012076>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0012076 |
| Sys ID | 281fce4a933d5ed0f669377efaba1077 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | VDI/Linux |
| Service | Engineering Infrastructure |
| Service offering | VDI/Linux |
| Workflow state | Published |
| Published | 2024-12-12T00:00:00 |
| Valid to | 2025-11-12T00:00:00 |
| Author | Govardhan Mallangi |
| Views / uses | 0.0 / 9.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, VDI/Linux, Engineering Infrastructure, VDI/Linux, Published |

*This page is a read-only copy. Edits belong on the original.*

**Gvim - E233: Cannot Open Display**

**E233 : Cannot open Display issue:**

We often encounter this type of issue when users attempt to launch 'gvim,'a powerful text editor.

![a01fc28a-Pasted-image.png](../../../../assets/337281339/a01fc28a-Pasted-image.png)

**Solution:**

**Method-1 :**

1.First, open a new Terminal/Konsole window and execute this:

       echo $DISPLAY

2.Remember the exact output of that command,

3.Then back in your original terminal session, run this:

      setenv DISPLAY :1

4.In my example, the output of the first command was :1

5.Yours might be :1.0 or :2 etc. - use the exact output of the first command.

     setenv DISPLAY hostname:sessionid

     setenv DISPLAY gmallang-lx01.adbldesign.analog.com:1

**Method:2**if we see error while doing " echo $DISPLAY ", we need to setup manually.

=========================

Error:

[gmallang@gmallang-lx01 /home/gmallang]$ echo $DISPLAY

DISPLAY: Undefined variable

=========================

![ec1fc28a-Pasted-image.png](../../../../assets/337281339/ec1fc28a-Pasted-image.png)

In this case we need to setup DISPLAY environmental variable manually using below method.

       setenv DISPLAY gmallang-lx01.adbldesign.analog.com:1
