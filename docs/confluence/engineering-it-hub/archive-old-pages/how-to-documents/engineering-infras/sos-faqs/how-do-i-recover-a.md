# How do I recover a deleted directory or file?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848076/How+do+I+recover+a+deleted+directory+or+file](how-do-i-recover-a.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848076 |
| Space | EEKMS |
| Created | 2024-08-02T08:54:20.365Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2025-02-27T06:59:22.847Z |
| Last updated by | Former user (Deleted) |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | sos-faq, user, faq-article, sos, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

To recover a deleted directory or file:

1. Select the desired directory and check it out.
2. Show the directory revisions by doing a Tree->Show Directory Revisions in the SOS GUI.
3. Find the revision of the directory that last contained the file or directory you want and do a diff with the current directory.
4. Find the two lines that correspond to the file or directory that was deleted.  

   *[attachment not copied: sosRecoverDir.png]* [open the file](../../../../../assets/109848076/sosRecoverDir.png)
5. In you terminal, change into the .SOS directory in your workarea.
6. In DIRS directory open up the file with the name of the directory you want to edit.
7. In case of multiple DIRS directories, use find to find the file name (find . -name fileName -print).
8. In this file add the two lines found in the previous step. After this is done, check in the directory in SOS then restart the tool.
9. The directory or file should now be visible again.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216100"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
