# Overview of Autovm

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109851411/Overview+of+Autovm</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109851411</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2025-02-18T12:43:44.599Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2025-02-18T13:00:01.323Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>1</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, autovm, engineering-infrastructure, informational-article, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Introduction

AutoVM is the web tool you use to create a Virtual Desktop Interface, check its status, reboot your system, and make configuration changes. This can be done with no sysadmin intervention.

Once your VDI is ready to use, you will receive a notification email. You'll then be able to see if it's up, troubleshoot basic VNC woes, add more cores/memory, reboot/hard reset if necessary, and access a web shell from the site.

The link to the AutoVM page is [http://autovm.eng.analog.com](http://autovm.eng.analog.com/).

Currently, AutoVM is only supported at Wilmington division sites.

# AutoVM Admin

Here is all general things you need to know about AutoVM as an admin.

Jesse, the original author, also did an [ITC Talk](https://analog.sharepoint.com/sites/ADITube/_layouts/15/stream.aspx?id=%2Fsites%2FADITube%2FVideos%2F1442969354c7a9e%2D720%2Emp4&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2Eb580c95a%2Da766%2D4aa8%2D8d43%2Dc723ded46900)in 2015.

## Developing AutoVM

Check out the documentation here: <https://cad.analog.com/jesse-dev-notes>

### To Fix

Issue: AutoVM does not allow users whose 'l' attribute contains space to build a VM (even though their sites are linked to a site where AutoVM is enabled)

## Site Setup

### DNS - Adding IPs or readding IPs of removed VDIs

#### Forward zone files

DNS forward zone files should have reserved, commented out entries for AutoVM. The commented section for each reserved address ***MUST***include the string `RESERVED-FOR-AUTOVM`.

##### Regular A record Reservation Lines for *servers*

```
;reservedforvm.csdesign.analog.com. IN A 10.76.157 ; RESERVED-FOR-AUTOVM;reservedforvm.csdesign.analog.com. IN A 10.76.157 ; RESERVED-FOR-AUTOVM
```

##### Regular A record Reservation Lines for *clients*

```
;reservedforvdi.csdesign.analog.com. IN A 10.65.123 ; RESERVED-FOR-AUTOVM;reservedforvdi.csdesign.analog.com. IN A 10.65.124 ; RESERVED-FOR-AUTOVM
```

#### Reverse zone files

Reverse zone files ***MUST***have reserved, commented out entries as well. Example:

##### PTR record Reservation Lines for *clients*.

```
;72 IN PTR reservedforvdi.adsiv.analog.com.;73 IN PTR reservedforvdi.adsiv.analog.com.
```

##### PTR record Reservation Lines for *servers.*

```
;50 IN PTR reservedforvm.adsiv.analog.com.;51 IN PTR reservedforvm.adsiv.analog.com.
```

### YAML Files for Site Variables

You'll need to ensure you fill out every section of your site in the site YAML file. The file is under RCS revision control and contains all sites under Alan Refalo (plus slowly more as we accommodate them).

- Site YAML file: `/cad/adi/etc/yaml/site_variables.yaml`
- Gloabl YAML file: `/cad/adi/etc/yaml/global_defaults.yaml`

### SSH Keys

Make sure that SSH keys work from `adsweb3.adsdesign.analog.com`and can access your DNS server, netapp, kickstart server, and admin hosts. All of those hosts are variables in the site variables YAML file.

### Netapp

If 7mode, you'll just need to make sure that root keys have access from [asdweb3.adsdesign.analog.com](http://asdweb3.adsdesign.analog.com). If cluster mode, you'll need to set up special access role, user, private keys for the vdiauto user. You can check out [sjntapclst.adsiv.analog.com](http://sjntapclst.adsiv.analog.com) for a working example. Here's a sample of the roles set up:

```
sjntapclst::> role show -vserver sjntapclst -role vdiauto
  (security login role show)
           Role          Command/                                      Access
Vserver    Name          Directory                               Query Level
---------- ------------- --------- ----------------------------------- --------
sjntapclst vdiauto       DEFAULT                                       none
sjntapclst vdiauto       df                                            all
sjntapclst vdiauto       vserver export-policy                         all
3 entries were displayed.
```

## Virtual Env

Starting from Version 2.10.1, AutoVM has been converted to virtualenv.

It means instead of using the local Python libraries or CSCD Python libraries, it now uses the library in /home/<dir to autovm>/autovm\_virtenv/. This allows libraries and their versions being isolated from app to app. And allows easy testing and upgrading. It also makes the dependencies clear per application.

This changes the way of calling CLI scripts slightly. Now instead of calling like'./autovm\_cli.py', you will need to source the virtualenv file, and run 'python autovm\_cli.py'.

Steps to use CLI starting from verion 2.10.1:

- `$ cd /home/wilmweb/avm.adsdesign.analog.com/ autovm_virtenv`
- `$ source bin/activate.csh`

This will drop you into a Shell like this:

[autovm\_virtenv] [lli@adsweb3]>

- Run 'which python' and make sure the result is as follows (not something in /cad/ or /usr/)

/home/wilmweb/[avm.adsdesign.analog.com/autovm\_virtenv/bin/python](http://avm.adsdesign.analog.com/autovm_virtenv/bin/python)

Then run the cli scripts:

- `$ cd /home/wilmweb/avm.adsdesign.analog.com/ autovm/APIs`
- `$ python autovm_cli.py -h`

## Troubleshooting

### Sessions aren't being deleted for web interface or free ips not being reported

Ensure the following exist:

[vdiauto@adsweb3 ~]$ crontab -l  
## AutoVM ##  
0,30 \* \* \* \* cd /home/wilmweb/[avm.adsdesign.analog.com/autovm/APIs](http://avm.adsdesign.analog.com/autovm/APIs) && python reap\_session.py >& /dev/null  
0 0 \* \* 0 cd /home/wilmweb/[avm.adsdesign.analog.com/autovm/APIs](http://avm.adsdesign.analog.com/autovm/APIs) && python ip\_report.py >& /dev/null

### If the webshell isn't working

The quickest fix is to run:

`$ ssh adsweb3.adsdesign.analog.com`

`$ sh /etc/rc.local`

where /etc/rc.local should contain the init scripts for AutoVM webshell setup.

To fix the issue step-by-step, log on to [adsweb3.adsdesign.analog.com](http://adsweb3.adsdesign.analog.com) and do a `ps aux | grep wssh`. You should see:

```
[root@adsweb3 ~]# ps aux | grep wsshwssh 24283 0.0 0.1 319172 18160 pts/1 Sl 09:28 0:00 /usr/bin/python /usr/bin/wsshd
```

If you don't see that, that means there's no daemon running, so you should `su - wssh`and run `nohup wsshd &`and then exit.

The other thing is the SSL tunneling needs to be up:

```
[root@adsweb3 autovm.eng.analog.com]# ps aux | grep stunnel
```

```
stunnel 21728 0.0 0.0 128468 2464 ? Ssl 09:20 0:00 stunnel stunnel.conf
```

If you *don't*see the above stunnel process when you grep ps aux, then run `stunnel /home/wilmweb/avm.adsdesign.analog.com/autovm/.config/stunnel.conf`, and you should be all set. If it's still broken, you will need to read any error messages given and possibly do an `strace`.

### Rebuild/Terminate from the Web panel

Simply go to <https://autovm.eng.analog.com/admin#building>and either Rebuild or Terminate drop down and submit. *Note: This will only delete the VDI from disk and try to recreate the DNS records if they don't exist before proceeding as normal. This will not remove DNS records or remove netgroup entries.*

### Clean up a VDI/VM that failed, before trying again

Sometimes a VDI fails and it was due to something in the local environment, if you're sure of that or want to do some testing, and want to continue with the same VDI, you'll have to remove all the things stored in AutoVM's state as well as the usual things from virtual machines. First thing's first though, you'll want to remove the vm\_state line in the database, here's how:

- First, get the database credentials to the site you want to edit, (the dev site is [devautovdi.adsiv.analog.com](http://devautovdi.adsiv.analog.com) and the prod is [autovm.eng.analog.com](http://autovm.eng.analog.com)). You can get them by grabbing them from their directory in San Jose like so: look in `/home/wilmweb/avm.adsdesign.analog.com/autovm/.config/config.yaml`
- Then go to the web server: [adsweb3.adsdesign.analog.com](http://adsweb3.adsdesign.analog.com) (or asdweb3dev for the dev site) and do: `mysql -h adsdb1.adsdesign.analog.com -u <username> -p <name_of_database>`It'll then prompt you for the password you grabbed.
- Run the following to grab all the current states available: `select * from vm_state;`
- Look at the fqdn you want to remove and run, (note: [gbosossrv2.cld.analog.com](http://gbosossrv2.cld.analog.com) is an example): `delete from vm_state where fqdn='gbosossrv2.cld.analog.com';`
- Check to make sure the state is gone agan by running: `select * from vm_state;`

Now that you've gotten autovm's one caching mechanism done, you should be all set to clean up anything else left behind. To do a clean build here are the places you'll have to delete your VDI/VM build:

- DNS: both the a record and PTR record (You only need to do this if the build failed on configuration of the DNS portion, and if you do, it would be to readd the reservation lines, this rarely occurs though unless the number of IPs in the forward zone files doesn't match the rev zone file. )
- vcenter: you'll need to (shut it down if it's powered on) and then right click it and delete from disk

You should be set to try another build via <https://autovm.eng.analog.com/admin>, however if it still fails, you'll need to retrace all steps involved in manually creating a VDI. I am recommending searching the VM/VDI name in `/home/wilmweb/avm.adsdesign.analog.com/autovm/logs/AutoVM.log`and `/home/wilmweb/avm.adsdesign.analog.com/autovm/logs/autovm_web.error_log`.

### SSL expired or need to generate a new one?

- Info specific to San Jose: <https://cad.analog.com/ssl-certificate-installation>
- Generating a new wildcard for any ADI SSL: <https://cad.analog.com/how-to-create-wild-card-ssl-certs>

## FAQs

### Want AutoVM set up at another site

You'll need to open a cadbug with the San Jose Sysadmin site. They will evaluate your site and help you out.

### Where are the logs?

Application Logs:

`/home/adsweb3/avm.adsdesign.analog.com/logs/`

Apache Logs:

`/var/log/cad/autovm/`

Starting from Dec 2019, AutoVM admin panel has added a feature allowing admins to track the logs via the browser.

After a build/rebuild is submitted, take a look under the 'Currently Building' tab. There's a link on the rightmost column to track the activities. If you log on and only see a 'dummy\_stream', you need to add yourself to this LDAP group:

cn=graylog\_ro,ou=UnixGroups,ou=global,dc=analog,dc=com

If you don't see any logs associated with that pid, please refresh the admin panel page, and re-click the 'Track It' link.

### Adding/Removing Memory/Cores Questions

- Reconfigure button is only available to users in RHEL6 (they won't see it if their VDI is RHEL5).
- Adding/removing memory to any RHEL5 machine: run `/cad/div/admin/bin/VMware_memory_increase.sh`to have changes take effect
- Adding/removing cores: system *must*be rebooted, but can be done by user through [https://autovm.eng.analog.com](https://autovm.eng.analog.com/)
- Can view user's Reboot Button attempts in `/home/wilmweb/avm.adsdesign.analog.com/autovm/logs/reboots.log`

### Add Users to AutoVM

- Source virtual environment

- ssh [adsweb3.adsdesign.analog.com](http://adsweb3.adsdesign.analog.com)
- cd /home/wilmweb/[avm.adsdesign.analog.com/autovm](http://avm.adsdesign.analog.com/autovm)
- source ../autovm\_virtenv/bin/activate.csh

- Run Add users script:

- cd APIs/
- python create\_user.py --users <space seperated user list>

You will be prompted for your Linux LDAP password. After which the script will either complete successfully or print out the errors it had while trying your request. You can double check the entries that were input into the database by going to autoVMs 'user site management' tab on the admin page and searching for the user. Ensure you reload the webpage before trying the search.

### Add Users to Sites

- Source virtual environment

- ssh [adsweb3.adsdesign.analog.com](http://adsweb3.adsdesign.analog.com)
- cd /home/wilmweb/[avm.adsdesign.analog.com/autovm](http://avm.adsdesign.analog.com/autovm)
- source ../autovm\_virtenv/bin/activate.csh

- Run modify users sites script:

- cd APIs/
- python modify\_user\_sites.py --users <space seperated user list> --sites <space seperated sites list>

This script will add the list of users to all the sites listed in the sites list. You can double check the success of all site additions for a specific user by going to the autoVM 'user site management' tab on the admin page and selecting the user.

### Removing a VM

- A VM can be removed on the admin panel, under the tab of 'Delete a VM'
- For sanity, data integrity and security purpose, A VM can only be removed by AutoVM when it is powered off.
- This only removes the VM from vCenter. It leaves the other resources (such as the DNS record, the DHCP reservation) as is. To remove the others, refer to the sections below

#### Removing DNS records

- This function CHANGES the A record and the PTR record to a reserved DNS record instead of removing them.
- For example,

- **[jdunn-lx03.adsdesign.analog.com](http://jdunn-lx03.adsdesign.analog.com)**will become **;[reservedforvdi.adsdesign.analog.com](http://reservedforvdi.adsdesign.analog.com)**
- **[sjsos-old.adsiv.analog.com](http://sjsos-old.adsiv.analog.com)**will become **;[reservedforvm.adsdesign.analog.com](http://reservedforvm.adsdesign.analog.com)**

- DO NOT use this to remove a DNS entry which is NOT in the same subnet as the VMs/VDIs.

#### Removing Using CLI

Remove VM (server)

- ```
  delete_vm.py --fqdn jdunn-server.adsdesign.analog.com --site Wilmington --removeVM --removeDNS --server
  ```

Remove VDI (client)

- ```
  delete_vm.py --fqdn jdunn-server.adsdesign.analog.com --site Wilmington --removeVM --removeDNS
  ```

### Frequently seen error messages and their meanings

#### Datastore/Template issue

The template may not be in the right place or accessible, *or*the datastore is inaccessible. Jason Dunn will generally be able to help with this. Here's what you'd see in the `/home/wilmweb/avm.adsdesign.analog.com/autovm/logs/autovm_web.error_log`:

```
Traceback (most recent call last):
  File "/home/sjweb/autovm.eng.analog.com/APIs/autovm_cli.py", line 180, in 
    DNS_comment, price, manager_email, username, name)
  File "./lib/autovm_functions.py", line 126, in create_vm_cli
    short_hostname, cpus, mem, os_template)
  File "./lib/autovm_functions.py", line 1638, in lets_clone_this_dude
    vm_name, cpus, mem)
  File "./lib/autovm_functions.py", line 1595, in create_vm
    tasks.wait_for_tasks(service_instance, [task])
  File "./lib/tools/tasks.py", line 56, in wait_for_tasks
    raise task.info.error
pyVmomi.VmomiSupport.CannotAccessFile: (vim.fault.CannotAccessFile) {
   dynamicType = ,
   dynamicProperty = (vmodl.DynamicProperty) [],
   msg = 'Unable to access file ds:///vmfs/volumes/879253f0-cc737dfa/adgtmysql',
   faultCause = ,
   faultMessage = (vmodl.LocalizableMessage) [],
   file = 'ds:///vmfs/volumes/879253f0-cc737dfa/adgtmysql'
}
```

#### DNS troubles

*DNS is what causes around 75% of issues in AutoVM, always check that you have the commented out IP reservation lines for servers and clients. Also, be sure to check the PTR file for COMMENTED OUT reservation lines.*

Conflicts of PTR records will cause issues. This generally happens when someone adds a reservation line for an IP that already has a hostname. Here's an example of what you might see in the `/var/log/cad/autovm/autovm_web.error_log`:

```
[Tue Mar 01 13:00:15 2016] [error] 2016-03-01 13:00:15,260 INFO root (admin_get) 1097:139641090291456 - reached admin panel
Traceback (most recent call last):
  File "/home/sjweb/autovm.eng.analog.com/APIs/autovm_cli.py", line 180, in 
    DNS_comment, price, manager_email, username, name)
  File "./lib/autovm_functions.py", line 88, in create_vm_cli
    ip_addr = check_DNS(site, fqdn, True)
  File "./lib/autovm_functions.py", line 456, in check_DNS
    "{0} RETURNED: {1}".format(socket_hostname, ip_addr))
Exception: lli-lx01.adsiv.analog.com: PTR RECORD ISSUE, POSSIBLE CONFLICT. PLEASE CHECK/FIX. REV LOOKUP OF aguarin-lx01.adsiv.analog.com RETURNED: 10.82.114.96
```

Another common issue is a total lack of commented out IP lines in either A record or PTR record file. This is fixed by following the setup at the top of this page. Here's an example of what you'd typically see in `/var/log/cad/autovm/autovm_web.error_log`:

```
Traceback (most recent call last):
  File "/home/sjweb/autovm.eng.analog.com/APIs/autovm_cli.py", line 180, in 
    DNS_comment, price, manager_email, username, name)
  File "./lib/autovm_functions.py", line 87, in create_vm_cli
    precached_ip = update_DNS(site, fqdn, DNS_comment, server, False)
  File "./lib/autovm_functions.py", line 375, in update_DNS
    ip_addr = fix_ip_line(dns_line)
  File "./lib/autovm_functions.py", line 671, in fix_ip_line
    ip = dns_line.split()[3]
AttributeError: 'NoneType' object has no attribute 'split'
```

Sometimes AutoVM will convert multiple IPs because the reservation lines were not created properly OR because San Jose isn't resolving changes in DNS at a remote site. (this is a Jason Dunn contact thing as it comes down to things not replicating properly across sites if that is the case. To test do a `host nameofsomevm.adsiv.analog.com`and if it returns NXDOMAIN and you've verified the actual zone files have the IP, you know it's a replication issue.) It'll cause multiple IPs to be associated with your VM you created if you try to submit a rebuild before resolving the underlying issue (to resolve: clean up DNS and ensure your reservation lines look exactly the same as the examples above and/or fix replication issues.) Here's an example of an error you might see in `/var/log/cad/autovm/autovm_web.error_log`:

```
Traceback (most recent call last):
  File "/home/sjweb/autovm.eng.analog.com/APIs/autovm_cli.py", line 180, in 
    DNS_comment, price, manager_email, username, name)
  File "./lib/autovm_functions.py", line 87, in create_vm_cli
    precached_ip = update_DNS(site, fqdn, DNS_comment, server, False)
  File "./lib/autovm_functions.py", line 401, in update_DNS
    "still got the following: ", e)
Exception: ('Checked two minutes after DNS update, and still got the following: ', Exception (gaierror(-2, 'Name or service not known'),))
```

## Software Dependencies

### Python

[http://adsgit.adsdesign.analog.com:7990/projects/AVM/repos/requirements/...](http://adsgit.adsdesign.analog.com:7990/projects/AVM/repos/requirements/browse)

### WSSH and STUNNEL

These are installed from

<https://github.com/aluzzardi/wssh>

and

`yum install stunnel`

## Release Notes

2.10.3 - added check for zombie build process and sends alert to admins

2.15.9 - added logging to Graylog and let admins search logs by pid.

# VDI Health Checker Admin Manual

VDI Health Checker is a module integrated in AutoVM system. By running the Health Checker a user can check a VDI's network connectivity and system load.  This utility is intended to allow the sysadmin to evaluate any users' VDI and potentially resolve issues they may have. Below are detailed explanations of utility of the VDI Health Checker may provide.

The VDI Health Checker can work on both the user interface and admin panel interface. Admin panel interface has the enhanced feature to help Sysadmin only.

## Modules

As the integrated module of AutoVM system, vdi health checker is designed as modules. 2 mainly additional modules are designed to add features to AutoVM, connection\_detect.py and vdi\_health\_functions.py. They are stored in the lib directory as AutoVM system, in the /lib directory. Some front codes were modified to add results.

connection\_detect.py is a module that detect the connections the users connected to VDI, Wired/Wifi/VPN etc. Based on the connections, Wired connection is stable and faster, so it would not affect the VDI performance. WLAN/VPN is not stable, it may decrease the VDI access performance.

vdi\_health\_function.py is a module that check the system load. In the module, system load/CPU usage, memory status is investigated through the top command. This module is also the main module which call connection\_detect.py and then produce the suggestions and necessary actions. So, the users and sysadmin could be easier to troubleshoot most of VDI access and performance issues.

### Connection\_Detect Module

Function: get\_vnc\_connection (fqdn, username, site)

Required input: VDI fqdn, username, site

Output: connection status

Username is the necessary parameter. We have the naming conversion to create the VDI, fqdn can be created automatically. Query the LDAP server and the user site can be set as the site parameter. So, his default fqdn would be username-lx01.site.analog.com (site was mapped based on the yaml file). In the user interface, this method is the only way to create the fqdn and the site parameter is always blank and useless. But due to users may have VDIs in other sites permanent or temporarily, the site parameter should match the VDI located. So, in the admin panel interface, the site parameter can be set diff with the default. If leave it blank, it would be also set default by querying the LDAP server. If it was set, the host fqdn will be created based on the site parameter.

There are some other functions included to support the above-mentioned functions.

### check\_rtt

Check the rtt value to separate the wireless and wired in a small site in which they shared the same IP subnet.

### check\_ip\_is\_vpn

Check the users access terminal is VPN or not.

### get\_site\_by\_username

Get the default site parameter by the username

### launch\_command\_by\_ssh

Try to run ssh “command” on remote clients. The function seems to be an enhanced function for ssh

### VDI\_Health\_Functions Module

Function: vdi\_health\_check(username, site)

Required Input: username, site

Output: Msg

Msg format and information would be detail explained in the user manual.

  
In the module, 3 Dictionaries were defined, ErrorDic, NetDic, SuggDic. ErrorDic defined messages matched to any errors we checked. NetDic defined messages the connection\_detect reply. SuggDic defined messages that after checking, any suggestions we provide to the users.

Based on username, call get\_site\_by\_username to return the user's default site. If the parameter "site" is not set, use the default site to create the user VDI FQDN. If the "site" is set other than the default, create the user VDI FQDN based on the site.

Before checking the performance, it would check the VDI status, return error messages if there are some errors exist. The common error could be like the following:

- UID error, it could be user id does not exist.
- VDI hostname error, it could be no hostname found, mostly happen on other sites.
- VDI power off, it could cause the coming check failed.
- VDI network lost/loss, it could be network issues, down or slow due to packets loss.
- VDI ssh service stop, it could the sshd service on the VDI stopped.

All error information can be found in the user guide.

SSH access is the most important check for all the subsequent check.

Try ssh to VDI to run “cat /proc/cpuinfo | grep \'model name\' | wc -l”. If the reply came back, LCPU number can be used to compare our standard CPU cores and it means SSH worked fine. If the reply failed, it means after waiting 50ms for reply and tried 5 times, nothing would receive, we assumed the SSH service is down.

VDI is always on the remote network, so network quality is also important for the VDI performance. The health checker would try to ping VDI from the management node to test, no reply or network loss would report as error. If it is fine, call network\_detect module to check the user laptop to VDI network connections. Wired connections would be our suggested network connections because wired connection is stable and faster than other connections. So, if the connection is other than wired, the suggestion part msg will add one line to suggest to wired connection.

Another issue which may decrease the VDI performance is the VDI resource usage. The common method checking the linux resource usage is to use “top” command. But the top command is real and update every minute. It would change ever minutes and the result may vary differently in batch mode. It would cause the wrong conclusions. So the function launch\_command\_by\_ssh was involved to check many times and return the every results which can be used to get statistics results and reply a more exact conclusions.

The common top results may like the following using “top -b | head -n 5”:

top - 13:57:55 up 168 days,  5:28, 26 users,  load average: 0.07, 0.02, 0.00

Tasks: 406 total,   1 running, 404 sleeping,   0 stopped,   1 zombie

Cpu(s):  0.2%us,  2.8%sy,  0.0%ni, 96.8%id,  0.2%wa,  0.0%hi,  0.0%si,  0.0%st

Mem:  32876128k total,  9285628k used, 23590500k free,   735616k buffers

Swap: 10911740k total,        0k used, 10911740k free,  2293640k cached

There are 5 lines, numbering from 0-4.

In line 0, load average shows the latest 1 min, 5 min 15 min load average which can determine the load trends, getting busy or free. But 15 min load is more straight reflect the system normally status. 1 min load high means temporarily issues. 15 min load high means the system performance issues always exist and need be checked and solved.

In a single-core CPU, the load 0 mean no CPU resource used. Load 1 mean full CPU resource usage. Load bigger than 1 means over CPU resource needed. For a multiple-core CPU or multi-sock CPU, the load will be multiple. So this is the reason we need check the LCPU and set the full load to LCPUx1.

About load details explainations refer:

<http://blog.scoutapp.com/articles/2009/07/31/understanding-load-averages>

Basically, “,” was the separator to separate the zone. Here, due the uptime over than 1 days, there would be one more day zone added. So locate the average 15 min load need some special checking. Of course, last number could be set, but for future parameter we may need, I would not prefer this way.

In line 2, all CPU usage showed there. The first zone separated by “,” include the percent of user CPU usage which affect how much user’s jobs requiring CPU. The second zone separated by “,” include the percent system CPU usage. The most part CPU usage will be the user CPU usage plus system CPU usage. In a physical Linux system, we expected the CPU usage less than 70%. But in our VDI, not all CPU resource is dedicated to VDI, we expected the CPU usage less than 60% (planned).

Memory usage seems complicated. Not all system memory was mapped to the physical memory. The memory map technology is using swap space to map higher memory address. So, line 3, line 4 are used to evaluate the memory usage. If the memory was 70% used, but the swap space is not frequently changed, it means the memory is higher than we expected, but it is OK. If the swap space change much, it would show the memory is not enough and frequency exchange between the physical memory and the disks. The disk I/O is always slower than the physical memory access and it would always cause the performance issues and need user attentions.

Based on the all top command output and the necessary conclusions were made, the return msg was assembled to reflect the conclusions. The conclusions will be showed as “suggestions” on the webpage. All message need to be showed in the webpage was returned separated by “;”.

# VDI Health Checker Users Guide

VDI Health Checker is a module integrated in AutoVM system. By running the Health Checker a user can check a VDI's network connectivity and system load.  This utility is intended to allow the user to evaluate their VDI and potentially resolve issues without the need to open a CADBUG with Linux System Administration support. Below are detailed explanations of the messages the VDI Health Checker may provide. Before opening a CADBUG, please find the message you are receiving from the health checker and ensure that you have fully evaluated the issue you are experiencing.

## Network Connectivity Messages

The most common cause for performance issues reported  for VDI's is that the machine the user is connection from, typically a Windows PC, is *connected Wirelessly* and/or is coming in though a *VPN connection.*

#### *VDI Health Check messages: Wired, Wired Suspect, Wireless, Wireless Suspect, VPN, and MAN/WAN*

Message: `Wired, VNC connection is good.`

This message indicates that your connection is wired and should not be effecting performance.

Message: `Wired Suspect, VNC connection seems good.`

At small sites it is more difficult to determine whether a system is wired or on wireless but our evaluation of the system seems to indicate that the PC you are connecting from is doing so via a wired connection and the network should not be effecting performance

Message*:*`Wireless, VNC connection is suspect, you are on a wireless connection, performance will be degraded or sporadic.`

This message indicates that your Windows PC is on a wireless connection. To resolve this issue, you will want to ensure that you have wireless turned off on your PC and that you have a physical network connection to your PC or docking station.

Message: `Wireless Suspect, VNC connection is suspect, you appear to on a wireless connection, performance may be degraded or sporadic.`

At smaller sites it is more difficult to determine whether a system is wired or on wireless but our evaluation of the system seems to indicate that the PC you are connecting from is on wireless. When you receive this message you will want to ensure that you have wireless turned off on your PC and that you have a physical network connection to your PC or docking station.

- For both of these messages, ***please note that******just because you have a wire plugged in, this does not mean that you are connected via that wired connection.*** Many PC's will default to wireless and in some cases the wired connection is disabled in the BIOS of the system. [You will need to contact IT Services for assistance with your Windows PC if you are having trouible connecting via a wired connection.](http://getit.corpnt.analog.com/)

Message: `VPN, VNC connection is going through VPN and is subject to VPN and home network limitations, performance may be degraded or sporadic.`

This message indicates that you are connected through VPN. In this case there are three issues that can degrade performance: the ADI VPN box can be slow, you can be connected to a VPN box that is not in your region, or you can have a home network issue.

- For assistance with potential VPN performance issues you will need to [contact IT Srevices](http://getit.corpnt.analog.com/), however on days where there may be large amounts of ADI Employees working from home, VPN simply becomes overloaded and slow. For example during weather events.
- For assistance in understanding the VPN system you are and should be connected to you should contact IT Services. However, for the computer savvy, you can determine your current VPN server by looking at the properties on the VPN connection and see if this server name makes sense, or have this information ready when you contact IT services.
- For assistance with your home network, you will need to debug this yourself and/or contact you Internet Service Provider.

Message: `Cross Site Access, VNC connection is not to a VDI at your local site, connection speed is subject to MAN/WAN link performance, performance may be degraded or sporadic.`

This message indicates that you are connect to a VNC server that is not within the confines of your local site, for example you may be connecting from a small site to a larger data center. In some cases your site may have been set up such that this is the standard for connecting to your Virtal machine but is some cases this may be occuring out of necessaty or by mistake.

- If you are at a site with no local R&D infrastructure and connecting back to a different sites data center to work in the R&D environment and are experiencing VDI performance issues, [please contact us via CADBUG](https://cadbug.adsdesign.analog.com/cadbug-bin/cadbug.cgi) so we can investigate the issue
- If you are connecting to a VDI at a site other than your home site, where there is an R&D infrastructure in place at your home site, you will be subject to WAN performance and should, if possible, connect to a VDI at your local site. If you do not have a VDI at your local site you can request one via the [Automatic Virtual Machine site](https://autovm.eng.analog.com/).

Message: `Wired and Wireless, Please use wired connection to get better performance.`

This message indicates that your connection are both wired and wireless, please use wired connection to get better performance.

Message: `No Connection to VDI, You are not connected to your VDI.`

This message indicates that you are not connecting your VDI at the moment.

## Error Message Defination

Message: `The user name AAA can't be found, please input a valid one.`

*Explaination:*The username cannot be found in the LDAP server. It could be a user name input error or the account was locked. Please correct and try again.

Message: `There is no VDI BBB existed in vCenter, please create one first.`

*Explaination:*The default VDI was assume [username-lx01.site.analog.com](http://username-lx01.site.analog.com). (Site is the user primary site matched in the LDAP). This error indicate that the VDI cannot be found in vCenter. If you need check the VDI status in another site, please ask Sysadmin to help check.

Message: `The VDI fqdn BBB currently powered off, please power on.`

*Explaination:*The error means the VDI power status is "Power Off". You can power on in the autovm page or you can ask Sysadmin for help.

Message: `The VDI BBB cannot be reached through the AutoVM, either external or internal network issues, please contact local network team and try again.`

*Explaination:*We tested the VDI network status from autovm web server. This error means from the web server, the VDI does not response. It would be network issues between the web server and VDI, or external network issues. Ask sysadmin to check if necessary, contact network team.

Message: `The VDI BBB can be reached, but with packet loss CCC, please contact local network team and try again.`

*Explaination:*This error means the VDI can be reached from the web server, but has packet loss. Ask sysadmin to contact network team.

Message: `The VDI BBB can't be accessed through SSH, please contact system admin and try again.`

*Explaination:*This error means VDI cannot be accessed by SSH. SSHD service can be stopped or the system is busy to response for ssh request. Call Sysadmin help.

## Suggestion Message Explaination

```
It seems VDI BBB working healthy.
```

*Explaination:*It measn everything is OK. Everything is under control. There should not be any issues.

```
Your connection is not wired, please switch to wired to improve access performance.
```

*Explaination:*It means your connections to VDI is not wired, either VPN or Wireless. It would cause the network performance low than we expected. We strongly suggested users to connect to VDI through wired connections which would have good network performance. Try to switch wired network and reconnect.

```
The VDI CPU usage seems higher than we expected, please submit to RS.
```

*Explaination:*Commonly the CPU we expected not higher than 70%. If the users are running very heavy jobs which hit CPU more than 70% and for a long time, you can get this warning. And we suggested the user to submit jobs to RS instead of running in VDI. Or you should request more CPU resource through the AutoVM page.

```
It seems the memory is not enough, suggested to add more memory if possible.
```

*Explaination:*Linux Memory control is very special. If you got this suggestions, it means, you have very frequency data exchange between the memory and the swap. If possible, you should add more memory to decrease the data exchange. Change memory can be done through the AutoVM page.

```
The memory seems OK, but the usage is more than expected.
```

*Explaination:*Refer the above explainations. The difference is there is no much swap used, but memory was used much than 70%. It means the memory is OK, but need to investigation. It was a warning.

```
Our standard vCPU is DDD, it seems your vCPU is not standard.
```

*Explaination:*It was the information message which told you how many vCPU assigned to your VDI. It would cause the result in cpu performance.You can change it through the AutoVM page.<

## AutoVM Reference Page

[https://autovm.eng.analog.com](https://autovm.eng.analog.com/)

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1398934"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3>On this page</h3><h3><ul><li><a href="#introduction">Introduction</a></li><li><a href="#autovm-admin">AutoVM Admin</a></li><li><a href="#developing-autovm">Developing AutoVM</a></li><li><a href="#site-setup">Site Setup</a></li><li><a href="#virtual-env">Virtual Env</a></li><li><a href="#troubleshooting">Troubleshooting</a></li><li><a href="#faqs">FAQs</a></li><li><a href="#software-dependencies">Software Dependencies</a></li><li><a href="#release-notes">Release Notes</a></li><li><a href="#vdi-health-checker-admin-manual">VDI Health Checker Admin Manual</a></li><li><a href="#modules">Modules</a></li><li><a href="#vdi-health-checker-users-guide">VDI Health Checker Users Guide</a></li><li><a href="#network-connectivity-messages">Network Connectivity Messages</a></li><li><a href="#error-message-defination">Error Message Defination</a></li><li><a href="#suggestion-message-explaination">Suggestion Message Explaination</a></li><li><a href="#autovm-reference-page">AutoVM Reference Page</a></li></ul></h3><h3>Related articles</h3><p></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p></p></div></td></tr></tbody></table>
