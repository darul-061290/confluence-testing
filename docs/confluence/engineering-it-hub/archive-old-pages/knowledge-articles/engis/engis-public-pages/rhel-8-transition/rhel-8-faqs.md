# RHEL 8 FAQs

**Original:** <https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337018910/RHEL+8+FAQs>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1139676086 |
| Space | ENGIS |
| Created | 2024-07-17T04:29:37.885-04:00 |
| Created by | Sajan Varier |
| Last updated | 2025-05-09T12:31:22.358-04:00 |
| Last updated by | Daniel Liu |
| Version | 78 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

- OS Version :  RedHat 8.8. Present OS on VD/CFL's are Cent OS 7.9

*Reason: CentOS 7 is now end of life, and many of ADI’s EDA vendors will not support it moving forward. To support the latest EDA tools and flows, all compute systems currently running CentOS 7 will be upgraded to Red Hat Enterprise Linux 8 (RHEL8)*

- Perl :  OS default 5.24 (Other versions available through module load: 5.22, 5.38.2)
- Python :
  - Python 2 is end of support from 2020, This version will not be available in RedHat 8
  - Python 3 OS default 3.12.2 (Modules available: 3.6.2, 3.7.3, 3.9.19, 3.12.2)
- Binaries
  - 64 bit is the default / recommended version for binaries for future supportability.
  - While 32 bit is supported in RH8, we do not encourage as future OS versions will be supporting only 64 bit binaries. If you have complied any application in 32 bit, it is recommended to recompile them in RH8 OS in 64bit version
- CAD tools
  - Recent, and commonly used CAD tools are available in RH8. Please verify using *module avail <tool\_name>* to see available versions

