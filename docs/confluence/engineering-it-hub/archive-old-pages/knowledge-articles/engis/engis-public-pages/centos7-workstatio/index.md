# CentOS7 Workstation Upgrade

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="index.md">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337021879/CentOS7+Workstation+Upgrade</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>119326829</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2019-12-13T14:29:44.964-05:00</td></tr><tr><th>Created by</th><td>Jerry Hershkowitz</td></tr><tr><th>Last updated</th><td>2023-11-29T08:24:16.205-05:00</td></tr><tr><th>Last updated by</th><td>Unknown User (jdunn)</td></tr><tr><th>Version</th><td>7</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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

[CentOS7 OS Initial bugs and fixes](centos7-os-initial.md)

[CentOS7 Top Level Test Plan](centos7-top-level.md)

[CentOS7 EDA Vendor Information](centos7-eda-vendor.md)
