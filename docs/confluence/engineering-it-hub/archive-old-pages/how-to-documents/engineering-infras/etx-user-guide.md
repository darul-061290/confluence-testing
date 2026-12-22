# ETX User Guide

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849119/ETX+User+Guide](etx-user-guide.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849119 |
| Space | EEKMS |
| Created | 2024-05-06T04:58:24.342Z |
| Created by | Poornauday Gurijala |
| Last updated | 2026-06-06T20:03:40.624Z |
| Last updated by | Nivaldo Junior |
| Version | 9 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | etx, engis, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

Getting Started with Exceed TurboX

## Introduction

Exceed TurboX lets you use your local computer to access and work with applications located on a remote Linux system.

In other words, you can use your local computer to view, control, and/or manipulate applications running on a computer situated in a different physical location (for example, in a different office).

Before you can access these remote applications, you must start a session.

## Starting Exceed TurboX Dashboard

Note: Exceed TurboX Dashboard requires either a supported Java Runtime Environment (JRE) or the Native Client Launcher (Windows only). If the launcher you want to use is not already installed on your computer, Exceed TurboX will prompt you to install the required launcher when you start Exceed TurboX Dashboard.

To start Exceed TurboX Dashboard:

1. Open your Web browser.
2. In the address bar of your Web browser, type the Exceed TurboX Dashboard Web address (URL).

   Web address depends on your sites ETX broker, please see ETX Brokers *(source page: ETX Brokers)* to choose the right ETX broker for your site.
3. The sign-in screen will be displayed as shown in the picture below.

## Signing into Exceed TurboX Dashboard

To sign into Exceed TurboX Dashboard:

1. On the sign-in screen, enter your Linux username and password.
2. If you want to display Exceed TurboX Dashboard in a different language, select the name of the language in the drop-down list located in the bottom-left corner of the screen.![](../../../../assets/109849119/resize)
3. After entering your Linux Credentials, Click  **Sign in.**  You can now start using Exceed TurboX Dashboard.

## Using and configuring Exceed TurboX Dashboard

### Workspace in Exceed TurboX Dashboard

**Exceed TurboX Dashboard**  is your access point for starting a session and accessing applications remotely. You can use it to:

- view, configure and manage sessions you have started, suspended or that have been shared with you
- create and manage profiles
- view messages sent by administrators
- configure your Exceed TurboX user settings

The following photos describe the four main dashboard areas and information about the task you can perform in each area.

#### Toolbar

Each icon has different functions as described in the table below:

<span id="viewing-administrator-messages"></span><span id="etx-administrators-can-send-message-to-individual-group-users-about-server-maintenance-or-other-pertinent-system-information-note-you-can-delete-individual-messages-by-hovering-over-the-message-and-clicking-on-the-delete-this-message-icon-or-delete-all-messages-by-clicking-the-delete-all-read-messages-icon-after-signing-in-you-can-view-your-messages-at-any-time-by-clicking-the-messages-icon-in-the-dashboard-toolbar"></span>

|  |  |
| --- | --- |
| **Viewing administrator messages** | ETX administrators can send message to individual/group users about server maintenance or other pertinent system information.  Note: You can delete individual messages by hovering over the message and clicking on the Delete this message icon or delete all messages by clicking the Delete all read messages icon.  After signing-in, you can view your messages at any time by clicking the Messages icon in the dashboard toolbar. |
| **Configuring your user settings** | You must set up your user settings before you can work with dashboard.  Note: Your user settings also display additional, read-only information.  The name and email address displayed in your settings are retrieved from LDAP server. These values are read-only. |
| **Signing out of Exceed TurboX** | Signing out of Exceed TurboX Dashboard does not affect any session that is running or suspended. If you are working in a session and sign out of the dashboard, or close your Web browser, you can continue working in the session at a later time.  You must sign into the dashboard again only if you need to launch other sessions, manage your profiles o r to resume a previous session  Note: I f you close Exceed TurboX Dashboard while you are working in a session, you can start the dashboard again from the Exceed TurboX menu. |

#### Search bar

<span id="searching-for-a-session-or-profile"></span><span id="the-search-text-box-located-in-the-top-right-corner-of-exceed-turbox-dashboard-lets-you-search-for-active-suspended-and-shared-sessions-and-profiles-by-name-to-perform-a-search-1-in-the-search-box-enter-the-complete-or-partial-name-of-the-session-or-profile-you-want-to-locate-2-click-the-search-for-sessions-and-profiles-icon-the-search-results-are-displayed-in-exceed-turbox-dashboard"></span>

|  |  |
| --- | --- |
| **Searching for a session or profile** | The Search text box, located in the top-right corner of Exceed TurboX Dashboard, lets you search for active, suspended, and shared sessions and profiles by name.  To perform a search:  1. In the search box, enter the complete or partial name of the session or profile you want to locate.  2. Click the Search for sessions and profiles icon.  The search results are displayed in Exceed TurboX Dashboard. |
| **Sorting sessions and profiles** | By default, session and profile thumbnail images are sorted in ascending order by date. The sorting icons are located on the left side of the Search toolbar.  You can use these icons to sort all of the thumbnail images located in all of the panels displayed in the screen, according to the criterion you select.    After sorting sessions and profiles initially, you can reverse the sort order by clicking the sorting icon that you previously used. |

#### Session/profile panels with thumbnail images

##### Expanding and collapsing sessions and profile panels

To expand or collapse a panel, use the following action icons at the top of the panel.

<span id="click-to-show-the-contents-of-a-collapsed-panel"></span>

|  |  |
| --- | --- |
|  | Click to show the contents of a collapsed panel. |
|  | Click to hide the contents of an expanded panel. |
|  | Indicates the number of items within a collapsed panel. Note: You can also click this icon to show the contents of the panel. |
|  | Click to show only favorite profiles.  Note: Available only when the Profiles panel is extended. |
|  | Click to show all profiles.  Note: Available only when the Profiles panel is extended |

##### Creating profile

**To create a new profile:**

1. In Exceed TurboX Dashboard, expand the  **Profiles**  panel.
2. In the Profiles panel, click the  **Add**  button.
3. In the left pane, select the profile template you want to use and click  **Create profile.**  There are only one template that can be used which is the  **ADI Custom Startup 1.** The profiles dialog box is displayed in Basic mode.
4. To specify a new name for the profile, click the default profile name at the top of the dialog box, and then type a new name.
5. Specify the basic and/or advanced settings for the profile as needed.

   In Basic mode, you can click each tab at the top of the dialog box to display different groups of settings.

   To switch to Advanced mode, click the Advanced mode button. In this mode, you can click each tab in the left navigation pane to display different groups of settings.
6. When you have finished, click the Save button. You can now use the profile to launch a session.

##### Copying a Profile

Top copy a profile to be able to edit and customize it, hover over an existing profile and click the small picture that has 2 pieces of paper in it.  This will create a copy of the profile.

Then give it a profile name and click save.  A custom profile will have a gear icon instead of the 'i' icon, allowing you to make changes to the profile.

#### Thumbnail images

##### Using session and application action icons

The icons are displayed when you place the mouse pointer over a session thumbnail image or profile image in Dashboard.

##### Working with action icons for profiles

ETX was configured by the system administrators to suit the ADI environment.

The  **lock icon**  displayed in the top-right hand corner of the profile indicates that you can use or duplicate the profile, but cannot edit or delete it.

Hover your mouse pointer over an image in the Profiles panel to access the following action icons:

<span id="toggle-between-marking-the-profile-as-a-favorite-and-unmarking-it-as-a-favorite"></span>

|  |  |
| --- | --- |
|  | Toggle between marking the profile as a favorite and unmarking it as a favorite. |
|  | Use this profile to launch a session. |
|  | Open the profile configuration dialog box to view the details of the profile. If you created the profile, you can edit the settings. |
|  | Duplicate the profile. Use this option to create new profiles either from profiles you have already created or from global profiles. |
|  | Create a shortcut to the profile from any location on your computer (for example, your desktop). Use this option to access sessions more easily. \*Note: This will create a new session and not resume a suspended session. |
|  | Delete the profile. You can only delete profiles that you created. |

##### Working with action icons for active sessions

Hover your mouse pointer over the thumbnail image of a session in the Active panel to access the following action icon:

<span id="transfer-the-active-session-to-your-local-computer"></span>

|  |  |
| --- | --- |
|  | Transfer the active session to your local computer. |
|  | Open the session details dialog box to view information about the active session, including the date and time you started the session and when the thumbnail screen capture was last refreshed. |
|  | Share the active session with one or more users.  After you share a session, the share icon appears on the thumbnail. |
|  | Suspend the active session. |
|  | Terminate the active session. |

##### Working with action icons for suspended session

Hover your mouse pointer over the thumbnail image of a session in the Suspended panel to access the following action icons:

<span id="resume-the-suspended-session"></span>

|  |  |
| --- | --- |
|  | Resume the suspended session. |
|  | Open the session details dialog box to view information about the suspended session, including the date and time the session was suspended, and when the thumbnail screen capture was last refreshed |
|  | Terminate the suspended session. |

##### Working with action icons for shared sessions

Hover your mouse pointer over the thumbnail image of a session in the Shared panel to access the following action icons:

<span id="join-the-shared-session"></span>

|  |  |
| --- | --- |
|  | Join the shared session. |
|  | Open Exceed TurboX Share Manager which displays participants in the shared session and their current status (Invited, Joined, Departed). |

### Types of profile

There are three types of profiles configured by the system administrators to help the users so they can easily connect to their machines as shown in the picture below

![](../../../../assets/109849119/etx_profile.png.png)

The  **"Guest" profile**  is the ETX broker site's  **guest machine.**  When launching this session, you will be automatically entering the sites guest machine in a window mode.

**The "multi-monitor" profile**  will automatically connect you to your VDI in a  **Multi-Monitor**  viewing mode.

- **Multi-Monitor**  - Your Windows and Linux window managers will be interwoven together. Allows the use of 3 monitors and maximizing a Linux window to 1 monitor while using the others for Windows or Linux.

The  **"Window Mode" profile**  will automatically connect you to your VDI but in a  **Window**  viewing mode.

- **Window Mode**  - This will present you with the ETX environment in a standard window.

### Sharing sessions

The Share feature lets you share your session with one or more users, so that they can view your session and participate in it from their computers. This feature is useful if you are providing a demonstration, working remotely, or getting technical support.

The following types of users are involved in session sharing:

- The session owner is the one who launches the session and invites other users to join it.
- Participants are invited users who choose to join the session. A participant can also be an administrator whose shadow request you have accepted. Participants may be given the control of the input or, if the collaborative sharing mode is enabled, grab the input when the soft cursor becomes available, without having to receive explicit control by the session owner.

#### Sharing your sessions with other users

To share your session:

1. In Exceed TurboX Dashboard, launch the session you want to share. The Active panel appears displaying the session thumbnail.
2. Place the mouse pointer over the active session's thumbnail to display the action icons.
3. Click the share icon. ![](../../../../assets/109849119/resize) the following dialog box will display
4. To add a user, begin typing their name in the "Search" box. A list of users will display, select a user from this list.  
   **Note,** that only users previously registered with the ETX broker will display.  **For example, if you want to share a session with a machine registered to the Limerick ETX Server/Broker, then all users will need to have logged into the Limerick ETX Server/Broker before their name will appear in the share list.**
5. If you have previously saved shared session lists, you can load one or more of them. If you load multiple lists, the users from each list are listed together.
6. If you want to reuse the share list in the future, click the  **Save**  icon. ![](../../../../assets/109849119/etx_save.png)
7. Click  **Start.**

#### Joining sessions upon invitation

After another user has shared session with you, you will receive a notification.

To join a shared session:

1. In the  **Shared**  panel in Exceed TurboX Dashboard, place your mouse pointer over the thumbnail of the shared session you want to join. The sharing action icons are displayed.
2. Do one of the following:

   - To join after opening Share Manager, which lets you view information about the session and who has been invited to join, click the Details icon to open Share Manager, and then click Join in the bottom, right-hand corner. ![](../../../../assets/109849119/resize)
   - To join without using Share Manager, click the  **Join**  icon. ![](../../../../assets/109849119/resize)
3. If you are prompted to permit the Java applet to run, click **Run.**

   The session opens in a new window on your desktop.

#### How will you know if a session has been shared with you?

You are notified when users invite you to share a session (whether you are working in the dashboard or in a session). Exceed TurboX provides the following types of notifications:

- When you log into Dashboard, you receive an invitation in your Exceed TurboX message box.
- If you are already working in the dashboard, the Shared panel appears. It displays the thumbnail of the session you can join.
- If you are working in a session, a pop-up invitation is displayed in the session window.
- If e-mail messaging is enabled in your user settings, you receive an invitation at your primary e-mail address (also specified in your user settings).

#### Leaving a session, you joined

When you leave, your status changes to Departed in the Server Manager.

To leave a session, do one of the following:

- Close the session window.
- In Share Manager, click  **Leave**  in the bottom, right hand corner.
- In exceed TurboX Dashboard, place your mouse pointer over the session's thumbnail in the Shared panel and click the  **Leave**  icon. ![](../../../../assets/109849119/resize)

## Troubleshooting

### Performance issues

If you have an older laptop, a low-end graphics card in your laptop, or graphics drivers for your GPU that are out of date, you may see a lot of ghosting artifacts when dragging a remote window around your desktop, expecially on higher resolution ETX environments (Muli-Monitor sessions included).  We have put in place "Alternate" profiles that have a configuration that will change how ETX redraws the desktop. From ETX: " The flag 'proxy.Scaler=0' forces the proxy to use legacy GDI calls instead of Direct2D to draw to the screen. If Direct2D is slower, this indicates a bug in the user's video drivers.'

Direct2D (Available in the standard profiles) is the recommended method by ETX and will provide better performance on GPUs with current (non-buggy) drivers.  The Alternate profiles should not be considered the default and should only be used if you see performance issues.

Those profiles are:

- VDI - Window Mode - Alternate
- VDI - Multi Monitor - Alternate

We may add additional changes to improve the performance for these types of pf machines but should not be used unless necessary.  Newer laptops/GPUs and updated graphics cards will not perform any better and may actually be worse.  Please only use these profiles if you know you need to.

### VPN Connection Failed

Issue: after authenticating with 2FA, VPN fails with this error:

VPN Connection Failed

The modem (or other connecting device) is already in use or is not configured properly.

Resolution: Reboot your laptop, then try again.

### Session Failure (failed to launch session)

If you encounter a Session Failure like this:

On your PC, try this:

- Close all web browsers you are using to access ETX
- Uninstall the 'OpenText ETX Client Launcher' in the Control Panel under 'Programs and Features'.
- After uninstalling this application, go to your file browser and delete the directory:  **C:\Users\<YOUR USERID>\.etxc-webcache**  where <YOUR USERID> is your Windows login.
- Then log back into your ETX dashboard in your web browser and launch a profile (NOTE: if you're using chrome, you'll have to click on the gear icon at the top right, go to 'client settings' and download/install the MSI first)

### Generating a trace for ETX support

From an existing running session, Do the following to start the trace:

Start the trace

In multi-monitor mode, hover your mose over the ETX application in the Windows toolbar, then right-click, select 'Tools', and then 'Start Trace'

From a Windowed Mode session, right-click the Exceed icon in the top left corner of the window to get the menu, then select 'Tools' and then 'Start Trace'.

Add comments to the trace:

In the window that opens, add a comment such as 'BEGIN" and click 'Insert' to identify where the problem starts, then reproduce the issue, and then add a comment of 'END' and click 'Insert'.

Then click the 'Stop Trace' button to stop the trace.

You will then be prompted to download the trace file.  Please download the trace file and send it to the EEHELP support person you are working with to get it submitted to OpenText for help with your issue.

**\*NOTE\*** keep your trace as short as possible and only run the necessary steps to reproduce the issue between starting and stopping the trace.  These traces can get VERY LARGE, very fast.

## FAQ

### Additional FAQs

Found here: [https://cad.analog.com/etx-faqs](../../../engineering-infras/etx-faqs/index.md)

### How do I change the Desktop Window Manager

The system default window manager is set by the OS.  If you'd like to change your desktop window manager, simply create/edit the following file in your home directory "~/.etxdesktop".  In this file, put a single line that has the name of the desktop window manager you'd like to use.  Options include, but are not limited to::

- KDE
- MATE
- GNOME (in CentOS7 this will default to MATE)
- FVWM

Once you edit and save this file, the next time you launch an ETX session, you will get this window manager.  You can even leave your existing ETX session running with one window manager, change the file, and then start a new session which would have a different window manager.  **REMEMBER**  that this is site specific.  If you edit this file at one site, starting an ETX session at another site will look at that site for the file in your home directory.  If it does not find that file, you will get the default window manager.

### Turn Buzzer Off in Gnome Terminals

If you wish to turn off the beep sound in Gnome terminals, please open a terminal Window, click on Edit -> Profile Preference, under the General tab, uncheck 'Terminal Bell' and click on 'Close'. Refer to images below.

### Fonts are larger in xemacs compared to VNC

One user reported that "The default font shows huge text in xemacs (when compared to VNC)".  The solution was to copy a profile, and under the Advanced Settings, go to Fonts, and select ONLY the following fonts, while unchecking the others:

- misc
- Type1
- 75dpi
- 100dpi
- TTF

### How do I find the line speed of my ETX connection

Locate the ETX icon by expanding the hidden icons in the Windows Panel (next to the clock):

Hover the mouse over the ETX icon, find the 'Response Time':

### Fullscreen Window Mode

To configure ETX to mimic RealVNC's fullscreen window behavior, configure a custom profile with the below settings:

### Enable/disable Linux background in Multi-Monitor Mode

Multi-Monitor mode sets your default background to your PC.  If you want access to your Linux background and Desktop, follow these steps:

Hover your mouse over the session on the Windows taskbar:

Then right click on the thumbnail that appears and select 'View' and then toggle the checkmark next to 'Show Desktop Backdrop'.

Enable the selection by placing a checkmark next to ''Show Desktop Backdrop', and you will be shown the Linux Desktop.  Please note that this may slow down your ETX performance.

### Switching to between primary and alternate keyboard mapping

In some locations the primary keyboard mapping is set to the regional language as a default. Generally speaking, an alternate mapping is also available.

Hover your mouse over the session on your Windows taskbar.

Then right click on the thumbnail that appears and select 'Input' and then select 'Switch to Alternate Keyboard' or 'Switch to Primary Keyboard' depending on which one you are currently using.  
![](../../../../assets/109849119/resize)

Attachments:

![](https://confluence.analog.com/modules/file/icons/image-x-generic.png) [etx-buzzer1.png](../../../../assets/109849119/etx-buzzer1.png)

![](https://confluence.analog.com/modules/file/icons/image-x-generic.png) [etx-buzzer2.png](../../../../assets/109849119/etx-buzzer2.png)

![](https://confluence.analog.com/modules/file/icons/image-x-generic.png) [etx-speed1.png](../../../../assets/109849119/etx-speed1.png)

![](https://confluence.analog.com/modules/file/icons/image-x-generic.png) [etx-speed2.png](../../../../assets/109849119/etx-speed2.png)

![](https://confluence.analog.com/modules/file/icons/image-x-generic.png) [etx-window-fullscreen.png](../../../../assets/109849119/etx-window-fullscreen_0.png)

### On this page

### Related articles

*[contentbylabel macro removed in this copy — resolves against the new space]*
