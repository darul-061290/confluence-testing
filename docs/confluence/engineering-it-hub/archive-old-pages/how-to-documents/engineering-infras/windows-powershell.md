# Windows PowerShell

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="windows-powershell.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109860213/Windows+PowerShell</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109860213</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2026-04-08T05:33:08.236Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2026-04-08T05:37:13.709Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>1</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, how-to-article, infrastructure, engineering-infrastructure</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Summary

This article provides information on how to get started on Windows PowerShell.

# Procedure

1. On your Windows PC, open the Start menu and search for and open " **Windows PowerShell"**
2. please enter  guest machine name  **ssh <domain>.****[analog.com](http://analog.com/ "http://analog.com/")****-l <uid>**
3. (eg. ssh  [guestc7.engus1.analog.com](http://guestc7.engus1.analog.com/) -l pfutado2)

   ![image-2025-11-11_11-17-24.png](../../../../assets/109860213/image-2025-11-11_11-17-24.png)
4. log in using your Linux password and DUO MFA
5. If your password has expired, you will be prompted to reset it. Otherwise, enter the command **passwd.**
6. It will request for you to enter your current password. Press enters afterwards.
7. It will then ask you for a new password.  
   Here is the Linux password policy: [https://cad.analog.com/linux-ldap-password-policy](https://confluence.analog.com/linux+ldap+password+policy)
8. Enter it twice to confirm the password.
9. Now try and access the share again.
10. If it doesn’t work, and if you have it mapped, disconnect and remap it again.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1669345"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3>On this page</h3><h3></h3><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p></p></div></td></tr></tbody></table>
