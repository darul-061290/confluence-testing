# NetApp filer not sending traps - the SNMP daemon in OnTap 8.1 can have some issues.

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847938/NetApp+filer+not+sending+traps+-+the+SNMP+daemon+in+OnTap+8.1+can+have+some+issues.](netapp-filer-not-s.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109847938 |
| Space | EEKMS |
| Created | 2024-08-01T09:51:33.987Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T12:56:59.375Z |
| Last updated by | Sidhartha Mohanty |
| Version | 5 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | support-agent, cicpi, engineering-infrastructure, troubleshooting-article, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

NetApp filer not sending traps - the SNMP daemon in OnTap 8.1 can have some issues.

# Solution

To resolve this issue:

If you already had a traphost and added a new one you may find that only the most recently added host receives traps (despite them both being listed in the output of 'snmp traphost'). The command *snmp init 1* will usually resolve this. Sometimes the filer will report that no traphosts are configured but will continue to send the traps anyway, it is not known what causes that (and it often resolves itself).

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-support-agent-1042042"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
