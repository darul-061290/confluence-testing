# Procedure for resetting Linux password

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="procedure-for-rese.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109860248/Procedure+for+resetting+Linux+password</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109860248</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2026-04-08T05:50:05.665Z</td></tr><tr><th>Created by</th><td>Sidhartha Mohanty</td></tr><tr><th>Last updated</th><td>2026-04-08T05:51:05.989Z</td></tr><tr><th>Last updated by</th><td>Sidhartha Mohanty</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, how-to-article, linux, none</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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

![image-2025-10-31_10-37-52.png](../../../../assets/109860248/image-2025-10-31_10-37-52.png)

**Or**

2. Log in to one of the guest machines at your site and run the `passwd` command. You cannot perform this step if you don’t know your current Linux password. **Note:** You can change your Linux password using the CentOS 7 guest box (listed below according to your site location), since the `passwd` command does not work on RHEL 8.  
Example:  ***passwd***

ssh -X [guestc7.adsdesign.analog.com](http://guestc7.adsdesign.analog.com/)

You will be prompted to verify you want to connect and then asked for your LINUX password.

***You can change your password using **PuTTY** or **Windows PowerShell**. For detailed instructions, please refer to the*** [Using PuTTY and Windows PowerShell - EE Learning and Support - ADI Confluence](using-putty-and-wi.md).

The current list of guest machines available at ADI sites can be found in the following section

# Guest Machines

<span id="adi-site"></span><span id="guest-machine-name"></span><span id="location"></span>

<table class="wrapped"><thead><tr><td style="text-align: left;vertical-align: top;"><p><strong><a class="external-link" href="https://cad.analog.com/guest-access?order=name&amp;sort=asc" rel="nofollow">ADI Site</a></strong></p></td><td style="text-align: left;vertical-align: top;"><p><strong><a class="external-link" href="https://cad.analog.com/guest-access?order=field_guest_machine_name&amp;sort=asc" rel="nofollow">Guest Machine Name</a></strong></p></td><td style="text-align: left;vertical-align: top;"><p><strong><a class="external-link" href="https://cad.analog.com/guest-access?order=name_1&amp;sort=asc" rel="nofollow">Location</a></strong></p></td></tr></thead><tbody><tr><td style="text-align: left;vertical-align: top;"><p>Ashburn</p></td><td style="text-align: left;vertical-align: top;"><p><a class="external-link" href="http://guest.engus1.analog.com/" rel="nofollow"> guestc7.engus1.analog.com</a></p></td><td style="text-align: left;vertical-align: top;"><p>Ashburn, VA United States</p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>Bangalore</p></td><td style="text-align: left;vertical-align: top;"><p><a class="external-link" href="http://guest.adbldesign.analog.com/" rel="nofollow"> guestc7.adbldesign.analog.com</a></p></td><td style="text-align: left;vertical-align: top;"><p>Bangalore, India</p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>Beijing</p></td><td style="text-align: left;vertical-align: top;"><p><a class="external-link" href="http://guest.bdcdesign.analog.com/" rel="nofollow"> guestc7.bdcdesign.analog.com</a></p></td><td style="text-align: left;vertical-align: top;"><p>Beijing, China</p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>Cavite</p></td><td style="text-align: left;vertical-align: top;"><p><a class="external-link" href="http://guest.adgtdesign.analog.com/" rel="nofollow"> adgtc7etxguest1.adgtdesign.analog.com</a></p></td><td style="text-align: left;vertical-align: top;"><p>Cavite, Philippines</p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>Limerick</p></td><td style="text-align: left;vertical-align: top;"><p>guestc7<a class="external-link" href="http://guest.adbvdesign.analog.com/" rel="nofollow">.adbvdesign.analog.com</a></p></td><td style="text-align: left;vertical-align: top;"><p>Limerick, Ireland</p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>Milan</p></td><td style="text-align: left;vertical-align: top;"><p><a class="external-link" href="http://guest.engeu1.analog.com/" rel="nofollow"> mlnc7guest.engeu1.analog.com</a></p></td><td style="text-align: left;vertical-align: top;"><p>Milan, Italy, Cairo, Egypt, Valencia, Spain</p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>San Jose</p></td><td style="text-align: left;vertical-align: top;"><p><a class="external-link" href="http://guest.adsiv.analog.com/" rel="nofollow"> guestc7.adsiv.analog.com</a></p></td><td style="text-align: left;vertical-align: top;"><p>San Jose, CA United States, Colorado Springs, CO United States</p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>Wilmington</p></td><td style="text-align: left;vertical-align: top;"><p><a class="external-link" href="http://guest.adsdesign.analog.com/" rel="nofollow"> guestc7.adsdesign.analog.com</a></p></td><td style="text-align: left;vertical-align: top;"><p>Wilmington, MA United States</p></td></tr></tbody></table>

  
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1575877"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3>On this page</h3><h3></h3><p><br/></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p></p></div></td></tr></tbody></table>
