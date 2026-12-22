# Kerberos and RS Cron Failures

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840453/Kerberos+and+RS+Cron+Failures](kerberos-and-rs-cr.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| **Source system** | Confluence |
| **Source page ID** | 109840453 |
| **Space** | EEKMS |
| **Created** | 2019-06-27T13:31:12.203Z |
| **Created by** | Anonymous |
| **Last updated** | 2024-10-21T09:00:42.281Z |
| **Last updated by** | Former user (Deleted) |
| **Version** | 7 |
| **Placed under** | Engineering |
| **Copied at** | 2026-10-07T11:43:02 |
| **Labels** | user, infrastructure, engineering-infrastructure, troubleshooting-article, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

A regression runs successfully when executed manually from a Linux terminal but fails when executed through a scheduled cron job.

Example error:

```
ADSIM Fatal :: RS bsub command failed

ERROR, bsub: could not obtain the kerberos
cache file (get_fail:20, scp_fail:0)
```

### Possible Cause

The cron job may not have access to the same Kerberos credentials as the interactive terminal session.

### Troubleshooting Steps

#### Step 1: Open a Linux terminal

Log in to the Linux environment where the cron job runs.

#### Step 2: Check Kerberos credentials

```
klist
```

![image-20261210-054314.png](../../../assets/337281518/image-20261210-054314.png)

!!! info
    **Expected result:** Valid Kerberos ticket information is displayed.

    If no valid ticket is available, continue to Step 3.

#### Step 3: Obtain a Kerberos ticket

Run:

```
kinit
```

![image-20261210-054500.png](../../../assets/337281518/image-20261210-054500.png)

!!! info
    Enter your password when prompted.

Verify the ticket:

```
klist
```

#### Step 4: Check the scheduled job

!!! info
    If the Kerberos ticket is valid but the cron job still fails, contact Engineering IT.

    A valid ticket in your terminal does not guarantee that the scheduled cron process can access it.

### Escalation

!!! info
    Provide Engineering IT with:

    1. Linux username.
    2. Hostname where the cron job runs.
    3. Exact error message.
    4. Output of `klist` (excluding sensitive credential information).
    5. Time of the failed cron execution.

    Engineering IT will investigate the Kerberos credential access associated with the scheduled job.

### Reference

!!! info
    Kerberos User Guide

    **Related issue:** EEHELP-23550

# 

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1044722"></span>

|  |  |
| --- | --- |
| **Audience** | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| **Document Type** | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| **Related tool or process** | Which tool or process is this article related to? Select from the list of options. |
| **UDE Function** | Which UDE Functional area does this relate to? |
| **Author** |  |
| **Contributors** | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| **Date updated** | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
