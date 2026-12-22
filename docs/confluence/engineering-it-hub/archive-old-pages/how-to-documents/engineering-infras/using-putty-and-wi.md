# Using PuTTY and Windows PowerShell

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109860233/Using+PuTTY+and+Windows+PowerShell](using-putty-and-wi.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109860233 |
| Space | EEKMS |
| Created | 2026-04-08T05:47:33.321Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2026-04-08T05:49:48.357Z |
| Last updated by | Sidhartha Mohanty |
| Version | 3 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, informational-article, vendor-tools, engineering-infrastructure |

*This page is a read-only copy. Edits belong on the original.*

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
    Here is the Linux password policy: [https://cad.analog.com/linux-ldap-password-policy](../../linux-ldap-passwor.md)
15. Enter it twice to confirm the password.
16. Now try and access the share again.
17. If it doesn’t work, and if you have it mapped, disconnect and remap it again.

**Windows PowerShell**

1. On your Windows PC, open the Start menu and search for and open " **Windows PowerShell"**
2. please enter  guest machine name  **ssh <domain>.****[analog.com](http://analog.com/ "http://analog.com/")****-l <uid>**
3. (eg. ssh  [guestc7.engus1.analog.com](http://guestc7.engus1.analog.com) -l pfutado2)
4. *[attachment not copied: image-2025-11-11\_11-17-24.png]* [open the file](../../../../assets/109860233/image-2025-11-11_11-17-24.png)
5. log in using your Linux password and DUO MFA
6. If your password has expired, you will be prompted to reset it. Otherwise, enter the command **passwd.**
7. It will request for you to enter your current password. Press enters afterwards.
8. It will then ask you for a new password.  
   Here is the Linux password policy: [https://cad.analog.com/linux-ldap-password-policy](../../linux-ldap-passwor.md)
9. Enter it twice to confirm the password.
10. Now try and access the share again.
11. If it doesn’t work, and if you have it mapped, disconnect and remap it again.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1669352"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this pageRelated articles   *[contentbylabel macro removed in this copy — resolves against the new space]* |
