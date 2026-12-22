# Where to find log messages?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847935/Where+to+find+log+messages](where-to-find-log.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109847935 |
| Space | EEKMS |
| Created | 2024-08-01T09:43:54.263Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T12:54:07.362Z |
| Last updated by | Former user (Deleted) |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | support-agent, how-to-article, faq-article, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

The receiver and handler scripts use the *logger* command to store their log output. On most systems this means that entries are added to the /var/log/messages file (they will be tagged with the script's name). You will see messages every time a trap is processed including what handlers were run and any output from them. This is useful if you find a quota has been reached but no alert sent (the scripts will output why they are not handling a trap).

On a default RHEL5 system the snmptrapd process also logs to /var/log/messages. The default configuration logs all incoming traps, you can disable that by adding -

`doNotLogTraps yes`

to the file /etc/snmp/snmptrapd.conf.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216276"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
