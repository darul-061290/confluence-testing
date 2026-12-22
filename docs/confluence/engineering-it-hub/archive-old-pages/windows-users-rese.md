# Windows Users Resetting Their Linux Password

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109838953/Windows+Users+Resetting+Their+Linux+Password](windows-users-rese.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109838953 |
| Space | EEKMS |
| Created | 2019-02-26T17:47:24.762Z |
| Created by | Richard Adams |
| Last updated | 2026-08-04T05:30:56.217Z |
| Last updated by | Poornauday Gurijala |
| Version | 7 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, informational-article, engineering-infrastructure, linux, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Introduction

Many PC based Engineering R&D Design and Development tools need to connect to the Linux R&D environment via a Linux service called Samba. In order to access Samba so that you can use PCB/Allegro tools, run Cadence or other Design Tools on your PC, you need to have and maintain a valid Linux R&D account .

This means that you will need to log into Linux periodically to change your Linux password. Your password will expire every 6 months as per [ADI's Linux R&D password Policy](linux-ldap-passwor.md).

Please bear in mind that 2-Factor Authentication is also required to log into the Linux R&D Environment. [DUO/2FA Quick Links Page](troubleshooting/duo-2fa/index.md)

If you believe you have a Linux account but do not know the password you can [CLICK HERE](https://getcad.eng.analog.com/passreset)and use your Active Directory (Windows) credentials to verify your identity and reset your Linux password. This will generate a random password with a short expiration time. When you receive the temporary password via email you should change it to a password of your choice immediately by logging in to a Linux system and running the ***passwd*** command.

**Note:** If your Linux R&D Account is locked then you will need to [contact your local CAD Systems Administration Team](https://jira.analog.com/servicedesk/customer/portal/15)to unlock it before proceeding.

You must now login to a Linux system using the temporary password you have just received and then run the ***passwd***command to set a password of your choice. Your new password will then be set to expire in 6 months.

If you do not have a Linux box that you regularly use then we recommend the use of PuTTY to connect to one of your local site guest machines

- For information on PuTTY and how to download it [CLICK HERE](how-to-documents/engineering-infras/putty.md)
- - To see an example of the PuTTY configuration window [CLICK HERE](https://cad.analog.com/sites/default/files/putty.png)
  - On first connection you will see a *“Security Alert”* popup, click Yes to accept this as it is a trusted host.
- For a list of site guest machines [CLICK HERE](https://cad.analog.com/guest-access)
- When you have logged in to the terminal please use the *passwd*command to change your password

**Note:** The [Linux Password Policy](linux-ldap-passwor.md) is stricter than the Windows password policy and the two passwords should not be the same.

**Related issues**

[EEHELP-2075](https://jira.analog.com/browse/EEHELP-2075)

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1082844"></span>

|  |  |
| --- | --- |
| **Audience** | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| **Document Type** | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| **Related tool or process** | Which tool or process is this article related to? Select from the list of options. |
| **UDE Function** |  |
| **Author** |  |
| **Contributors** | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| **Date updated** | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
