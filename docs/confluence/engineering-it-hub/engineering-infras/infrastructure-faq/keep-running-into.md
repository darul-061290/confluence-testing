# Keep running into swap and crashing

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840451/Keep+running+into+swap+and+crashing](keep-running-into.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| **Source system** | Confluence |
| **Source page ID** | 109840451 |
| **Space** | EEKMS |
| **Created** | 2019-03-07T14:51:44.172Z |
| **Created by** | Anonymous |
| **Last updated** | 2024-05-27T10:45:13.558Z |
| **Last updated by** | Poornauday Gurijala |
| **Version** | 8 |
| **Placed under** | Engineering |
| **Copied at** | 2026-10-07T11:43:02 |
| **Labels** | user, infrastructure, troubleshooting-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

Your virtual machine is running low on memory, causing slow performance, swapping, crashes, or failed simulations.

## Step 1: Check Available Memory

Open a terminal on your Linux virtual machine.

```
free -h
```

![image-20261210-051946.png](../../../assets/337281269/image-20261210-051946.png)

!!! info
    This displays:

    - **total:** Total system memory
    - **used:** Memory currently used
    - **available:** Memory available for applications
    - **Swap:** Swap space usage

## Step 2: Check Memory Usage

```
top
```

![image-20261210-052147.png](../../../assets/337281269/image-20261210-052147.png)

!!! info
    This displays running processes and their memory usage.

    To exit, press `q`.

!!! note
    **Important:** Do not terminate processes unless you know they are safe to stop.

## Step 3: Check Your Virtual Machine Memory

1. Open [AutoVM](https://autovm.eng.analog.com/).
2. Sign in using your approved credentials.
3. Locate your virtual machine.
4. Check its allocated memory.
5. If an approved memory-increase option is available, follow the portal instructions.

!!! note
    Do not change memory settings while important simulations are running.

![image-20261210-052517.png](../../../assets/337281269/image-20261210-052517.png)

### Step 4: Verify the Issue

After an approved memory adjustment, run:

```
  free -h
```

!!! info
    Confirm that the expected memory allocation is displayed.

    If appropriate, retry the affected application or simulation.

    If the issue continues, contact Engineering IT.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1044702"></span>

|  |  |
| --- | --- |
| **Audience** | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| **Document Type** | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| **Related tool or process** | Which tool or process is this article related to? Select from the list of options. |
| **UDE Function** | Which UDE Functional area does this relate to? |
| **Author** |  |
| **Contributors** | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| **Date updated** | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
