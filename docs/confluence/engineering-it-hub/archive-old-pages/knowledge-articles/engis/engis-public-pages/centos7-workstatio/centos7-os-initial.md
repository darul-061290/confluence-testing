# CentOS7 OS Initial bugs and fixes

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337019718/CentOS7+OS+Initial+bugs+and+fixes](centos7-os-initial.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 116046530 |
| Space | ENGIS |
| Created | 2019-11-15T08:42:33.275-05:00 |
| Created by | Unknown User (jdunn) |
| Last updated | 2020-08-05T04:22:54.811-04:00 |
| Last updated by | Bob Lansley |
| Version | 30 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

Please use the following form to track any problems you find with CentOS7.

<span id="problem-description"></span><span id="reporter"></span><span id="assignee"></span><span id="resolved"></span><span id="fix"></span><span id="additional-notes"></span>

| Problem description | Reporter | Assignee | Resolved | Fix | Additional Notes |
| --- | --- | --- | --- | --- | --- |
| Puppet manifest updates needed for CentOS | Conor/Bob/Jason | Jason | Yes | Added CnetOS to manifests where previously it was RedHat or RedHatEnterpriseWorkstation |  |
| No startup information in virtual console in vsphere | Conor | Jason | Yes | Fix create\_ks\_config.sh script to default to multi-user instead of graphical default | I think it's something in puppet causing this from minimal testing. |
| ETX must be uninstalled then reinstalled. | Conor/Jason | Jason | Yes | - Jason implemented fix to ETX install script. - Puppet updated to use new ETX script in Limerick and US. |  |
| Firewall manifest needs to be updated to include firewalld rules for SDC | Conor/Bob | Bob |  | Create firewalld rules for ETX and VNC | /cad/adi/admin/puppet/files/firewall/public.xml.rhel7.etxcn.vnc |
| tmpwatch manifest needs to be updated as KRB credential cache's name changed | Conor | Bob |  | After running for several months now it seems this is not required for CentOS and presumably RHEL7  5th Aug - Notice some issues mounting /cache/picache after period of inactivity. Syuspect this could be due to user credential cvache being removed from /tmp after 10 days. | - /tmp/krb5cc\_machine\_ANALOG.COM changed to /tmp/krb5ccmachine\_ANALOG.COM in Centos/Rhel 7 - tmpwatch cron no longer exists in RH7/CentOS7 instead it is serviced by:    - /usr/lib/systemd/system/systemd-tmpfiles-clean.timer   - /usr/lib/systemd/system/systemd-tmpfiles-clean.service   - /etc/tmpfiles.d/\*.conf   - /run/tmpfiles.d/\*.conf   - /usr/lib/tmpfiles.d/tmp.conf - systemd-tmpfiles --clean tmp.conf  (useful for testing) |
| Linux email reply-to appears as username@FQDN of sending host client | Conor | Bob |  | Create null client mail config for postfix | - /cad/adi/admin/puppet/files/postfix/[null\_client.cf](http://null_client.cf) |
| /etc/redhat-release does not have 'Red Hat' in it, and some apps may have a problem with this | Alan/Jason | Jason | Yes | Dave M made changes to modules so that we can link /etc/centos-release-upstream to /etc/redhat-release.  This is done in puppet | - /etc/redhat-release is a link to /etc/centos-release - Could change it to link to /etc/centos-release-upstream |
| MATE has different binary to start, will cause problems with ETX/VNC needing different profiles | Jason | Jason | Yes | Linked /bin/gnome-session → /bin/mate-session | For VNC need to set /etc/sysconfig/desktop to DESKTOP=GNOME |
| Add finger and ksh packages | Alan/Jason | Jason | Yes | Added to packages manifest |  |
| Old version of Firefox installed and set as launcher | Bob |  |  | Remove firefox using packages manifest and /usr/share/applications/firefox.desktop launcher in misc\_files manifest |  |
| Firefox/Chome updates | Jason | Jason | Yes | Chrome 78 and FF 70 both installed for CentOS7 in CSCD |  |
| git flow fails | Keith |  |  |  | Pretty sure this is something new as this was used previously in RHEL7 without failure.  [kpike@kpike-lx01]> git flow File "/cad/adi/apps/gnu/linux/x86\_64/7/bin/git-flow", line 58 except (GitflowError, GitCommandError), e: ^ SyntaxError: invalid syntax  Unknown User (kpike) , this is a python 3 error. Except statements in Python 3 have to be "except <Error> as e:". The "as" syntax is backwards compatible to 2.6 I think? |
| /cad/local/bin/passwd wrapper not working | Richard Adams | Dave M and Rich | Yes | package pam\_krb5 had to be installed on all CentOS systems |  |
| mail config not setup | Conor |  | No | Bob has first pass null mail client config | No mail config in place yet |
| DG fails to install properly on CentOS7 | Jason/Dave |  |  |  |  |
| Need to remove shutdown/reboot option | Jason |  |  |  |  |
| acroread fails to find the correct libraries | Conor |  |  |  | sudo yum provides [libgdk\_pixbuf\_xlib-2.0.so](http://libgdk_pixbuf_xlib-2.0.so).0 sudo yum provides [libgtk-x11-2.0.so](http://libgtk-x11-2.0.so).0  Are we still supporting this? The version of acroread is very out of date as Adobe no longer supports Linux releases of it. |
| dos2unix ( not there ) | Dionis |  |  |  |  |
| ApacheDirectoryStudio - does not load, but respawns eventually taking up all the memory | Dionis |  |  |  |  |
| ldapcat Error: Perl module "Net::LDAP" was not found. On a RHEL system you can usually install it (as root) with -  **yum install perl-LDAP ← run as root works**  Do you want to to pre-install ? | Dionis | Jason | Yes | perl-LDAP set to install on all C7 RH7 systems via puppet. |  |
| OpenManage does not install on Dell CFL's | Bob | Bob |  |  | Needs RHEL7 RPMs and hack to install script |
