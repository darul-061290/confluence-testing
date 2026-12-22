# CentOS7 site cutover activities

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="centos7-site-cutov.md">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337023366/CentOS7+site+cutover+activities</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>165282022</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2020-05-26T05:09:39.789-04:00</td></tr><tr><th>Created by</th><td>Bob Lansley</td></tr><tr><th>Last updated</th><td>2020-06-15T09:23:18.008-04:00</td></tr><tr><th>Last updated by</th><td>Unknown User (jdunn)</td></tr><tr><th>Version</th><td>5</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

## Overview

There are two main tasks at cutover. These are to:

1. Upgrade, and rename where necessary, all CFL
2. Complete any outstanding VDI upgrades to CentOS

Whilst the cutover is going to be a significant task at larger sites there is a reasonable amount of preparation work than can be completed ahead of cutover date.

## CFL renaming

1. Gather CFL details and generate new hostname map
   1. /cad/adi/admin/bin/CFLinventory creates domainCFL.csv that lists oldname,model,cpu,newname.macaddress,israb
2. Add new CFL ethers values into LDAP
   1. /cad/adi/admin/bin/updateCFLethers uses the generated domainCFL.csv from step 1
3. **RAB:** Create CNAME for new hostname to existing hostname
4. **RAB:** Lichao needs to rename the CFL in the RAB database
   1. NOTE: A copy of the puppet controlled limits.conf file will becreated in the regional puppet file repository. This is to avoid issues with hostname mismatches between prep work and cutover. The old files shoul dbe removed after cutover e.g. /cad/local/rab/limits/limits.conf.old\_hostname
5. Remove old hostname entries [Satellite Server](http://Satellite Serverhttps//adsrhnsat.adsdesign.analog.com). A sat server admin will be able to bulk delete.
   1. **NOTE:** The bootstrap will fail to re-register a CFL with a different hostname if the old entry still exists.
6. Create the kickstart files for all CFL's using the current hostname:
   1. ./create\_ks\_config.sh CFLhostname -m XXX -o 7 -lu6 -O [emea\_engis@analog.com](mailto:emea_engis@analog.com) -s d -t s -g RELEASE -f CENTOS -z -Z  
      where XXX = 630, 730, B200 or other (default)
7. Run reboot\_net\_install\_linux with the current hostname on CFL
8. Update DNS (cfl and cfl-drac)
9. Reboot all CFL
   1. **Note:** Depending on the number of CFL and infrastructure constraints it may be prudent to split the list into batches of upgrades to reduce load on the network, NetApp and Sat Server infrastructure
10. Rename the hosts in the site RS config file and run badmin reconfig

## VDI migration

The hope is that the majority of users will have self upgraded ahead of the cutover date published for each site.

At cutover any remaining VDI at the site will need to be upgraded to CentOS.

1. Generate a short hostname list of these remaining systems. For example:
   1. sudo /cad/adi/admin/dsh/dsh -c -m `/cad/adi/admin/bin/dsh\_nodes.sh -dmundesign -tw` lsb\_release -i | grep lx01 | grep RedHatEnterpriseWorkstation | awk -F. '{print $1}'
   2. If you are migrating VDI at a consolidation site it is best to split your host groups into 2 groups:
      1. Machines that DO NOT need their IP changed
      2. Machines that DO need their IP changed.
      3. AutoVM seemed happier when the batches of machines provided to the admin upgrade page were of only one type or the other.
2. Log in to [AutoVM](https://autovm.eng.analog.com)and select the "Upgrade VM OS" tab from the Admin Panel
3. Paste the list of hostnames into the hostname field
4. Set OS and Build Type to CentOS 7.6 Client
5. If needed select "Consolidate Subnets"

**Note:** Depending on the number of VDI and infrastructure constraints it may be prudent to split the list into batches of upgrades to reduce load on the network, NetApp and Sat Server infrastructure

## Guest Machines

Guest machines are being configured differently to enable kerberos on them.

1. CentOS7 guest machines
   1. Build as many <site>c7etxguest# hosts as are appropriate for the site
   2. Add them to the guest pool in ETX
   3. Verify <site>c7guest has been built and CNAME'd to guest.<domain> in DNS.
2. RHEL 6 guest machines
   1. Build a <site>rh6guest machine if not already exists (can/should we use existing <site>rh6guest1)
   2. Set guestrh6 CNAME to <siterh6guest, mentioned previously
   3. Build <site>rh6etxguest# machines
   4. dd above machines to ETX guest pool for RH6.
3. After changing the 'guest' CNAME (or any others, you'll need to update the ssh keys for immediate access:
   1. Run this for the hostname you want to correct in the system known\_hosts files: /cad/adi/admin/ssh/bin/scan\_pub.sh <HOSTNAME>
