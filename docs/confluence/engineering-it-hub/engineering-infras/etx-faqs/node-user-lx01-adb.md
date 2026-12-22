# Node 'user-lx01.adbldesign.analog.com:5510',specified as 'Node targeting' , is not available (user-id entered in lower case)'

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="node-user-lx01-adb.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840476/Node+user-lx01.adbldesign.analog.com+5510+specified+as+Node+targeting+is+not+available+user-id+entered+in+lower+case</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840476</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2023-08-17T05:17:06.035Z</td></tr><tr><th>Created by</th><td>Govardhan Mallangi</td></tr><tr><th>Last updated</th><td>2024-05-27T10:51:27.045Z</td></tr><tr><th>Last updated by</th><td>Poornauday Gurijala</td></tr><tr><th>Version</th><td>7</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, troubleshooting-article, engineering-infrastructure, etx, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1046990"></span>

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
