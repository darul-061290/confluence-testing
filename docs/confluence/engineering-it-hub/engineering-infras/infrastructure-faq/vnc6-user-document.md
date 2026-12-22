# VNC6 User Documentation

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="vnc6-user-document.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109853193/VNC6+User+Documentation</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109853193</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-05-08T09:47:36.293Z</td></tr><tr><th>Created by</th><td>Poornauday Gurijala</td></tr><tr><th>Last updated</th><td>2026-05-30T13:17:25.852Z</td></tr><tr><th>Last updated by</th><td>Nivaldo Junior</td></tr><tr><th>Version</th><td>7</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, informational-article, infrastructure, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

Target audience of this document

Engineering users of Linux workstations who access their workstations via PCs or laptops.

# Important Notices for users of VNC6 (server on Linux)

- To determine if you are using VNC 6 Server on your Linux machine currently, run the following command in a termianl on your Linux system rpm -qa | grep realvnc and note the version of real-vnc-server. If this version is 5.x.x, no action is required. However, if the version is 6.x.x you may need to do the following:
- Aliases - Comment out all private aliases for VNC, until you have checked out the new features of VNC6.
- Move your ~/.vnc out of the way because there are config files in this directory that may not work as well with the new version of VNC. e.g. mv ~/.vnc ~/.myoldvnc
  - NOTICE: If you are running the new VNC6 in a Wilmington-supported site, your ~/.vnc directory may already have been moved for you. Look for a file called ~/.vnc/ADI\_VNC. If this file exists, then you don't have to move your ~/.vnc .
- For security purposes, we are implementing a 2-hour idle timeout on VNC sessions.

- As VNC sessions are available on machines other than ADI laptops (i.e. personal machines through VPN) we cannot guarantee that a screensaver is running.

# What's new with VNC6

- <https://www.realvnc.com/docs/desktop-release-notes.html>

# Getting Started with VNC

If you're new to VNC, then here are a few steps to get you going:

