# Linux LDAP Password Policy

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849759/Linux+LDAP+Password+Policy](linux-ldap-passwor.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849759 |
| Space | EEKMS |
| Created | 2024-05-03T07:01:10.256Z |
| Created by | Poornauday Gurijala |
| Last updated | 2026-05-30T13:14:00.036Z |
| Last updated by | Nivaldo Junior |
| Version | 7 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | engis, linux, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

The Linux LDAP password policy is set up to reflect the Active Directory password policy.  Currently the LDAP/Linux Policy is slightly more restrictive than Active Directory.

# R&D Linux password policy

- Password Expired every 180 Days.
- Password History set to 10.
- Expiration Warnings sent 14 days in advance of expiration.
- Account locked 14 days after password expires.
- 6 failed logs in attempts will disable the account temporarily.
- Do not repeat the same character more than 3 times in a row
- Minimum password length 8 characters.
- Must contain at least 4 out of the following 4 conditions:
  - Uppercase alphabetic character
  - Lowercase alphabetic character
  - Numeric character
  - Special character

Though the password Policy does not require it, we recommend that your password not include you login or name. We also recommend that you update your Windows and Linux Password at the same time and that your Windows and Linux passwords do not match.

# Corporate policy

Password Rules:

1. Must be a minimum of 8 characters long.
2. Can not contain any part of your ADI Network User Name.
3. Must contain at least 3 out of the following 4 conditions:
   - an uppercase alphabetic character
   - a lowercase alphabetic character
   - a numeric character
   - a special character
4. Cannot use last 10 passwords (enforce password history 10 passwords remembered).
5. Must be changed at least every 180 days (maximum password age 180).
6. Can only be changed once every 7 days (minimum password age 7).

### On this page

### 

### Related articles

*[contentbylabel macro removed in this copy — resolves against the new space]*
