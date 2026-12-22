# P4 - How to Change Editor?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840480/P4+-+How+to+Change+Editor](p4-how-to-change-e.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840480 |
| Space | EEKMS |
| Created | 2019-05-23T08:38:23.465Z |
| Created by | Former user (Deleted) |
| Last updated | 2024-05-27T10:45:35.064Z |
| Last updated by | Poornauday Gurijala |
| Version | 6 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, how-to-article, engineering-infrastructure, perforce, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Summary

This article provides information on how to avoid creating a zombie process when changing the editor in p4v and how to change the default editor (gedit) to other editors (like gvim, etc.).

# Procedure

To change the default editor (gedit) to other editors (like gvim, etc.), do the following:

1. Go to Edit ->Preferences ->File editors →add
2. Select extension as . , application as /cad/adi/apps/gnu/linux/x86\_64/6/bin/gvim
3. Check the box “always use selected application”
4. Add any other extension that you normally use.
5. Restart p4v  

   *[attachment not copied: p4-change editor.jpg]* [open the file](../../../../assets/109840480/p4-change%20editor.jpg)
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1047004"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
