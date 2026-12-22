# RHEL 8 FAQs and Troubleshooting Guide

## Overview

ADI's Linux compute systems now run **Red Hat Enterprise Linux 8 (RHEL 8)**. The migration from CentOS 7 is complete.

This guide answers common questions about RHEL 8, lists known issues with workarounds, and gives step-by-step troubleshooting for ETX sessions.

## RHEL 8 at a Glance

<span id="item"></span><span id="details"></span>

| Item | Details |
| --- | --- |
| Operating system | RedHat 8.8 |
| Perl | OS default 5.24. Other versions are available through `module load`: 5.22, 5.38.2. |
| Python 2 | Not available. Python 2 has been end of support since 2020. |
| Python 3 | OS default 3.12.2. Modules available: 3.6.2, 3.7.3, 3.9.19, 3.12.2. |
| Binaries | 64-bit is the default and recommended. 32-bit is supported in RHEL 8 but discouraged, because future OS versions will support only 64-bit binaries. Recompile 32-bit applications in 64-bit on RHEL 8. |
| CAD tools | Recent and commonly used CAD tools are available. Run `module avail <tool_name>` to see the available versions. |

## Reset Your Linux Password

!!! note
    The `passwd` command does not work on RHEL 8 because of a known bug. Reset your password from a **CentOS 7** guest machine instead.

1. Start a CentOS 7 guest VDI from the ETX browser (see [Accessing CentOS 7 Systems](../../archive-old-pages/knowledge-articles/engis/engis-public-pages/rhel-8-transition/access-to-centos-7.md)).
2. In the CentOS 7 session, open a terminal and run `passwd`.
3. Sign in to your RHEL 8 VDI again with the new password.

## Window Managers

RHEL 8 provides both **KDE** and **GNOME**.

- GNOME does not support multi-monitor in RHEL 8. If you use GNOME and need multiple monitors, switch to KDE: remove the GNOME entry from `~/.etx_desktop` in your home directory, terminate your ETX session, and restart it.
- MATE and FVWM are not supported. If they appear in `~/.etx_desktop`, MATE is mapped to GNOME and FVWM is mapped to KDE.
- By default, open applications use the Icons-Only Task Manager. To change it, right-click the task bar and choose **Show Alternatives > Task Manager**.

## Known Issues and Workarounds

<span id="tool"></span><span id="issue"></span><span id="workaround-or-solution"></span><span id="status"></span>

