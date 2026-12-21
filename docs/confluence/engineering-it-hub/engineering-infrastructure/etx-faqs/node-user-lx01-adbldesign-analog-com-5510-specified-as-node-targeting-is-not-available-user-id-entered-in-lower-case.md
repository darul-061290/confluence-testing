# Node 'user-lx01.adbldesign.analog.com:5510',specified as 'Node targeting' , is not available (user-id entered in lower case)'

**Original:** <https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840476/Node+user-lx01.adbldesign.analog.com+5510+specified+as+Node+targeting+is+not+available+user-id+entered+in+lower+case>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840476 |
| Space | EEKMS |
| Created | 2023-08-17T05:17:06.035Z |
| Created by | Govardhan Mallangi |
| Last updated | 2024-05-27T10:51:27.045Z |
| Last updated by | Poornauday Gurijala |
| Version | 7 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, engineering-infrastructure, etx, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

Node 'user-lx01.adbldesign.analog.com:5510',specified as 'Node targeting' , is not available (user-id entered in lower case).

# Cause

The possible causes for this issue are as follows:

Cause 1: Host/machine may be hung due to high resource (CPU/Memory) usage.

Cause 2: The "otetxcn" service was responsible to launch the ETX, if process is not running the VDI

# Solution

To resolve this issue, see the following:

## Solution to Cause 1

To resolve cause 1, do the following:

### Resolution from End-user

Initiate a restart/reboot on the machine using self-service portal [autovm](https://autovm.eng.analog.com/login).

Note: Login to autovm using Linux credentials and VDI at Wilmington Datacenter. If access is disabled for the reboot machine, generate a ticket with ENGIS support.

### Resolution from Support Team

If machine was not pingable or SSH'ble, restart the machine from VMware Console.

## Solution to Cause 2

- If machine was ssh'ble and resource usage was optimal, support engineer needs to check the status of "otetxcn" service using below command.  
  # systemctl status otetxcn
- If service was inactive or not running need to use below command to bring the service up.  
  # systemctl start otetxcn
- Once the service was up and running, need to check whether the connection was listening on the port/socket "5510" , by using below commands.  
  # netstat -tunlp | grep -i 5510  
  OR   
  # ss -tnlp | grep -i 5510
- If connection was listening on 5510 port and otetxcn service was up and running, now, user good to launch the session from his end without any error message.
- There will be a situation where otetxcn service failed to start or port not listening on 5510, there might be a situation where ETX client package was corrupted on the VDI. Now we need to try install the package on the VDI.  
  # /cad/adi/admin/ETX/install\_etxcn.sh -u (to uninstall package)  
  # /cad/adi/admin/ETX/install\_etxcn.sh -i (to install package)
- Once package installation was done, it is good to start and check status of the otetxcn service.  
  # systemctl start otetxcn  
  # systemctl status otetxcn

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
