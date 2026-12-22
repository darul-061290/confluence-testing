# How to Reset Linux Password

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840467/How+to+Reset+Linux+Password](how-to-reset-linux.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840467 |
| Space | EEKMS |
| Created | 2018-11-07T06:56:35.958Z |
| Created by | Former user (Deleted) |
| Last updated | 2026-08-05T10:15:22.423Z |
| Last updated by | Vishwanatha Kamashettysharanappa |
| Version | 17 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, how-to-article, engineering-infrastructure, linux, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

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

| Method | Works On | Notes |
| --- | --- | --- |
| Web Portal (recommended) | Any device with a browser | Uses Microsoft Authenticator for MFA |
| `passwd` command | CentOS 7 guest machines only | Does **not** work on RHEL 8 VDIs |

## Option 1: Via the Web Portal (Recommended)

1. Go to the [**Engineering Password Reset Portal**](https://passreset.eng.analog.com/)and login using your ADI **.**
2. You will be redirected to the **Microsoft Sign-in** page.
3. Enter your **ADI email address** and click **Next**.
4. Enter your **Windows password** and click **Sign in**.
5. **Approve** the sign-in request by entering the number displayed on computer screen into your **Microsoft Authenticator** app on your mobile device.
6. Once authenticated, select your **Linux username** from the list.

   *[attachment not copied: image2022-5-19\_10-2-44.png]* [open the file](../../../assets/109840467/image2022-5-19_10-2-44.png)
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

|  |  |
| --- | --- |
| **Audience** | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| **Document Type** | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| **Related tool or process** | Which tool or process is this article related to? Select from the list of options. |
| **UDE Function** | Which UDE functional area does this relate to? |
| **Author** |  |
| **Contributors** | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| **Date updated** | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
