# 1 What Changed

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337022520/1+What+Changed](1-what-changed.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1249559243 |
| Space | ENGIS |
| Created | 2024-11-05T19:02:01.495-05:00 |
| Created by | Jeff Putsch |
| Last updated | 2024-11-05T19:21:16.215-05:00 |
| Last updated by | Jeff Putsch |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

## What was the upgrade

On  the entire Perforce infrastructure was upgraded:

**Commit Server:**

1. The commit server, previously located in Wilmington was moved to Ashburn.
2. The commit server has been moved to new, larger, hardware.
3. There are now 4 servers that could serve as a commit server:
   1. A primary server in Ashburn
   2. An high availability standby in Asburn
   3. Two standby servers in San Jose providing business-continuity  and/or disaster recovery coverage in a high availability setup.
4. All commit server OSes are running RedHat 8.10
5. The commit server is no longer directly accessible by users, all access shall be via Edge servers.
**Edge Servers:**  

1. All edge servers have been replaces with new VMs running RedHat 8.10
2. Memory sizes on most Edge servers has been increased.
3. All edge servers now have a name of "p4e.<domain>" where "<domain>" is the domain of the corresponding SDC. See the table to the right. These names are implemented as CNAMES (aliases) in DNS allowing for future updates and moves with less impact to users and systems.
4. All old edge server names have been replaced with a CNAME (alias) pointing to the new name.
5. The edge servers in Cairo and AWS Gov Cloud were retired.
