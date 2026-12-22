# Modus GUI not working on CentOS machine

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840469/Modus+GUI+not+working+on+CentOS+machine](modus-gui-not-work.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| **Source system** | Confluence |
| **Source page ID** | 109840469 |
| **Space** | EEKMS |
| **Created** | 2020-07-02T13:27:33.704Z |
| **Created by** | Former user (Deleted) |
| **Last updated** | 2026-06-05T10:22:23.663Z |
| **Last updated by** | Akhil Saju |
| **Version** | 11 |
| **Placed under** | Engineering |
| **Copied at** | 2026-10-07T11:43:02 |
| **Labels** | user, infrastructure, troubleshooting-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

When opening MODUS GUI on a CentOS machine through ETX, the application displays a blank window without text.

![image-20261210-061456.png](../../../assets/337281072/image-20261210-061456.png)

# Possible Cause

!!! info
    The issue may occur when the ETX desktop environment is configured to use GNOME.

# Resolution

### Step 1: Open a terminal

Open a terminal in your ETX session.

### Step 2: Configure KDE

Enter the following command:

```
echo KDE > ~/.etxdesktop
```

!!! info
    Press **Enter**.

    This configures KDE as the desktop environment for your next ETX session.

### Step 3: Start a new ETX session

!!! info
    1. Save your work.
    2. Close your current ETX session.
    3. Start a new ETX session.

### Step 4: Verify MODUS GUI

!!! info
    Launch MODUS GUI again.

    **Expected result:** MODUS GUI opens normally and displays its text and interface.

    If the problem continues, contact Engineering IT.

!!! note
    **Important Note:** Modus 18.\* and lower are not supported in CentOS 7. It is suggested that you move to Modus 19.10 or a higher version.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1046982"></span>

|  |  |
| --- | --- |
| **Audience** | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| **Document Type** | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| **Related tool or process** | Which tool or process is this article related to? Select from the list of options. |
| **UDE Function** | Which UDE Functional area does this relate to? |
| **Author** |  |
| **Contributors** | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| **Date updated** | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
