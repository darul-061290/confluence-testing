# ETX Quick Start Guide

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849737/ETX+Quick+Start+Guide](etx-quick-start-gu.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849737 |
| Space | EEKMS |
| Created | 2024-05-06T04:56:27.127Z |
| Created by | Poornauday Gurijala |
| Last updated | 2026-06-05T10:10:29.175Z |
| Last updated by | Deeksha Durgad |
| Version | 10 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | etx, engis, ude-quick-start-guide, user, informational-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

Exceed TurboX

## Introduction

Exceed TurboX Provides remote access to applications running on Linux servers in the data center and makes them available to a variety of platforms.  Engineering Enablement supports the Windows platform, while it is known to work on Linux and Mac (OS X) desktops, and Apple® iPad (iOS) devices.

## Getting Started with ETX

1. Make sure you have a VDI

   You can only connect to a VDI with ETX, if that VDI is at a datacenter that has an ETX server.  If you do not have a VDI at a datacenter, then either request one on the [Cad Portal](https://autovm.eng.analog.com/) or be willing to use a guest machine.
2. Be sure to have signed up for 2FA

   To be able to VPN into the Secure cloud, you will need to be enrolled into 2FA.  Please click here for the 2FA Documentation.
3. Download and install the SDC VPN Client

   To Access ETX in the Secure Cloud, you'll need to install the SDC VPN client on your machine.  Please follow the directions located on the[Secure Development Cloud VPN](../../archive-old-pages/how-to-documents/engineering-infras/vpn-faqs/secure-development.md) page.
4. Open a Web Browser

   To access your Linux Environment using ETX, use a web browser (e.g. Firefox, Safari, Chrome, Internet Explorer and Microsoft Edge).
5. Choose your site's ETX Broker

   To view the ETX broker for your site please see ETX Brokers *(source page: ETX Brokers)* or simply go to [***etx.domain.analog.com***](http://etx.domain.analog.com) (domain stands for the domain name of your site, e.g. [etx.adgtdesign.analog.com](http://etx.adgtdesign.analog.com) for Philippines).
6. Log-in Using your Linux Credentials  
   ![](../../../assets/109849737/resize)

   **When using ETX for the first time you must download/install the MSI file first before launching a profile.**

   For  **Firefox**,  **Safari, Internet Explorer**  and  **Microsoft Edge users,** you will be prompted to download and install the ETX client. Follow the prompts to install the client.

   **For chrome users,**

   On the User settings dialog box, under Client Settings, click Test compatibility. The Client Compatibility Wizard opens.

   The Client Compatibility Wizard checks your system for the Native Client Launcher and, if necessary, allows you to download and install the launcher.

   On the  **Welcome**  screen, click **Next.**

   On the Native Client Launcher Verification screen, click **Download.**

   Choose a Profile

   After installation, you will see a couple of profiles that provide access to different viewing modes of the Linux Environment.

   Note: Only connect to the VDI profiles if you know you have a personal VDI (Virtual Machine). Otherwise use the guest profile.

   **Viewing Modes**

   **Multi-Monitor -**  Your Windows and Linux window managers will be interwoven together. Allows the use of 3 monitors and maximizing a Linux window to 1 monitor while using the others for Windows or Linux.

   **Window Mode**  - This will present you with the ETX environment in a standard window.
7. Connect To a Machine

   Hover the mouse in the profile of your choice, click the play button and wait for the etx to launch the profile.

   You will know when you are done if you can see the profile in the active sessions like the picture below and your ETX session will start.

   For more details of the usage, tricks and tips on ETX, kindly visit [ETX User Guide](../../archive-old-pages/how-to-documents/engineering-infras/etx-user-guide.md) .
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1420717"></span>

|  |  |
| --- | --- |
| **Audience** | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| **Document Type** | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| **Related tool or process** | Which tool or process is this article related to? Select from the list of options. |
| **UDE Function** | Which UDE Functional area does this relate to? |
| **Author** |  |
| **Contributors** | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| **Date updated** | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
