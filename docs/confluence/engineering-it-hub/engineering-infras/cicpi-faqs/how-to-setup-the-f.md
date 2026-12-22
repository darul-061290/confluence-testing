# How to setup the filers

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849097/How+to+setup+the+filers](how-to-setup-the-f.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849097 |
| Space | EEKMS |
| Created | 2024-08-01T09:29:33.072Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T09:10:15.426Z |
| Last updated by | Sidhartha Mohanty |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

Each filer at the site which will store CICPI data needs to have SNMP enabled and have the IP address of the admin node added as a traphost. Traps can be sent to multiple hosts (up to 8 in OnTap 8.1).

`options snmp.enable on  
snmp traphost add <ip of admin node>  
snmp init 1`

**Note**: The *snmp init 1* will cause the SNMP daemon to (re)start on the filer which triggers several traps to be sent (one of them 'coldstart' refers to the state of the SNMP daemon - not the filer) and may cause an alert from any other traphost which you have monitoring the filer. The *snmp* command without any arguments will list the current settings

**Note**: In OnTap  8.1 it seems the output can be incorrect. Occasionally the traphosts are not shown, although the traps are sent. Or if multiple traphosts are listed the traps may not be sent to all of them. A case has been opened with NetApp  support, performing an additional *snmp init 1* usually resolves issues.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216908"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
