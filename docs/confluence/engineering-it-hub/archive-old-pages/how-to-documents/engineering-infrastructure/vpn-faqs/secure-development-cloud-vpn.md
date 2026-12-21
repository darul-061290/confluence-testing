# Secure Development Cloud VPN

**Original:** <https://analog-ee.atlassian.net/spaces/EEKMS/pages/109853551/Secure+Development+Cloud+VPN>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109853551 |
| Space | EEKMS |
| Created | 2024-05-06T05:00:33.187Z |
| Created by | Poornauday Gurijala |
| Last updated | 2026-05-30T13:17:46.306Z |
| Last updated by | Nivaldo Junior |
| Version | 11 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | ude-tools, user, informational-article, vpn, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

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

![](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/install_vpn.png)

Wait for a couple of minutes to complete the installation, then press any key to continue

![](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/cmd_prompt.png) .

Navigate the desktop or search for the "connect tunnel”

From the icon click on the drop-down and choose which network access you’ll be connecting based on the use case as mentioned below.

![](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/vpn_options.png)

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

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **North America** | |  | **EMEA** | |
| **Your Site** | **Datacenter** | **Your Site** | **Datacenter** |
| Ottawa, Canada | Wilmington       [https://download.analog.com/entsectools/SDC\_VPN\_Client/Wilmington.zip](https://download.analog.com/entsectools/SDC_VPN_Client/Wilmington.zip "Wilmintington_installer_URL ") | Limerick, Ireland | Limerick  [https://download.analog.com/entsectools/SDC\_VPN\_Client/Limerick.zip](https://download.analog.com/entsectools/SDC_VPN_Client/Limerick.zip "Limerick_installer_vpn") |
| Toronto, Canada | Cork, Ireland |
| Chelmsford, MA | Newbury, UK |
| Wilmington, MA | Glasgow, Scotland |
| Boston, MA | Edinburgh, Scotland |
| Norwood, MA | Valencia, Spain | Valencia  [https://download.analog.com/entsectools/SDC\_VPN\_Client/Valencia.zip](https://download.analog.com/entsectools/SDC_VPN_Client/Valencia.zip "Valencia_installer _vpn") |
| Cairo, Egypt | Cairo  [https://download.analog.com/entsectools/SDC\_VPN\_Client/Cairo.zip](https://download.analog.com/entsectools/SDC_VPN_Client/Cairo.zip "https://download.analog.com/entsectools/SDC_VPN_Client/Cairo.zip") |
| Greensboro, NC | Ashburn  <https://download.analog.com/entsectools/SDC_VPN_Client/Ashburn.zip> | Munich, Germany | Milan  [https://download.analog.com/entsectools/SDC\_VPN\_Client/Milan.zip](https://download.analog.com/entsectools/SDC_VPN_Client/Milan.zip "Milan_vpn_installer") |
| Raleigh, NC | Istanbul, Turkey |
| Cary, NC |
| Milan, Italy |
| Somerset, NJ | Bangalore, India | Bangalore  [https://download.analog.com/entsectools/SDC\_VPN\_Client/Bangalore.zip](https://download.analog.com/entsectools/SDC_VPN_Client/Bangalore.zip "Banaglore_installer_vpn") |
| Longmont, CO | Colorado  [https://download.analog.com/entsectools/SDC\_VPN\_Client/Colorado.zip](https://download.analog.com/entsectools/SDC_VPN_Client/Colorado.zip "Colorado_installer_url") | **APAC** | |
| Colorado Springs, CO | Cavite, Philippines | Cavite [https://download.analog.com/entsectools/SDC\_VPN\_Client/Cavite.zip](https://download.analog.com/entsectools/SDC_VPN_Client/Cavite.zip "Cavite_vpn_installer") |
| Albuquerque, NM | Singapore, Asia |
| Dallas, TX | Melbourne, Australia |
| Salt Lake City, UT | San Jose   [https://download.analog.com/entsectools/SDC\_VPN\_Client/SanJose.zip](https://download.analog.com/entsectools/SDC_VPN_Client/SanJose.zip "San_Jose_installer_url") | Beijing, China | Beijing  [https://download.analog.com/entsectools/SDC\_VPN\_Client/Beijing.zip](https://download.analog.com/entsectools/SDC_VPN_Client/Beijing.zip "Beijing") |
| Portland, OR | Shanghai, China |
| Grass Valley, CA | Hangzhou, China |
| Santa Rosa, CA |
| Union City, CA |
| Milpitas, CA |
| San Jose, CA |
| Santa Barbara, CA |
| Phoenix, AZ |
| San Diego, CA |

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

![](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/package_cpy_error.png)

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

![](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/connect_tunnel_app.png)

# For Duo Push Users

### Enter your Windows Username/Password and click 'Connect" .

![](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/duo_push.png)

#### After clicking on Connect, you will get a push notification on your phone. Accepting the push notification on your phone will log you in to VPN.

If you are not receiving a push notification on your phone, refer to this:

<https://cad.analog.com/2fa-guide#I_am_not_receiving_Duo_Push_notifications_on_my_phone>

## For Yubikey Users

### Enter your Windows Username/Password, add a comma, then tap on your Yubikey

![](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/yubikey_snap.png)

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
    - Find the line with "IP Address"![](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/connect_tunnel_ip.png)
    - The following table defines which addresses correlate to which site
      - |  |  |
        | --- | --- |
        | **IP Address** | **Site** |
        | 10.66.x.y | Wilmington |
        | 10.65.x.y | Ashburn VA |
        | 10.94.x.y | Colorado Springs |
        | 10.84.x.y | Santa Clara Square |
        | 10.99.x.y | Beijing |
        | 10.116.x.y | Cavite |
        | 10.121.x.y | Bangalore |
        | 10.132.x.y | Limerick |
        | 10.43.x.y | Valencia |
        | 10.104.x.y | Milan |
        | 10.123.x.y | Cairo |
    - If your IP matches a site that you are not expecting, then you may be able to use the following information to force your VPN to connect to your intended site

      |  |  |
      | --- | --- |
      | **Site** | **Local VPN Server** |
      | WIlmington | [wilm.sdcr.analog.com](http://wilm.sdcr.analog.com) |
      | Ashburn VA | [ashb.sdcr.analog.com](http://ashb.sdcr.analog.com) |
      | Colorado Springs | [colo.sdcr.analog.com](http://colo.sdcr.analog.com) |
      | Santa Clara Square | [scsq.sdcr.analog.com](http://scsq.sdcr.analog.com) |
      | Beijing | [beij.sdcr.analog.com](http://beij.sdcr.analog.com) |
      | Cavite | [adgt.sdcr.analog.com](http://adgt.sdcr.analog.com) |
      | Bangalore | [bang.sdcr.analog.com](http://bang.sdcr.analog.com) |
      | Limerick | [limk.sdcr.analog.com](http://limk.sdcr.analog.com) |
      | Valencia | [val.sdcr.analog.com](http://val.sdcr.analog.com) |
      | Milan | [mln.sdcr.analog.com](http://mln.sdcr.analog.com) |
      | Cairo | [cai.sdcr.analog.com](http://cai.sdcr.analog.com) |
    - If you are connected to the VPN, disconnect first.
    - Open your SDC Remote Access VPN client and choose Properties![](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/edit_config.png)
    - In the next window, enter the Local VPN Server for the site you want to connect to![](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/sdc_vpn_config.png)
    - Change the server to one for the data center where you want to connect like "[bang.sdcr.analog.com](http://bang.sdcr.analog.com)"![](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/change_sdc.png)
      - Select "Other" for Login into dropdown and type "SDCR Access" on the text field box and click OK.  
        ![](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/scdr_access.png)
      - Enter your AD userid and Password and try to connect.

# Attachments [vpnlogin-yubikey.png](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/vpnlogin-yubikey.png) [vpnlogin-push.png](https://analog-ee.atlassian.net/wiki/download/attachments/109853551/vpnlogin-push.png)

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this pageRelated articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
