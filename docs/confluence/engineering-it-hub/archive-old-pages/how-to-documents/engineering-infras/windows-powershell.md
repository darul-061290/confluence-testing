# Windows PowerShell

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109860213/Windows+PowerShell](windows-powershell.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109860213 |
| Space | EEKMS |
| Created | 2026-04-08T05:33:08.236Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2026-04-08T05:37:13.709Z |
| Last updated by | Sidhartha Mohanty |
| Version | 1 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, how-to-article, infrastructure, engineering-infrastructure |

*This page is a read-only copy. Edits belong on the original.*

# Summary

This article provides information on how to get started on Windows PowerShell.

# Procedure

1. On your Windows PC, open the Start menu and search for and open " **Windows PowerShell"**
2. please enter  guest machine name  **ssh <domain>.****[analog.com](http://analog.com/ "http://analog.com/")****-l <uid>**
3. (eg. ssh  [guestc7.engus1.analog.com](http://guestc7.engus1.analog.com/) -l pfutado2)

   *[attachment not copied: image-2025-11-11\_11-17-24.png]* [open the file](../../../../assets/109860213/image-2025-11-11_11-17-24.png)
4. log in using your Linux password and DUO MFA
5. If your password has expired, you will be prompted to reset it. Otherwise, enter the command **passwd.**
6. It will request for you to enter your current password. Press enters afterwards.
7. It will then ask you for a new password.  
   Here is the Linux password policy: [https://cad.analog.com/linux-ldap-password-policy](../../linux-ldap-passwor.md)
8. Enter it twice to confirm the password.
9. Now try and access the share again.
10. If it doesn’t work, and if you have it mapped, disconnect and remap it again.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1669345"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this pageRelated articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
