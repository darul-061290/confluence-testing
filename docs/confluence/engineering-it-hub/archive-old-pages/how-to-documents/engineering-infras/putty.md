# PuTTY

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="putty.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109857162/PuTTY</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109857162</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-05-08T06:36:54.300Z</td></tr><tr><th>Created by</th><td>Poornauday Gurijala</td></tr><tr><th>Last updated</th><td>2026-05-30T13:19:12.010Z</td></tr><tr><th>Last updated by</th><td>Nivaldo Junior</td></tr><tr><th>Version</th><td>8</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>kkghrkgthrhjngngfgfutbdf, eekms-kb-article, user, informational-article, engineering-infrastructure, vendor-tools</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

PuTTY is an SSH and telnet client, developed originally by Simon Tatham for the Windows platform. PuTTY is open-source software that is available with source code and is developed and supported by a group of volunteers. Please note that port 22 (SSH) is blocked when using VPN, you will need to use telnet instead.

# Download and Install PuTTY

1. Go here: <http://getit.corpnt.analog.com>.
2. On the right-hand side, under **Software > Remote Control**, select **PuTTY**.
3. Fill in the form with your information.
4. Add it to your cart.
5. Click **Submit Request**.
6. PuTTY will be pushed out to your computer shortly.

# Use PuTTY:

1. To Open Putty,  
    **Start > All Programs > PuTTY > PuTTY**.
2. If you receive a certificate/security prompt, click **Allow**.
3. In the **host** field, put in the full hostname for your Linux machine or [guest machine hostname].   
   See <https://cad.analog.com/guest-access> for a list of your local guest machine to use.
4. In the **session** field, put in the full hostname for your Linux machine or [guest machine hostname].
5. Click **Save**.   
   You'll be able to connect automatically to this session in the future by double-clicking it.
6. Select the **SSH radio button** underneath Connection type.
7. Double clicks on the saved entry under the **Default Settings** in the sessions box.
8. Click **Yes** for any messages that come up.
9. When the prompt asks for a login, enter your **Linux username** and press **Enter**.
10. When prompted for a password, enter it and press **Enter**.   
    It's normal to not see anything appear in the console when typing in the password, so you can press enter after you've entered the password. The input will be accepted and either log you in or give you an error message.
11. Once logged in, you can use the window as you would any terminal on you Linux/UNIX machine at ADI, entering commands, starting command line-based operations, starting vncserver and so on.

# Reset Linux Password using PuTTY

1. If you are having trouble accessing a Samba share, then reset your Linux password using PuTTY.
2. When the prompt asks for a login, enter your Linux username and press enter.
3. When prompted for a password, enter it and press enter.   
   It's normal to not see anything appear in the console when typing in the password, so you can press enter after you've entered the password. The input will be accepted and either display the prompt again or give you an error message.
4. If your password has expired, you will be prompted to reset it. Otherwise, enter the command **passwd.**
5. It will request for you to enter your current password. Press enters afterwards.
6. It will then ask you for a new password.   
   Here is the Linux password policy: [https://cad.analog.com/linux-ldap-password-policy](https://confluence.analog.com/linux+ldap+password+policy)
7. Enter it twice to confirm the password.
8. Now try and access the share again.
9. If it doesn’t work, and if you have it mapped, disconnect and remap it again.

# Notes on using Putty on Aventail

1. If you are using Aventail on a non-ADI PC, you will be able to use Putty to connect with telnet only once you have logged into the ADI Aventail Server. You will not be able to connect with SSH.
2. If you are using an ADI PC, you can use telnet or SSH but if you use SSH you will need to change the port to 4201.
3. As Putty is only an SSH/Telnet client, you will not be able to xdisplay graphical applications back through the Putty session to your Windows desktop.
  
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1576299"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3>On this page</h3><h3></h3><h3>Related articles</h3><p><br/></p><p></p></div></td></tr></tbody></table>
