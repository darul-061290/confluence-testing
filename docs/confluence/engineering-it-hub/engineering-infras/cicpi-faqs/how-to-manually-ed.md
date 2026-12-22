# How to Manually Edit the Custom SOS Configuration?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849025/How+to+Manually+Edit+the+Custom+SOS+Configuration](how-to-manually-ed.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849025 |
| Space | EEKMS |
| Created | 2024-08-01T10:18:01.565Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2025-02-27T06:55:08.097Z |
| Last updated by | Former user (Deleted) |
| Version | 4 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

You may need to edit the ACL sosd.cfg file manually. On the Member Management page ensure the box is checked at the bottom of the page, called Use a custom SOS configuration.

*[attachment not copied: acl-sosd.cfg\_.png]* [open the file](../../../assets/109849025/acl-sosd.cfg_.png)

  
If you are going to manually update the sosd.cfg file you need to use sosadmin commands *getcfg*and *putcfg*to edit this configuration file. Refer to the section: Editing ACL files using sosadmin commands for more information.

**Note:**If you change the settings on the Member Management page to update the ACL sosd.cfg file manually you should note that the the CICPI Member Management page for your project will not reflect the manual changes you have added in the custom sosd.cfg file. Therefore you will need to consult the sosd.cfg file for the correct settings. You can deselect the custom sosd.cfg check box if you no longer wish to manually make changes. However you may have to reference the sosd.cfg file going forward and ensure the CICPI Member Management page for the project matches the sosd.cfg file contents. You may have to update the Member Management page to reflect your manual changes.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216858"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
