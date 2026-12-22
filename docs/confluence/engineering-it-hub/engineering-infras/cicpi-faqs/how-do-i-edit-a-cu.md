# How do I edit a customised ACL sosd.cfg if required?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848895/How+do+I+edit+a+customised+ACL+sosd.cfg+if+required](how-do-i-edit-a-cu.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848895 |
| Space | EEKMS |
| Created | 2024-08-01T10:06:06.557Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T04:55:41.496Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

To edit the content of the sosd.cfg file, make a copy of the file located on the SOS server using the sosadmin command [getcfg](http://www.adbvdesign.analog.com/cad/sosDocumentation)

`sosadmin getcfg server-name proj_name unix server destination file`

Update the temporary file with required changes (i.e. /tmp/ad1234.log) and then update the modified sosd.cfg file on the SOS server using the command putcfg.

`sosadmin putcfg server_name proj unix server destination file`

For more information on sosadmin commands, see ClioSoft documentation.

`sosadmin help`

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216745"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
