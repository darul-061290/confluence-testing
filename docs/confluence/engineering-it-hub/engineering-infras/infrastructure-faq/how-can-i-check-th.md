# How can I check the availability of compute farm resources?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109839040/How+can+I+check+the+availability+of+compute+farm+resources](how-can-i-check-th.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| **Source system** | Confluence |
| **Source page ID** | 109839040 |
| **Space** | EEKMS |
| **Created** | 2023-05-04T09:21:14.114Z |
| **Created by** | Prarthana Ajith |
| **Last updated** | 2024-05-27T10:50:57.577Z |
| **Last updated by** | Poornauday Gurijala |
| **Version** | 12 |
| **Placed under** | Engineering |
| **Copied at** | 2026-10-07T11:43:02 |
| **Labels** | infrastructure, user, faq-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

## Overview

Use this guide to check whether compute hosts and job queues are reporting available resources before submitting a job. You do not need administrator access to perform these read-only checks in an approved scheduler environment.

Audience: Engineering users with access to the approved Linux / HyperScheduler (RS) environment.

*Note: Command output varies by site and scheduler version. The examples below are illustrations, not actual screenshots. This guide is pending final validation by Engineering IT.*

## Before you begin

- Sign in to your approved Engineering Linux environment and open a terminal.
- Use the environment associated with your project or site. Results may differ by cluster.
- If a command is unavailable or you are unsure which environment to use, stop and contact Engineering IT. Do not use sudo.

### Step 1. Check compute host load

In the terminal, enter: bload

**What to look for:** Find the host name and status. If a host is shown as unavailable or dashed out, do not use it as available capacity. A listed host does not guarantee your job can run.

![image-20261204-051136.png](../../../assets/337281613/image-20261204-051136.png)

### Step 2. Check queue status

In the terminal, enter: bqueues

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1082762"></span>

|  |  |
| --- | --- |
| **Audience** | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| **Document Type** | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| **Related tool or process** | Which tool or process is this article related to? Select from the list of options. |
| **UDE Function** | Which UDE Functional area does this relate to? |
| **Author** |  |
| **Contributors** | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| **Date updated** | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |

**What to look for:** Find the queue you normally use. Check whether it is open/active and whether jobs are running or pending. Even an open queue may have waiting jobs.

![image-20261204-051330.png](../../../assets/337281613/image-20261204-051330.png)

### Step 3. (Optional): Check your jobs

If you already submitted a job, enter: bjobs

**What to look for:** RUN means your job is running; PEND means it is waiting. A pending job does not always mean the compute farm is down.

![image-20261204-051515.png](../../../assets/337281613/image-20261204-051515.png)

## How to interpret the results

<span id="what-you-see"></span><span id="what-it-means-next-step"></span>

|  |  |
| --- | --- |
| **What you see** | **What it means / next step** |
| **Hosts listed with normal load** | The farm is reporting hosts. Check the queue and your job requirements too. |
| **Host marked D / dashed out** | That host is not currently usable by the scheduler. Do not restart it. |
| **Queue closed or inactive** | Jobs may not be accepted or dispatched. Contact Engineering IT if unexpected. |
| **Job in PEND** | Resources, licenses, limits or policy may be preventing placement. Record the job ID. |
| **Command not found / no response** | Check your approved login environment, then contact Engineering IT if it persists. |

## When to contact Engineering IT

Raise a ticket through your normal IT support channel when commands fail, the expected queue is missing or inactive, or your job remains pending unexpectedly. Include:

- Your username and site / compute environment
- Queue name, host name (if known) and job ID (if applicable)
- The exact command, error message or screenshot
- Date/time (including time zone) and business impact

Safety: Do not run service restart, host reboot, scheduler configuration or administrative commands. Engineering IT will investigate and escalate to the compute/scheduler support team as required.
