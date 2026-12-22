# CentOS 7 support at ADI

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="centos-7-support-a.md">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337021114/CentOS+7+support+at+ADI</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>123569871</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2020-01-15T16:25:50.257-05:00</td></tr><tr><th>Created by</th><td>Alan Refalo</td></tr><tr><th>Last updated</th><td>2020-02-05T11:43:54.591-05:00</td></tr><tr><th>Last updated by</th><td>Alan Whooley</td></tr><tr><th>Version</th><td>8</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

## Summary

ADI has been investigating our next Linux desktop platform to follow on from RedHat Enterprise Linux (RHEL) 6.x.  For the last 10+ years, we have been using RedHat Linux as the standard for all Linux development.  At this point, ADI is planning to use CentOS 7 rather than RHEL 7.

### What is CentOS?

To understand what CentOS is you must first understand that RedHat Enterprise Linux is assembled from open source components to form a consistent and supportable open-source operating system.  The thing that is unique about RHEL is that while they define a specific version of the OS, for instance, RHEL 7, as a collection of specific versions of the packages when it gets released, they do backport various bug and security fixes to those fixed versions.  Then from there, they have to release all the code back into open source.

CentOS takes all the open-source components that makeup RHEL, removes all RedHat branding and then build them in the same way that RHEL is built.  What this does is make an OS that is binary compatible with RHEL. What you do not get with CentOS is the enterprise-level support one gets, and pays for, with RHEL.

From the [CentOS Wiki](https://wiki.centos.org/) () :

*"CentOS Linux is a community-supported distribution derived from sources freely provided to the public on Red Hat or CentOS git for Red Hat Enterprise Linux (RHEL). As such, CentOS Linux aims to be functionally compatible with RHEL. The CentOS Project mainly changes packages to remove upstream vendor branding and artwork. CentOS Linux is no-cost and free to redistribute. Each CentOS version is maintained until the equivalent RHEL version goes out of general support. A new CentOS version is made available once a new RHEL version is rebuilt - approximately every 6-12 months for minor point releases and several years for major version bumps. The length of time the rebuild takes varies from weeks for point releases to months for major version bumps. This results in a secure, low-maintenance, reliable, predictable and reproducible Linux environment."*

### Why is it a good choice for ADI?

The reason we are investigating CentOS, as opposed to just using RHEL, is about flexibility and cost.  We are already planning for a future where design workloads will be able to burst into a cloud-based compute environment.  For this to work, we need to have OS that we can quickly spin up thousands of new instances and then remove them when the workloads are completed.  CentOS will give us that flexibility while maintaining compatibility with RHEL, as well as saving money.

ADI's peers are also trending towards CentOS as the standard OS, for the same reasons ADI has decided to migrate to CentOS.  We have talked to a number of other semiconductor companies and have found that most of them are already using CentOS as their primary platform, the companies include Nvidia, Marvell, Xilinx, AMD, Synopsys, and Broadcom.

### Risk Analysis

The main risk is that a tool developer and verified on an RHEL based environment will behave differently in a CentOS-based environment, leading to a negative impact on a development's safety goal(s). ADI has assessed this risk as  low due to the following factors:

- As captured above, CentOS is binary compatible with RHEL, where RHEL is the main development platform by our EDA vendors.
- ADI has a pre- and post-deployment plan giving a high level of confidence that if a particular tool has issues running on a CentOS environment that it will be caught.
- All tools used in the development of a safety-related part will be individually assessed on their Tool Confidence Level.  Confidence in the tool's output will need to be justified, independent of the OS the tool is running on.
- Based on conversations with both our industry peers and tool vendors there is an industry trend towards CentOS as the OS system.

### Pre-Deployment Plan

Prior to deploying CentOS7 on user systems, the EE team has developed a pre-deployment test plan to ensure that both the inhouse and vendor provide tools used in ADI's development environment will continue to operate as expected under CentOS. The details of this test plan and its associated outcomes can be found in the [CentOS7 Top Level Test Plan](centos7-top-level.md)

ADI also engaged with our main tool vendors to understand their support model for CentOS. Specific details of their feedback can be found in [CentOS7 EDA Vendor Information](centos7-eda-vendor.md). The general position is that while they officially develop on and support RHEL7, their expectation is that their tools will work on CentOS given that it is binary compatible to RHEL, and they will support CentOS-based installations if any reported issues can also be reproduced on RHEL systems. ADI intends to maintain a pool of RHEL7 systems for tool debug purposes.

### Post Deployment Plan

ADI will maintain a small pool of RHEL systems that are equivalent in version to the CentOS version deployed to user systems. These systems will be used to carry out cross-platform testing if/when issues do arise with vendor software. ADI will also continue to work with our tool vendors to understand their CentOS support roadmap and adapt our strategy if required at any stage.

### Conclusion

ADI assessment/viewpoint that CentOS7 and RHEL7 are binary compatible, that both are built from the same source, with CentOS re-branding, and thus they can be treated as one and the same. Adopting CentOS rather than RHEL in our development environment is of very low risk and is not envisaged to have a safety impact on our developments.
