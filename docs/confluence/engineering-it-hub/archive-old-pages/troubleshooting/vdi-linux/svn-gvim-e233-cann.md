# [svn] Gvim - E233 : Cannot open Display

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012076">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012076</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0012076</td></tr><tr><th>Sys ID</th><td>281fce4a933d5ed0f669377efaba1077</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>VDI/Linux</td></tr><tr><th>Service</th><td>Engineering Infrastructure</td></tr><tr><th>Service offering</th><td>VDI/Linux</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-12-12T00:00:00</td></tr><tr><th>Valid to</th><td>2025-11-12T00:00:00</td></tr><tr><th>Author</th><td>Govardhan Mallangi</td></tr><tr><th>Views / uses</th><td>0.0 / 9.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, VDI/Linux, Engineering Infrastructure, VDI/Linux, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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
