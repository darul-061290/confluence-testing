# Xauthority Issue Resolution – GUI Application Access (X11 / Allegro)

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109860022/Xauthority+Issue+Resolution+GUI+Application+Access+X11+Allegro](xauthority-issue-r.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109860022 |
| Space | EEKMS |
| Created | 2026-04-12T18:57:12.258Z |
| Created by | Nandha Kannan |
| Last updated | 2026-08-27T16:42:54.118Z |
| Last updated by | Nandha Kannan |
| Version | 16 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

**Category:** Linux | GUI | X11 Authentication  
**Severity:** Medium (User Impact – GUI Applications Unavailable)

## **Issue Description:**

Users are unable to launch GUI-based applications (such as Allegro) and encounter the following error:

**"BadAccess (attempt to access private resource denied) "**

This prevents access to graphical applications in both local and remote (VDI/X11 forwarding) sessions.

## **Symptoms:**

- GUI applications fail to launch
- X11-related errors displayed
- User is able to log in, but GUI apps do not open
- Issue may occur after system reboot, session disconnect, or permission changes

## **Root Cause:**

The issue occurs when the `.Xauthority` file is missing, corrupted, or has incorrect permissions, or when the XAUTHORITY environment variable is not set correctly.This file is required for X11 authentication and stores the necessary cookies to allow access to the X server.

## **Resolution:**

1. Verify the XAUTHORITY variable:  
   **echo $XAUTHORITY**

   Ensure it points to "/home/<uid>/.Xauthority" :  
   **~/.Xauthority**

   If not set or incorrect, export it:  
   **setenv XAUTHORITY ~/.Xauthority**
2. Create the `.Xauthority` file (if missing) on user home directory:

   **touch ~/.Xauthority**
3. Set correct permissions:

   **chmod 600 ~/.Xauthority**
4. Generate a new authentication cookie:

   **xauth generate $DISPLAY . trusted**
5. Verify the cookie entry:  
   **xauth list**

   Ensure an entry corresponding to the current display (`$DISPLAY`) is present.

## **Validation:**

- Run:

  **echo $XAUTHORITY**

  (Should return ~/.Xauthority)
- Launch a test GUI application (e.g., **xclock or xterm**)
- Verify that the intended application (e.g., Allegro) opens successfully without errors

## **Impact Analysis:**

- Existing GUI applications already running will continue to function normally, as X11 authentication is validated at the time of connection
- Newly launched applications will use the updated authentication cookie
- No interruption to active sessions is expected under normal conditions
- In rare cases, applications that attempt to reconnect to the X server may require re-authentication
- Remote or forwarded X11 sessions may require re-login if cookie inconsistencies occur

## **Outcome:**

- XAUTHORITY variable is correctly set
- A valid `.Xauthority` file is present
- X11 authentication is restored
- GUI applications function as expected

## **Applicability:**

- Linux systems using X11
- tcsh-based environments
- Remote sessions (SSH with X forwarding, VDI)
- GUI-based tools such as Allegro and similar applications

## **Notes:**

- Ensure the `$DISPLAY` variable is correctly set before running the `xauth` command

**Related articles :**  
  
**[Launching a GUI Application fails with X11 connection rejected because of wrong authentication - EE Learning and Support - ADI Confluence](troubleshooting/eng-is-end-user-se/svn-launching-a-gu.md)**  
**X Window Display Initialization failure WARNING DISPLAY "<not defined>" - EE Learning and Support - ADI Confluence** *(source page: X Window Display Initialization failure WARNING DISPLAY &quot;&lt;not defined&gt;&quot;)*  
**Allegro gives "X Error: BadAccess" at startup - EE Learning and Support - EE Documentation** *(source page: Allegro gives &quot;X Error: BadAccess&quot; at startup)*  
  
**Reference Ticket:**  
  
**[INC1142657 | Incident | ServiceNow](https://analogdevicesprod.service-now.com/incident.do?sys_id=335ec001cfc40394792eb2e34d851c2b&sysparm_view=&sysparm_record_target=task&sysparm_record_row=1&sysparm_record_list=assigned_toISEMPTY%5Eactive%3Dtrue%5Esys_class_name%21%3Dsc_req_item%5Eassignment_group%3D1b425a811bb8b4108b9bedb8b04bcbb4%5Esys_class_name%21%3Dsc_request%5EORDERBYopened_at&sysparm_record_rows=3)**

<span id="audience"></span><span id="user-1669980"></span>

|  |  |
| --- | --- |
| **Audience** |  |
| **Document Type** |  |
| **Related tool or process** |  |
| **UDE Function** |  |
| **Author** | Nandha Kannan |
| **Date updated** |  |
| **Date published** |  |

**On this page**
