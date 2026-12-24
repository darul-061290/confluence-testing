# How to Reset Your Linux Password (Windows Users)

## Overview

Many PC-based engineering tools, such as PCB/Allegro and Cadence, connect to the Linux R&D environment through a Linux service called Samba. To use them from your Windows PC you need a **valid Linux R&D account** and a Linux password that has not expired.

Your Linux password expires every **6 months (180 days)**. This guide shows how to reset or change it, how to set up Multi-Factor Authentication (MFA), and what to do if something goes wrong.

!!! info
    The Linux Password Reset Portal signs you in with your ADI Active Directory account and **Microsoft Authenticator MFA**. You need Microsoft Authenticator set up on your phone before you start.

## Quick Start

1. Make sure [Microsoft Authenticator is set up](#set-up-microsoft-authenticator) on your phone.
2. Open the [Linux Password Reset Portal](https://passreset.eng.analog.com/) and sign in with your ADI account.
3. Approve the MFA request in Microsoft Authenticator.
4. Choose your Linux username and enter a new password that meets the [password policy](#linux-password-policy).
5. Reconnect your network drives, as described in [After You Reset Your Password](#after-you-reset-your-password).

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
6. Enter your new Linux password and enter it again to confirm. It must meet the [password policy](#linux-password-policy).
7. Click **Submit**.

note56455a8a-14fd-31ad-a477-82aa1930311bpanel\_c1

If your Linux account is locked, the portal cannot unlock it. See [My Account Is Locked](#my-account-is-locked).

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

<table ac:local-id="e67ba1f2-b1f0-3dc1-b3f5-751b376b5b28" data-layout="default"><tbody><tr ac:local-id="fa3128cc-a15a-3637-b962-d188766d290b"><th ac:local-id="37807a2c-2c6c-3ba7-b6a9-b5ce6b15bcc7"><p local-id="f82e32f2-f39e-30c4-9d60-c400f63f1f57">Site</p></th><th ac:local-id="ee210ab8-66b7-330b-9015-ad92904edea2"><p local-id="61b7f05d-ae1a-3233-84fd-1ff35c50d0d5">Guest machine</p></th><th ac:local-id="2b24aea7-1666-3715-89b1-c3f6df2e7a8b"><p local-id="e107b0f5-2081-3aa3-8954-f1f97d25547e">Location</p></th></tr><tr ac:local-id="b2abc1e1-0048-351f-8d2c-14cdba632041"><td ac:local-id="99c3fd33-39b5-3477-8596-c69a22994697"><p local-id="7cb13598-fd24-32a2-87a8-db3a9c803831">Ashburn</p></td><td ac:local-id="edeacc80-0cb8-3af3-b412-fe3bab224f4f"><p local-id="64714b70-8dad-369a-bd22-c8ed6f0b4b06">guestc7.engus1.analog.com</p></td><td ac:local-id="6a58ff6f-7e6a-3efc-9f14-88bb38e621c0"><p local-id="16dd655c-ebc7-3e61-85bd-deda147d9cdb">Ashburn, VA, United States</p></td></tr><tr ac:local-id="3fb50fcf-7684-327d-8ec2-a9e2b8ed44a7"><td ac:local-id="644e0651-3718-3b37-a214-61369c5168cc"><p local-id="0b9a7b53-0990-3894-802b-c5f91d2d3bb4">Bangalore</p></td><td ac:local-id="9e05b7c2-c108-34ef-97ef-7270f4bc7c0e"><p local-id="a729c320-e5e3-3c18-a889-2b45367f19e8">guestc7.adbldesign.analog.com</p></td><td ac:local-id="cd908be4-7a5b-386d-8889-ffaa4608cc3f"><p local-id="478f1070-3cc9-3220-98af-88c159f97830">Bangalore, India</p></td></tr><tr ac:local-id="e1c87007-9a62-3b9a-af88-a7289fb31e76"><td ac:local-id="ac1d4e8f-4aa4-388b-bbd6-f72f11bd344c"><p local-id="64c8463d-0d04-36a1-aac4-80779ec75768">Beijing</p></td><td ac:local-id="dbd1d90e-502b-3084-b339-36b10da7b7ef"><p local-id="bde0d5c6-33cb-3d15-8b0f-a94e0573268f">guestc7.bdcdesign.analog.com</p></td><td ac:local-id="9ed3a3c2-150c-30ff-b7b7-ae4f68b1256c"><p local-id="15b9bf15-0132-3ddf-beb6-a354f8ac2c47">Beijing, China</p></td></tr><tr ac:local-id="d2d1f965-6948-358f-bc57-57ad0cc29335"><td ac:local-id="aaec5032-5e68-3c84-90a0-79ec2f5d980d"><p local-id="a7ec225f-11a7-339b-913a-34bf4ac7a54e">Cavite</p></td><td ac:local-id="53f332e6-8b5e-37a8-bef1-b22ecd42bad1"><p local-id="47161c6f-86a3-3f29-9261-2c99d0bb99be">adgtc7etxguest1.adgtdesign.analog.com</p></td><td ac:local-id="5113f2ca-3f57-3c4f-90ae-8bd6341f7df3"><p local-id="5e0a5371-15d2-397a-8db8-663006886e29">Cavite, Philippines</p></td></tr><tr ac:local-id="9a586f99-5a5c-368e-adf0-fb5ef9301bbf"><td ac:local-id="50664960-b013-3280-946e-7ae3c25e3a56"><p local-id="097263f0-1903-3ea5-bcdd-9165a797c925">Limerick</p></td><td ac:local-id="5b889494-8547-3a40-beba-021d9d786af8"><p local-id="f6af0b96-034c-3db5-b430-1093844fcdfb">guestc7.adbvdesign.analog.com</p></td><td ac:local-id="ea364397-1880-3b1e-b220-05cfe432737a"><p local-id="1075322a-3739-3d0e-8ed5-2cbe88e4b6be">Limerick, Ireland</p></td></tr><tr ac:local-id="738b1a0e-325c-363d-9e69-b851f509477f"><td ac:local-id="18fe6b84-5f55-3d1f-9f17-0165f00f8a47"><p local-id="a1313364-97b0-3424-b526-49f052d3bf0c">Milan</p></td><td ac:local-id="775715d7-6d6d-3ceb-86d8-eacdcbd37265"><p local-id="e1fa88ba-9fc9-3aed-aa6b-10109d104f31">mlnc7guest.engeu1.analog.com</p></td><td ac:local-id="da000826-0697-35e3-bcd1-dfe840e25c2b"><p local-id="f0302e11-119b-353c-ace6-bc6e5713dc06">Milan, Italy; Cairo, Egypt; Valencia, Spain</p></td></tr><tr ac:local-id="ba846c42-f72a-3f5c-b409-2c1fb287fe2c"><td ac:local-id="7e2daf5a-8290-30ee-92e6-730d5f06d9d1"><p local-id="c5c46157-e67b-3ded-8092-976ef3741ce7">San Jose</p></td><td ac:local-id="acf8f224-5d9a-3d2d-89b8-466be926bf55"><p local-id="66b82774-5925-3d80-b65a-821c528edade">guestc7.adsiv.analog.com</p></td><td ac:local-id="3574cc12-c912-3aac-b167-3c12d26370fd"><p local-id="ce76acad-dfa7-30ab-809c-de7fa6838865">San Jose, CA and Colorado Springs, CO, United States</p></td></tr><tr ac:local-id="309b3270-c3e4-3cc1-b80f-0ab24a900bc2"><td ac:local-id="dd85ae2f-b469-3a9e-84ef-a98a9c7f4ffd"><p local-id="a511ab60-918c-32b9-9255-caa98ef35401">Wilmington</p></td><td ac:local-id="00aeed2b-e473-32df-9458-aaa32c3c9bdf"><p local-id="0e36562b-65ba-38ea-aa66-732b35623420">guestc7.adsdesign.analog.com</p></td><td ac:local-id="e68dcd68-3bd7-3637-af53-ae9b43a3de27"><p local-id="247b90aa-c6d1-3f0c-86cd-c63b203f1f19">Wilmington, MA, United States</p></td></tr></tbody></table>

## Linux Password Policy

The Linux password policy is **stricter than the Windows policy**, so your Linux and Windows passwords should not be the same.

<span id="rule"></span><span id="requirement"></span>

<table ac:local-id="0359f8cc-ca28-3049-92cf-b4344c11a7a9" data-layout="default"><tbody><tr ac:local-id="b755ec2d-fefb-3b3f-a3a0-b0ae9ea62a67"><th ac:local-id="4e512ffc-5890-3173-b604-d27d6f994b69"><p local-id="1ac76a16-e92f-3aa3-987e-9c9317fd165e">Rule</p></th><th ac:local-id="69bbf078-c5e4-3c60-8e68-acde79de873e"><p local-id="3fef35af-a6d0-3ef6-92e9-e95355f3e42e">Requirement</p></th></tr><tr ac:local-id="a607fd40-ba8c-3982-94e3-cab9fe9fd19f"><td ac:local-id="5c6aa340-b04d-3bc0-8ea7-f0865a388881"><p local-id="9bd33c12-ef00-3272-b515-e46c985014d0">Length</p></td><td ac:local-id="c8faa8ae-f682-3807-a5d1-62f8ab630261"><p local-id="14d350a6-8acf-3133-b5ab-1b0ba2f88ec2">At least 8 characters.</p></td></tr><tr ac:local-id="a93213a3-41cd-3b38-bf50-90c6c83154ba"><td ac:local-id="617d6a88-86e3-377c-8f22-87b8e1531a69"><p local-id="e9ffdf31-f7aa-3e73-8dc0-0cef03a2ec36">Character types</p></td><td ac:local-id="c92fd7a2-aa07-3bba-a27e-128a660b88e1"><p local-id="b2d75df6-120e-30f8-8d7c-6df942f905b3">Include all four: uppercase, lowercase, number and special character. All four types must appear in the first 8 characters. Example format: <code>Th!s.1s-special</code>. Do not reuse this example.</p></td></tr><tr ac:local-id="aaaafa25-d7df-3649-9ffd-365b61624a53"><td ac:local-id="12f7f2b1-a95f-3cfb-9e50-444b3a49c57f"><p local-id="229ea25c-50ee-30c6-ba90-48a50e45d98e">Repeats</p></td><td ac:local-id="ebf58c3a-74af-3068-985d-c9fe45c73855"><p local-id="e407bfaa-5fae-3aab-9ea8-3e7246543cd4">Do not repeat the same character more than 3 times in a row.</p></td></tr><tr ac:local-id="498a840e-c0e1-347c-b145-8f3a2ba00e28"><td ac:local-id="11ed39b4-7fa0-3472-9b35-d5a37dcebf58"><p local-id="fd75a052-6194-3791-8c9a-e9a8346f253f">History</p></td><td ac:local-id="4bb335df-428d-3ed9-8edc-4b460e8ca49b"><p local-id="1744fa8f-1eb9-3715-9a5e-38d970b2c109">You cannot reuse your last 10 passwords.</p></td></tr><tr ac:local-id="30fcf3c6-12bd-3e69-b3bf-a82f36d39a80"><td ac:local-id="c2de08e7-feea-3a7e-9476-a388d2b42c1f"><p local-id="a7006b36-39af-3dcb-afbb-297fb59ec170">Expiry</p></td><td ac:local-id="699cf060-fe12-3c82-b671-f5292bd820fa"><p local-id="033c394a-050b-3167-bd4b-4b5046534abc">Passwords expire every 180 days. Warnings are sent 14 days before expiry.</p></td></tr><tr ac:local-id="41a4edd5-e563-385d-b9d4-e126d0434ba4"><td ac:local-id="200a3684-7e0d-3673-bed3-ca277755b309"><p local-id="8fe17ba4-8317-39b6-8151-1790b874be1b">Locking</p></td><td ac:local-id="1771b6f8-4d23-3e24-89e3-69fc55e04df9"><p local-id="1d7280cd-638a-30df-bbfb-6b77e1542905">The account is locked 14 days after the password expires. 6 failed sign-in attempts disable the account temporarily.</p></td></tr></tbody></table>

We also recommend that you do not include your login name or your own name, and that you update your Windows and Linux passwords at the same time but keep them different.

## After You Reset Your Password

- **Reconnect network drives.** If a mapped Linux share stops working, disconnect it and map it again with your new password.
- **Sign in to your VDI** with the new password.
- **GNOME Keyring:** if the keyring does not unlock after the change, see [GNOME Keyring Not Unlocking After Linux/LDAP Password Change](vdi-faqs/gnome-keyring-not.md).

## Troubleshooting

<span id="what-you-see"></span><span id="what-to-do"></span>

<table ac:local-id="2a664322-cb1f-3452-9936-4dcb833c001a" data-layout="default"><tbody><tr ac:local-id="eff3b1ef-0d69-3771-9441-874401e0c2cb"><th ac:local-id="f4561266-908f-3b4a-b02d-4388e186f584"><p local-id="abed7c8b-5ed9-39b7-961a-02f6a531f893">What you see</p></th><th ac:local-id="c9acb1b7-dfc3-323d-ac0c-04d51e6961dd"><p local-id="d6a9adb6-15c8-3b9c-a79a-3441a28fe7af">What to do</p></th></tr><tr ac:local-id="94ab5de7-4465-3626-9ecb-84fe99be5042"><td ac:local-id="a884bc2b-5db1-351d-8d53-4b4466f0c3e0"><p local-id="5e528f0d-94de-3ec8-8535-3a24b44caabe">I cannot sign in to the Password Reset Portal, or I am asked for MFA I do not have</p></td><td ac:local-id="97d48106-be98-3bad-9b7c-c1ed35444062"><p local-id="7aad0e3c5ce8">Install and register Microsoft Authenticator with your ADI work account. See <a href="#set-up-microsoft-authenticator">Set Up Microsoft Authenticator</a>.</p></td></tr><tr ac:local-id="0f3bbbae-8c16-365a-87d1-d354a8a515a9"><td ac:local-id="665bb42e-4417-3e2f-89c4-5e477368d4d3"><p local-id="8239ea5e-0046-327e-95af-912b17cdacce">I do not get the number-matching request on my phone</p></td><td ac:local-id="038176e0-090e-339a-9169-558d6a4c171a"><p local-id="0972f11e-d729-369e-b554-23be05cb10a6">Open Microsoft Authenticator and check that your work account is listed. Make sure notifications are allowed for the app and your phone has a connection. If it still fails, submit a ticket.</p></td></tr><tr ac:local-id="25cdeba8-ac04-3d8f-af9d-d5dc5fc9ffc2"><td ac:local-id="a93ba461-1655-3e96-ac48-bc474acb8cfd"><p local-id="ad8def34-eb19-3ea6-a5df-68b03eaf60cf">Authenticator registration fails</p></td><td ac:local-id="eb86816a-3206-32a1-b888-0b4e10365f1f"><p local-id="9761c79c-3d43-3291-8fd7-9b0fa6d62512">Submit a ticket to Engineering IT. An MFA reset requires verification of your Active Directory account.</p></td></tr><tr ac:local-id="147ac72e-7fa7-35d8-8e05-6c3eac4e9dab"><td ac:local-id="e980cf33-a9af-3c4b-a436-fd16cc9a8781"><p local-id="24ca93bf-062f-3b08-a063-828721262ea5">My password was rejected</p></td><td ac:local-id="ec1c1bc7-89c6-32ef-ac57-f3a4ab9faceb"><p local-id="3ce1316c-ab67-32d6-9e3e-589113d3a121">Check it against the <a href="#linux-password-policy">password policy</a>, especially the four character types in the first 8 characters and the last-10 history rule.</p></td></tr><tr ac:local-id="ac367c45-76c9-31c4-8843-232dd22bd751"><td ac:local-id="82211827-30fb-3cfe-9029-1a01a4e7a649"><p local-id="8ceba6c9-4a39-3fb0-b5c7-739f320e87aa"><code>passwd</code> does not work</p></td><td ac:local-id="b0fd032b-7738-35d9-8b0f-ca4a476890a1"><p local-id="ea386208-0df9-3fca-b553-b214910f5592">You are probably on a RHEL 8 VDI. Use the web portal, or run <code>passwd</code> on a CentOS 7 guest machine.</p></td></tr><tr ac:local-id="ea27f304-6dc4-3472-aeaa-82d63c6587e5"><td ac:local-id="a71c410e-119e-339d-a94c-2bf720f77992"><p local-id="cf59ceaf-a84a-34f6-9afb-d98decb62480">My account is locked</p></td><td ac:local-id="798a38f5-fa04-31f8-8669-33f40dbd899b"><p local-id="92f53386-d651-3181-b1de-9e7a9b56ad03">See <a href="#my-account-is-locked">My Account Is Locked</a>.</p></td></tr><tr ac:local-id="31c666ed-7feb-352b-8cb2-b25dc84a2c1c"><td ac:local-id="5912bb5d-4471-3521-b4bc-b114f5cfcea7"><p local-id="e699e6e3-fea3-3f12-9071-05e48dee0752">I still cannot sign in to my VDI</p></td><td ac:local-id="2152d8ae-67e8-357c-ac8c-6d8493cd0c71"><p local-id="32d5cfd6-8293-3aea-ba16-a34eca0564dc">See <a href="#i-cannot-sign-in-to-my-vdi">I Cannot Sign In to My VDI</a>.</p></td></tr></tbody></table>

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

<table ac:local-id="afac02c9-60f0-33e2-b531-707890a9e487" data-layout="default"><tbody><tr ac:local-id="7def0681-f1c9-3b73-9d65-7bbfc30ab1b9"><th ac:local-id="c8971450-00d1-3aed-bc40-ed1d39d72b64"><p local-id="277437a9-df99-377b-9507-bca9917e4d81"><strong>Audience</strong></p></th><td ac:local-id="4b5b6c5b-bf04-3c4f-8571-e1dc7d0211f0"><p local-id="c64e1dcb-7147-3818-97d7-2d34e4709be9">User</p></td></tr><tr ac:local-id="41894762-ee80-35b1-bf3e-3123c75b3266"><th ac:local-id="960c90c5-edde-3e73-8d92-4f9e919461d9"><p local-id="e11b8503-9ae7-3f8a-9e17-809d22774e1b"><strong>Document Type</strong></p></th><td ac:local-id="97deb445-2eaf-3f27-868f-50b73bde5c7c"><p local-id="802db4ed-6eb9-3f14-921f-b85798085695">How-to article</p></td></tr><tr ac:local-id="fb3b5259-b033-3580-a707-722cfd1d90ee"><th ac:local-id="c27fa808-ca77-322d-b8d9-c2fe57406298"><p local-id="5aed7c3f-40bf-3224-9438-ab294532ff87"><strong>Related tool or process</strong></p></th><td ac:local-id="59530fe6-c402-3f14-abfe-27f96169faa4"><p local-id="27cc6467-a734-3791-a1db-94eee95f94ae">Linux password, MFA, Password Reset Portal</p></td></tr><tr ac:local-id="05fbff7d-fe59-3468-9f6a-51cf2fcb0f1e"><th ac:local-id="27c3bec7-c914-309b-b1f7-d58430723766"><p local-id="94647f24-1780-309e-81b5-25f5f46a5593"><strong>Author</strong></p></th><td ac:local-id="3ea5bb10-6134-3a09-b531-e214f76b1d70"><p local-id="621f4b82-d484-326e-825d-fe0881624854">Praveen Futado</p></td></tr><tr ac:local-id="97ba2691-e587-340f-994e-d408e1eedfdd"><th ac:local-id="a2e6092f-1b32-3c6c-80bd-01c3d0b47084"><p local-id="be945ba3-7a6d-36d4-a7a4-3f5c76410a8f"><strong>Owner</strong></p></th><td ac:local-id="083d9265-08d1-3df7-83e5-0e20f5644e5c"><p local-id="b15c4fa6-c88d-3838-8701-b2c1e467ea58">Praveen Futado</p></td></tr></tbody></table>

**On this page**

- [Overview](#overview)
- [Quick Start](#quick-start)
- [Set Up Microsoft Authenticator](#set-up-microsoft-authenticator)
- [Option 1: Reset Your Password with the Web Portal (Recommended)](#option-1-reset-your-password-with-the-web-portal-recommended)
- [Option 2: Change Your Password from a Linux Guest Machine](#option-2-change-your-password-from-a-linux-guest-machine)
- [Linux Password Policy](#linux-password-policy)
- [After You Reset Your Password](#after-you-reset-your-password)
- [Troubleshooting](#troubleshooting)
- [Support](#support)
