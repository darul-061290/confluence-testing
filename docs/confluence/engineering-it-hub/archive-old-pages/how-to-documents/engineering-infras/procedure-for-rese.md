# Procedure for resetting Linux password

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109860248/Procedure+for+resetting+Linux+password](procedure-for-rese.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109860248 |
| Space | EEKMS |
| Created | 2026-04-08T05:50:05.665Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2026-04-08T05:51:05.989Z |
| Last updated by | Sidhartha Mohanty |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, how-to-article, linux, none |

*This page is a read-only copy. Edits belong on the original.*

**Summary**

This article provides information on how to reset Linux password.

**Prerequisites**

Receives an email that your Engineering UNIX account \*\*\* xyzabcd \*\*\* password has expired or is about to expire. The expiration date for this account is set to: xx/xx/xxxx (Month/Day/Year)

**Linux Password Policy requires:**

1. Must include **Upper case, lower case, numeric,** and **special character,**and **numeric**.  
   Example**: Th!s.1s-special**.
2. The four different characters must occur in the first 8 characters of the password.
3. You will be able to log in three times with your temporary password.
4. You cannot use the previous 10 passwords

**Note**: The Linux policy is STRICTER than the Windows policy.

For more information, see [Linux LDAP Password Policy](../../linux-ldap-passwor.md).

# Procedure

You can update your ADI Linux password by either using the **[CAD Web Portal](https://getcad.eng.analog.com/)** or login to the **Engineering Linux Environment**.

1. Go to **[CAD Web Portal](https://getcad.eng.analog.com/).  
   <https://getcad.eng.analog.com/passreset>**

*[attachment not copied: image-2025-10-31\_10-37-52.png]* [open the file](../../../../assets/109860248/image-2025-10-31_10-37-52.png)

**Or**

2. Log in to one of the guest machines at your site and run the `passwd` command. You cannot perform this step if you don’t know your current Linux password. **Note:** You can change your Linux password using the CentOS 7 guest box (listed below according to your site location), since the `passwd` command does not work on RHEL 8.  
Example:  ***passwd***

ssh -X [guestc7.adsdesign.analog.com](http://guestc7.adsdesign.analog.com/)

You will be prompted to verify you want to connect and then asked for your LINUX password.

***You can change your password using **PuTTY** or **Windows PowerShell**. For detailed instructions, please refer to the*** [Using PuTTY and Windows PowerShell - EE Learning and Support - ADI Confluence](using-putty-and-wi.md).

The current list of guest machines available at ADI sites can be found in the following section

# Guest Machines

<span id="adi-site"></span><span id="guest-machine-name"></span><span id="location"></span>

| **[ADI Site](https://cad.analog.com/guest-access?order=name&sort=asc)** | **[Guest Machine Name](https://cad.analog.com/guest-access?order=field_guest_machine_name&sort=asc)** | **[Location](https://cad.analog.com/guest-access?order=name_1&sort=asc)** |
| --- | --- | --- |
| Ashburn | [guestc7.engus1.analog.com](http://guest.engus1.analog.com/) | Ashburn, VA United States |
| Bangalore | [guestc7.adbldesign.analog.com](http://guest.adbldesign.analog.com/) | Bangalore, India |
| Beijing | [guestc7.bdcdesign.analog.com](http://guest.bdcdesign.analog.com/) | Beijing, China |
| Cavite | [adgtc7etxguest1.adgtdesign.analog.com](http://guest.adgtdesign.analog.com/) | Cavite, Philippines |
| Limerick | guestc7[.adbvdesign.analog.com](http://guest.adbvdesign.analog.com/) | Limerick, Ireland |
| Milan | [mlnc7guest.engeu1.analog.com](http://guest.engeu1.analog.com/) | Milan, Italy, Cairo, Egypt, Valencia, Spain |
| San Jose | [guestc7.adsiv.analog.com](http://guest.adsiv.analog.com/) | San Jose, CA United States, Colorado Springs, CO United States |
| Wilmington | [guestc7.adsdesign.analog.com](http://guest.adsdesign.analog.com/) | Wilmington, MA United States |

  
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1575877"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this page     *[contentbylabel macro removed in this copy — resolves against the new space]* |
