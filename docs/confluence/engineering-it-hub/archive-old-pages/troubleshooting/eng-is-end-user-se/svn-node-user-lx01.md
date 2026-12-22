# [svn] Node 'user-lx01.adbldesign.analog.com:5510',specified as 'Node targeting' , is not available

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011206>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011206 |
| Sys ID | 8bc1be5483da5ad002cb9ff16daad332 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | ENG IS End User Self-Help |
| Workflow state | Published |
| Published | 2024-12-02T00:00:00 |
| Valid to | 2025-12-02T00:00:00 |
| Author | Pragul Rajendran |
| Views / uses | 12.0 / 82.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, ENG IS End User Self-Help, Published |

*This page is a read-only copy. Edits belong on the original.*

# **Node 'user-lx01.adbldesign.analog.com:5510',specified as 'Node targeting' , is not available**

**Issue :**

When user attempts to launch an ETX session  they are encountered with an error message**"Node '[user-lx01.adbldesign.analog.com](http://user-lx01.adbldesign.analog.com/):5510',specified as 'Node targeting' , is not available (user-id entered in lower case)"**

**(Please note the userid showing up with small case and red exclamation mark on top right corner of the ETX profile.)**

**Root Cause :**

There are multiple causes for this issue as listed below:

- Host being in hung state owing to heavy memory/CPU contention.
- otetxcn service is responsible to render the ETX ,if the service is not running in VDI it could possibly cause an issue.

**Resolution:**

**Case 1: Host being in hung state owing to heavy memory/CPU contention.**

**i. Resolution from End user's  Perspective:-**

            In case an user believes that the VM is in hung state because of a memory/CPU intensive job being triggered  by them on the VDI .User's can initiate a reboot of the VM using autovm using URL **<https://autovm.eng.analog.com>.**

**ii. Resolution from Support team's Perspective:-**

            In case the machine is UnSSHable and VM console shows high memory/CPU utilization ,then the VM can be rebooted from VM console.

**Case 2: otetxcn service not running in VDI(for support team)**

             In case the server is SSHable and memory/CPU utilization is optimal ,then support team should switch to a super user and check the status of otetxcn using command .

**systemctl status otetxcn**

            In case the service is found to be inactive/not running support team can attempt to start the service up using command

**systemctl start otetxcn**

 Once the service is up and running it ,user can enumerate the sockets listening for connection on port 5510 using ss command and it should show etxpm service.

**ss -ntlp|grep 5510  
                   LISTEN 0 128 :::5510 :::\* users:(("etxpm",pid=33063,fd=11))**

         In case the service is found to be listening on 5510 port and  otetxcn service is running , users would be able to connect to it and launch ETX session just fine.

         In situation where otetxcn service fails to start up or listen on port 5510 , there could be possibility of corruption of ETX client side packages on the VDI and we can attempt to reinstall the package using command.

**/cad/adi/admin/ETX/install\_etxcn.sh -r**

         Once the ETX client packages are reinstalled we should be able to restart the service just fine .

**systemctl start otetxcn**

**systemctl status otetxcn**
