# Secure Development Cloud VPN

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109853551/Secure+Development+Cloud+VPN</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109853551</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-05-06T05:00:33.187Z</td></tr><tr><th>Created by</th><td>Poornauday Gurijala</td></tr><tr><th>Last updated</th><td>2026-05-30T13:17:46.306Z</td></tr><tr><th>Last updated by</th><td>Nivaldo Junior</td></tr><tr><th>Version</th><td>11</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>ude-tools, user, informational-article, vpn, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

The SonicWall VPN service is scheduled to retire on November 30, 2025.

# Purpose

In order to access the engineering environment through the Secure Development Cloud (SDC), you must connect to the Secure Development Cloud (SDC) VPN in order for us to be sure that your connection is encrypted and secure.

# Requirements

In order for us to be able to support the VPN client on PCs, you must be using a 64-bit machine.  We also HIGHLY recommend that you use a newer PC (i.e. under warranty) to get a reasonable degree of performance.

# VPN Access to Datacenters

We have VPN servers at each centralized datacenter.  Having a VPN connection to these datacenters will enable users to use [ETX](https://cad.analog.com/etx-quick-start-guide) (A remote graphical tool, better than VNC) to connect to their VDI.

The VPN Client installers are available to download from the URL mentioned on the below table for respective datacenter.

Once the installer is downloaded from the URL, please extract it and double click on it to start the installation process.

You will see a prompt UAC (as shown below) to input username and password then ask you to install the SDC VPN Profile, click “yes” to proceed.

![install_vpn.png](../../../../../assets/109853551/install_vpn.png)

Wait for a couple of minutes to complete the installation, then press any key to continue

![cmd_prompt.png](../../../../../assets/109853551/cmd_prompt.png) .

Navigate the desktop or search for the "connect tunnel”

From the icon click on the drop-down and choose which network access you’ll be connecting based on the use case as mentioned below.

![vpn_options.png](../../../../../assets/109853551/vpn_options.png)

**Windows 10 Users, note:**  You will need elevated permissions to install the VPN client.  If you don't have that access, please contact ITSD to get help installing the client on your PC.  EIS helpdesk (Engg IS L1.5) personnel do not have the ability to help you with this.

An example of the new connections is as follows (Datacenterwill be replaced by the datacenter name appropriate for your use)

- ***Datacenter*  SDC Network Access** 
  - Using the ADIWLAN WiFi is  **NOT**  recommended or supported for normal daily usage

- Use this for access to your  *Datacenter*  SDC environment when you are  **in the office**

- **SDC Remote Access** 
  - If you are using a personal PC, access is limited to ETX & VNC, and all ADI resources must be accessed through ETX/VNC sessions.

- Use this for access to your  *Datacenter*  SDC when you are  **out of the office**   (e.g. home, hotel etc.)
- This also gives acces to your ADI email and other corporate services if you are on an ADI PC

- **Analog VPN Connection**

- **This does NOT  allow any access to the SDC environment!**
- Can only be used to  access the ADI network for email and corporate services from outside**of ADI.**

# Which datacenter to use

Each datacenter will require a different configuration.  Based on the map and table below, determine your datacenter

<span id="north-america"></span><span id="emea"></span>

<table class="wrapped"><tbody><tr><td colspan="2" style="text-align: center;"><strong> North America </strong> <strong> </strong></td><td rowspan="28"><strong> <br/></strong><strong> </strong></td><td colspan="2" style="text-align: center;"><strong> EMEA </strong> <strong> </strong></td></tr><tr><td><strong> Your Site </strong></td><td><strong> Datacenter </strong></td><td><strong> Your Site </strong></td><td><strong> Datacenter </strong></td></tr><tr><td><p><span> Ottawa, Canada </span></p></td><td rowspan="7"><p>Wilmington</p><span> </span> <span> </span> <span> </span><p> <a href="https://download.analog.com/entsectools/SDC_VPN_Client/Wilmington.zip" title="Wilmintington_installer_URL ">https://download.analog.com/entsectools/SDC_VPN_Client/Wilmington.zip</a> </p><span> </span> <span> </span> <span> </span></td><td><p>Limerick, Ireland</p></td><td rowspan="5"><p>Limerick</p><p> <a href="https://download.analog.com/entsectools/SDC_VPN_Client/Limerick.zip" title="Limerick_installer_vpn">https://download.analog.com/entsectools/SDC_VPN_Client/Limerick.zip</a> </p></td></tr><tr><td><span> Toronto, Canada </span></td><td>Cork, Ireland</td></tr><tr><td><span> Chelmsford, MA </span></td><td>Newbury, UK</td></tr><tr><td>Wilmington, MA</td><td>Glasgow, Scotland</td></tr><tr><td>Boston, MA</td><td>Edinburgh, Scotland</td></tr><tr><td rowspan="2">Norwood, MA</td><td>Valencia, Spain</td><td><p>Valencia</p><p> <a href="https://download.analog.com/entsectools/SDC_VPN_Client/Valencia.zip" title="Valencia_installer _vpn">https://download.analog.com/entsectools/SDC_VPN_Client/Valencia.zip</a> </p></td></tr><tr><td>Cairo, Egypt</td><td><p>Cairo</p><p> <a href="https://download.analog.com/entsectools/SDC_VPN_Client/Cairo.zip" title="https://download.analog.com/entsectools/SDC_VPN_Client/Cairo.zip">https://download.analog.com/entsectools/SDC_VPN_Client/Cairo.zip</a> </p></td></tr><tr><td>Greensboro, NC</td><td rowspan="5"><p>Ashburn</p><p> <a href="https://download.analog.com/entsectools/SDC_VPN_Client/Ashburn.zip">https://download.analog.com/entsectools/SDC_VPN_Client/Ashburn.zip</a> </p></td><td><p>Munich, Germany</p></td><td rowspan="4"><p>Milan</p><p> <a href="https://download.analog.com/entsectools/SDC_VPN_Client/Milan.zip" title="Milan_vpn_installer">https://download.analog.com/entsectools/SDC_VPN_Client/Milan.zip</a> </p></td></tr><tr><td>Raleigh, NC</td><td rowspan="2">Istanbul, Turkey</td></tr><tr><td rowspan="2"><span> Cary, NC </span></td></tr><tr><td>Milan, Italy</td></tr><tr><td><span> Somerset, NJ </span></td><td>Bangalore, India</td><td><p>Bangalore</p><p> <a href="https://download.analog.com/entsectools/SDC_VPN_Client/Bangalore.zip" title="Banaglore_installer_vpn">https://download.analog.com/entsectools/SDC_VPN_Client/Bangalore.zip</a> </p></td></tr><tr><td>Longmont, CO</td><td rowspan="4"><p>Colorado</p><p> <a href="https://download.analog.com/entsectools/SDC_VPN_Client/Colorado.zip" title="Colorado_installer_url">https://download.analog.com/entsectools/SDC_VPN_Client/Colorado.zip</a> </p></td><td colspan="2"><p style="text-align: center;"><strong> APAC </strong></p></td></tr><tr><td>Colorado Springs, CO</td><td>Cavite, Philippines</td><td rowspan="3">Cavite<p> <a href="https://download.analog.com/entsectools/SDC_VPN_Client/Cavite.zip" title="Cavite_vpn_installer">https://download.analog.com/entsectools/SDC_VPN_Client/Cavite.zip</a> </p></td></tr><tr><td>Albuquerque, NM</td><td>Singapore, Asia</td></tr><tr><td>Dallas, TX</td><td>Melbourne, Australia</td></tr><tr><td><p>Salt Lake City, UT</p></td><td rowspan="10"><p><span> San Jose </span></p><span> </span><p> <a href="https://download.analog.com/entsectools/SDC_VPN_Client/SanJose.zip" title="San_Jose_installer_url">https://download.analog.com/entsectools/SDC_VPN_Client/SanJose.zip</a> </p><span> </span> <span> </span> <span> </span> <span> </span> <span> </span> <span> </span></td><td><p><span> Beijing, China </span></p></td><td rowspan="10"><span> Beijing </span><p> <a href="https://download.analog.com/entsectools/SDC_VPN_Client/Beijing.zip" title="Beijing">https://download.analog.com/entsectools/SDC_VPN_Client/Beijing.zip</a> </p><span> </span><span> </span></td></tr><tr><td><p>Portland, OR</p></td><td><p><span> Shanghai, China </span></p></td></tr><tr><td><span> Grass Valley, CA </span></td><td rowspan="8"><span> Hangzhou, China </span></td></tr><tr><td><p><span> Santa Rosa, CA </span></p></td></tr><tr><td><span> Union City, CA </span></td></tr><tr><td><span> Milpitas, CA </span></td></tr><tr><td><span> San Jose, CA </span></td></tr><tr><td><span> Santa Barbara, CA </span></td></tr><tr><td><span> Phoenix, AZ </span></td></tr><tr><td><span> San Diego, CA </span></td></tr></tbody></table>

If you have trouble accessing the ftp site from Chrome or Edge, the following may help.   You may need to enable this option in Chrome or Edge. Please follow the below steps.

1. Enter the command in the browser's address bar.

a. For chrome, enter chrome://flags

b. For Edge, enter edge://flags

2. Search for Enable support for FTP URLs

 3. Set the status of the flag Enable support for FTP URLs to Enable.

4. Restart browser.

# Installing the VPN Client

The VPN Client we are using is called "  **Connect Tunnel**  " VPN client.  Once you've determined the datacenter site you will be connecting to via VPN, download the appropriate VPN client zip file from the URL mentioned below the datacenter name, extract the installer file from the zip and initiate the installation process by double clicking the installer file.  If it asks, 'Are you sure you want to uninstall this product', answer yes.  It is uninstalling the existing VPN client on your machine, and will reinstall it with the new configurations

Note: - please make sure that the profile gets copied successfully, you should see following message on successful copy, else you may have to retry the procedure.

![package_cpy_error.png](../../../../../assets/109853551/package_cpy_error.png)

# VPN Changes in Jul/Aug 2020

Starting July 2020, Corp IT will be changing a configuration on SDC VPN for NIST compliance. The change  **does not require downtime.** However, after the change, the steps to connecting VPN will be changed. Refer to the section on Connecting to VPN below.

### Dates for VPN changes

Colorado – 7-14-2020; 7AM EST

Greensboro - 7-16-2020; 7AM EST

Santa Clara - 7-20-2020; 7AM EST

Wilmington - 7-22-2020; 7AM EST

Ashburn - 9-15-2020; 7AM EST

# Connecting to VPN

#### 1. Find the "connect Tunnel" VPN client, and click on the appropriate VPN icon

Windows 10 should look similar to this:

![connect_tunnel_app.png](../../../../../assets/109853551/connect_tunnel_app.png)

# For Duo Push Users

### Enter your Windows Username/Password and click 'Connect" .

![duo_push.png](../../../../../assets/109853551/duo_push.png)

#### After clicking on Connect, you will get a push notification on your phone. Accepting the push notification on your phone will log you in to VPN.

If you are not receiving a push notification on your phone, refer to this:

<https://cad.analog.com/2fa-guide#I_am_not_receiving_Duo_Push_notifications_on_my_phone>

## For Yubikey Users

### Enter your Windows Username/Password, add a comma, then tap on your Yubikey

![yubikey_snap.png](../../../../../assets/109853551/yubikey_snap.png)

Yubikey users need to log in to SDC VPN using Duo Append mode: <https://guide.duo.com/append-mode>

Example shown in the picture above.

## For Passcode Users

If you rely on the 6-digit OTP from Duo Mobile App, or if you obtain a temp passcode from a sysadmin, the login steps will be similar to logging in with Yubikey.

In the password field, enter your Windows password, follow by a comma, then enter the 6-digit passcode, then hit 'Connect'.

## Troubleshooting

- Cannot install the VPN Client
  - If the error is 'The requested operation requires elevation"
    - Right-click the execeutable and select 'Run as administrator'
    - If that doesn't work, please contact the IT Service Desk ( [ITServiceDesk@analog.com](mailto:ITServiceDesk@analog.com) ) for assistance
- After logging in with Duo, VPN prompts "VPN Connection Failed. The phone line is busy" 
  - This can be fixed by rebooting the laptop
- Slow VPN Access from non-ADI office
  - If you are experiencing slow VPN access, you may want to check to see if you are connected to the correct VPN servers.
  - Corp IS has long made use of geolocation with the VPN servers, meaning globally you can use 1 hostname to connect, and you should be connected to your closest physical VPN server.  We know there are times this does not work.
  - The easiest way to determine if you are connected to your expected VPN server is based on your VPN IP
    - **The following is confirmed to work on ADI Windows 10 PCs**
    - Run the folloing command to get your VPN information
      - Click on the start menu, type 'cmd', and click on the 'Command Prompt' Application that show up.
      - *Type the following command* 
        - netsh int ip show config "Connect Tunnel"
    - Find the line with "IP Address"![connect_tunnel_ip.png](../../../../../assets/109853551/connect_tunnel_ip.png)
    - The following table defines which addresses correlate to which site
      - <span id="ip-address"></span><span id="site"></span>

        <table class="wrapped"><tbody><tr><td><strong> IP Address </strong></td><td><strong> Site </strong></td></tr><tr><td>10.66.x.y</td><td>Wilmington</td></tr><tr><td>10.65.x.y</td><td>Ashburn VA</td></tr><tr><td>10.94.x.y</td><td>Colorado Springs</td></tr><tr><td>10.84.x.y</td><td>Santa Clara Square</td></tr><tr><td>10.99.x.y</td><td>Beijing</td></tr><tr><td>10.116.x.y</td><td>Cavite</td></tr><tr><td>10.121.x.y</td><td>Bangalore</td></tr><tr><td>10.132.x.y</td><td>Limerick</td></tr><tr><td>10.43.x.y</td><td>Valencia</td></tr><tr><td>10.104.x.y</td><td>Milan</td></tr><tr><td>10.123.x.y</td><td>Cairo</td></tr></tbody></table>
    - If your IP matches a site that you are not expecting, then you may be able to use the following information to force your VPN to connect to your intended site<span id="site"></span><span id="local-vpn-server"></span>

      <table class="wrapped"><tbody><tr><td><strong> Site </strong></td><td><strong> Local VPN Server </strong></td></tr><tr><td>WIlmington</td><td><a href="http://wilm.sdcr.analog.com">wilm.sdcr.analog.com</a></td></tr><tr><td>Ashburn VA</td><td><a href="http://ashb.sdcr.analog.com">ashb.sdcr.analog.com</a></td></tr><tr><td>Colorado Springs</td><td><a href="http://colo.sdcr.analog.com">colo.sdcr.analog.com</a></td></tr><tr><td>Santa Clara Square</td><td><a href="http://scsq.sdcr.analog.com">scsq.sdcr.analog.com</a></td></tr><tr><td>Beijing</td><td><a href="http://beij.sdcr.analog.com">beij.sdcr.analog.com</a></td></tr><tr><td>Cavite</td><td><a href="http://adgt.sdcr.analog.com">adgt.sdcr.analog.com</a></td></tr><tr><td>Bangalore</td><td><a href="http://bang.sdcr.analog.com">bang.sdcr.analog.com</a></td></tr><tr><td>Limerick</td><td><a href="http://limk.sdcr.analog.com">limk.sdcr.analog.com</a></td></tr><tr><td>Valencia</td><td><a href="http://val.sdcr.analog.com">val.sdcr.analog.com</a></td></tr><tr><td>Milan</td><td><a href="http://mln.sdcr.analog.com">mln.sdcr.analog.com</a></td></tr><tr><td>Cairo</td><td><a href="http://cai.sdcr.analog.com">cai.sdcr.analog.com</a></td></tr></tbody></table>
    - If you are connected to the VPN, disconnect first.
    - Open your SDC Remote Access VPN client and choose Properties![edit_config.png](../../../../../assets/109853551/edit_config.png)
    - In the next window, enter the Local VPN Server for the site you want to connect to![sdc_vpn_config.png](../../../../../assets/109853551/sdc_vpn_config.png)
    - Change the server to one for the data center where you want to connect like "[bang.sdcr.analog.com](http://bang.sdcr.analog.com)"![change_sdc.png](../../../../../assets/109853551/change_sdc.png){ width="388" }
      - Select "Other" for Login into dropdown and type "SDCR Access" on the text field box and click OK.  
        ![scdr_access.png](../../../../../assets/109853551/scdr_access.png){ width="272" }
      - Enter your AD userid and Password and try to connect.

# Attachments [vpnlogin-yubikey.png](../../../../../assets/109853551/vpnlogin-yubikey.png) [vpnlogin-push.png](../../../../../assets/109853551/vpnlogin-push.png)

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1421126"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3>On this page</h3><h3><ul><li><a href="#purpose">Purpose</a></li><li><a href="#requirements">Requirements</a></li><li><a href="#vpn-access-to-datacenters">VPN Access to Datacenters</a></li><li><a href="#which-datacenter-to-use">Which datacenter to use</a></li><li><a href="#installing-the-vpn-client">Installing the VPN Client</a></li><li><a href="#vpn-changes-in-julaug-2020">VPN Changes in Jul/Aug 2020</a></li><li><a href="#connecting-to-vpn">Connecting to VPN</a></li><li><a href="#for-duo-push-users">For Duo Push Users</a></li><li><a href="#for-yubikey-users">For Yubikey Users</a></li><li><a href="#for-passcode-users">For Passcode Users</a></li><li><a href="#troubleshooting">Troubleshooting</a></li><li><a href="#attachments-vpnlogin-yubikeypng-vpnlogin-pushpng">Attachments vpnlogin-yubikey.png vpnlogin-push.png</a></li></ul></h3><h3>Related articles</h3><p></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p></p></div></td></tr></tbody></table>
