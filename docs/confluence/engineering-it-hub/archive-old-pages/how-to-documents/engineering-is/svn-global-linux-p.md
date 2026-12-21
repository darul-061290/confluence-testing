# [svn] Global - Linux Password Reset

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011595>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011595 |
| Sys ID | b10e77bfcf82cf10792eb2e34d851c3a |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering IS |
| Service | Engineering Infrastructure |
| Service offering | Engineering Linux Password |
| Workflow state | Published |
| Published | 2026-07-24T00:00:00 |
| Valid to | 2027-07-20T00:00:00 |
| Author | Rachel Clayton |
| Views / uses | 52.0 / 1598.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering IS, Engineering Infrastructure, Engineering Linux Password, Published |

*This page is a read-only copy. Edits belong on the original.*

# **Global - Linux Password Reset**

|  |  |  |  |
| --- | --- | --- | --- |
| **Escalation** | | **Categorization** | |
| **L1** | **IT Service Desk** | **Service** | **Engineering Development Environment** |
| **L2** | - **ENG IS Support** for Linux account issues - **Microsoft Authenticator registration fails follow escalation path of [KB0010415](https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010415)** | **Service Offering** | **Engineering Linux Password** |

## Purpose

To provide guidance on the Engineering Linux Password Reset Portal authentication change from Duo MFA to Microsoft Authenticator MFA and assist users with configuring Microsoft Authenticator for Linux password reset activities.

## 

## Scope

This article applies to users who access the Engineering Linux Password Reset Portal to maintain or reset their Linux passwords.

## 

## Audience

- ADI Employees
- Contractors (CWKs)
- Engineering Linux Users
- IT Service Desk Analysts

## 

## Applies To

- Engineering Linux Environment
- Engineering Password Reset Portal
- Microsoft Authenticator
- Microsoft Entra ID Authentication

# Troubleshooting Pathway and Process

**Note:** MFA Reset requires AD Account verification procedure, please refer to this KBA for verification process: **<https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010858>**

## Step 1: Symptom

User reports one of the following:

- Unable to access the Engineering Password Reset Portal.
- Duo authentication is no longer available.
- Prompted to use Microsoft Authenticator instead of Duo.
- Unable to complete MFA when resetting Linux password.

Engineering Password Reset Portal:

**<https://getcad.eng.analog.com/passreset>**

---

## Step 2: Possible Causes

- Microsoft Authenticator is not installed on the user's mobile device.
- Microsoft Authenticator is not configured with the user's work account.
- User is attempting to authenticate using the old Duo process.
- User is unable to approve the MFA challenge.
- Microsoft Authenticator registration has not been completed.

---

## Step 3: Resolution Steps

### Use Microsoft Authenticator for Linux Password Reset

Effective Date: 27 July 2026

Beginning **27 July 2026**, the Engineering Password Reset Portal uses Microsoft Authenticator MFA instead of Duo MFA.

1. Navigate to the Engineering Password Reset Portal:
   - **<https://getcad.eng.analog.com/passreset>**
2. Enter your ADI email address when redirected to the **[Microsoft Sign-In page](https://mysignins.microsoft.com/security-info)**.
3. Enter your Windows password.
4. A **Microsoft Authenticator** challenge will be displayed.
5. Open the **Microsoft Authenticator app** on your **mobile device**.
6. Enter the number displayed on the sign-in screen into the Authenticator app.
7. Approve the sign-in request.
8. After successful authentication, continue with the Linux password reset process.
9. The password reset functionality remains unchanged after authentication.

### 

### Configure Microsoft Authenticator

If Microsoft Authenticator is not yet configured, complete the following steps.

#### Install the Application

1. Download Microsoft Authenticator from:
   - Apple App Store
   - Google Play Store

#### Register Your Account

1. Go to:
   - **<https://mysignins.microsoft.com/security-info>**
2. Sign in with your ADI work account.
3. Select Add sign-in method.
4. Choose **Authenticator app**.
5. Follow the setup instructions until a QR code is displayed.

#### Configure Microsoft Authenticator

1. Open the Microsoft Authenticator application on your mobile device.
2. Select **+ (Add Account)**.
3. Select **Work or School Accoun**t.
4. Select **Scan QR Code**.
5. Scan the **QR code** displayed on your computer.

**Reference: <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010415>**

#### Complete Verification

1. Approve the verification notification or enter the verification code if prompted.
2. Complete the registration wizard.

#### Test Authentication

1. Sign out of a Microsoft 365 application such as:
   - Outlook
   - Teams
   - SharePoint
2. Sign back in.
3. Confirm that an authentication notification is received in Microsoft Authenticator.

---

## Validation

Successful configuration is confirmed when:

- User can successfully sign in using Microsoft Authenticator.
- User receives MFA approval requests on their mobile device.
- User can access the Engineering Password Reset Portal.
- User can successfully change or reset their Linux password.

---

## FAQs

### Q1: What changed on 27 July 2026?

A: The Engineering Password Reset Portal changed from using Duo MFA to Microsoft Authenticator MFA.

### Q2: Do I still need Duo Mobile for Linux password resets?

A: No. Microsoft Authenticator is now the required MFA solution for the Engineering Password Reset Portal.

### Q3: Has the password reset process changed?

A: No. Only the authentication method changed. The Linux password reset functionality remains the same.

### Q4: What if I do not have Microsoft Authenticator installed?

A: Install Microsoft Authenticator and register your work account before attempting to access the Password Reset Portal.

- <https://play.google.com/>
- <https://apps.apple.com/>

### Q5: Which account should I register in Microsoft Authenticator?

A: Register your ADI work account used for Windows and Microsoft 365 sign-in.

### Q6: Does this change impact any other Engineering tools?

A: No, not at this time. Only passreset is affected

### Q7: If Duo will continue to be used, in what scenarios will it still be required?

A: In the Engineering environment it will still be needed in these scenarios:

- Contractors still accessing via SonicWall VPN
- Any users using VNC
- Any staff who use sudo (this is predominantly sysadmins and some EE staff)

---

## Escalation

Escalate to Engineering Linux Support - **ENG IS** (L2) if:

- User cannot access the Password Reset Portal after successful MFA.
- Microsoft Authenticator registration fails.
- User has issue on Linux Account
- The portal displays authentication errors after successful Microsoft sign-in.
- The Linux password reset process fails after authentication.
- Multiple users report similar authentication issues indicating a potential service outage.

Escalate to **L2 Support**.

**Note:** Do **NOT** assign tickets to **Engineering and User Services Support****Reference:**

[How to reset your Linux password as a Windows PC User(analog.com)](https://analog.atlassian.net/wiki/display/EEKMS/Windows+Users+Resetting+Their+Linux+Password)

[Linux LDAP Password Policy(analog.com)](https://analog.atlassian.net/wiki/display/EEKMS/Windows+Users+Resetting+Their+Linux+Password)

[Global - MFA Reset Guide](https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010047)

[Important change to Engineering Linux Password Reset Portal.msg](https://analogdevicesprod.service-now.com/sys_attachment.do?sys_id=b8754c40cfd6cf10792eb2e34d851c52)
