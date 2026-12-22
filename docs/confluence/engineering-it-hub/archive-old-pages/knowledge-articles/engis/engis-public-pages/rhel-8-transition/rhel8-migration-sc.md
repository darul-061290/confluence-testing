# RHEL8 Migration Schedule - IT Communication

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337020250/RHEL8+Migration+Schedule+-+IT+Communication](rhel8-migration-sc.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1242019213 |
| Space | ENGIS |
| Created | 2024-10-28T00:31:43.122-04:00 |
| Created by | Sajan Varier |
| Last updated | 2024-10-30T21:26:38.554-04:00 |
| Last updated by | Sajan Varier |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

*[attachment not copied: image-2024-10-28\_10-7-45-1.png]* [open the file](../../../../../../assets/337020250/image-2024-10-28_10-7-45-1.png)

**OVERVIEW**

Planned: ADI Engineering Environment upgrade to Red Hat Enterprise Linux 8 (RHEL8) from Sunday, November 10, 2024 through Monday, December 30, 2024.

**AUDIENCE / IMPACT**

All compute systems within the ADI Engineering Environment currently running CentOS 7

- Individual user VDIs (Virtual Desktop Infrastructure)
- ADI’s Hyper Scheduler compute farm
- RAB (Reserve a Box) compute systems
- AWS cloud infrastructure

**REASON**

Compute systems within ADI’s Engineering Environment currently use the CentOS 7 Linux operating system. CentOS 7 is now end of life, and many of ADI’s EDA vendors will not support it moving forward. To support the latest EDA tools and flows, all compute systems currently running CentOS 7 will be upgraded to Red Hat Enterprise Linux 8 (RHEL8). RHEL8 is a leading enterprise Linux platform preferred by many of ADI’s EDA vendors and cloud infrastructure providers.

**CHANGE WINDOW**

The release of RHEL8 to production is planned to begin on a phased basis starting on **Sunday, November 10, 2024,** and finishing by **Monday, December 30, 2024**. The site-wide schedule is below.

<span id="sdc-location"></span><span id="start-end-date"></span>

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **SDC Location** | **Start & End Date** |  | **SDC Location** | **Start & End Date** |
| Wilmington | Nov 10 | San Jose | Dec 21 – Dec 22 |
| Beijing , Cavite (ADGT) | Nov 16 – Nov 17 | Milan | Dec 26 – Dec 27 |
| Ashburn | Nov 28 – Nov 30 | Limerick | Dec 27 – Dec 28 |
| Mead - AWS | Dec 7 – Dec 8 | Bangalore | Dec 28 – Dec 30 |

**ACTION REQUIRED**

We understand that major upgrades like this can cause disruption. To minimize this, we ask that project leads notify Engineering Enablement of any projects using Functional Safety flows or are scheduled to tapeout during Q4 2024 and early Q1 2025, by logging a ticket through the [EE Helpdesk RHEL8 ticket bucket](https://jira.analog.com/servicedesk/customer/portal/15/create/1264).

**ADDITIONAL INFORMATION**

RHEL8 test VDIs are now available at each SDC. You can access them by launching one of the RHEL8 ETX profiles added to each site’s Exceed TurboX Dashboard. This setup allows you to test your tools, workflows, scripts, and other components using RHEL8 before the main rollout. Please note that these RHEL8 VDIs are for testing purposes only and should not be used for production tasks or work, as they may require downtime for updates. More information is available on the [RHEL8 Transition Confluence page](index.md).

Kind Regards,

**IT & Engineering Enablement**
