# ETX Quick Start Guide – Full

## Overview

This guide explains how to enable a new user on a company-provided laptop to access ADI's engineering R&D infrastructure. The infrastructure is hosted on Linux and accessed using **Exceed TurboX (ETX)**, which offers web-based remote desktops for UNIX, Linux and Windows.

Complete the two steps below, in order.

<span id="step"></span><span id="activity"></span><span id="outcome"></span>

| Step | Activity | Outcome |
| --- | --- | --- |
| 1 | Verify the Netskope Client | Netskope is running with all services enabled (green). |
| 2 | Access the ETX Linux environment | ETX is configured and your Linux virtual desktop (VDI) is launched. |

## Step 1: Verify Netskope

Netskope is pre-installed on the laptop. Check its status from the system tray in the bottom-right corner of your screen. Confirm the following:

<span id="service"></span><span id="expected-status"></span>

| Service | Expected status |
| --- | --- |
| Internet Security | Enabled (green) |
| Private Access | Enabled (green) |
| Endpoint DLP | Enabled (green) |

!!! note
    If any service is disabled (red), restart your laptop and check the status again.

### If the Netskope Client is not installed

1. In the search bar, type **Software Center** and open the application.
2. Go to **Applications > Netskope Client** and click **Install**.
3. When the installation completes, restart your laptop.
4. After the restart, verify that the Netskope Client is installed and working correctly.

## Step 2: Access the ETX Linux Environment

1. Open the ETX broker for your site (see [ETX Brokers](etx-brokers.md), on-prem and AWS) using **Microsoft Edge**.
2. Sign in with your Linux credentials. The user ID must be **all lowercase**. If you need to reset your Linux password, see .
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

| Channel | Details |
| --- | --- |
| Call | x3500 from an ADI phone or Microsoft Teams |
| Email | itservicedesk@analog.com |
| Web | Create a ticket using the [GetIT form](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket) |

## Important URLs

<span id="resource"></span><span id="link"></span><span id="description"></span>

| Resource | Link | Description |
| --- | --- | --- |
| Linux Password Reset Portal | [passreset.eng.analog.com](https://passreset.eng.analog.com) | Reset your Linux password (Microsoft Entra ID SSO and MFA) |
| ETX User Guide | [ETX User Guide](../../archive-old-pages/how-to-documents/engineering-infras/etx-user-guide.md) | Detailed ETX documentation |
| VDI Management | [autovm.eng.analog.com](https://autovm.eng.analog.com) | Build a VD at the on-prem location, and reboot or reconfigure the CPU and memory of your Linux VD |
| Cloud Self-Service Portal | [cssp.web.analog.com](https://cssp.web.analog.com/) | Build a VD at the on-prem location or on the AWS Cloud (both are supported) |
| CAD Support | eehelp.web.analog.com | CAD tool support |
| IT Support | [getit.corpnt.analog.com](https://getit.corpnt.analog.com/) | Linux infrastructure, Windows, VPN and email support |

<span id="audience"></span><span id="user"></span>

|  |  |
| --- | --- |
| **Audience** | User |
| **Document Type** | How-to article |
| **Related tool or process** | ETX, VDI |
| **Author** | Praveen Futado |
| **Owner** | Praveen Futado |

**On this page**
