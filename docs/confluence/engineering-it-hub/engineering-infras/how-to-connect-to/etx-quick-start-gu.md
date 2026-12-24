# ETX Quick Start Guide – Full

## Overview

This guide explains how to enable a new user on a company-provided laptop to access ADI's engineering R&D infrastructure. The infrastructure is hosted on Linux and accessed using **Exceed TurboX (ETX)**, which offers web-based remote desktops for UNIX, Linux and Windows.

Complete the two steps below, in order.

<span id="step"></span><span id="activity"></span><span id="outcome"></span>

<table ac:local-id="1ead24d8912b" data-layout="default"><tbody><tr ac:local-id="f353d88d44d7"><th ac:local-id="c0adcefe5b28"><p local-id="8b846085200b">Step</p></th><th ac:local-id="6519c8546c6f"><p local-id="ccd0edc27e98">Activity</p></th><th ac:local-id="59c796dc5d98"><p local-id="38920c74560b">Outcome</p></th></tr><tr ac:local-id="ac51c41a8536"><td ac:local-id="5db2d75c5bb7"><p local-id="60af4d164f41">1</p></td><td ac:local-id="8ee811146040"><p local-id="0f21e5c137c2">Verify the Netskope Client</p></td><td ac:local-id="0bb5944c315b"><p local-id="3f188a7f19b2">Netskope is running with all services enabled (green).</p></td></tr><tr ac:local-id="c0fb96765eb0"><td ac:local-id="2c9593b03ee5"><p local-id="d4818fbe146d">2</p></td><td ac:local-id="f3e589ca66e9"><p local-id="2a5e93105f05">Access the ETX Linux environment</p></td><td ac:local-id="8b07cd724031"><p local-id="6fb946563084">ETX is configured and your Linux virtual desktop (VDI) is launched.</p></td></tr></tbody></table>

## Step 1: Verify Netskope

Netskope is pre-installed on the laptop. Check its status from the system tray in the bottom-right corner of your screen. Confirm the following:

<span id="service"></span><span id="expected-status"></span>

<table ac:local-id="0126d486cdb1" data-layout="default"><tbody><tr ac:local-id="139d15206d2b"><th ac:local-id="7dbca92c1701"><p local-id="c7f4a6b24e86">Service</p></th><th ac:local-id="10af6b427fc8"><p local-id="3f0e917a72a9">Expected status</p></th></tr><tr ac:local-id="8dbcc735cfb5"><td ac:local-id="a86f7f502b32"><p local-id="7ede24bc8429">Internet Security</p></td><td ac:local-id="0f17b5488e30"><p local-id="fc234c15554a">Enabled (green)</p></td></tr><tr ac:local-id="852261c1f89e"><td ac:local-id="d21b541a6a97"><p local-id="2388cad0da62">Private Access</p></td><td ac:local-id="29bb221c0a79"><p local-id="3b784894ad62">Enabled (green)</p></td></tr><tr ac:local-id="c0d3d9e80311"><td ac:local-id="bb297c103368"><p local-id="5f25cf56a80a">Endpoint DLP</p></td><td ac:local-id="0c1e22c08f4f"><p local-id="46cf4b073807">Enabled (green)</p></td></tr></tbody></table>

!!! note
    If any service is disabled (red), restart your laptop and check the status again.

### If the Netskope Client is not installed

1. In the search bar, type **Software Center** and open the application.
2. Go to **Applications > Netskope Client** and click **Install**.
3. When the installation completes, restart your laptop.
4. After the restart, verify that the Netskope Client is installed and working correctly.

## Step 2: Access the ETX Linux Environment

