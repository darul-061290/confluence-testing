# How do I setup access controls on the project?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848944/How+do+I+setup+access+controls+on+the+project](how-do-i-setup-acc.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848944 |
| Space | EEKMS |
| Created | 2024-08-01T10:44:53.831Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T06:59:24.693Z |
| Last updated by | Sidhartha Mohanty |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

To restrict any level of access this is done through modification of the file sosd.cfg. The project administrator can get this file to edit with the following command:

`module load sos  
sosadmin getcfg "project_name" "project_name" unix server sosd.cfg`

You can then edit the sosd.cfg file to reflect the permissions you desire. This file is commented so it should be easy to update. After this you can put the new file in place with this command:

`sosadmin putcfg "project_name" "project_name" unix server sosd.cfg`

**Note:**if you choose to use a custom sosd.cfg file by selecting the checkbox and pressing submit on the Member Management page, any further permissions changes you make on the Member Management page will be ignored. Any changes you make to the custom sosd.cfg file will also not be reflected on the Member Management page. If you would like to convert back to using CICPI's Member Management page, select the Use a custom sosd.cfg file checkbox and press submit.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216786"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