| Tool | Issue | Workaround or solution | Status |
| --- | --- | --- | --- |
| ETX and GNOME | Multi-monitor does not work from the GNOME window manager. | Switch to KDE by deleting the GNOME entry in `~/.etx_desktop` in your home directory. | Red Hat is working on a fix. Not expected in the near future. |
| ETX secondary session | A secondary session on the same VD shows a grey screen. | Click **Fix Secondary Session Grey Screen** on the [ETX Issue Self Help Page](https://ashavaapi.engsvc.analog.com:5000/). If the issue persists, contact IT support. | Known issue. IT is working on a fix. |
| Python 2 | Python 2 scripts are not supported. Red Hat has dropped Python 2. | Port your programs to Python 3. | N/A |
| gvim | The clipboard copy option does not work. | Use mouse-button copy and paste, or Ctrl+C and Ctrl+V. | N/A |
| CICPI / SOS | CICPI/SOS is not supported. | To run SOS commands, log in to the CentOS 7 guest machine. Jobs can still run in the RedHat environment. If you must keep using SOSv6, see CICPI/SOS Users. | N/A |
| `finger` command | The `finger` command is deprecated. | Use `pinky`. Similar commands include `who`, `w` and `last`. | N/A |
| `passwd` command | The `passwd` command does not work in RHEL 8 (known bug). | Reset your password from a CentOS 7 guest machine. See Reset Your Linux Password above. | Known bug |
| cron: command not found | Environment variables and paths are not set when a script runs through cron. | Add `SHELL=/usr/bin/tcsh` at the start of the crontab file. | N/A |
| vxe module and p4v | p4v does not load if the vxe module is loaded in the current shell. | Open a new terminal to launch p4v. | Fix identified, not yet implemented. |
| VNC / xrandr | xrandr does not resize the desktop correctly. | Run `plasmashell --replace &` after xrandr. Ignore the warnings. | IT recommends using ETX. |
| Adice and co-simulations that rely on Adice | The Lintel64 version of Adice and its models are not compatible with RHEL 8. | - Use the **Lin2** version. On RHEL 8 the default is Lin2, so you do not need to add `-lin2`. - For safety\_adice, use or switch to the `fs-18` version (Lin2 is the default). For `fs-17` or older, add `-lin2` on RHEL 8 machines. - For Adsim, add `EXTRA_ADICE_OPTIONS : -lin2` to your `sim.setup`. | N/A |
| Adice and GNOME terminals | Datserv fails to launch from GNOME terminals, so Adice/R10 cannot be used. | Close existing sessions and launch Adice/R10 again. fs-18 might not include these fixes. The Adice team will release a new safety\_adice version with the latest RHEL 8 fixes. | Fixed for standard Adice. |
| Calibre | Only a selection of Calibre modules is available on RHEL 8. | Older versions, or versions with known issues, are not available. Upgrade to a newer or the default version. This includes FuSa projects. `calibre/adi/2023.4_49` is the default. | N/A |
| QuERC | QuERC fails with a Python 2 error. | The runset file was created on CentOS 7. Re-save the runset file and try again. | N/A |
| ADE | Simulation behaves oddly: the log says finished but ADE still says simulating; plotting is very slow; the log says mismatch finished but ADE shows a Sim Error; jobs stay pending and are not submitted. | 1. Check your VDI RAM with `free -h`. If it is about 15 GB, it is too low to run Virtuoso/ADE. To increase it: close ADE and Virtuoso, terminate ETX, open [AutoVM](https://autovm.eng.analog.com/), go to the **Specifications** tab, set RAM to 48 GB, then reboot from the **Status** tab. Launch ETX and start Virtuoso. If you do not have permission on AutoVM, file a ticket with IT. 2. If more RAM does not help, switch the Job Control Mode from the default LSCS to ICRP, especially with Virtuoso 6.18. 3. In general, LSCS is recommended for Virtuoso 23 and ICRP for Virtuoso 6.18. | N/A |
| Dolphin file manager | File system not responding pop-ups. Dolphin tries to mount all network paths when you browse `/proj`, `/nobackup`, `/home` or `/proj_nobackup`, and caches data from subdirectories. | Use another file manager that is default with KDE or GNOME. | No fix found yet. |

## Troubleshooting Guide: ETX Sessions

Save your work before you start.

### Settings or profile problems

Your profiles may need to be recreated.

1. Rename `~/.kde` to `.kde_centos`, then log out and log back in.
2. If the issue persists, rename `~/.config` to `~/.config.centos`, then log out and log back in. This resets all settings to default.

note008887871132panel\_c1

You will need to redo your customizations. If the issue persists, submit a support ticket.

You will need to redo your customizations. If the issue persists, submit a support ticket.

### Grey screen when connecting

**Option 1:** click **Fix All Session Grey Screen** on the [ETX Issue Self Help Page](https://ashavaapi.engsvc.analog.com:5000/).

**Option 2:** fix it from PowerShell.

1. On your Windows PC, search for **PowerShell** and open it.
2. Connect to your VD and sign in with your Linux password and DUO MFA:

   ```
   ssh <uid>-lx01.<domain>.analog.com -l <uid>
   ```
3. If `~/.etxdesktop` has entries such as MATE, rename the file.
4. Rename the old settings:

   ```
   mv ~/.kde .kde_centos
   mv ~/.config ~/.config.centos
   ```

   This resets font settings to default.
5. Reconnect to your VD from the ETX portal.

### Clear the user cache

1. Terminate your current ETX session.
2. In PowerShell, connect to your VD (see the ssh command above) and sign in with your Linux password and DUO MFA.
3. Run:

   ```
   rm -rf ~/.cache/*
   ```
4. Relaunch ETX.

### Reset all user settings

1. Terminate your current ETX session.
2. In PowerShell, connect to your VD and sign in with your Linux password and DUO MFA.
3. Run:

   ```
   cd ~
   mv .cache .cache_centos7
   mv .config .config_centos7
   mv .local .local_centos7
   mv .kde .kde_centos7
   mv .gstreamer-0.10 .gstreamer-0.10_centos7
   mv .gtkrc-2.0 .gtkrc-2.0_centos7
   mv .gtkrc-2.0-kde4 .gtkrc-2.0-kde4_centos7
   ```
4. Relaunch ETX.

### High memory use by baloo\_file

The `baloo_file` process indexes files to speed up searches in the file manager. If it uses a lot of VDI memory, turn off indexing: open **Application Launcher > System Settings > File Search**, then clear **Also Index File Content**.

### Other window manager problems

Most remaining issues come from window manager settings of the previous OS. Rename `~/.kde`, `~/.cache` and `~/.config`, save all your work, terminate your session from the ETX portal, and start a fresh session.

!!! info
    If an issue persists after any of these steps, contact IT Support.

## Tool Versions and Qualification

- EE follows the CAD Tool Installation and Removal Guidelines to manage the release, default version, archival and deletion of software used in functional safety developments.
- Any change in tool version must be **qualified** by the project team. This depends on the tool, but can be as simple as rerunning an analysis and showing the results match the older release. Do some level of acceptance testing for any new tool version and document the reason for the change.
- Most tools EE provides are not FS-qualified. Adice, Adice's related tools and Virtuoso are the exceptions.
- The latest CAD and IT/system modules are deployed. If you need a specific older version, submit a ticket. IT/EE will assess whether it can be installed. For older versions that are incompatible or rarely used, you may use a CentOS 7 guest ETX.
- Hyper Scheduler, the next-generation RS, is supported on RedHat 8 and CentOS 7.

## Legacy Environments

- A limited number of CentOS 7 guest VDIs can be started from the ETX browser (see [Accessing CentOS 7 Systems](../../archive-old-pages/knowledge-articles/engis/engis-public-pages/rhel-8-transition/access-to-centos-7.md)). Use them for password resets, SOS commands, and tools that are not available on RHEL 8.
- A limited set of CFLs is available for batch jobs in a separate CentOS 7 RS cluster. To run interactive or RS batch jobs, log in to a CentOS guest machine.
- The CentOS 7 cluster is not available at Wilmington/adsdesign or the AWS SDCs (engawsap1/engawsus1).

## Using and Configuring the ETX Dashboard

The **Exceed TurboX (ETX) Dashboard** is your access point for starting a session and accessing applications remotely. Use it to:

- View, configure and manage sessions you have started, suspended, or that have been shared with you.
- Create and manage profiles.
- View messages sent by administrators.
- Configure your ETX user settings.

The dashboard has four main areas: the toolbar, the search bar, the session and profile panels, and the thumbnail images with their action icons.

### Toolbar

<span id="icon"></span><span id="function"></span>

| Icon | Function |
| --- | --- |
| Messages | ETX administrators can send messages to individual users or groups about server maintenance or other system information. After you sign in, click the **Messages** icon to view them. To delete one message, hover over it and click **Delete this message**. To delete all read messages, click **Delete all read messages**. |
| User settings | Set up your user settings before you work with the dashboard. They also show read-only information: your name and email address come from the LDAP server and cannot be changed. |
| Sign out | Signing out does not affect any running or suspended session. If you sign out of the dashboard or close your browser, you can continue working in the session later. Sign in to the dashboard again only to launch other sessions, manage profiles, or resume a previous session. If you close the dashboard while working in a session, you can start it again from the ETX menu. |

### Search and sort

- **Search:** enter the full or partial name of a session or profile in the **Search** box (top-right corner) and click **Search for sessions and profiles**. Active, suspended and shared sessions and profiles are searched by name.

  ![](../../../assets/109849119/resize)
- **Sort:** thumbnails are sorted by date in ascending order by default. Use the sorting icons on the left of the search toolbar to sort the thumbnails in all panels. Click the same icon again to reverse the order.

  ![](../../../assets/109849119/etx_sort.png)

### Expanding and collapsing panels

Use the icons at the top of each session or profile panel to expand or collapse it.

<span id="icon"></span><span id="function"></span>

| Icon | Function |
| --- | --- |
|  | Shows the contents of a collapsed panel. |
|  | Hides the contents of an expanded panel. |
|  | Shows the number of items in a collapsed panel. You can also click it to show the panel contents. |
|  | Shows only favorite profiles. Available only when the **Profiles** panel is expanded. |
|  | Shows all profiles. Available only when the **Profiles** panel is expanded. |

### Profile types

System administrators configured three profiles so you can connect to your machines easily.

![](../../../assets/109849119/etx_profile.png.png)<span id="profile"></span><span id="what-it-does"></span>

| Profile | What it does |
| --- | --- |
| Guest | Connects you to the ETX broker site's guest machine in window mode. |
| Multi-Monitor | Connects you to your VDI in multi-monitor mode. Your Windows and Linux window managers are interwoven, so you can use up to 3 monitors and maximize a Linux window on one monitor while using the others for Windows or Linux. |
| Window Mode | Connects you to your VDI in a standard window. |

### Creating a profile

1. In the dashboard, expand the **Profiles** panel and click **Add**.
2. In the left pane, select the profile template and click **Create profile**. Only one template is available: **ADI Custom Startup 1**. The profile dialog opens in Basic mode.
3. To rename the profile, click the default name at the top of the dialog and type a new name.
4. Specify the basic or advanced settings you need. In Basic mode, click the tabs at the top to see different groups of settings. To switch to Advanced mode, click **Advanced mode**, then use the tabs in the left pane.
5. Click **Save**. You can now use the profile to launch a session.

### Copying a profile

To customize a profile, hover over an existing profile and click the **Duplicate** icon (two sheets of paper). Give the copy a name and click **Save**. A custom profile shows a gear icon instead of the information icon, so you can change its settings.

### Action icons for profiles

ETX is configured by the system administrators for the ADI environment. A **lock** icon in the top-right corner of a profile means you can use or duplicate it, but not edit or delete it. Hover over a profile in the **Profiles** panel to see these icons:

<span id="icon"></span><span id="action"></span><span id="what-it-does"></span>

| Icon | Action | What it does |
| --- | --- | --- |
|  | Favorite | Marks or unmarks the profile as a favorite. |
|  | Launch | Uses the profile to launch a session. |
|  | Details | Opens the profile configuration dialog. You can edit the settings only for profiles you created. |
|  | Duplicate | Creates a new profile from one you created or from a global profile. |
|  | Shortcut | Creates a shortcut to the profile in any location on your computer, such as the desktop. The shortcut starts a new session; it does not resume a suspended one. |
|  | Delete | Deletes the profile. You can delete only profiles you created. |

### Action icons for sessions

Hover over a session thumbnail to see its action icons.

<span id="panel"></span><span id="icon"></span><span id="action"></span><span id="what-it-does"></span>

| Panel | Icon | Action | What it does |
| --- | --- | --- | --- |
| Active |  | Transfer | Transfers the active session to your local computer. |
| Active |  | Details | Shows when you started the session and when the thumbnail was last refreshed. |
| Active |  | Share | Shares the session with one or more users. A share icon then appears on the thumbnail. |
| Active |  | Suspend | Suspends the session. |
| Active |  | Terminate | Terminates the session. |
| Suspended |  | Resume | Resumes the session. |
| Suspended |  | Details | Shows when the session was suspended and when the thumbnail was last refreshed. |
| Suspended |  | Terminate | Terminates the session. |
| Shared |  | Join | Joins the shared session. |
| Shared |  | Details | Opens Share Manager, which shows participants and their status (Invited, Joined, Departed). |
| Shared |  | Leave | Leaves the shared session. |

### Sharing sessions

Sharing lets one or more users view your session and take part in it from their own computers. It is useful for demonstrations, remote work, and technical support.

- The **session owner** launches the session and invites other users.
- **Participants** are invited users who join the session. A participant can also be an administrator whose shadow request you accepted. Participants may be given control of the input. If collaborative sharing mode is enabled, they can grab the input when the soft cursor becomes available, without explicit control from the owner.

#### Share your session

1. Launch the session you want to share. The **Active** panel shows its thumbnail.
2. Hover over the thumbnail and click the **Share** icon.
3. To add a user, start typing a name in the **Search** box and select the user from the list. Only users already registered with the ETX broker are listed. For example, to share with a machine registered to the Limerick ETX server/broker, every user must have logged in to that broker first.
4. To load saved share lists, select one or more. Users from multiple lists are combined. To reuse the current list later, click **Save**.
5. Click **Start**.

#### Join a shared session

When another user shares a session with you, you receive a notification. In the **Shared** panel, hover over the session thumbnail and do one of the following:

- Click **Details** to open Share Manager, review the session and invited users, then click **Join** (bottom-right).
- Click **Join** to join without Share Manager.

The session opens in a new window on your desktop.

You are notified of an invitation in these ways:

- When you sign in to the dashboard, the invitation is in your ETX message box.
- If you are already in the dashboard, the **Shared** panel appears with the session thumbnail.
- If you are working in a session, a pop-up invitation appears in the session window.
- If email messaging is enabled in your user settings, you receive an email at your primary address.

#### Leave a session you joined

Your status changes to **Departed** in Share Manager when you leave. To leave, do one of the following:

- Close the session window.
- In Share Manager, click **Leave** (bottom-right).
- In the dashboard, hover over the session in the **Shared** panel and click **Leave**.

## ETX Client Troubleshooting

### Performance issues and ghosting

On an older laptop, a low-end graphics card, or outdated GPU drivers, you may see ghosting artifacts when you drag a remote window, especially in higher-resolution ETX sessions (including multi-monitor). The **Alternate** profiles change how ETX redraws the desktop. The flag `proxy.Scaler=0` forces the proxy to use legacy GDI calls instead of Direct2D. If Direct2D is slower, it indicates a bug in your video drivers.

Direct2D, used in the standard profiles, is recommended by ETX and performs better on GPUs with current drivers. Use the Alternate profiles only if you see performance issues, because newer laptops and GPUs will not perform better and may perform worse:

- VDI - Window Mode - Alternate
- VDI - Multi Monitor - Alternate

### VPN connection failed

**Issue:** after 2FA authentication, the VPN fails with: *VPN Connection Failed. The modem (or other connecting device) is already in use or is not configured properly.*

**Resolution:** reboot your laptop and try again.

### Session failure (session fails to launch)

1. Close all web browsers you use to access ETX.
2. In Control Panel under **Programs and Features**, uninstall **OpenText ETX Client Launcher**.
3. Delete the folder `C:\Users\<YOUR USERID>\.etxc-webcache`, where `<YOUR USERID>` is your Windows login.
4. Sign in to the ETX dashboard in your browser and launch a profile. In Chrome, first click the gear icon at the top right, go to **Client settings**, and download and install the MSI.

### Generate a trace for ETX support

1. From a running session, start the trace:

   - Multi-monitor mode: hover over the ETX application in the Windows taskbar, right-click, then choose **Tools > Start Trace**.
   - Window mode: right-click the Exceed icon in the top-left corner of the window, then choose **Tools > Start Trace**.
2. In the window that opens, type a comment such as `BEGIN` and click **Insert** to mark where the problem starts. Reproduce the issue, then add a comment such as `END` and click **Insert**.
3. Click **Stop Trace**, then download the trace file when prompted.
4. Attach the trace file to an [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket) ticket so it can be submitted to OpenText.

note248f606d3b46panel\_c1

Keep the trace as short as possible and run only the steps needed to reproduce the issue. Traces can become very large very quickly.

Keep the trace as short as possible and run only the steps needed to reproduce the issue. Traces can become very large very quickly.

## ETX FAQs

More ETX FAQs are available at [cad.analog.com/etx-faqs](../etx-faqs/index.md).

### Change the desktop window manager

The OS sets the default window manager. To change it, create or edit `~/.etxdesktop` in your home directory and put a single line with the window manager name, for example `KDE` or `GNOME`. The next ETX session you launch uses it. You can leave an existing session running, change the file, and start a new session with a different window manager.

note99105344d0ecpanel\_c1

This is site specific. If you edit the file at one site, an ETX session at another site looks for the file in the home directory at that site. If it is not found, you get the default window manager.

This is site specific. If you edit the file at one site, an ETX session at another site looks for the file in the home directory at that site. If it is not found, you get the default window manager.

### Turn off the beep in GNOME terminals

Open a terminal window, choose **Edit > Profile Preferences**, clear **Terminal Bell** on the **General** tab, and click **Close**.

### Fonts are larger in xemacs than in VNC

Copy a profile, go to **Advanced Settings > Fonts**, and select only these font groups, clearing the others: misc, Type1, 75dpi, 100dpi, TTF.

### Find the line speed of your ETX connection

Expand the hidden icons in the Windows taskbar (next to the clock), find the ETX icon, and hover over it to see the **Response Time**.

### Full-screen window mode

To mimic RealVNC's full-screen window behavior, create a custom profile and configure its window settings accordingly.

### Show or hide the Linux background in multi-monitor mode

Multi-monitor mode shows your PC background by default. To see your Linux background and desktop, hover over the session in the Windows taskbar, right-click the thumbnail that appears, choose **View**, and select **Show Desktop Backdrop**. Clear it to hide the Linux desktop again. Showing the backdrop may slow ETX performance.

### Switch between primary and alternate keyboard mapping

![](../../../assets/109849119/resize)

At some locations the primary keyboard mapping is the regional language, and an alternate mapping is usually available. Hover over the session in the Windows taskbar, right-click the thumbnail, choose **Input**, then **Switch to Alternate Keyboard** or **Switch to Primary Keyboard**.

## Support

- **Linux OS or tools issues:** submit a ticket through [GetIT](https://getit.corpnt.analog.com/sc/app.aspx?app=home) and select **Engineering Linux Support**.
- **CAD tool issues:** open a ticket through the [Engineering Enablement Help Center](https://jira.analog.com/servicedesk/customer/portal/15/user/login?destination=portal%2F15).
<span id="audience"></span><span id="user"></span>

|  |  |
| --- | --- |
| **Audience** | User |
| **Document Type** | FAQ and troubleshooting guide |
| **Related tool or process** | ETX, VDI, RHEL 8 |
| **Author** | Praveen Futado |
| **Owner** | Praveen Futado |

**On this page**
