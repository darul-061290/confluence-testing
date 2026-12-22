# RHEL 8 FAQs and Troubleshooting Guide

## Overview

ADI's Linux compute systems now run **Red Hat Enterprise Linux 8 (RHEL 8)**. The migration from CentOS 7 is complete.

This guide answers common questions about RHEL 8, lists known issues with workarounds, and gives step-by-step troubleshooting for ETX sessions.

## RHEL 8 at a Glance

<span id="item"></span><span id="details"></span>

<table ac:local-id="e1c1bb2bb084" data-layout="default"><tbody><tr ac:local-id="3bbc3a2aa3a5"><th ac:local-id="09e361cd0731"><p local-id="f67ea6fe3e1a">Item</p></th><th ac:local-id="a00ee3e54ace"><p local-id="13859cdc9c4a">Details</p></th></tr><tr ac:local-id="7d012a4371ea"><td ac:local-id="101959f8e322"><p local-id="2239993fd734">Operating system</p></td><td ac:local-id="8faa5cc935cc"><p local-id="acad15a5c87b">RedHat 8.8</p></td></tr><tr ac:local-id="83bcab96bbac"><td ac:local-id="49901968271e"><p local-id="0ea25768ff58">Perl</p></td><td ac:local-id="23560935c084"><p local-id="e3adc0a03954">OS default 5.24. Other versions are available through <code>module load</code>: 5.22, 5.38.2.</p></td></tr><tr ac:local-id="c6ee63803137"><td ac:local-id="fe35c59db601"><p local-id="4e9a08ef523c">Python 2</p></td><td ac:local-id="59c18e52e800"><p local-id="4f25dc0367ab">Not available. Python 2 has been end of support since 2020.</p></td></tr><tr ac:local-id="db84cf1883df"><td ac:local-id="8429e653e813"><p local-id="0393db3225a4">Python 3</p></td><td ac:local-id="9b0a15b6beb5"><p local-id="f5119e5d807c">OS default 3.12.2. Modules available: 3.6.2, 3.7.3, 3.9.19, 3.12.2.</p></td></tr><tr ac:local-id="8891f5fb63cd"><td ac:local-id="a41ad4d18ede"><p local-id="55697d906c2f">Binaries</p></td><td ac:local-id="78e29670122e"><p local-id="1fbacfb3a3a7">64-bit is the default and recommended. 32-bit is supported in RHEL 8 but discouraged, because future OS versions will support only 64-bit binaries. Recompile 32-bit applications in 64-bit on RHEL 8.</p></td></tr><tr ac:local-id="cfd1352ddbe7"><td ac:local-id="bcbeb1ced3b1"><p local-id="e6a56ef127fd">CAD tools</p></td><td ac:local-id="dce4a1a12dce"><p local-id="1360df1ff020">Recent and commonly used CAD tools are available. Run <code>module avail &lt;tool_name&gt;</code> to see the available versions.</p></td></tr></tbody></table>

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

