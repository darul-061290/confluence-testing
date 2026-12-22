# Post dgdaemon libz segfault issues: DG audit and tidy up

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337019157/Post+dgdaemon+libz+segfault+issues+DG+audit+and+tidy+up](post-dgdaemon-libz.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1355454526 |
| Space | ENGIS |
| Created | 2025-03-10T04:48:13.118-04:00 |
| Created by | Bob Lansley |
| Last updated | 2025-04-29T13:55:07.494-04:00 |
| Last updated by | Guy Girardeau |
| Version | 95 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

### Actions to take:

1. Ensure ssh hostkeys are correct to all CFL
2. Ensure DG is installed and running on all CFL
3. Ensure /dgagent/prcsflgs.dat has been updated

### ssh hostkey audit:

The ssh hostkeys need to be re-added to the sitewide ssh\_known\_hosts files. To do this re-run the setup\_ssh script and then run puppet on each host and the admin box.

On the site admin box as root:

1. Build a list of known CFL hosts:
   1. grep HOST ${RS\_HOME}/config/servers | grep -v "//" | awk '{print $2}' > /tmp/currentCFL.lis
2. Build a list of ssh errors
   1. /cad/adi/admin/dsh/dsh -f /tmp/currentCFL.lis -c 'uptime 2>&1 1>/dev/null' 2>> /tmp/sshErrors
3. Create a host list
   1. grep WARNING /tmp/sshErrors | awk -F: '{print $1}' > /tmp/sshHostkeyErrors.lis
4. Run a dsh to recreate the ssh hostkey in ssh\_known\_hosts
   1. /cad/adi/admin/dsh/dsh -f /tmp/sshHostkeyErrors.lis /cad/adi/admin/ssh/bin/setup\_ssh.sh -k
      1. **Note:** Do not use the -c (concurrent flag here)
5. Run puppet agent on these hosts to update local ssh\_known\_hosts
   1. /cad/adi/admin/dsh/dsh -f /tmp/sshHostkeyErrors.lis -c puppet agent -t
6. Run puppet agent on the admin box
   1. puppet agent -t
7. Verify ssh is now clean
   1. /cad/adi/admin/dsh/dsh -f /tmp/sshHostkeyErrors.lis uptime

### DG audit:

1. Use the CFL list generated in step 1 to run a dsh against all CFL
   1. /cad/adi/admin/dsh/dsh -f /tmp/currentCFL.lis -c 'ls -altr /dgagent/prcsflgs.dat' > /tmp/prcsflagsCheck.log
   2. **Note:** Any standard output may indicate an issue with the remote box that needs investigation, for example:
      1. cfl08026: ssh\_exchange\_identification: Connection closed by remote host
      2. cfl11006: ls: cannot access '/dgagent/prcsflgs.dat': No such file or directory
      3. cfl07016: Connection timed out during banner exchange
2. Validate the prcsflagsCheck.log (file size should be 31757)
   1. grep -v 31757 /tmp/prcsflagsCheck.log
   2. Anything shown is an error
3. Investigate and resolve issues where DG has not updated the /dgagent/prcsflags.dat file

### Hosts with issues:

<span id="fqdn-hostname"></span><span id="issue"></span><span id="resolution"></span><span id="comments"></span>

|  | FQDN Hostname | Issue | Resolution | Comments |
| --- | --- | --- | --- | --- |
|  | cfl08029.adbvdesign | prcsflags.dat not up to date | remove dg, reboot | Up to date |
|  | cfl09035.adbvdesign | prcsflags.dat not up to date | remove dg, reboot | Up to date |
|  | cfl08039.adbvdesign | prcsflags.dat not up to date | remove dg, reboot | Up to date |
|  | cfl10012.adbvdesign | prcsflags.dat not up to date | remove dg, reboot | Up to date |
|  | dlnx417.adbvdesign | prcsflags.dat not up to date |  | Need to query requirement for this host |
|  | cfl08026.adbvdesign | Up but unresponsive | Rebooted | R630 no idrac |
|  | cfl11006.adbvdesign | No prcsflags.dat file | remove dg, reboot | Up to date |
|  | cfl07016.adbvdesign | System offline | Rebooted | Up to date |
|  | cfl08008.bdcdesign | System offline |  | prcsflags.dat is up to date |
|  | cfl08001.bdcdesign | System offline |  | prcsflags.dat is up to date |
|  | cfl11014.bdcdesign | No prcsflags.dat file | jobs running , did hclosed the machine,waiting for jobs to complete | prcsflags.dat is up to date |
|  | cfl11009.bdcdesign | No prcsflags.dat file | removed dg, rebooted | prcsflags.dat is up to date |
|  | cfl11006.bdcdesign | No prcsflags.dat file | removed dg, rebooted |  |
|  | cfl11007.bdcdesign | No prcsflags.dat file | removed dg , since jobs are running did 'hclose\_until\_reboot',pending |  |
|  | cfl11002.bdcdesign | prcsflags.dat not up to date | jobs running , did hclosed the machine,waiting for jobs to complete |  |
|  | cfl10001.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl09021.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl11013.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl10020.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl09034.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl10025.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl07038.bdcdesign | prcsflags.dat not up to date |  | prcsflags.dat is up to date |
|  | cfl09009.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl10024.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl11003.bdcdesign | No prcsflags.dat file |  |  |
|  | cfl10002.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl10009.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl10006.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl09031.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl07044.bdcdesign | prcsflags.dat not up to date |  | prcsflags.dat is up to date |
|  | cfl10017.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl10008.bdcdesign | prcsflags.dat not up to date |  |  |
|  | cfl11008.bdcdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11004.bdcdesign | No prcsflags.dat file |  |  |
|  | cfl11013.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11012.adgtdesign | No prcsflags.dat file |  | prcsflags.dat is up to date |
|  | cfl11020.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11016.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11011.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11008.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11007.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11019.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11009.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11032.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11010.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11003.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11027.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11014.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11033.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11015.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11004.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11018.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11030.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11002.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11036.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11021.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11022.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11026.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11034.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11025.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11025.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11037.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11028.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11029.adgtdesign | No prcsflags.dat file | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl07001.adgtdesign | System offline | Removed conflict IP | prcsflags.dat is up to date |
|  | cfl07002.adgtdesign | System offline | Removed conflict IP | prcsflags.dat is up to date |
|  | cfl11035.adgtdesign | prcsflags.dat not up to date | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl10005.adgtdesign | prcsflags.dat not up to date | Closed in rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl11023.adgtdesign | prcsflags.dat not up to date | Closed to rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl09020.adgtdesign | prcsflags.dat not up to date | Closed to rs wait for job to finished, remove dg, reboot | prcsflags.dat is up to date |
|  | cfl07004.engeu1 | Not responsive | Rebooted | Up to date |
|  | cfl09014.engeu1 | Not booting-hw errors |  |  |
|  | cfl10024.engeu1 | Not booting-hw errors |  | Retired |
|  | cfl11051.engeu1 | No prcsflgs.dat file | remove dg, reboot, reinstalled DG | Up to date |
|  | cfl11019.engeu1 | No prcsflgs.dat file | remove dg, reboot, reinstalled DG | Up to date |
|  | cfl10033.engeu1 | prcsflags.dat not up to date |  | Up to date |
|  | cfl11001.engeu1 | prcsflags.dat not up to date | remove dg, reboot | Up to date |
|  | cfl11003.engeu1 | prcsflags.dat not up to date | remove dg, reboot | Up to date |
|  | cfl11004.engeu1 | prcsflags.dat not up to date | remove dg, reboot | Up to date |
|  | cfl07005.engeu1 | prcsflags.dat not up to date | remove dg, reboot | Up to date |
|  | cfl11040.engeu1 | prcsflags.dat not up to date |  | Up to date |
|  | cfl08034.engeu1 | prcsflags.dat not up to date | remove dg, reboot | Up to date |
|  | cfl11002.engeu1 | prcsflags.dat not up to date | remove dg, reboot | Up to date |
|  | cfl10031.engeu1 | prcsflags.dat not up to date | remove dg, reboot | Up to date |
|  | cfl10010.engeu1 | prcsflags.dat not up to date | remove dg, reboot | Up to date |
|  | cfl06006.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | cfl06010.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | cfl06013.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | cfl06017.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Machine won't boot up |
|  | cfl06025.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | cfl08035.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | dacsrv4.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | palladium1.adsdesign | prcsflags.dat not up to date |  | OS not supported (RHEL6.9) |
|  | palz2srv1.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | palz2srv2.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | px2srv1.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | px2srv2.adsdesign | prcsflags.dat not up to date | Re-installed DG | Up to date |
|  | rfwsrv10.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | rfwsrv13.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | rfwsrv15.adsdesign | prcsflags.dat not up to date |  | /cad/adi/admin/verdasys/scripts/install.verdasys: No such file or directory |
|  | rfwsrv18.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | rfwsrv19.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | rfwsrv9.adsdesign | prcsflags.dat not up to date | Re-installed DG, reboot | Up to date |
|  | cfl11020.adbldesign | prcsflags.dat not up to date | remove dg, reboot |  |
|  | cfl11054.adbldesign | prcsflags.dat not up to date | remove dg, reboot |  |
|  | cfl11019.adbldesign | prcsflags.dat not up to date | jobs running , did hclosed the machine,waiting for jobs to complete |  |
|  | cfl11062.adbldesign | prcsflags.dat not up to date | jobs running, did hclosed the machine,waiting for jobs to complete | Up to date |
|  | cfl11022.adbldesign | prcsflags.dat not up to date | jobs running, did hclosed the machine,waiting for jobs to complete | Up to date |
|  | cfl11051.adbldesign | prcsflags.dat not up to date | jobs running, did hclosed the machine,waiting for jobs to complete | Up to date |
|  | cfl11052.adbldesign | prcsflags.dat not up to date | jobs running, did hclosed the machine,waiting for jobs to complete | Up to date |
|  | cfl11024.adbldesign | prcsflags.dat not up to date | remove dg, reboot |  |
|  | cfl11017.adbldesign | DG not installed | RAB-ehp2 |  |
|  | cfl11038.adbldesign | DG not installed | RAB-ehp2 |  |
|  | cfl11031.adbldesign | DG not installed | RAB-ehp2 |  |
|  | cfl11050.adbldesign | DG not installed | RAB-ehp2 |  |
|  | cfl09028.adbldesign | DG not installed | jobs running, did hclosed the machine,waiting for jobs to complete | Up to date |
|  | cfl09023.adbldesign | DG not installed | jobs running, did hclosed the machine,waiting for jobs to complete | Up to date |
|  | cfl11016.adbldesign | DG not installed | jobs running, did hclosed the machine,waiting for jobs to complete |  |
|  | cfl11025.adbldesign | DG not installed | RAB-ehp2 |  |
|  | cfl11008.adbldesign | DG not installed | RAB-ehp2 |  |
|  | cfl11007.adbldesign | DG not installed | jobs running, did hclosed the machine,waiting for jobs to complete |  |
|  | cfl11058.adbldesign | DG not installed | jobs running, did hclosed the machine,waiting for jobs to complete |  |
|  | cfl08028 | prcsflags.dat not up to date | remove dg, reboot |  |
