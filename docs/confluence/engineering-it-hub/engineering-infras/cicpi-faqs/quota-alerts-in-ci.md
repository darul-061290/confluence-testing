# Quota alerts in CICPI

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848999/Quota+alerts+in+CICPI](quota-alerts-in-ci.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848999 |
| Space | EEKMS |
| Created | 2024-08-01T09:25:58.227Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T06:47:00.787Z |
| Last updated by | Sidhartha Mohanty |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, informational-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

Systems administrators can set limits on the amount of disk space that can be used with CICPI projects. These limits can apply to files owned by a particular Unix group or to a qtree (a special top-level directory inside a volume on NetApp filer systems). The filers that store CICPI data can be configured to send Simple Network Management Protocol (SNMP) messages (known as SNMP traps) to an admin node at the site. This node runs a script that registers the quota event in a database and sends an email notification to the users containing a link to web-pages that show how space has been used and details of the quota limit. Alerts are sent when limits are reached, but not when the disk space falls below the limit again.

# Who receives an alert ?

## For project data (/proj)

Alert emails are sent to the users who own files in the location affected by the quota limit. The file ownership is determined by the most recent disk scan. The project administrators are copied on the email. If no disk scan exists and no project administrator is identified then an email alert is sent to the site administrators or a CADBUG is submitted.

## For SOS repositories data (/sos\_db or /sos\_cache)

An alert email is sent to the site administrator or a CADBUG is submitted (depends on the 'use CADBUG' option for the site in 'Domain Settings' under the CICPI Admin section).

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216826"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
