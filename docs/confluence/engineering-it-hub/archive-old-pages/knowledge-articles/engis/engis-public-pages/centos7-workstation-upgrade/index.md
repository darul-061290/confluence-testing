# CentOS7 Workstation Upgrade

**Original:** <https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337021879/CentOS7+Workstation+Upgrade>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 119326829 |
| Space | ENGIS |
| Created | 2019-12-13T14:29:44.964-05:00 |
| Created by | Jerry Hershkowitz |
| Last updated | 2023-11-29T08:24:16.205-05:00 |
| Last updated by | Unknown User (jdunn) |
| Version | 7 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

This is a late-2019, early 2020 project.

# Motivation

We are going to test and consider deploying CentOS7 on workstations and compute nodes instead of RHEL7 for the reasons below:

►Similarity to Red Hat

- Since CentOS is built using the same source code as Red Hat, it is binary compatible
- This is common practice for large companies to not have a 1:1 machine:subscription with Red Hat

►Cloud

- Red Hat does not have a licensing model for bursting into the cloud
- Using CentOS will allow us to deploy as many cloud instances as we want

►Financial

- About 2/3 of our Red Hat license cost is (~5000) Workstations
- Significant savings can be made by moving our workstation class machines to CentOS

►Upgrade plan

- Since we need to upgrade our platform (since the industry-wide roadmap is moving beyond RHEL 6.x), only slightly more resources needed to deploy CentOS7
- (If) we need to revert to RHEL7, we will be able to do so relatively easily (all work will not be lost)

# Links

[CentOS7 OS Initial bugs and fixes](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337281432)

[CentOS7 Top Level Test Plan](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337281477)

[CentOS7 EDA Vendor Information](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337281231)
