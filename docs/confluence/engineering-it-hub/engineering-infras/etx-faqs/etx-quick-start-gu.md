# ETX Quick Start Guide

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849737/ETX+Quick+Start+Guide</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109849737</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-05-06T04:56:27.127Z</td></tr><tr><th>Created by</th><td>Poornauday Gurijala</td></tr><tr><th>Last updated</th><td>2026-06-05T10:10:29.175Z</td></tr><tr><th>Last updated by</th><td>Deeksha Durgad</td></tr><tr><th>Version</th><td>10</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>etx, engis, ude-quick-start-guide, user, informational-article, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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
   ![etx_login.png-514x394.png](../../../assets/109849737/etx_login.png-514x394.png)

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

<table data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 146.0px;"/><col style="width: 405.0px;"/></colgroup><tbody><tr><th><p><strong>Audience</strong></p></th><td><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></td></tr><tr><th><p><strong>Document Type</strong></p></th><td><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></td></tr><tr><th><p><strong>Related tool or process</strong></p></th><td><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></td></tr><tr><th><p><strong>UDE Function</strong></p></th><td><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></td></tr><tr><th><p><strong>Author</strong></p></th><td><p></p></td></tr><tr><th><p><strong>Contributors</strong></p></th><td><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p></td></tr><tr><th><p><strong>Date updated</strong></p></th><td><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p><br/></p><p></p></td></tr></tbody></table>
