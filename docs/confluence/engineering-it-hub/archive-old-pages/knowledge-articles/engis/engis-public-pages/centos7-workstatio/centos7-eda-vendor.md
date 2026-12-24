# CentOS7 EDA Vendor Information

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337021812/CentOS7+EDA+Vendor+Information</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>119326849</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2019-12-13T14:35:33.970-05:00</td></tr><tr><th>Created by</th><td>Jerry Hershkowitz</td></tr><tr><th>Last updated</th><td>2020-05-07T11:51:23.435-04:00</td></tr><tr><th>Last updated by</th><td>Alan Whooley</td></tr><tr><th>Version</th><td>20</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

- [Major Vendors](#major-vendors)
- [Minor Vendors](#minor-vendors)

# Major Vendors

## Cadence

Cadence's [Compute Platform Roadmap](https://www.cadence.com/content/dam/cadence-www/global/en_US/documents/support/cadence-platform-support-plan.pdf) for 2018-2020 shows RHEL 6.5+ and RHEL7 as "Supported", and CentOS 7 (and CentOS 6.5+) as supported for "Selected Products".  Alan Refalo got a clarification from Cadence (from Alberto Yap in Cadence "Platform Services" department, via Jeremy Gelbwachs), in July, 2019, that explained that "Selected" means only those products that are used by Cadence customers on CentOS.  Alan also received further clarifications and assurances from Cadence.

From Adam Sherer via email to Alan Whooley on 2020-01-09:

*"Red Hat is generally supported by Cadence, but CentOS is only supported on a reactive product-by-product basis. Since Red Hat and CentOS track the same version numbers, the products that do support CentOS often provide support similar to the corresponding Red Hat version as cited on [Cadence.com](http://Cadence.com). It is important to note that while Red Hat is staffed to respond to bugs, CentOS is not because it is an open-source development. This fact also affects the Cadence ability to provide reactive support for CentOS."*

From Craig Kemp via email to Aidan Hennessy on 2020-01-24, specifically in relation to Virtuoso.

*"Since CentOS is an “unofficial OS” (community-driven, with no commercial support or backing), we are challenged to provide full support because we have no way to know each and every local version of CentOS is actually the same and 100% compatible with the RHEL source from which it is derived. What this means is for a product like Virtuoso where we do not have official support, we will make our best efforts to recreate any issues, but if we can’t reproduce the issue, we will ask you to recreate it on a supported OS.*  
*All that said, Virtuoso runs on CentOS and we’ve had no issues from customers who are “unofficially” using it.  So we have no concerns with ADI using it – in the very unlikely event you run into CentOS specific issues, we will work with you to figure out how to report/resolve."*

A significant number of Cadence's products produce an "Unsupported OS" related message on start-up when launched on CentOS. ADI is engaged with Cadence since early 2020 to have these messages removed from their tools and for Cadence to publish clearer, more up to date information as to their support for CentOS.

## Synopsys

Synopsys's [Compute Platforms Roadmap](https://www.synopsys.com/support/licensing-installation-computeplatforms/compute-platforms/compute-platforms-roadmap.html) web page, as viewed in Dec. 2019, shows that their "Foundation" releases O (2018.06-2018.12), P (2019.03-2019.09) and Q (2019.12 - 2020.06) all fully support CentOS 6.6+ and CentOS 7.x (as well as RHEL 6.6+ and 7.x).  The web page does not show plans beyond the Q Foundation series.

## Mentor

As of 2020-05-07 Calibre supports the CentOS operating system An excerpt from Mentor's Calibre Platform Support Overview and Roadmap:

*"The Calibre toolset is supported for use with the Linux® operating system systems supplied by Red Hat, CentOS, and SUSE. <snip>**CentOS Linux is a community-driven free software effort that is derived from the sources of Red Hat Enterprise Linux (RHEL). The Calibre product line is tested and qualified with both RHEL and CentOS, and any references to a specific RHEL version in the Roadmap applies equally to CentOS."*

Prior to 2020-05-07 their Calibre roadmap stated:

*"If customers encounter problems using Mentor Graphics tools on an unsupported Linux distribution, and the problem can be duplicated on a supported production Linux distribution, it will be addressed through normal Mentor Graphics support policies. If a problem only exists on the unsupported Linux distribution, the fix lies in a change to the Linux environment, not the Mentor Graphics product. In this case, customers should contact their Linux supplier.*Calibre Customer Support can assist a customer by attempting to reproduce an issue on one of the fully qualified production Linux versions."

[AMS Eldo Roadmap](https://docs.sw.siemens.com/en-US/product/852852046/doc/DC201701018.docs.ams_rn.en_us/html/config_compat2)  only supports - RedHat[1](https://docs.sw.siemens.com/documentation/external/201701018/en/docs/htmldocs/ams_rn/config_compat2.html#wp131265) Enterprise Linux (RHEL) 6, RHEL 7 and SuSE Linux Enterprise Server (SLES) 11

## Keysight

Keysight has different platform support roadmaps for different Keysight product families.  Their general information, as viewed in Dec. 2019, is on their [Software Versions, Computer Platforms and Operating Systems](https://www.keysight.com/main/editorial.jspx?cc=US&lc=eng&ckey=1486421&nid=-33740.775684.00&id=1486421&cmpid=zzfindeesof-os-roadmap) web page.  In general, for the tool families that they support on Linux, they show support for RHEL7 for the recent releases.  They do not mention CentOS on their roadmaps.

In an email from Frank Ditore at Keysight, to Jerry Hershkowitz at ADI, on Jan., 21, 2020, Frank said,

"We do not officially support CentOS.   I do have other customers using ADS on CentOS and we do our best to support them.   There have been more than a few issues over the years that have been problematic but overall ADS does work.  I don’t recall all the details but some of the issues were around QT libraries and other cross-platform elements of ADS that can be quirky with CentOS.  If you are committed to CentOS we will do our best to support but please keep in mind that we do not officially support."

# Minor Vendors

(please list in alphabetical order)

## Ansys

Ansys's [Computing Platform Support](https://www.ansys.com/-/media/ansys/corporate/files/pdf/solutions/it-professionals/platform-support/ansys-platform-support-strategy-plans-august-2019.pdf?la=en&hash=B49F0829D0F8E375D38B4DCF837D94E10AE9244E) memo, dated August 2019, shows that their ANSYS 2019 R3 releases are supported on CentOS 7.4, 7.5 and 7.6 (as well as RHEL 7.4, 7.5 and 7.6).  This memo also announced that 2019R3 will be the last Ansys release to support RHEL 6.x.  More information, and a link to the latest version of their Computing Platform Support memo, may be found on their general [Platform Support](https://www.ansys.com/solutions/solutions-by-role/it-professionals/platform-support) page.

Ansys's next memo, dated January 2020, adds to the above, explaining that after their 2020 R2 release, they will drop support for CentOS/RHEL 7.4, and 7.5, just supporting 7.6 and later versions.

(Jason Dunn says that we are using CentOS 7.6.)

For older versions, Release 17.0 (HFSS 2016) is the first time that Ansys's Platform support information mentions Red Hat 7 (although specifically 7.0 and 7.1, and they don't mention CentOS).  For Release 18.0 (HFSS 2017), they do support CentOS7, but only CentOS 7.2 is mentioned.  Their 2019R2 release is the first to explicitly mention subversion 6 (CentOS 7.6).

## MathWorks

The following is taken from [MathWorks Linux System Requirements](https://uk.mathworks.com/support/requirements/matlab-system-requirements.html), where the page lists Red Hat Enterprise Linux 7 (minimum 7.3) as supported. As captured in [CentOS 7 support at ADI](centos-7-support-a.md)] CentOS7.6 that is planned to be deployed in ADI is binary compatible with RHEL 7.6.

*"MATLAB and Simulink have been validated on the Linux distributions listed on this page. It is likely that other distributions with Linux kernel version 2.6 or later and glibc version 2.12 or later can successfully run MATLAB and Simulink, but technical support will be limited."*

## Methodics

RHEL7/CentOS is one of the official Linux Distribution supported by Methodics. This has been verbally confirmed by Methodics as well. Found the following page on CentOS as one of the supported Installation [here](https://docs.methodics.com/pages/viewpage.action?pageId=5899530).