<table ac:local-id="5e82880bf26b" data-layout="default"><tbody><tr ac:local-id="f36c7f0fbb9a"><th ac:local-id="2337b35070b5"><p local-id="43fa76c07c94">Tool</p></th><th ac:local-id="d239a5c6991f"><p local-id="dac4fab63084">Issue</p></th><th ac:local-id="f09d11fdf663"><p local-id="ebabe161220f">Workaround or solution</p></th><th ac:local-id="566a41f37d53"><p local-id="359a41a88103">Status</p></th></tr><tr ac:local-id="d8b277ff6164"><td ac:local-id="2c053066616e"><p local-id="eed2798c4210">ETX and GNOME</p></td><td ac:local-id="5dbff23aed80"><p local-id="dabe02eb2958">Multi-monitor does not work from the GNOME window manager.</p></td><td ac:local-id="746b1f8a1357"><p local-id="f2f6aad1ed85">Switch to KDE by deleting the GNOME entry in <code>~/.etx_desktop</code> in your home directory.</p></td><td ac:local-id="662c452098c2"><p local-id="389e4af687e5">Red Hat is working on a fix. Not expected in the near future.</p></td></tr><tr ac:local-id="49852de415e6"><td ac:local-id="d857a0c22976"><p local-id="f01e06c137b4">ETX secondary session</p></td><td ac:local-id="eb5343d97248"><p local-id="e55ebd0cf10d">A secondary session on the same VD shows a grey screen.</p></td><td ac:local-id="9726a5edb590"><p local-id="939f62906481">Click <strong>Fix Secondary Session Grey Screen</strong> on the <a href="https://ashavaapi.engsvc.analog.com:5000/">ETX Issue Self Help Page</a>. If the issue persists, contact IT support.</p></td><td ac:local-id="cbd1661752ee"><p local-id="958bf6afa4f6">Known issue. IT is working on a fix.</p></td></tr><tr ac:local-id="b4e245b9692e"><td ac:local-id="344176b3800d"><p local-id="2b194ff214eb">Python 2</p></td><td ac:local-id="9d357c4d7328"><p local-id="35b65bdfaf54">Python 2 scripts are not supported. Red Hat has dropped Python 2.</p></td><td ac:local-id="d2de3cf614c4"><p local-id="afb326eca82a">Port your programs to Python 3.</p></td><td ac:local-id="a3d34f051509"><p local-id="393525176c18">N/A</p></td></tr><tr ac:local-id="a4a96e539152"><td ac:local-id="c584a7ab72a0"><p local-id="098c35b9e639">gvim</p></td><td ac:local-id="965baaee8d31"><p local-id="7e72cee8067b">The clipboard copy option does not work.</p></td><td ac:local-id="2e755c4ae186"><p local-id="2d44e9ce94ff">Use mouse-button copy and paste, or Ctrl+C and Ctrl+V.</p></td><td ac:local-id="9ad25ab50ac1"><p local-id="6e448d155785">N/A</p></td></tr><tr ac:local-id="17d73e045ff4"><td ac:local-id="15595bb4af74"><p local-id="4ae33fde3f1f">CICPI / SOS</p></td><td ac:local-id="289014b83aee"><p local-id="9b5c71c768b0">CICPI/SOS is not supported.</p></td><td ac:local-id="555eba33fcef"><p local-id="f7865c2e3314">To run SOS commands, log in to the CentOS 7 guest machine. Jobs can still run in the RedHat environment. If you must keep using SOSv6, see CICPI/SOS Users.</p></td><td ac:local-id="fd08f15fc4a9"><p local-id="8899febc8518">N/A</p></td></tr><tr ac:local-id="7e9beff30951"><td ac:local-id="b1498f11a72e"><p local-id="4eb22bf4a043"><code>finger</code> command</p></td><td ac:local-id="91d06f4a2795"><p local-id="ca4537121052">The <code>finger</code> command is deprecated.</p></td><td ac:local-id="38cf14d0bbd1"><p local-id="611063213338">Use <code>pinky</code>. Similar commands include <code>who</code>, <code>w</code> and <code>last</code>.</p></td><td ac:local-id="ea4aa15ed500"><p local-id="adb1db7b4a06">N/A</p></td></tr><tr ac:local-id="141882e4e26a"><td ac:local-id="e59082e47446"><p local-id="fe068e6a1ad7"><code>passwd</code> command</p></td><td ac:local-id="441e4f3861df"><p local-id="5ee53e05a3c7">The <code>passwd</code> command does not work in RHEL 8 (known bug).</p></td><td ac:local-id="f5500c6995b0"><p local-id="8fad218c0e2c">Reset your password from a CentOS 7 guest machine. See Reset Your Linux Password above.</p></td><td ac:local-id="3544e04708e9"><p local-id="47b8073f93b3">Known bug</p></td></tr><tr ac:local-id="393718d56790"><td ac:local-id="2ea4a094e092"><p local-id="f653b3f5b36f">cron: command not found</p></td><td ac:local-id="1bc2b9ad5748"><p local-id="0422c94339a8">Environment variables and paths are not set when a script runs through cron.</p></td><td ac:local-id="8b8e15441b9e"><p local-id="b91ea0d0ceff">Add <code>SHELL=/usr/bin/tcsh</code> at the start of the crontab file.</p></td><td ac:local-id="068807373d69"><p local-id="f3bd27db5295">N/A</p></td></tr><tr ac:local-id="eb6b2874e1b7"><td ac:local-id="3dc7a5aa089d"><p local-id="5f9343e1a2a5">vxe module and p4v</p></td><td ac:local-id="0b2a814eb1b4"><p local-id="9c53a935a762">p4v does not load if the vxe module is loaded in the current shell.</p></td><td ac:local-id="e7c84d234990"><p local-id="0bd8d9d59dd9">Open a new terminal to launch p4v.</p></td><td ac:local-id="d81cd9375b99"><p local-id="46860b8636f3">Fix identified, not yet implemented.</p></td></tr><tr ac:local-id="7d8cadcf7157"><td ac:local-id="09c6565985e8"><p local-id="f8b8c0b01f70">VNC / xrandr</p></td><td ac:local-id="80e7eaac8416"><p local-id="8f9636532837">xrandr does not resize the desktop correctly.</p></td><td ac:local-id="02d55a37df0a"><p local-id="a42710899913">Run <code>plasmashell --replace &amp;</code> after xrandr. Ignore the warnings.</p></td><td ac:local-id="911929bd1712"><p local-id="48b1f5af53ab">IT recommends using ETX.</p></td></tr><tr ac:local-id="841e501a876e"><td ac:local-id="b0cf084bf888"><p local-id="75b4538f98a4">Adice and co-simulations that rely on Adice</p></td><td ac:local-id="1177185ce552"><p local-id="e705cdfc1e1d">The Lintel64 version of Adice and its models are not compatible with RHEL 8.</p></td><td ac:local-id="2d16fb3e870d"><ul local-id="ee00fa88a6d7"><li local-id="620c5da5cfe4"><p local-id="b07bfcab3f33">Use the <strong>Lin2</strong> version. On RHEL 8 the default is Lin2, so you do not need to add <code>-lin2</code>.</p></li><li local-id="6473ddbcb466"><p local-id="604b4f134972">For safety_adice, use or switch to the <code>fs-18</code> version (Lin2 is the default). For <code>fs-17</code> or older, add <code>-lin2</code> on RHEL 8 machines.</p></li><li local-id="c26d71158e18"><p local-id="e3c45c644400">For Adsim, add <code>EXTRA_ADICE_OPTIONS : -lin2</code> to your <code>sim.setup</code>.</p></li></ul></td><td ac:local-id="d3c5442ecdfd"><p local-id="fa3cb40b4c90">N/A</p></td></tr><tr ac:local-id="ecfdbed1dbfd"><td ac:local-id="eeafb4ad7346"><p local-id="a74bfd89b7c3">Adice and GNOME terminals</p></td><td ac:local-id="9eb46b7f4404"><p local-id="0281cb4f77b2">Datserv fails to launch from GNOME terminals, so Adice/R10 cannot be used.</p></td><td ac:local-id="fe92fcc6fec0"><p local-id="022442d78907">Close existing sessions and launch Adice/R10 again. fs-18 might not include these fixes. The Adice team will release a new safety_adice version with the latest RHEL 8 fixes.</p></td><td ac:local-id="89a5f39eb225"><p local-id="91d09d2ff26c">Fixed for standard Adice.</p></td></tr><tr ac:local-id="c3f3b106a177"><td ac:local-id="59994af84cbc"><p local-id="183fdc5525a9">Calibre</p></td><td ac:local-id="9e78d5da5cda"><p local-id="17ad964f4aa7">Only a selection of Calibre modules is available on RHEL 8.</p></td><td ac:local-id="d3cb4eabe844"><p local-id="73cb0b96ab71">Older versions, or versions with known issues, are not available. Upgrade to a newer or the default version. This includes FuSa projects. <code>calibre/adi/2023.4_49</code> is the default.</p></td><td ac:local-id="13bb8d73d760"><p local-id="007e52e74dda">N/A</p></td></tr><tr ac:local-id="47d2acd92523"><td ac:local-id="15f68b4b5458"><p local-id="0aaa81a84fe4">QuERC</p></td><td ac:local-id="f659e2822075"><p local-id="1ee22239e492">QuERC fails with a Python 2 error.</p></td><td ac:local-id="c1d0a6495f56"><p local-id="a80f0854c545">The runset file was created on CentOS 7. Re-save the runset file and try again.</p></td><td ac:local-id="5a05c660ee7e"><p local-id="379d62df0fea">N/A</p></td></tr><tr ac:local-id="c5ecced5c215"><td ac:local-id="4714119533eb"><p local-id="9dfcdedd34ac">ADE</p></td><td ac:local-id="09de381fb5d8"><p local-id="554871a8b43e">Simulation behaves oddly: the log says finished but ADE still says simulating; plotting is very slow; the log says mismatch finished but ADE shows a Sim Error; jobs stay pending and are not submitted.</p></td><td ac:local-id="b28ec1e81f80"><ol local-id="ea7baf550218" start="1"><li local-id="e003e1f121f4"><p local-id="55a5a19d65fa">Check your VDI RAM with <code>free -h</code>. If it is about 15 GB, it is too low to run Virtuoso/ADE. To increase it: close ADE and Virtuoso, terminate ETX, open <a href="https://autovm.eng.analog.com/">AutoVM</a>, go to the <strong>Specifications</strong> tab, set RAM to 48 GB, then reboot from the <strong>Status</strong> tab. Launch ETX and start Virtuoso. If you do not have permission on AutoVM, file a ticket with IT.</p></li><li local-id="b43976c8ded5"><p local-id="13657128cfbc">If more RAM does not help, switch the Job Control Mode from the default LSCS to ICRP, especially with Virtuoso 6.18.</p></li><li local-id="37d8c652e6c0"><p local-id="1a0ff33d7e97">In general, LSCS is recommended for Virtuoso 23 and ICRP for Virtuoso 6.18.</p></li></ol></td><td ac:local-id="e9d6c0ff5950"><p local-id="e15dbd57b9a7">N/A</p></td></tr><tr ac:local-id="78d6710f03b4"><td ac:local-id="764e782692aa"><p local-id="e9aa134ea5fa">Dolphin file manager</p></td><td ac:local-id="2ed57402f9d4"><p local-id="9ab3fbffb04b">File system not responding pop-ups. Dolphin tries to mount all network paths when you browse <code>/proj</code>, <code>/nobackup</code>, <code>/home</code> or <code>/proj_nobackup</code>, and caches data from subdirectories.</p></td><td ac:local-id="713b9281069c"><p local-id="0ec0aa4d6749">Use another file manager that is default with KDE or GNOME.</p></td><td ac:local-id="e5e48f406cd9"><p local-id="22ff9f8b8a58">No fix found yet.</p></td></tr></tbody></table>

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

