# [svn] ETX- Security Warning

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012105">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012105</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0012105</td></tr><tr><th>Sys ID</th><td>7a1af3768342169002cb9ff16daad3cb</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>VDI/Linux</td></tr><tr><th>Service</th><td>Engineering Infrastructure</td></tr><tr><th>Service offering</th><td>VDI/Linux</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-12-12T00:00:00</td></tr><tr><th>Valid to</th><td>2025-11-27T00:00:00</td></tr><tr><th>Author</th><td>Govardhan Mallangi</td></tr><tr><th>Views / uses</th><td>0.0 / 5.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, VDI/Linux, Engineering Infrastructure, VDI/Linux, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**ETX- Security Warning**

**Indication:**

In a recent VDI migration from Valencia to Milan, users encountered a security warning when launching the Milan VDI, as below:

![321af376-ETX-Warning-Message.png](../../../../assets/337281398/321af376-ETX-Warning-Message.png)

**Resolution from Support Team:**

In this case we need to follow the below steps.

        1. Kill the "otetxcn" process running on the VDI as shown below

                                                           **# ps -ef | grep -i etx**

**# sudo kill -9 <pid>**

                        2. Reinstall the "otetxcn" service on the machine using below commands

                                                         **# sudo /cad/adi/admin/ETX/install\_etxcn.sh -u     (to uninstall package)**

**# sudo /cad/adi/admin/ETX/install\_etxcn.sh -i     (to install package)**

                      3. Now ask user to give a try to launch the VDI.
