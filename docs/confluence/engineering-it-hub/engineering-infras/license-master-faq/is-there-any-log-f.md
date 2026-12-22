# Is there any log file of what LicenseMaster did and how the allotment decisons are made?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109846545/Is+there+any+log+file+of+what+LicenseMaster+did+and+how+the+allotment+decisons+are+made](is-there-any-log-f.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109846545 |
| Space | EEKMS |
| Created | 2024-10-03T11:58:02.017Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-11-25T09:42:38.808Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, engineering-infrastructure, lm-faq, license, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

Yes – there are two options available:

#1  Log file.

A text file on the server which is servicing all the RS clusters currently license-master-nwd.

Path:  /soft/cadmin/lmaster/bin/lmaster.log   in Norwood.

#2 Events SQL database

LM writes every event, meaning request from RS, LM’s decision to allot, Current license consumption etc.. into an SQLite database on the server.

Path: /soft/cadmin/lmaster/bin/.db/Events.db

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1333983"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
