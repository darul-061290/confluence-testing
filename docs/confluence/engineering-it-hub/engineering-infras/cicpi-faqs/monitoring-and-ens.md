# Monitoring and ensuring stability of snmptrapd service in Nagios

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849455/Monitoring+and+ensuring+stability+of+snmptrapd+service+in+Nagios](monitoring-and-ens.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849455 |
| Space | EEKMS |
| Created | 2024-08-01T09:46:52.416Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T12:39:17.186Z |
| Last updated by | Sidhartha Mohanty |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

The snmptrapd service is sometimes temperamental add it to Nagios to check it is always running. It can hang or freeze and need to be killed. After starting the service look in /var/log/messages for errors sometimes it complains that the port is in use.

# Solution

To resolve this issue, check that none of the handler scripts are running (and no existing snmptrapd process) then restart the service.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1217135"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
