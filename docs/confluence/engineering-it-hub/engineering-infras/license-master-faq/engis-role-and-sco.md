# ENGIS Role and Scope in License Ticket Handling

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109856776/ENGIS+Role+and+Scope+in+License+Ticket+Handling](engis-role-and-sco.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109856776 |
| Space | EEKMS |
| Created | 2025-06-25T07:03:33.919Z |
| Created by | Govardhan Mallangi |
| Last updated | 2025-11-10T10:03:55.968Z |
| Last updated by | Deeksha Durgad |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | system-administrator, license, none, informational-article, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Introduction

This article outlines the roles and responsibilities of the ENGIS team in managing license-related support tickets. It aims to set clear expectations regarding license tickets, particularly during the transition of licensing responsibilities to the EEHELP team.

# Actions

As ENG Infra, our scope is limited to installing, renewing, and deleting licenses, and rebooting the license server when it goes down. We perform only basic troubleshooting when a user reports they can’t obtain a license.

- If a license request is denied by policy (handled by the EEHELP team) or all licenses are in use (advise the user to wait until one becomes available, we can collect data with **lmstat** command), we need to gather the relevant logs and artifacts and log a Jira ticket for further investigation.

To check license usage with "**lmstat**" command:

```
1. Overall server health & usage: Shows whether the server is up/down and lists usage for every feature on that host.       # lmstat -c <port@license server>2. Feature-specific usage: Shows current usage for just that feature.       # lmstat -c <port@license server> -f <feature>3. License Expiry dates: Lists expiration dates for all licensed features on that server.       # lmstat -c <port@license server> -i
```

Tools to check License usage:

License Monitoring " [[License Monitor] Summary - Grafana](https://grafana.adbldesign.analog.com/d/jmLn9tKZx/license-monitor-summary?orgId=1) "

EDA License Dashboard "[eesw.web.analog.com/licdb/](https://eesw.web.analog.com/licdb/)"

Check license usage on "[License Master Deck](https://license-master-wilm.adsdesign.analog.com/masterdeck/bin/ml.master.cgi?license=VC-LINT-BASE&user=ANY&site=&project=&USER_NAME=gmallang&view=debug_license)"

!!! info
    All licensing activities will soon be handled by EEHELP. However, while we’re still in transition, please direct any install or update requests for the following servers to EE support.

- ashsvcrh7licsrv2.engsvc
- ashsvcrh7licsrv5.engsvc
- ashsvcrh7licsrv6.engsvc
- ashsvcrh7licsrv7.engsvc
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-system-administrator-1477689"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this page |
