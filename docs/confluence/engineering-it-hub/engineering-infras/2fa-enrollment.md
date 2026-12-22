# 2FA Enrollment

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="2fa-enrollment.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847750/2FA+Enrollment</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109847750</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-05-03T10:26:38.759Z</td></tr><tr><th>Created by</th><td>Poornauday Gurijala</td></tr><tr><th>Last updated</th><td>2026-08-05T09:57:42.736Z</td></tr><tr><th>Last updated by</th><td>Vishwanatha Kamashettysharanappa</td></tr><tr><th>Version</th><td>15</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>engis, user, informational-article, autovm, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Introduction

ADI uses two Multi-Factor Authentication (MFA) methods depending on your role and use case:

<span id="mfa-method"></span><span id="used-for"></span><span id="who-needs-it"></span>

<table data-layout="default"><tbody><tr><th><p>MFA Method</p></th><th><p>Used For</p></th><th><p>Who Needs It</p></th></tr><tr><td><p><strong>Microsoft Authenticator</strong></p></td><td><p>Linux Password Reset Portal and other Microsoft Services</p></td><td><p>All engineering Linux users (employees and contractors)</p></td></tr><tr><td><p><strong>DUO</strong></p></td><td><p>SDC VPN (Sonicwall Connect Tunnel), elevated sudo access</p></td><td><p>Contractors not yet migrated to Netskope; IT/EE staff with elevated privileges</p></td></tr></tbody></table>

note2a25720f0563

As of July 2026, the [Linux Password Reset Portal](https://passreset.eng.analog.com/) uses **Microsoft Entra ID SSO** + **MFA (Microsoft Authenticator)** instead of DUO. Full-time ADI employees no longer need DUO enrollment unless they have elevated (sudo) privileges.

As of July 2026, the [Linux Password Reset Portal](https://passreset.eng.analog.com/) uses **Microsoft Entra ID SSO** + **MFA (Microsoft Authenticator)** instead of DUO. Full-time ADI employees no longer need DUO enrollment unless they have elevated (sudo) privileges.

Supported Browsers: Chrome, Firefox, Safari, Internet Explorer 8 or later, and Opera.

# How to Enroll a Smartphone?

## Set Up Microsoft Authenticator

Follow these steps to install and configure Microsoft Authenticator:

1. Install **Microsoft Authenticator** from the [Apple App Store](https://apps.apple.com/app/microsoft-authenticator/id983156458) or [Google Play Store](https://play.google.com/store/apps/details?id=com.azure.authenticator) on your smartphone.
2. Go to: <https://mysignins.microsoft.com/security-info> and sign in with your ADI work account.
3. Select **Add sign-in method** and choose **Microsoft** **Authenticator.**

   ![](https://analog.atlassian.net/wiki/download/attachments/50738695/image-2026-8-4_11-21-57.png?version=1&modificationDate=1785918819641&api=v2)
4. Follow the prompts until a QR code is displayed.
5. Open **Microsoft Authenticator** on your phone.
6. Tap **+** > **Work or school account** > **Scan QR code.**
7. Scan the QR code shown on your computer.
8. Approve the test notification or enter the code shown in the app. Finish the wizard.

   ![](https://analog.atlassian.net/wiki/download/attachments/50738695/image-2026-8-4_11-29-17.png?version=1&modificationDate=1785918819877&api=v2)
9. Sign out and back into a Microsoft 365 service (Outlook, Teams, etc.). Confirm that a notification is sent to the Microsoft Authenticator app.

## Set-up DUO Authenticator (Contractors / Elevated Access Only)

note39f216d70296

DUO enrollment is only required for contractors who access the SDC via Sonicwall Connect Tunnel VPN, and for IT/EE staff with elevated (sudo) privileges.

DUO enrollment is only required for contractors who access the SDC via Sonicwall Connect Tunnel VPN, and for IT/EE staff with elevated (sudo) privileges.

The 2FA administration team will contact you when it is time to enroll.

For quick instructions, please watch these video tutorials:

- [Duo 2FA iPhone Registration](https://analog.sharepoint.com/sites/ADITube/_layouts/15/stream.aspx?id=%2Fsites%2FADITube%2FVideos%2F150731191008a7e%2D720%2Emp4)
- [Using Duo Push with an Android or iPhone Device](https://analog.sharepoint.com/sites/ADITube/_layouts/15/stream.aspx?id=%2Fsites%2FADITube%2FVideos%2F1506107161183b4%2D720%2Emp4)

### Enrollment Steps

1. Go to the DUO Self-Service Management Portal (<https://duo2fa.eng.analog.com>) and log in with you Linux credentials.
2. Select **Start** setup on the Welcome screen.
3. Choose your device type (**Mobile phone** recommended) and select **Continue**.

   ![](https://analog.atlassian.net/wiki/download/attachments/50738695/image-2026-8-4_11-38-46.png?version=1&modificationDate=1785918819931&api=v2)
4. Select the country, enter your phone number, verify it is correct, check the confirmation box, and click Continue.

   ![](https://analog.atlassian.net/wiki/download/attachments/50738695/image-2026-8-4_11-52-24.png?version=1&modificationDate=1785918819979&api=v2)
5. Choose your device's operating system and select Continue.

   ![](https://analog.atlassian.net/wiki/download/attachments/50738695/image-2026-8-4_11-53-5.png?version=1&modificationDate=1785918820029&api=v2)
6. Install Duo Mobile from the App Store (iOS) or Google Play (Android). Return to the enrollment window and select I have Duo Mobile installed.

   ![](https://analog.atlassian.net/wiki/download/attachments/50738695/image-2026-8-4_12-2-4.png?version=1&modificationDate=1785918820076&api=v2)
7. Scan the barcode displayed on screen using Duo Mobile's built-in scanner. The Continue button activates after a successful scan.
8. Select **Send me a Push** to test. Tap Approve on the notification received on your phone.

### Add a Backup Device

Adding a backup device ensures you can authenticate if your primary device is unavailable.

1. Authenticate with your primary device at the DUO portal (<https://duo2fa.eng.analog.com>).
2. Select **Add another device**.
3. Follow the same enrollment steps above for your backup device (landline desk phone recommended).

# How to enroll a Yubikey?

Detailed instructions for configuring your Yubikey and enrolling with it are available on our Yubikey policy page [here](../archive-old-pages/how-to-documents/engineering-infras/yubikey-policy.md).

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1421122"></span>

<table data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 160.0px;"/><col style="width: 418.0px;"/></colgroup><tbody><tr><th><p><strong>Audience</strong></p></th><td><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></td></tr><tr><th><p><strong>Document Type</strong></p></th><td><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></td></tr><tr><th><p><strong>Related tool or process</strong></p></th><td><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options. </ac:placeholder></p><p></p></td></tr><tr><th><p><strong>UDE Function</strong></p></th><td><p><ac:placeholder>Which UDE functional area does this relate to? </ac:placeholder></p><p></p></td></tr><tr><th><p><strong>Author</strong></p></th><td><p></p></td></tr><tr><th><p><strong>Contributors</strong></p></th><td><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p></td></tr><tr><th><p><strong>Date updated</strong></p></th><td><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3>On this page</h3><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p><br/></p><p></p></td></tr></tbody></table>