1. Open the ETX broker for your site (see [ETX Brokers](etx-brokers.md), on-prem and AWS) using **Microsoft Edge**.
2. Sign in with your Linux credentials. The user ID must be **all lowercase**. If you need to reset your Linux password, see [Reset your Linux password](#reset-your-linux-password).
3. To configure ETX, open **User Settings > Client Settings**.
4. Run **Test Launcher**.
5. Complete the setup using the wizard. The Client Compatibility Wizard checks your system for the Native Client Launcher and, if necessary, lets you download and install it.
6. Download and install the ETX Launcher if prompted.
7. Launch your Linux VDI. After installation, you will see several profiles that provide different viewing modes of the Linux environment.
8. Select the profile **VDI Windows Mode Alternate**, then click **Launch**.

!!! tip
    **Expected outcome:** You are set up to use the Engineering R&D environment.

## Reset your Linux password

The Linux Password Reset Portal uses Microsoft Entra ID single sign-on (SSO) with multifactor authentication (MFA) through Microsoft Authenticator. Sign in with your ADI Active Directory account and approve the Microsoft Authenticator prompt on your phone.

!!! info
    **Before you begin:** Make sure Microsoft Authenticator is configured on your mobile device.

Portal: [passreset.eng.analog.com](https://passreset.eng.analog.com). For password requirements, see the Linux LDAP Password Policy.

## What to Expect

- Each user has a virtual desktop (VD) with the host name `<userid>-lx01.<site>design.analog.com`, running RHEL 8.
- A KDE window manager-based session starts on your VD when you start the ETX session.
- The session stays active after you disconnect from ETX. To reconnect at a later login, click the play button on the **Suspended** icon in the ETX portal.

## AWS Cloud Access

AWS Cloud access is provisioned only for projects hosted on the AWS Cloud, and may not apply to all users. Before taking any action, contact your Reporting Manager or Team Lead to confirm the project requirements. Once aligned, you can create a Virtual Desktop (VD) in the designated location through the Cloud Self-Service Portal ([CSSP](https://cssp.web.analog.com/)). CSSP can build a VD at the on-prem location or on the AWS Cloud, while [AutoVM](https://autovm.eng.analog.com) builds a VD at the on-prem location.

## Support

For any issues, contact the IT Service Desk (ITSD) using one of the channels below.

<span id="channel"></span><span id="details"></span>

<table ac:local-id="056faa6d0f69" data-layout="default"><tbody><tr ac:local-id="f4e16845e88a"><th ac:local-id="2a3f07110c6f"><p local-id="d6ba641beb7d">Channel</p></th><th ac:local-id="c8573021da1c"><p local-id="e84619632489">Details</p></th></tr><tr ac:local-id="8c70326477c1"><td ac:local-id="5ad3c4849dec"><p local-id="dce001c9bba2">Call</p></td><td ac:local-id="2f7752c516d5"><p local-id="d7295c23cdf2">x3500 from an ADI phone or Microsoft Teams</p></td></tr><tr ac:local-id="afa180b5d955"><td ac:local-id="e2328ebeca9b"><p local-id="07860ca6f0a5">Email</p></td><td ac:local-id="8ed45f6016dd"><p local-id="8fbf684e6e34">itservicedesk@analog.com</p></td></tr><tr ac:local-id="3907fa37c49f"><td ac:local-id="569699a8e9f9"><p local-id="c6959b30c94e">Web</p></td><td ac:local-id="afcc4c5efa2b"><p local-id="07903fa8d2e2">Create a ticket using the <a href="https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&amp;category_id=Tools&amp;product_id=IT%5FSupport%5FTicket">GetIT form</a></p></td></tr></tbody></table>

## Important URLs

<span id="resource"></span><span id="link"></span><span id="description"></span>

<table ac:local-id="c860b8f4156b" data-layout="default"><tbody><tr ac:local-id="1ee62dccc59e"><th ac:local-id="55b0b452cac2"><p local-id="754ff04f17d0">Resource</p></th><th ac:local-id="8421edfeef69"><p local-id="adb0a366d098">Link</p></th><th ac:local-id="8e5b916284f9"><p local-id="e1dfd6d4d9b5">Description</p></th></tr><tr ac:local-id="1629aa7d363e"><td ac:local-id="0c4470923101"><p local-id="41110390f07b">Linux Password Reset Portal</p></td><td ac:local-id="5fcd32c89424"><p local-id="f3e12288ff00"><a href="https://passreset.eng.analog.com">passreset.eng.analog.com</a></p></td><td ac:local-id="6da4db5fa15a"><p local-id="70352b4f7097">Reset your Linux password (Microsoft Entra ID SSO and MFA)</p></td></tr><tr ac:local-id="bb0ade373c39"><td ac:local-id="134a80c7d77f"><p local-id="8dd9e2d265f9">ETX User Guide</p></td><td ac:local-id="3f877939bd06"><p local-id="cf68fb2e8034"><a href="../../../archive-old-pages/how-to-documents/engineering-infras/etx-user-guide/">ETX User Guide</a></p></td><td ac:local-id="5f2e4da9a464"><p local-id="b0ac0e12e9fe">Detailed ETX documentation</p></td></tr><tr ac:local-id="c28d108fa73d"><td ac:local-id="88a90eadd9c1"><p local-id="bea87bafd28a">VDI Management</p></td><td ac:local-id="c7a731fb7a30"><p local-id="6258fe6e7ca6"><a href="https://autovm.eng.analog.com">autovm.eng.analog.com</a></p></td><td ac:local-id="8161b7c82a9f"><p local-id="207c4e7c8aff">Build a VD at the on-prem location, and reboot or reconfigure the CPU and memory of your Linux VD</p></td></tr><tr ac:local-id="7695b44e9542"><td ac:local-id="3eb8243e8308"><p local-id="477c3cb5a269">Cloud Self-Service Portal</p></td><td ac:local-id="b47f9e236f2e"><p local-id="3fe498b6767b"><a href="https://cssp.web.analog.com/">cssp.web.analog.com</a></p></td><td ac:local-id="ffc59c4ab4b6"><p local-id="ea6ca36cd694">Build a VD at the on-prem location or on the AWS Cloud (both are supported)</p></td></tr><tr ac:local-id="784bac59cac8"><td ac:local-id="00176218aa26"><p local-id="4111b9388bea">CAD Support</p></td><td ac:local-id="8a0f71ac5bd7"><p local-id="062a0c3dbe9f">eehelp.web.analog.com</p></td><td ac:local-id="833478228229"><p local-id="488641788c30">CAD tool support</p></td></tr><tr ac:local-id="47beeb483758"><td ac:local-id="229f08c423b2"><p local-id="3342527c0872">IT Support</p></td><td ac:local-id="b89255580cb8"><p local-id="4272885b3737"><a href="https://getit.corpnt.analog.com/">getit.corpnt.analog.com</a></p></td><td ac:local-id="b5370129d65e"><p local-id="a897248ecd8d">Linux infrastructure, Windows, VPN and email support</p></td></tr></tbody></table>

<span id="audience"></span><span id="user"></span>

<table ac:local-id="4531f16b9d19" data-layout="default"><tbody><tr ac:local-id="98645e9805cd"><th ac:local-id="996efdff8b77"><p local-id="2c2c65e4a7e0"><strong>Audience</strong></p></th><td ac:local-id="07bbff7ef3c3"><p local-id="5d2a95b162ae">User</p></td></tr><tr ac:local-id="b6ace6dc99f2"><th ac:local-id="40b9701cb57b"><p local-id="a1f724ccf6fc"><strong>Document Type</strong></p></th><td ac:local-id="e4b78f05a80b"><p local-id="03d33288abed">How-to article</p></td></tr><tr ac:local-id="153665053dee"><th ac:local-id="e02bfad391c4"><p local-id="461fdf757432"><strong>Related tool or process</strong></p></th><td ac:local-id="487def762642"><p local-id="d0df97cf8485">ETX, VDI</p></td></tr><tr ac:local-id="63c67ddcc261"><th ac:local-id="b47963049752"><p local-id="b50ce4edcfda"><strong>Author</strong></p></th><td ac:local-id="3962e45d8195"><p local-id="b757a4e324bb">Praveen Futado</p></td></tr><tr ac:local-id="246d56a21086"><th ac:local-id="0ea494ae8b7b"><p local-id="c3ba036c1e8b"><strong>Owner</strong></p></th><td ac:local-id="dfc01c0710af"><p local-id="8ee5866ab4a7">Praveen Futado</p></td></tr></tbody></table>

**On this page**

- [Overview](#overview)
- [Step 1: Verify Netskope](#step-1-verify-netskope)
- [Step 2: Access the ETX Linux Environment](#step-2-access-the-etx-linux-environment)
- [Reset your Linux password](#reset-your-linux-password)
- [What to Expect](#what-to-expect)
- [AWS Cloud Access](#aws-cloud-access)
- [Support](#support)
- [Important URLs](#important-urls)
