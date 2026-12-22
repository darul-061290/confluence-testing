# [svn] ETX- Security Warning

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012105>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0012105 |
| Sys ID | 7a1af3768342169002cb9ff16daad3cb |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | VDI/Linux |
| Service | Engineering Infrastructure |
| Service offering | VDI/Linux |
| Workflow state | Published |
| Published | 2024-12-12T00:00:00 |
| Valid to | 2025-11-27T00:00:00 |
| Author | Govardhan Mallangi |
| Views / uses | 0.0 / 5.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, VDI/Linux, Engineering Infrastructure, VDI/Linux, Published |

*This page is a read-only copy. Edits belong on the original.*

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