<table ac:local-id="f65a3958c67c" data-layout="default"><tbody><tr ac:local-id="deee11e527e0"><th ac:local-id="91100f3fe90a"><p local-id="177405300da6">Icon</p></th><th ac:local-id="31b9fe42af72"><p local-id="f102c7a20936">Function</p></th></tr><tr ac:local-id="c606200cc4e7"><td ac:local-id="df236aced3b9"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_message-60x65.png"/><p local-id="9e1aac95f914">Messages</p></td><td ac:local-id="a9703db711c3"><p local-id="1825cf5b7710">ETX administrators can send messages to individual users or groups about server maintenance or other system information. After you sign in, click the <strong>Messages</strong> icon to view them. To delete one message, hover over it and click <strong>Delete this message</strong>. To delete all read messages, click <strong>Delete all read messages</strong>.</p></td></tr><tr ac:local-id="00225fadd7f4"><td ac:local-id="acecd01ed6f2"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_settings-65x63.png"/><p local-id="b6282f5d4ac5">User settings</p></td><td ac:local-id="d9e8915efd82"><p local-id="7e3ca586abf9">Set up your user settings before you work with the dashboard. They also show read-only information: your name and email address come from the LDAP server and cannot be changed.</p></td></tr><tr ac:local-id="bcda1b79c4bd"><td ac:local-id="3f6f44e119c9"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_sign-out-53x51.png"/><p local-id="29dd22eff931">Sign out</p></td><td ac:local-id="858a68f19ac1"><p local-id="6dce827399b5">Signing out does not affect any running or suspended session. If you sign out of the dashboard or close your browser, you can continue working in the session later. Sign in to the dashboard again only to launch other sessions, manage profiles, or resume a previous session. If you close the dashboard while working in a session, you can start it again from the ETX menu.</p></td></tr></tbody></table>

