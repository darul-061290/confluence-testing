# KDE/ETX Display Issues

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337019039/KDE+ETX+Display+Issues](kde-etx-display-is.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1536566547 |
| Space | ENGIS |
| Created | 2025-09-23T02:30:56.963-04:00 |
| Created by | Sajan Varier |
| Last updated | 2025-12-16T08:59:12.098-05:00 |
| Last updated by | Sajan Varier |
| Version | 18 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

This page is to track various issues reported by different engineers , look for common patterns and explore solutions

Major problem areas based on various issues reported.

<span id="sl"></span><span id="problem-area"></span><span id="typical-issues"></span><span id="fix-work-arounds"></span>

|  |  |  |  |
| --- | --- | --- | --- |
| SL | Problem Area | Typical Issues | Fix / work arounds |
|  | ETX Setting | - Display scaling - Docking/ multi-monitor switching | - Scaling : Check option is set to native   Advanced ETX Settings → Window Mode → Window options → Default to  Native This has helped to solve some of issues reported   - Dock/Undock with multi-monitor enabled  : Dock/Undock changes an active windows environment from multi to single monitor , this is a limitation and hence all issues need not get fixed. |
| 2 | KDE Window Manager | various issues related font , taskbar, mouse pointer etc.  Mostly caused by legacy settings in home dir carried over from C7 | KDE Clean up  Large  number of issues are caused by various dot files in the home directory from pre-RedHat 8 period and does not work well with new OD & KDE version. Resetting entire setting should address most of the issue.  To do this, go to  <https://ashavaapi.engsvc.analog.com:5000/> after terminating all active ETX sessions and click on Fix KDE Grey screen option  *Caveat : the KDE settings will default to basic , any customizations done will have to be redone. The dot files are backed up and location will be shown when running the tool in case it need to be reverted*.  *Virtuoso specific issues will have to be tested after the change , if it has helped* |
| 3 | Cadence Tool | Focusing  issues 3,9,14,16 | Follow below steps on KDE settings   1. settings --> system Setting --> Windows Management --> Focus --> Focus stealing preventions (None) 2. settings --> system Setting --> Windows Management --> Window Rules --> Import --> /cad/adi/etc/kde/focus\_stealing-disable.kwinrule   This has to be done by individuals facing the issue. |

**User Reported issues**  
(From RedHat Windows Manager Issues *(source page: RedHat Windows Manager Issues)* , and other chat/emails)

1. Display Scaling
   - #1, 10 in RedHat Windows Manager Issues *(source page: RedHat Windows Manager Issues)*
2. KDE Windows manager issues potentially caused by old settings
   - #5, 6, 8, 11,
   - menu / taskbar / border missing issues
3. Focusing issues
   - #3,9,14,16 in RedHat Windows Manager Issues *(source page: RedHat Windows Manager Issues)*
4. Others / TBD
   - #13 : may not have a fix, noticed delays proportional to number of workspaces.
   - #14
   - slow response while switching desktops/ graphics response (to be checked with network performance)
