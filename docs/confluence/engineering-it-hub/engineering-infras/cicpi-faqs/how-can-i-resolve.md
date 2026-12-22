# How can I resolve ownership issues with SOS files when a user leaves?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849127/How+can+I+resolve+ownership+issues+with+SOS+files+when+a+user+leaves](how-can-i-resolve.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849127 |
| Space | EEKMS |
| Created | 2024-08-01T10:06:48.238Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-07T09:07:30.845Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, cicpi-faq, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

If a user is removed from the Member Management list or their profile is made inactive due to leaving the company, any files they have created in a project will not be editable by other members. This is a known SOS bug.

Change the ownership of the files created by this user to a current member of the project (usually a project lead/admin). Here are the steps:

1. As a user with admin privileges (i.e. a project admin or sosadmin) change directory to your SOS workarea, open the SOS GUI
2. Select the . at the top of the directory tree.
   1. From the top menu, choose Select... -> All Below with Attribute...
   2. From the dialog box that opens, select the Owner attribute and then select the Value button and enter the username of the inactive member.
   3. Select the OK button. All files that are owned by that user will be selected.
3. Now select Modify Attrs from the top menu and from it's pulldown select Source File/Dir... .
   1. Change the Owner entry to the name of a current member/project admin.
   2. In the next dialog box click the Owner attribute to change and hit OK.

This will go through and change all files previously owned by the inactive member to the member you had selected. Now project members should be able to check in/out files that had been owned by the inactive member.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216928"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