### Search and sort

- **Search:** enter the full or partial name of a session or profile in the **Search** box (top-right corner) and click **Search for sessions and profiles**. Active, suspended and shared sessions and profiles are searched by name.

  ![](https://analog.atlassian.net/wiki/download/attachments/109849119/etx_search-244x32.png)
- **Sort:** thumbnails are sorted by date in ascending order by default. Use the sorting icons on the left of the search toolbar to sort the thumbnails in all panels. Click the same icon again to reverse the order.

  ![](https://analog.atlassian.net/wiki/download/attachments/109849119/etx_sort.png)

### Expanding and collapsing panels

Use the icons at the top of each session or profile panel to expand or collapse it.

<span id="icon"></span><span id="function"></span>

<table ac:local-id="b7338726e553" data-layout="default"><tbody><tr ac:local-id="765264aae1b7"><th ac:local-id="092e431300e0"><p local-id="83a0fbf6bd1b">Icon</p></th><th ac:local-id="8c93789c2ef8"><p local-id="2f358b88471a">Function</p></th></tr><tr ac:local-id="e905c03256d1"><td ac:local-id="1fa071e0f3da"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_play-45x44.png"/></td><td ac:local-id="aa3a89aa6f29"><p local-id="b352e2400ede">Shows the contents of a collapsed panel.</p></td></tr><tr ac:local-id="6b83cb3d0da9"><td ac:local-id="4ab50c7212ff"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_unplay-45x47.png"/></td><td ac:local-id="371597e14d0c"><p local-id="9600ba27b57b">Hides the contents of an expanded panel.</p></td></tr><tr ac:local-id="9457059bb389"><td ac:local-id="ed5b66b047a4"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_num-53x45.png"/></td><td ac:local-id="f8beed4e7552"><p local-id="940dba868709">Shows the number of items in a collapsed panel. You can also click it to show the panel contents.</p></td></tr><tr ac:local-id="0d6936f691b1"><td ac:local-id="58c1f2f6dc16"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_fav-48x44.png"/></td><td ac:local-id="31c80c760c31"><p local-id="bba7990c8cd8">Shows only favorite profiles. Available only when the <strong>Profiles</strong> panel is expanded.</p></td></tr><tr ac:local-id="577bc966ac8a"><td ac:local-id="f0bb560e680d"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_fave-55x50.png"/></td><td ac:local-id="b181f619e1e9"><p local-id="e6bff7e9e69c">Shows all profiles. Available only when the <strong>Profiles</strong> panel is expanded.</p></td></tr></tbody></table>

### Profile types

System administrators configured three profiles so you can connect to your machines easily.

![](https://analog.atlassian.net/wiki/download/attachments/109849119/etx_profile.png.png)<span id="profile"></span><span id="what-it-does"></span>

<table ac:local-id="0eac6381264e" data-layout="default"><tbody><tr ac:local-id="9844ecac1532"><th ac:local-id="64336382e99a"><p local-id="13ea70e1b038">Profile</p></th><th ac:local-id="32382087f20e"><p local-id="f623691e3a36">What it does</p></th></tr><tr ac:local-id="520120ca87d9"><td ac:local-id="b255e5faa149"><p local-id="261eed5fbc5d">Guest</p></td><td ac:local-id="2a8ed751fa27"><p local-id="da1cf77287d8">Connects you to the ETX broker site's guest machine in window mode.</p></td></tr><tr ac:local-id="ba1162bd9c09"><td ac:local-id="5f5537787cb0"><p local-id="d4b2708b8236">Multi-Monitor</p></td><td ac:local-id="a8b41f3e06e9"><p local-id="e1e2cd5ba69d">Connects you to your VDI in multi-monitor mode. Your Windows and Linux window managers are interwoven, so you can use up to 3 monitors and maximize a Linux window on one monitor while using the others for Windows or Linux.</p></td></tr><tr ac:local-id="2708e3239c7b"><td ac:local-id="10f6661462e5"><p local-id="7b261ac49f7e">Window Mode</p></td><td ac:local-id="afe16fe0a59e"><p local-id="a6c4bb30bcc9">Connects you to your VDI in a standard window.</p></td></tr></tbody></table>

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

<table ac:local-id="b8a1b66e86d3" data-layout="default"><tbody><tr ac:local-id="32cfb2fef022"><th ac:local-id="09e1866dae49"><p local-id="24799ec09f3b">Icon</p></th><th ac:local-id="f154dc03ad35"><p local-id="8587b81ea830">Action</p></th><th ac:local-id="7f8b89dc9e5e"><p local-id="a89436744437">What it does</p></th></tr><tr ac:local-id="ef106e3363fa"><td ac:local-id="2fa91ef3a5ae"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_favee-45x83.png"/></td><td ac:local-id="6c9ed68d65cf"><p local-id="87229257b1f9">Favorite</p></td><td ac:local-id="393eec247406"><p local-id="2f4f8f084db9">Marks or unmarks the profile as a favorite.</p></td></tr><tr ac:local-id="617482053946"><td ac:local-id="df030198bcf6"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_play-44x43.png"/></td><td ac:local-id="f6521ac341ee"><p local-id="27dabd0899f2">Launch</p></td><td ac:local-id="a0d720cfd1bf"><p local-id="288c5380c657">Uses the profile to launch a session.</p></td></tr><tr ac:local-id="1de13fedc3dc"><td ac:local-id="62977ab8f760"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_sett.png"/></td><td ac:local-id="16f597b5055b"><p local-id="c12c529c9af9">Details</p></td><td ac:local-id="2d94bc22b0a6"><p local-id="6413821a2133">Opens the profile configuration dialog. You can edit the settings only for profiles you created.</p></td></tr><tr ac:local-id="1ad487280adc"><td ac:local-id="e9ebfa72b470"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_dupli-48x47.png"/></td><td ac:local-id="63c09feedd3a"><p local-id="6522fe5e5332">Duplicate</p></td><td ac:local-id="1f59bc219083"><p local-id="979db666505a">Creates a new profile from one you created or from a global profile.</p></td></tr><tr ac:local-id="f252392be2f0"><td ac:local-id="7c79dffca496"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_shortcut-44x40.png"/></td><td ac:local-id="c314d07003ff"><p local-id="f11e95452718">Shortcut</p></td><td ac:local-id="c72a838924ad"><p local-id="0b9369b3ae48">Creates a shortcut to the profile in any location on your computer, such as the desktop. The shortcut starts a new session; it does not resume a suspended one.</p></td></tr><tr ac:local-id="31251d1450ce"><td ac:local-id="7357af51778e"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_delete-49x42.png"/></td><td ac:local-id="2d3986986217"><p local-id="46e949f8a217">Delete</p></td><td ac:local-id="4ae9239a5a03"><p local-id="11be4554cce0">Deletes the profile. You can delete only profiles you created.</p></td></tr></tbody></table>

### Action icons for sessions

Hover over a session thumbnail to see its action icons.

<span id="panel"></span><span id="icon"></span><span id="action"></span><span id="what-it-does"></span>

<table ac:local-id="3fcebfd3bd75" data-layout="default"><tbody><tr ac:local-id="c21c888a17ab"><th ac:local-id="2f809bd545bc"><p local-id="f363eb58bd8a">Panel</p></th><th ac:local-id="8815f376b467"><p local-id="7528b6e738f8">Icon</p></th><th ac:local-id="fe5f76b9540b"><p local-id="65b356d6fe3c">Action</p></th><th ac:local-id="430c446bf30a"><p local-id="8abc5bbe512e">What it does</p></th></tr><tr ac:local-id="a50563e093e7"><td ac:local-id="d54b22b82585"><p local-id="abd9b57f9f3e">Active</p></td><td ac:local-id="40bc2211e505"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_transfer-40x41.png"/></td><td ac:local-id="140076df7064"><p local-id="756e14aabd79">Transfer</p></td><td ac:local-id="6afd9f55fbac"><p local-id="7d3e0541daeb">Transfers the active session to your local computer.</p></td></tr><tr ac:local-id="10de816e82a0"><td ac:local-id="83e08825983d"><p local-id="1ae3b597bd12">Active</p></td><td ac:local-id="a695a9985fb1"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_info-39x39.png"/></td><td ac:local-id="4c136fe5deb9"><p local-id="fc5d63bb8c83">Details</p></td><td ac:local-id="0a6d935f6efe"><p local-id="367019d3dc9b">Shows when you started the session and when the thumbnail was last refreshed.</p></td></tr><tr ac:local-id="e198e68182fc"><td ac:local-id="c7d469d1bbcd"><p local-id="b136dc63df83">Active</p></td><td ac:local-id="d234c7432e5e"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_share-41x38.png"/></td><td ac:local-id="70cbbbc445fb"><p local-id="01cf5649353b">Share</p></td><td ac:local-id="c31ad0a65644"><p local-id="0063d5e326e3">Shares the session with one or more users. A share icon then appears on the thumbnail.</p><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_shared.png"/></td></tr><tr ac:local-id="3c074b6de4a0"><td ac:local-id="4e95e82e0ae9"><p local-id="6d9d1b253f58">Active</p></td><td ac:local-id="e75f916b8cbb"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_suspend-39x38.png"/></td><td ac:local-id="164db76fd19d"><p local-id="620c3ddbd807">Suspend</p></td><td ac:local-id="a420692ad022"><p local-id="50fd968ff096">Suspends the session.</p></td></tr><tr ac:local-id="f11bf959ed49"><td ac:local-id="f3b1a0c9287a"><p local-id="260fea906494">Active</p></td><td ac:local-id="5f81f401995a"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_terminate.png"/></td><td ac:local-id="8d7fd4043ca9"><p local-id="716eb0b18d9f">Terminate</p></td><td ac:local-id="cae54a66e33b"><p local-id="f46606208b94">Terminates the session.</p></td></tr><tr ac:local-id="4ca68645a12c"><td ac:local-id="4e4ca6268488"><p local-id="9949953ee2f4">Suspended</p></td><td ac:local-id="ec5af0600176"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_resume-40x41.png"/></td><td ac:local-id="edcb1f82deae"><p local-id="94e7e148e2e4">Resume</p></td><td ac:local-id="1cdae6e46e2e"><p local-id="2aa9c08b819c">Resumes the session.</p></td></tr><tr ac:local-id="cbf0936b5bfa"><td ac:local-id="787ebd3020dd"><p local-id="764aaf364c0e">Suspended</p></td><td ac:local-id="6eea660170f3"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_info-39x39.png"/></td><td ac:local-id="84fd15dedd18"><p local-id="0373f65b9649">Details</p></td><td ac:local-id="30995f645c2a"><p local-id="0d57b00086ae">Shows when the session was suspended and when the thumbnail was last refreshed.</p></td></tr><tr ac:local-id="5248ea5e7548"><td ac:local-id="d085ddeee7b8"><p local-id="896b66be613b">Suspended</p></td><td ac:local-id="7d3b71d5c94d"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_terminate.png"/></td><td ac:local-id="c7a0b2369737"><p local-id="cba7fd1ec6f3">Terminate</p></td><td ac:local-id="9c479267fce1"><p local-id="3f382c6757b1">Terminates the session.</p></td></tr><tr ac:local-id="cc6196252f73"><td ac:local-id="876bf59f0a4e"><p local-id="7192ba3cc37e">Shared</p></td><td ac:local-id="f18a3f107027"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_resume-30x31.png"/></td><td ac:local-id="b8243ea8a705"><p local-id="bc955426cf31">Join</p></td><td ac:local-id="fa08021799c8"><p local-id="94e7d605a771">Joins the shared session.</p></td></tr><tr ac:local-id="cbc6fc4e19b1"><td ac:local-id="b74303e7bb36"><p local-id="ebfff065829e">Shared</p></td><td ac:local-id="37e856ba899a"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_info-29x29.png"/></td><td ac:local-id="8d4c8408ecb8"><p local-id="0e32278c4f2e">Details</p></td><td ac:local-id="8becfd87a36d"><p local-id="94ea6f4c4f7d">Opens Share Manager, which shows participants and their status (Invited, Joined, Departed).</p></td></tr><tr ac:local-id="772d9c6e518c"><td ac:local-id="70e0afbec5f4"><p local-id="b587e7d34358">Shared</p></td><td ac:local-id="23b1b5b2538b"><img src="https://analog.atlassian.net/wiki/download/attachments/109849119/etx_leave-27x26.png"/></td><td ac:local-id="f7d03cf1fe55"><p local-id="e9d8c3facece">Leave</p></td><td ac:local-id="a49da17c49c9"><p local-id="b655b0b83502">Leaves the shared session.</p></td></tr></tbody></table>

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

More ETX FAQs are available at [cad.analog.com/etx-faqs](https://cad.analog.com/etx-faqs).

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

![](https://analog.atlassian.net/wiki/download/attachments/109849119/alternatekeyboardmapping-380x291.png)

At some locations the primary keyboard mapping is the regional language, and an alternate mapping is usually available. Hover over the session in the Windows taskbar, right-click the thumbnail, choose **Input**, then **Switch to Alternate Keyboard** or **Switch to Primary Keyboard**.

## Support

- **Linux OS or tools issues:** submit a ticket through [GetIT](https://getit.corpnt.analog.com/sc/app.aspx?app=home) and select **Engineering Linux Support**.
- **CAD tool issues:** open a ticket through the [Engineering Enablement Help Center](https://jira.analog.com/servicedesk/customer/portal/15/user/login?destination=portal%2F15).
<span id="audience"></span><span id="user"></span>

<table ac:local-id="e7765d86da30" data-layout="default"><tbody><tr ac:local-id="48f83fbf5602"><th ac:local-id="e6c97b215792"><p local-id="27cd80801ca6"><strong>Audience</strong></p></th><td ac:local-id="9e95042e3094"><p local-id="a13480ba8e5c">User</p></td></tr><tr ac:local-id="596e00b6ef09"><th ac:local-id="b363d2e0cf45"><p local-id="83df7bef6388"><strong>Document Type</strong></p></th><td ac:local-id="20e658e724f6"><p local-id="eddb1590c593">FAQ and troubleshooting guide</p></td></tr><tr ac:local-id="005df48b60ae"><th ac:local-id="6813ebcc12e5"><p local-id="80bd78e387c7"><strong>Related tool or process</strong></p></th><td ac:local-id="01d674ec3af2"><p local-id="2c11ec34a63b">ETX, VDI, RHEL 8</p></td></tr><tr ac:local-id="811e8149e2b8"><th ac:local-id="d3e8a5324c8b"><p local-id="4e7a8961da3c"><strong>Author</strong></p></th><td ac:local-id="0cbcd8b4a625"><p local-id="fd901f1b52e1">Praveen Futado</p></td></tr><tr ac:local-id="d083c7b383b9"><th ac:local-id="9be3bfdd9f9e"><p local-id="6d661ef3fe43"><strong>Owner</strong></p></th><td ac:local-id="f67df544514c"><p local-id="ab28dbcbdb30">Praveen Futado</p></td></tr></tbody></table>

**On this page**
