# How can I use this area for temporary layout verification output?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109848827/How+can+I+use+this+area+for+temporary+layout+verification+output](how-can-i-use-this.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109848827 |
| Space | EEKMS |
| Created | 2024-08-01T11:01:25.769Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-08-06T11:57:03.721Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, cicpi, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

For verification manager you could do the following:

1. Runup verification manager in the correct location i.e.  /proj/<projectname>/sos\_$user/$user
2. This automatically creates /proj/<projectname>/sos\_$user/$user/ver
3. mkdir -p /nobackup/$user/vmgr
4. mv /proj/<projectname>/sos\_$user/$user/ver /nobackup/$user/vmgr/<projectname>
5. ln -s /nobackup/$user/vmgr/<projectname> /proj/<projectname>/sos\_$user/$user/ver
6. ln -s /proj/<projectname>/sos\_$user/$user/cad.paths /nobackup/$user/vmgr/<projectname>/cad.paths

Now all future verification manager runs for this project will end up in the no-backup disk.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1216336"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