In case you want to migrate your VDI ahead of the scheduled date, please use the Upgrade option from from [AutoVM](https://autovm.eng.analog.com/) Portal

(All VD's will be migrated by IT during the cut over date)

We are targeting the upgrades between 1st November 29th December, 2024. Please refer to [RHEL8 Migration Schedule - IT Communication](https://analog.atlassian.net/wiki/display/ENGIS/RHEL8+Migration+Schedule+-+IT+Communication) for global deplyment schedule

A site-wise communication will be sent ahead of each site migration.

| Tool | Description | Workaround/Solution | Status |
| --- | --- | --- | --- |
| ETX and Gnome | Multi Monitor is not working from GNOME Window Manager: Multi-monitor is not supported in Gnome 2 | Please switch to KDE, by deleting GNOME entry in ~/.etx\_desktop file in your home directory | Red Hat working on a fix. Not likely to be ready in the near future. |
| ETX Secondary session | Secondary session on same VD shows grey screen | Click "Fix Secondary Session Grey Screen" from [ETX Issue Self Help Page](https://ashavaapi.engsvc.analog.com:5000/)  If issue persists, please contact IT support . | Known issue, IT is working on identifying fix |
| Python 2 | Python 2 scripts are not supported: Python 2 is end of life since 2020. Red Hat have dropped support for Python 2 | Please port your programs to python 3 | NA |
| gvim | Clipboard copy option does not work | Use other copy-paste options like using mouse button copy-paste or keyboard Ctrl-C-Ctrl-V | NA |
| CICPI/SOS | CICPI/SOS is NOT supported | If you need to run SOS commands, please log in to CentOS7 guest machine. Only running the SOS commands are not supported, you be able to run jobs in RedHat environment.  If you absolutely need to continue using SOSv6, please read the following documentation: [CICPI/SOS Users - Engineering Infrastructure - ADI Confluence](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337018903) | NA |
| *finger* command | The finger command has been deprecated | Please use *pinky* instead. Similar commands, include *who*, *w*, and *last* | NA |
| *passwd* command | The passwd command does not work in RHEL8 | Please change your Linux password from <https://getcad.eng.analog.com/> | IT is working on fix |
| cron jobs | Upgrade will erase the cron jobs created on your VD. You will need to reinstate the cron after the upgrade | Follow below steps to backup **before** the site upgrade:   - Type crontab -l > /home/<username>/crontab.out (writes the output of your crontab to a file) - After the upgrade run "crontab /home/<username>/crontab.out " to reinstate cron   Or, **After** a site upgrade:   - A backup of the cron for each CentOS VD is available at /cad/local/admin/centos7\_cronjobs. Extract the file related to your user ID and reinstate cron using crontab <file\_name> syntax. |  |
| cron - command not found error | Environment variables and paths are not set  when a script is run through cron. | Place SHELL=/usr/bin/tcsh in beginning of crontab file. | NA |
| vxe module breaks p4v | p4v will not load if the vxe module is loaded into the current shell environment | Please open a new terminal to launch p4v | Fix identified, not implemented yet. November 16th |
| VNC/xrandr | xrandr does not resize the desktop correctly | Please run ***plasmashell --replace &***  after running xrandr. Ignore the warnings. | IT recommends using ETX. |
| Adice and cosims which rely on Adice | Lintel64 is not supported on RHEL8. | There are two versions of Adice: Lintel64 and Lin2. The difference is the compiler tool chain used to compile Adice and the .am models.  The Lintel64 version and models are not compatible with RHEL8. Please use Lin2.  On RHEL8, the default is lin2 Adice (No need to add -lin2). If one is using safety\_adice versions, it’s recommended to use/switch to “fs-18”version (lin2 Adice is default). If it’s an older safety\_adice (fs-17 or older) in project setup, then one needs to add “-lin2” for RHEL-8 machines.  The Adice team updated amc last September. It now compiles both versions of the model in preparation for RHEL8. When you switch to RHEL8, your models might be OK if you’ve recompiled in the last two months  It you’re using Adsim: add the following to your sim.setup: EXTRA\_ADICE\_OPTIONS   : -lin2  Further info:  [Compiling a custom Verilog-A model for Adice Simulation](https://jira.analog.com/servicedesk/customer/kb/view/230219711?applicationId=c5227376-469c-3692-a705-b5a569e0da1b&portalId=15&pageNumber=1&resultNumber=1&q=RHEL8&q_time=1732828712530)  RHEL8, Adice Simulations and lin2 *(source page: RHEL8, Adice Simulations and lin2)* | NA |
| Adice and Gnome Terminals | “Datserv” is failing to launch from Gnome terminals. Users are unable to use Adice/R10. | Adice/R10 developers made some updates for fixing issues seen with Datserv/R10 on RHEL-8 machines. If you experience this issue please close existing sessions, launch Adice/R10/F10.  fs-18 might not capture these fixes. The Adice team will be releasing a new safety\_adice version to capture latest fixes for dealing with RHEL8 problems. | Fixed for standard Adice. |
| Calibre | Only a selection of Calibre modules are available on RHEL8 compared to CentOS7. | Older versions, or versions which have known issues, have not been made available in the RHEL8 environment. Please upgrade to a newer version of Calibre, or the default version of Calibre. This includes FuSa projects.  calibre/adi/2023.4\_49 is the default version on both CentOS7 and RHEL8. | NA |
| QuERC | QuERC fails with a Python 2 error. Example:  *[attachment not copied: image-2024-12-9\_11-28-4.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337018910/image-2024-12-9_11-28-4.png) | The runset file was created using Centos7. Please re-save your runset file and try again. | NA |
| ADE | Simulation may have some weird behaviors:   - Simulation log says finished, but ADE GUI still says simulating - Simulation finished, but plotting is very slow - mismatch finished in log file, but ADE GUI says Sim Error - Job keeps pending and isn't submitted into RS | 1. Check what is the RAM of your VDI using free -h command. If it is 15G+, it is too low to run Virtuoso/ADE. Follow the steps below to increase it:    1. Close ADE and Virtuoso    2. Terminate ETX    3. Go to <https://autovm.eng.analog.com/> , switch to Specifications tab and increase RAM to 48G. Then come back to Status tab to reboot it.       1. If You don't have permission on autovm, file a ticket against IT.    4. Launch ETX and start virtuoso 2. If increasing RAM doesn't help, try to switch the Job Control Mode from the default LSCS to ICRP. Especially when Virtuoso618 is used.     *[attachment not copied: image-2025-1-10\_16-9-42.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337018910/image-2025-1-10_16-9-42.png)    3. In general, LSCS is recommended for Virtuoso23 and ICRP is recommended for ICRP. |  |
| Dolphin file manager and File system not responding error pop-ups | Dolphin file manager tries to mount all network paths if someone browses at  /proj, /nobackup, /home, /proj\_nobackup level and caches data by browsing through subdirectories. This issue existed in CentOS7 as well though the pop-up was not occurring. | Use any other file manager that is default with KDE/GNOME | Currently solution / fix could not be found. |

---

RedHat 8 will continue to provide both KDE and GNOME environment as in CentOS 7.

Notes:

- GNOME won't support Multimonitor in RHEL8. If you are a Gnome user in CentOs 7, and you need to use multi monitor, you should switch to KDE. (Remove GNOME entry from .etxdesktop from your home directory, terminate present your ETX session and restart)
- MATE and FVWM are not supported. (If it is mentioned in your ~/.etxdesktop , MATE is mapped to GNOME and FVWM is mapped to KDE)

By default, open applications use Icons-Only Task Manager - you can use other alternatives via Right-Click on Task Bar → Show Alternatives → Task Manager

*[attachment not copied: image-2024-11-25\_21-2-15.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337018910/image-2024-11-25_21-2-15.png)

This could be due to newer version of OS and KDE. You may have to recreate the profiles. Folow following steps

- Rename ~/.kde to .kde\_centos , logout and relogin
- If issue persists rename ~/.config ~/.config.centos  , logout and relogin (this will make all settings to default)

Note: You will have to do customization again. If issue persists, submit support ticket

Log in to your VD or guest VD from your laptop using power shell and rename the set up files

Option 1:

- Click "Fix All Session Grey Screen" from [ETX Issue Self Help Page](https://ashavaapi.engsvc.analog.com:5000/)

Option 2:

- On your Windows PC, search  'powershell" and run
- On the power shell terminal, do ssh <uid>-lx01.<domain>.analog.com -l <uid>, log in using your linux password and DUO MFA
  - eg. ssh svarier-lx01.engus1.analog.com -l svarier
- Rename ~/.etxdesktop if it has entries like MATE
- mv ~/.kde to .kde\_centos
- mv ~/.config ~/.config.centos (this will make font settings to default)
- Retry connect to your VD from ETX portal

*If issue persists, contact IT Support*

- Terminate your current ETX session.
- On your Windows PC, open the Start menu and search for and open "powershell"
- In the powershell terminal:
  - ssh <uid>-lx01.<domain>.[analog.com](http://analog.com) -l <uid>  
    eg. ssh [svarier-lx01.engus1.analog.com](http://svarier-lx01.engus1.analog.com) -l svarier
  - log in using your linux password and DUO MFA
  - rm -rf ~/.cache/\*
- Relaunch ETX

*If issue persists, contact IT Support*

- Terminate your current ETX session.
- On your Windows PC, open the Start menu and search for and open "powershell"
- In the powershell terminal:
  - ssh <uid>-lx01.<domain>.[analog.com](http://analog.com/ "http://analog.com/") -l <uid>  
    eg. ssh [svarier-lx01.engus1.analog.com](http://svarier-lx01.engus1.analog.com/ "http://svarier-lx01.engus1.analog.com/") -l svarier
  - log in using your linux password and DUO MFA
  - cd ~
  - mv .cache .cache\_centos7
  - mv .config .config\_centos7
  - mv .local .local\_centos7
  - mv .kde .kde\_centos7
  - mv .gstreamer-0.10 .gstreamer-0.10\_centos7
  - mv .gtkrc-2.0 .gtkrc-2.0\_centos7
  - mv .gtkrc-2.0-kde4 .gtkrc-2.0-kde4\_centos7
- Relaunch ETX

*If issue persists, contact IT Support*

The process baloo\_file is for file indexing that can help speed up file searches in File manager GUI. If this is taking high VDI memory, turn off the indexing feature for file search settings.

From Application Launcher on the KDE task bar → search "System Settings " → On system settings, search "File Search" → On File Search setting de-select "Also Index File Content" option

Most of the issues are due to the window manager settings for previous OS. Please rename ~/.kde, ~/.cache and ~/.config file. Save all your work, terminate your session (you can do this from ETX portal) and start a fresh session

---

EE follows the guidelines recorded in [CAD Tool Installation and Removal Guidelines](https://analog.atlassian.net/wiki/display/EEFUSA/CAD+Tool+Installation+and+Removal+Guidelines) to manage releasing, updating the default version, archival, and deletion of software used or potentially used in functional safety developments.

The RHEL8 upgrade falls into Class #2. The requirement for EE is to document the test plan and process on how EE gained confidence in RH8 as a suitable OS. This is recorded through this RHEL8 Transition Confluence page.  
Each tool and flow has been tested with RHEL8 by the EE/IT tool or flow owner and is recorded here <https://analog.atlassian.net/wiki/display/ENGIS/RHEL8+Software+Testing>

Some tools, or tool versions, cannot be made available on RHEL8. In these cases you will have to update to a different tool, or a supported version of the tool, or use the CentOS7 Legacy environment: [Access to CentOS 7](https://analog.atlassian.net/wiki/display/ENGIS/Access+to+CentOS+7).

Any change in tool versions will need to be "qualified" by the project team. What this entails will be tool-dependent but it could be as simple as rerunning an analysis and showing that the results are compatible with the older release. The key is that you do some level of "acceptance" testing for any new tool version and document the reason for the change.

Note. The majority of tools which EE provides are not FS-qualified. Adice, Adice's related tools, and Virtuoso are the exceptions to this.

We have deployed latest CAD and IT/System modules. If there is a need for any specific older version of a tool, please submit a ticket.

Please note that all older versions are not supported in new Operating System. IT/EE team will assess feasibility of installing those tools. For older versions that are not compatible/ used sparingly, you may use CentOS7 guest ETX

Hyper Scheduler, the next generation RS is supported on both RedHat 8 and CentOS 7. It is NOT supported on operating systems older than CentOS7 like RedHat 6.8

---

You can start a CentOS 7 guest VDI from the ETX browser (see [Accessing CentOS 7 Systems](https://analog.atlassian.net/wiki/display/ENGIS/Access+to+CentOS+7) ) . A limited guest VDI's are available for such requirements. Please plan to recompile any applications that will be needed in future to ensure supportability  
A limited set of CFL's will be available for batch jobs as well in a separate RS centos7 cluster. To run interactive/RS batch jobs, you need to log-in to a centOS guest machine.

*(Note: CentOS7 cluster set up is not available in Wilmington/adsdesign and AWS (engawsap1/engawsus1) SDC's*

RedHat 5 and RedHat 6.8 guest VDI's can be started from the ETX window. These are end of support from RedHat and support will be on best effort basis.

---

For any queries related to the RedHat 8 upgrade project like schedule, project-specific dependencies, FuSa , tape-out impact etc., please submit your query to the project team at : [EE Helpdesk RHEL8 ticket queries](https://jira.analog.com/servicedesk/customer/portal/15/create/1264)

After the site migration,

- For any Linux OS/tools related issues, submit GetIT ticket (<https://getit.corpnt.analog.com/sc/app.aspx?app=home>) and select Engineering Linux Support
- For issues related to CAD tools, open a ticket through the [Engineering Enablement Help Center](https://jira.analog.com/servicedesk/customer/portal/15/user/login?destination=portal%2F15)
