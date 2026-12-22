# How to Reset Linux Password

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="how-to-reset-linux.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840467/How+to+Reset+Linux+Password</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840467</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2018-11-07T06:56:35.958Z</td></tr><tr><th>Created by</th><td>Former user (Deleted)</td></tr><tr><th>Last updated</th><td>2026-08-05T10:15:22.423Z</td></tr><tr><th>Last updated by</th><td>Vishwanatha Kamashettysharanappa</td></tr><tr><th>Version</th><td>17</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, how-to-article, engineering-infrastructure, linux, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Summary

This article provides information on how to reset your Linux password using the Engineering Password Reset Portal.

note9cc08b094847

The [Linux Password Reset Portal](https://passreset.eng.analog.com/) now uses **Microsoft Entra ID SSO + MFA (Microsoft Authenticator)** instead of DUO. You will sign in with your ADI Active Directory account and approve a Microsoft Authenticator prompt to access the portal.

The [Linux Password Reset Portal](https://passreset.eng.analog.com/) now uses **Microsoft Entra ID SSO + MFA (Microsoft Authenticator)** instead of DUO. You will sign in with your ADI Active Directory account and approve a Microsoft Authenticator prompt to access the portal.

**Before you begin:** Ensure you have [Microsoft Authenticator](https://mysignins.microsoft.com/security-info) configured on your mobile device. If not, see the [2FA Enrollment](../2fa-enrollment.md) page for setup instructions.

**Linux Password Policy requires:**

1. Must include **Upper case, lower case, numeric,** and **special character**.   
   Example**: Th!s.1s-special**.
2. The four different characters must occur in the first 8 characters of the password.
3. You will be able to log in three times with your temporary password.
4. You cannot use the previous 10 passwords

!!! note
    The Linux policy is STRICTER than the Windows policy.

For more information, see [Linux LDAP Password Policy](../../archive-old-pages/linux-ldap-passwor.md).

# Procedure

You can update your ADI Linux password by either using the [**Engineering Password Reset Portal**](https://passreset.eng.analog.com/) or by logging into the **Engineering Linux Environment**.

<span id="method"></span><span id="works-on"></span><span id="notes"></span>

<table data-layout="default"><tbody><tr><th><p>Method</p></th><th><p>Works On</p></th><th><p>Notes</p></th></tr><tr><td><p>Web Portal (recommended)</p></td><td><p>Any device with a browser</p></td><td><p>Uses Microsoft Authenticator for MFA</p></td></tr><tr><td><p><code>passwd</code> command</p></td><td><p>CentOS 7 guest machines only</p></td><td><p>Does <strong>not</strong> work on RHEL 8 VDIs</p></td></tr></tbody></table>

## Option 1: Via the Web Portal (Recommended)

1. Go to the [**Engineering Password Reset Portal**](https://passreset.eng.analog.com/)and login using your ADI **.**
2. You will be redirected to the **Microsoft Sign-in** page.
3. Enter your **ADI email address** and click **Next**.
4. Enter your **Windows password** and click **Sign in**.
5. **Approve** the sign-in request by entering the number displayed on computer screen into your **Microsoft Authenticator** app on your mobile device.
6. Once authenticated, select your **Linux username** from the list.

   ![image2022-5-19_10-2-44.png](../../../assets/109840467/image2022-5-19_10-2-44.png)
7. Enter and confirm your new Linux password (must comply with the Linux password policy above).
8. Click **Submit**.

## Option 2: Via the Linux Command Line

If you know your current Linux password, you can log into your VDI or a guest machine and run the `passwd` command:

```
passwd
```

note8365add65895

The `passwd` command works **only on CentOS 7 guest machines**. It does not work on RHEL 8 VDIs.

The `passwd` command works **only on CentOS 7 guest machines**. It does not work on RHEL 8 VDIs.

For Guest Machines list, see [Guest Access Information](guest-access-infor.md).

# Support

For any difficulties while using the password reset portal, raise an [Engineering IT Support ticket](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT_Support_Ticket). Select "**Password Reset**" on the "**I'm having issue with**" form field.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1046978"></span>

<table data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 158.0px;"/><col style="width: 437.0px;"/></colgroup><tbody><tr><th><p><strong>Audience</strong></p></th><td><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></td></tr><tr><th><p><strong>Document Type</strong></p></th><td><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></td></tr><tr><th><p><strong>Related tool or process</strong></p></th><td><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></td></tr><tr><th><p><strong>UDE Function</strong></p></th><td><p><ac:placeholder>Which UDE functional area does this relate to? </ac:placeholder></p><p></p></td></tr><tr><th><p><strong>Author</strong></p></th><td><p></p></td></tr><tr><th><p><strong>Contributors</strong></p></th><td><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p></td></tr><tr><th><p><strong>Date updated</strong></p></th><td><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p></p></td></tr></tbody></table>
