# How to Reset Your Linux Password (Windows Users)

## Overview

Many PC-based engineering tools, such as PCB/Allegro and Cadence, connect to the Linux R&D environment through a Linux service called Samba. To use them from your Windows PC you need a **valid Linux R&D account** and a Linux password that has not expired.

Your Linux password expires every **6 months (180 days)**. This guide shows how to reset or change it, how to set up Multi-Factor Authentication (MFA), and what to do if something goes wrong.

!!! info
    The Linux Password Reset Portal signs you in with your ADI Active Directory account and **Microsoft Authenticator MFA**. You need Microsoft Authenticator set up on your phone before you start.

## Quick Start

1. Make sure  on your phone.
2. Open the [Linux Password Reset Portal](https://passreset.eng.analog.com/) and sign in with your ADI account.
3. Approve the MFA request in Microsoft Authenticator.
4. Choose your Linux username and enter a new password that meets the .
5. Reconnect your network drives, as described in .

## Set Up Microsoft Authenticator

Do this once, before you use the Password Reset Portal.

1. Install **Microsoft Authenticator** on your smartphone from the [Apple App Store](https://apps.apple.com/app/microsoft-authenticator/id983156458) or [Google Play Store](https://play.google.com/store/apps/details?id=com.azure.authenticator).
2. On your PC, go to [mysignins.microsoft.com/security-info](https://mysignins.microsoft.com/security-info) and sign in with your ADI work account.
3. Select **Add sign-in method** and choose **Authenticator app**.
4. Follow the prompts until a QR code appears on your screen.
5. On your phone, open Microsoft Authenticator and tap **+**, then **Work or school account**, then **Scan QR code**.
6. Scan the QR code shown on your computer.
7. Approve the test notification, or enter the code shown in the app, and finish the wizard.
8. To test it, sign out of a Microsoft 365 app such as Outlook or Teams and sign in again. Confirm that you get a notification in Microsoft Authenticator.

## Option 1: Reset Your Password with the Web Portal (Recommended)

Use this if you forgot your Linux password or it has expired. It works from any device with a web browser.

1. Go to the [Linux Password Reset Portal](https://passreset.eng.analog.com/).
2. On the Microsoft sign-in page, enter your **ADI email address** and click **Next**.
3. Enter your **Windows password** and click **Sign in**.
4. A number appears on your computer screen. Open **Microsoft Authenticator** on your phone, enter that number, and approve the request.
5. Select your **Linux username** from the list.
6. Enter your new Linux password and enter it again to confirm. It must meet the .
7. Click **Submit**.

note56455a8a-14fd-31ad-a477-82aa1930311bpanel\_c1

If your Linux account is locked, the portal cannot unlock it. See .

If your Linux account is locked, the portal cannot unlock it. See [My Account Is Locked](#my-account-is-locked).

## Option 2: Change Your Password from a Linux Guest Machine

Use this only if you **know your current Linux password**. It is useful if you do not have a Linux box you use regularly.

!!! note
    The `passwd` command does **not work on RHEL 8** VDIs because of a known bug. Run it on a **CentOS 7 guest machine** from the table below.

### Connect with Windows PowerShell

1. On your Windows PC, open the Start menu, search for **Windows PowerShell** and open it.
2. Connect to the guest machine for your site, replacing `<guest_machine>` with its name from the table and `<uid>` with your Linux user ID:

   ```
   ssh <guest_machine> -l <uid>
   ```

   For example: `ssh guestc7.engus1.analog.com -l <uid>`
3. If asked to confirm the connection the first time, type `yes`.
4. Sign in with your current Linux password, and complete any MFA prompt that appears.
5. If your password has expired, you are prompted to change it. Otherwise, run `passwd`.
6. Enter your current password, then your new password twice to confirm.

### Connect with PuTTY

1. If PuTTY is not installed, request it from [GetIT](http://getit.corpnt.analog.com/) under **Software > Remote Control > PuTTY**, add it to your cart and click **Submit Request**. It is pushed to your PC shortly.
2. Open **PuTTY** from the Start menu.
3. In **Host Name**, enter the full guest machine name. Leave **Connection type** set to **SSH**. Enter a name in **Saved Sessions** and click **Save** so you can double-click it next time.
4. Click **Open**. On the first connection a Security Alert appears. Click **Yes**, because it is a trusted host.
5. Enter your Linux username and password, then run `passwd` and follow the prompts as above.

### Guest machines by site

<span id="site"></span><span id="guest-machine"></span><span id="location"></span>

| Site | Guest machine | Location |
| --- | --- | --- |
| Ashburn | guestc7.engus1.analog.com | Ashburn, VA, United States |
| Bangalore | guestc7.adbldesign.analog.com | Bangalore, India |
| Beijing | guestc7.bdcdesign.analog.com | Beijing, China |
| Cavite | adgtc7etxguest1.adgtdesign.analog.com | Cavite, Philippines |
| Limerick | guestc7.adbvdesign.analog.com | Limerick, Ireland |
| Milan | mlnc7guest.engeu1.analog.com | Milan, Italy; Cairo, Egypt; Valencia, Spain |
| San Jose | guestc7.adsiv.analog.com | San Jose, CA and Colorado Springs, CO, United States |
| Wilmington | guestc7.adsdesign.analog.com | Wilmington, MA, United States |

## Linux Password Policy

The Linux password policy is **stricter than the Windows policy**, so your Linux and Windows passwords should not be the same.

<span id="rule"></span><span id="requirement"></span>

| Rule | Requirement |
| --- | --- |
| Length | At least 8 characters. |
| Character types | Include all four: uppercase, lowercase, number and special character. All four types must appear in the first 8 characters. Example format: `Th!s.1s-special`. Do not reuse this example. |
| Repeats | Do not repeat the same character more than 3 times in a row. |
| History | You cannot reuse your last 10 passwords. |
| Expiry | Passwords expire every 180 days. Warnings are sent 14 days before expiry. |
| Locking | The account is locked 14 days after the password expires. 6 failed sign-in attempts disable the account temporarily. |

We also recommend that you do not include your login name or your own name, and that you update your Windows and Linux passwords at the same time but keep them different.

## After You Reset Your Password

- **Reconnect network drives.** If a mapped Linux share stops working, disconnect it and map it again with your new password.
- **Sign in to your VDI** with the new password.
- **GNOME Keyring:** if the keyring does not unlock after the change, see [GNOME Keyring Not Unlocking After Linux/LDAP Password Change](vdi-faqs/gnome-keyring-not.md).

## Troubleshooting

<span id="what-you-see"></span><span id="what-to-do"></span>

| What you see | What to do |
| --- | --- |
| I cannot sign in to the Password Reset Portal, or I am asked for MFA I do not have | Install and register Microsoft Authenticator with your ADI work account. See . |
| I do not get the number-matching request on my phone | Open Microsoft Authenticator and check that your work account is listed. Make sure notifications are allowed for the app and your phone has a connection. If it still fails, submit a ticket. |
| Authenticator registration fails | Submit a ticket to Engineering IT. An MFA reset requires verification of your Active Directory account. |
| My password was rejected | Check it against the , especially the four character types in the first 8 characters and the last-10 history rule. |
| `passwd` does not work | You are probably on a RHEL 8 VDI. Use the web portal, or run `passwd` on a CentOS 7 guest machine. |
| My account is locked | See . |
| I still cannot sign in to my VDI | See . |

### My Account Is Locked

The reset portal cannot unlock a locked Linux account. Submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket) and ask for your account to be unlocked before you try again.

### I Cannot Sign In to My VDI

1. Try signing in to [AutoVM](https://autovm.eng.analog.com/) with your **Linux** password. Or you can try signing in to the Cloud Self-Service Portal ([CSSP](https://cssp.web.analog.com/)).
2. If you cannot sign in to AutoVM, your account may be locked or you may be using the wrong password. Use your Linux password, not your Windows password, and reset it with the portal above.
3. If you can sign in to AutoVM, run a health check from the **Health Check** tab.
4. If the health check is clean, you may be connecting to the wrong port. You can connect with PuTTY or PowerShell to look for your session, or reboot your VDI.
5. If the health check is not clean, reboot your VDI from AutoVM.
6. If the reboot fails, submit a ticket to Engineering IT.

## Support

If you still need help, submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket). In the **I'm having issue with** field, select **Password Reset**.

<span id="audience"></span><span id="user"></span>

|  |  |
| --- | --- |
| **Audience** | User |
| **Document Type** | How-to article |
| **Related tool or process** | Linux password, MFA, Password Reset Portal |
| **Author** | Praveen Futado |
| **Owner** | Praveen Futado |

**On this page**
