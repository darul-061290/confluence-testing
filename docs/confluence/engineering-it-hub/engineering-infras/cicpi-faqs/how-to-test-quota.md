# How to test quota alerts?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849111/How+to+test+quota+alerts](how-to-test-quota.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849111 |
| Space | EEKMS |
| Created | 2024-08-01T09:42:29.543Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T08:52:59.903Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

To test you can deliberately set a low quota limit for a project data destination and then copy data in to exceed the limit, this should generate an email or cadbug and show on the quota alert page at [http://cicpi.adsdesign.analog.com/cicpi/quota\_alert.cgi?project={PROJECT\_NAME}](http://cicpi.adsdesign.analog.com/cicpi/quota_alert.cgi?project=%7BPROJECT_NAME%7D) (replace {PROJECT\_NAME} with the name of the project whose quota you exceeded or visit the project's CICPI page and click the 'Disk Quota Alerts' button). 

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216918"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
