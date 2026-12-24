# What is the process for setting up the admin node?

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849074/What+is+the+process+for+setting+up+the+admin+node</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109849074</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-08-01T09:28:12.915Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2024-08-07T08:44:38.947Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

e admin node is a site-local Linux (RHEL5) machine or virtual machine which has root access to the filers containing CICPI data. The node must have access to CSCD (Cad Software Centralized Distribution - the /cad/adi path in Unix). If the node already receives SNMP traps from the filers or other sources then you may need to adapt these steps.

1. Install net-snmp and net-snmp-utils on the admin node  
   `yum install net-snmp net-snmp-utils`
2. Copy (or merge if snmptrapd is already configured) /cad/adi/apps/adi/cicpi/templates/quota/etc/snmp/snmptrapd.conf to /etc/snmp/snmptrapd.conf  
   `mv /etc/snmp/snmptrapd.conf /etc/snmp/snmptrapd.conf.RHEL  
   cp /cad/adi/apps/adi/cicpi/templates/quota/etc/snmp/snmptrapd.conf /etc/snmp/snmptrapd.conf`This configuration tells snmptrapd what script to run when it receives a NetApp quota alert trap.
3. Create the handlers directory locally on the admin node  
   `mkdir -p /usr/local/admin/quota_alert/handlers`If you use a different path you will also need to change it in the /etc/snmp/snmptrapd.conf config file and netapp\_quota.sh script (from the next step)
4. Copy the trap receiver script  
   `cp /cad/adi/apps/adi/cicpi/templates/quota/local/netapp_quota.sh /usr/local/admin/quota_alert/netapp_quota.sh`The trap receiver script is run every time a NetApp quota event trap is received on the admin node, it runs each script in the 'handlers' directory until one of them exits with status 0 (and has therefore handled the trap). If none of the scripts handle the trap the default handler is run (if present).
5. Create a symbolic link to the the CICPI handler in CSCD  
   `ln -s /cad/adi/apps/adi/cicpi/templates/quota/handle_cicpi_quota /usr/local/admin/quota_alert/handlers/handle_cicpi_quota`**Note**: **Step 6** to **Step 8** is optional.
6. Copy the default handler to the admin node  
   `cp /cad/adi/apps/adi/cicpi/templates/quota/handle_default /usr/local/admin/quota_alert/handlers/handle_default`  
   The default handler simply emails the raw trap data to an email address. This can be useful for troubleshooting but since other types of quotas (user or file based ones) or quotas for non-CICPI data will not be handled  by the CICPI handler  you will receive when those limits are reached (see Step 8).
7. Edit the default handler and set the variable $MAILEE to the email address(es) that you want to receive and email when a trap is received which cannot be processed.
8. Create any additional handlers in /usr/local/admin/quota\_alert/handlers (begin their names with 'handle\_'), the script named 'handle\_default' is only run if none of the other scripts is successful.  You can use this setup to process other quotas but you must provide your own handler scripts. They should exit status 0 if they handled the trap or another value  if not. This can be used to alert users if they exceed their home directory quota for example. You can also put in 'dummy' scripts which just prevent the default handler running for certain situations - the file /cad/adi/apps/adi/cicpi/templates/quota/handle\_user\_ignore  is an example that just prevents emails for user-based quotas.
9. Enable the snmptrapd daemon at boot time  
   `chkconfig snmptrapd on.`
10. Start the service  
    `service snmptrapd start`  
    (check /var/log/messages for startup errors)
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216897"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