1. Identify the linux workstation you want to connect to, usually your current workstation. You can log on to [AutoVM](https://autovm.eng.analog.com/) and verify.
2. [Download the new VNC6](https://cad.analog.com/vnc6-user-documentation#Downloading_the_new_VNC6) viewer to your laptop or machine you want to connect from.
3. Follow the information under the [Dynamic VNC Sessions](https://cad.analog.com/vnc6-user-documentation#Dynamic_VNC_Sessions).

# Downloading the new VNC6

There are 2 options for installing RealVNC viewer on an ADI PC

## For employees

**Your computer will be rebooted after upgrading to VNC6.**

If you already have VNC Viewer 5 on your PC then you most likely will find that VNC Viewer 6 is available to you as an update in Software Center

- From the Start menu on your PC select Software Center
- Check for VNC viewer in the Available Software section
- Select and install

If you don't already have VNC viewer installed for Windows, or it doesn't appear in Software Center as an update:

- Browse to [GetITServices](https://getit.corpnt.analog.com/sc)
- Select Download Software, then Engineering Software, and then select RealVNC VNC Viewer
- Fill out the form (being sure to select the correct computer you want it advertised to), and select Add to Cart
  - The SLA indicates that this will be available to your computer within 1 hour of the request
- Verify that the cost is $0.00, and then select Submit Request
- Within 1 hour, you should receive an email indicating that the software is available for download.
- Go to Control Panel -> Programs and Features, and then select Install a program from the network. RealVNC Viewer 6.1.x English - Silent Install should be one of the options available to you.

## For contractors

To install VNC on a Non-Corporate provided PC, you can download the latest VNC version 6 from RealVNC website

<https://www.realvnc.com/en/connect/download/viewer/windows/>

The installation requires elevated permission (Run Elevated or Run as Administrator).

During installation, please uncheck "VNC Server" as shown in the picture below.

![](../../../assets/109853193/vnc-viewer-install.png)

At the end of installation, it is recommended to reboot your computer.

(Optional) If you would like to use the address book tool provided by RealVNC, you may download the full version of VNC from <http://www.realvnc.com/download/vnc> . However, when you go to install VNC, you don't have to install any of the server tools.

# Welcome Screen

When VNC6 viewer is first launched, you will see a window like the following:

![](../../../assets/109853193/vnc6-welcome.png)

Please uncheck 'Send anonymous usage data' and click on 'GOT IT'.

Note there's  **no need to sign in**  to RealVNC account. If you forgot the hostname of your VDI, please log on to [AutoVM](http://autovm.eng.analog.com) and verify.

## Starting VNC server manually

Just as the older versions of VNC, you can start a VNC session by logging into a machine and running the command vncserver . Arguments to this command such as resolution and color depth can be specified in the user's ~/.vnc/config.d/Xvnc file (You may need to create this file). You can view the defaults for all users in /etc/vnc/config.d/Xvnc . See the [VNC Tips & Tricks](https://cad.analog.com/vnc6-user-documentation#VNC_tips_and_tricks) for details on some useful options.

When you run the command vncserver , it will display the X server that you have just created (:1, :2, etc). Start your vncviewer application and connect to the fully qualified hostname and the display number.For example:

![](../../../assets/109853193/vnc6-2.png)

## Dynamic VNC sessions

To start a new session, or to connect to an existing session, you can connect your VNC viewer to display port  **5999**  of your host. For example:

- ```
  solar.adsdesign.analog.com:5999
  ```

If you don't have a VNC session created already, one will be created for you. If you already have a VNC session, or sessions, on that machine, you will be connected to the lowest numbered session that you own.

When your session gets created, please take note of the actual VNC session number that will be on the top left of your VNC Viewer window. For example, it might say [solar.adsdesign.analog.com](http://solar.adsdesign.analog.com):1, which means that your actual session number is 1.

![](../../../assets/109853193/vnc_session_number_arrow.png)

This is important to know, because there are rare cases were connecting to VNC using the 5999 ports may fail, i.e [solar.adsdesign.analog.com](http://solar.adsdesign.analog.com):5999. It that happens, you will have to connect to e.g. [solaris.adsdesign.analog.com](http://solaris.adsdesign.analog.com):1 to get back to your session.

### Viewer options

#### To view/change the vncviewer options while running vncviewer

- Move your mouse to the middle of the top of the window, and a graphical menu should drop down from a hidden location. Select the vncviewer options by clicking the gear icon as shown below:

![](../../../assets/109853193/vnc6-3.png)

#### VNC Address Book

- VNC6 has a new feature called the address book. It keeps commonly used connections like bookmarks in the panel. You can input all of the connection information once, and then just double click it to create the connection in the future.

### Screen Resolutions

Due to the variety of PCs and monitors being used at ADI, including the number of monitors you personally use, you may need to adjust the resolution of your screen when using a VNC session. The old option of using the -geometry no longer works but a variable called RandR exists to allow you to define multiple resolutions. This variable, and its values, are stored in a file called ~/.vnc/config.d/Xvnc They can be adjusted in one of two ways using the same syntax ( x\_valuexy\_value e.g. 1000x500), with each resolution value separated by a comma. We have not found a limit to the number of resolutions you can have.

#### Setting the RandR variable values:

1. Edit the RandR option in the ~/.vnc/config.d/Xvnc file to include all the resolutions you might need e.g. RandR=1024x768,800x600,1024x768,1152x864,1274x998,1280x720,1280x960,1280x1024,1360x768,1400x1050,1440x900,1600x900,1600x1200,1920x1080,1920x1200,3840x1080,3840x1200  **Note:**  This method requires you to log out of your unix session and reenter your VNC session before the resolutions can be utilized.
2. Open the VNC server options window from the VNC session icon, select the Advanced button at the bottom of the box, and select the Expert tab. Scroll down to RandR and enter/adjust in the desired resolutions in the field on the right. Select Apply and *OK.* This method automatically updates the ~/.vnc/config.d/Xvnc file and there is no need to exit your unix session.

#### Utilizing your defined resolutions:

1. The first value specified in the RandR value list is the default screen resolution that you will see when you start a VNC session. Adjust the value to suit your needs as specified in Setting the RandR variable values.
2. Any resolution listed can be accessed, at any time during a VNC session, using the following two methods providing the value used is specified in the RandR values list.

- In a terminal window type xrandr –s # where # is a number. For example, if you have 10 resolutions specified # can be any number from 0 through 9 e.g. xrandr –s 5
- In a terminal window type xrandr –s x\_valuexyvalue where x\_valuexy\_value is a resolution. For example, xrandr –s 1024x768

## VNC Server GUI

The VNC Server GUI allows you add users to your VNC session.

To launch it, please look for the VNC icon at the top right/bottom right panel bar.

If you cannot find the VNC icon, please follow the steps for GNOME or KDE desktops below.

### Gnome Desktop

Please right click on the panel bar, select "Add to Panel", it will open up a window of "Add to Panel".

![](../../../assets/109853193/gnome1.png)

Type "notification" in the search bar, you will see "Notification Area".

![](../../../assets/109853193/gnome2.png)

Click "Add" to add it to the panel. You will see the VNC icon in the panel.

### KDE Desktop

Please right click on the panel, select "Add Widget".

![](../../../assets/109853193/kde1.png)

You will see a window called "Add Widgets". Locate "System Tray" and click on the "Add Widget" button.

![](../../../assets/109853193/kde2.png)

You will then see the VNC icon in the system tray.

## Sharing VNC Sessions

Refer to this: <https://cad.analog.com/how-to-share-your-vdi-session-with-other-person>

## VNC tips and tricks

- DISPLAY variable - Note that if you need to set your DISPLAY variable to redirect your display, you should use the display number of the vnc session. I.E. if you are connected to hostname:3, then you would use setenv DISPLAY hostname:3
  - If you connect to hostname:5999, then you'll have to determine the actual display number (5999 is not a real display number for VNC). You can find this by echo'ing the DISPLAY variable in a terminal on the vnc session itself. Chances are if you don't know it, the display is :1.
  - There is a way to avoid setting the DISPLAY variable completely of course. If you ssh -X hostname to connect to a machine, the -X flag will automatically redirect your display to wherever you ran ssh from.
- Changing the Desktop Manager - If you would like to use a different desktop manager other than the default, you can add a line to your ~/.vnc/config file like the following:

- KDE - to make KDE your desktop use:

- -desktop kde

- GNOME/MATE - to make GNOME/MATE your desktop use:

- -desktop gnome

- To use Full Screen mode across two monitors after setting the correct resolution:
  - For PC's: select the pull-down menu from the center of your vncviewer session. In the VNC viewer options, go to the Expert tab (available when you click the Advanced button in the Basic tab), select UseAllMonitors and change the setting to *True.* You can also get to Options before selecting Connect from the vncviewer.
  - For Linux vncviewer, use the option '-fullscreenhint=0' in the vncviewer command, i.e. vncviewer -fullscreenhint=0 hostname:1 Then when you connect to the session, and select the fullscreen option from the dropdown at the top of the viewer, it will span across all monitors.
- Three monitor setups with VNC spanning two monitors:

- Calculate the resolution of the two monitors that will contain the VNC window. In windows you can find the resolutions by right clicking the desktop and clicking Screen Resolution. Click each monitor to see their resolutions.
- In your VNC client select a resolution matching what was calculated in the previous step. See [Screen Resolutions](#screen-resolutions) for specifics.
- Expand and move the VNC client window to the desired size and location. If there are scroll bars on the VNC window the resolution may need to be modified to accommodate window border sizes.

- To get rid of the 'dot' that's displayed in place of the cursor when you're typing: In the VNC viewer options, go to the Expert tab (available when you click the Advanced button in the Basic tab), then select DotWhenNoCursor and change the setting to *False.*

Attachments:  
 ![](https://confluence.analog.com/modules/file/icons/image-x-generic.png) [vnc6 viewer](../../../assets/109853193/vnc6-2.png "vnc6-2.png")   
 ![](https://confluence.analog.com/modules/file/icons/image-x-generic.png) [vnc6-3.png](../../../assets/109853193/vnc6-3.png)   
 ![](https://confluence.analog.com/modules/file/icons/image-x-generic.png) [vnc6-welcome.png](../../../assets/109853193/vnc6-welcome.png)   
 ![](https://confluence.analog.com/modules/file/icons/image-x-generic.png) [vnc-viewer-install.png](../../../assets/109853193/vnc-viewer-install.png)   
 ![](https://confluence.analog.com/modules/file/icons/image-x-generic.png) [gnome1.png](../../../assets/109853193/gnome1.png)   
 ![](https://confluence.analog.com/modules/file/icons/image-x-generic.png) [gnome2.png](../../../assets/109853193/gnome2.png)   
 ![](https://confluence.analog.com/modules/file/icons/image-x-generic.png) [kde1.png](../../../assets/109853193/kde1.png)   
 ![](https://confluence.analog.com/modules/file/icons/image-x-generic.png) [kde2.png](../../../assets/109853193/kde2.png)

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1403981"></span>

<table class="relative-table" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
