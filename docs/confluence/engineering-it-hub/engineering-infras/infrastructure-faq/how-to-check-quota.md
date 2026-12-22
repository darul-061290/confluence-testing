# How to check Quota for Home and Nobackup folders

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840438/How+to+check+Quota+for+Home+and+Nobackup+folders](how-to-check-quota.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| **Source system** | Confluence |
| **Source page ID** | 109840438 |
| **Space** | EEKMS |
| **Created** | 2018-11-07T06:31:14.883Z |
| **Created by** | Former user (Deleted) |
| **Last updated** | 2024-05-27T10:44:46.591Z |
| **Last updated by** | Poornauday Gurijala |
| **Version** | 8 |
| **Placed under** | Engineering |
| **Copied at** | 2026-10-07T11:43:02 |
| **Labels** | user, how-to-article, engineering-infrastructure, infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Overview

Use a Linux terminal to check Home folder usage. Use Quota Manager to view  
supported Nobackup quota details.

## 1. Check home folder usage in Linux

Open a terminal and enter the following command:

du -h --max-depth=1 "$HOME" --exclude=.snapshot | sort -h

![image-20261204-034200.png](../../../assets/337281776/image-20261204-034200.png)

## 2. Check Nobackup quota in Quota Manager

1. Open <https://qm.eng.analog.com/login>
2. Sign in using your Linux username and password.

   ![image-20261204-034924.png](../../../assets/337281776/image-20261204-034924.png)
3. After signing in, review your Nobackup quota details:  
   Location: the selected site or location.  
   Size: the quota size assigned to your Nobackup folder.  
   Time Remaining: the remaining duration of a special quota, if shown.  
   *Note: Size does not necessarily mean available free space.*

![image-20261204-045302.png](../../../assets/337281776/image-20261204-045302.png)

## 3. Need help?

Contact Engineering IT if your quota details are missing, the portal does not open,  
your folder is full, or you receive an error.  
Include your Linux username, site, affected folder, error and a screenshot  
when submitting a support ticket.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1043997"></span>

|  |  |
| --- | --- |
| **Audience** | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| **Document Type** | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| **Related tool or process** | Which tool or process is this article related to? Select from the list of options. |
| **UDE Function** | Which UDE functional area does this relate to? |
| **Author** |  |
| **Contributors** | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| **Date updated** | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
