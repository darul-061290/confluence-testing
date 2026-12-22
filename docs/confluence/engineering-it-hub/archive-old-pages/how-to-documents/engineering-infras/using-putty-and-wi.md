# Using PuTTY and Windows PowerShell

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="using-putty-and-wi.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109860233/Using+PuTTY+and+Windows+PowerShell</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109860233</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2026-04-08T05:47:33.321Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2026-04-08T05:49:48.357Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>3</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, informational-article, vendor-tools, engineering-infrastructure</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Download and Set-up PuTTY

1. Go here: [http://getit.corpnt.analog.com](http://getit.corpnt.analog.com/).
2. On the right-hand side, under **Software > Remote Control**, select **PuTTY**.
3. Fill in the form with your information.
4. Add it to your cart.
5. Click **Submit Request**.
6. PuTTY will be pushed out to your computer shortly.

# Use PuTTY:

1. To Open Putty,  
   **Start > All Programs > PuTTY > PuTTY**.
2. If you receive a certificate/security prompt, click **Allow**.
3. In the **host** field, put in the full hostname for your Linux machine or [guest machine hostname
4. In the **session** field, put in the full hostname for your Linux machine or [guest machine hostname].
5. Click **Save**
6. You'll be able to connect automatically to this session in the future by double-clicking it.
7. Select the **SSH radio button** underneath Connection type.
8. Double clicks on the saved entry under the **Default Settings** in the sessions box.
9. Click **Yes** for any messages that come up.
10. When the prompt asks for a login, enter your **Linux username** and press **Enter**.
11. When prompted for a password, enter it and press **Enter**.
12. If your password has expired, you will be prompted to reset it. Otherwise, enter the command **passwd.**
13. It will request for you to enter your current password. Press enters afterwards.
14. It will then ask you for a new password.  
    Here is the Linux password policy: [https://cad.analog.com/linux-ldap-password-policy](https://confluence.analog.com/linux+ldap+password+policy)
15. Enter it twice to confirm the password.
16. Now try and access the share again.
17. If it doesn’t work, and if you have it mapped, disconnect and remap it again.

**Windows PowerShell**

1. On your Windows PC, open the Start menu and search for and open " **Windows PowerShell"**
2. please enter  guest machine name  **ssh <domain>.****[analog.com](http://analog.com/ "http://analog.com/")****-l <uid>**
3. (eg. ssh  [guestc7.engus1.analog.com](http://guestc7.engus1.analog.com) -l pfutado2)
4. ![image-2025-11-11_11-17-24.png](../../../../assets/109860233/image-2025-11-11_11-17-24.png)
5. log in using your Linux password and DUO MFA
6. If your password has expired, you will be prompted to reset it. Otherwise, enter the command **passwd.**
7. It will request for you to enter your current password. Press enters afterwards.
8. It will then ask you for a new password.  
   Here is the Linux password policy: [https://cad.analog.com/linux-ldap-password-policy](https://confluence.analog.com/linux+ldap+password+policy)
9. Enter it twice to confirm the password.
10. Now try and access the share again.
11. If it doesn’t work, and if you have it mapped, disconnect and remap it again.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1669352"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3>On this page</h3><h3></h3><h3>Related articles</h3><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p></p></div></td></tr></tbody></table>
