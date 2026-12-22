# RHEL8 Migration Schedule - IT Communication

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="rhel8-migration-sc.md">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337020250/RHEL8+Migration+Schedule+-+IT+Communication</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1242019213</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2024-10-28T00:31:43.122-04:00</td></tr><tr><th>Created by</th><td>Sajan Varier</td></tr><tr><th>Last updated</th><td>2024-10-30T21:26:38.554-04:00</td></tr><tr><th>Last updated by</th><td>Sajan Varier</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

![image-2024-10-28_10-7-45-1.png](https://analog.atlassian.net/wiki/download/attachments/337020250/image-2024-10-28_10-7-45-1.png)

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

<table><tbody><tr><td><p><strong>SDC Location</strong></p></td><td><p><strong>Start &amp; End Date</strong></p></td><td rowspan="5"><p><strong> </strong></p></td><td><p><strong>SDC Location</strong></p></td><td><p><strong>Start &amp; End Date</strong></p></td></tr><tr><td><p>Wilmington</p></td><td><p>Nov 10</p></td><td><p>San Jose</p></td><td><p>Dec 21 – Dec 22</p></td></tr><tr><td><p>Beijing , Cavite (ADGT)</p></td><td><p>Nov 16 – Nov 17</p></td><td><p>Milan</p></td><td><p>Dec 26 – Dec 27</p></td></tr><tr><td><p>Ashburn</p></td><td><p>Nov 28 – Nov 30</p></td><td><p>Limerick</p></td><td><p>Dec 27 – Dec 28</p></td></tr><tr><td><p>Mead - AWS</p></td><td><p>Dec 7 – Dec 8</p></td><td><p>Bangalore</p></td><td><p>Dec 28 – Dec 30</p></td></tr></tbody></table>

**ACTION REQUIRED**

We understand that major upgrades like this can cause disruption. To minimize this, we ask that project leads notify Engineering Enablement of any projects using Functional Safety flows or are scheduled to tapeout during Q4 2024 and early Q1 2025, by logging a ticket through the [EE Helpdesk RHEL8 ticket bucket](https://jira.analog.com/servicedesk/customer/portal/15/create/1264).

**ADDITIONAL INFORMATION**

RHEL8 test VDIs are now available at each SDC. You can access them by launching one of the RHEL8 ETX profiles added to each site’s Exceed TurboX Dashboard. This setup allows you to test your tools, workflows, scripts, and other components using RHEL8 before the main rollout. Please note that these RHEL8 VDIs are for testing purposes only and should not be used for production tasks or work, as they may require downtime for updates. More information is available on the [RHEL8 Transition Confluence page](index.md).

Kind Regards,

**IT & Engineering Enablement**
