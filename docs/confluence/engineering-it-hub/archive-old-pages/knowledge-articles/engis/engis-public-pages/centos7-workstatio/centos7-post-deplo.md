# CentOS7 post deployment issues

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337022633/CentOS7+post+deployment+issues](centos7-post-deplo.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 189007224 |
| Space | ENGIS |
| Created | 2020-08-14T03:33:45.159-04:00 |
| Created by | Bob Lansley |
| Last updated | 2020-09-04T09:28:51.245-04:00 |
| Last updated by | Bob Lansley |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

This area to be used to log issues following deployment.

<span id="problem-description"></span><span id="reporter"></span><span id="assignee"></span><span id="resolved"></span><span id="fix"></span><span id="additional-notes"></span>

| Problem Description | Reporter | Assignee | Resolved | Fix | Additional Notes |
| --- | --- | --- | --- | --- | --- |
| User credential cache being removed after 10 days inactivity | Bob Lansley | Bob Lansley | Deployed via puppet 4th Sept 2020 | Replicate tmp.conf in /etc/tmpfiles.d/tmp.conf with 30d expiry | Manifests as returning users getting permission issues on KRB mounts, resolved by running kinit   - tmpwatch cron no longer exists in RH7/CentOS7 instead it is serviced by:    - /usr/lib/systemd/system/systemd-tmpfiles-clean.timer   - /usr/lib/systemd/system/systemd-tmpfiles-clean.service - Conf files in order of precedence   - /etc/tmpfiles.d/\*.conf   - /run/tmpfiles.d/\*.conf   - /usr/lib/tmpfiles.d/tmp.conf - systemd-tmpfiles --clean tmp.conf  (useful for testing) |
| Automount issues with global\_auto.home, auto.rhome and /net | Bob Lansley |  |  |  | Manifests as:   - Multiple mounts on /tmp/.glbl\_home.XXX (EMEA only, as not using the qtree creation) - Multiple /rhome mounts to non-existent locations - File ownership issues with /net (often appearing as nobody:nobody) |
| Mail config issues | Unknown User (jdunn) |  |  |  | Possibly only an issue at U.S. locations.  EMEA using null client mail config for postfix to resolve email reply-to appearing as username@FQDN of sending host client.   - /cad/adi/admin/puppet/files/postfix/[null\_client.cf](http://null_client.cf/) |
| Time issues reported in CS | Unknown User (jdunn) |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
