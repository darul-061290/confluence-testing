# How do I know if licensing checks are enabled using LM for queue?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843958/How+do+I+know+if+licensing+checks+are+enabled+using+LM+for+queue](how-do-i-know-if-l.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| **Source system** | Confluence |
| **Source page ID** | 109843958 |
| **Space** | EEKMS |
| **Created** | 2024-10-03T12:09:40.495Z |
| **Created by** | Sidhartha Mohanty |
| **Last updated** | 2024-10-03T12:10:34.592Z |
| **Last updated by** | Sidhartha Mohanty |
| **Version** | 1 |
| **Placed under** | Engineering |
| **Copied at** | 2026-10-07T11:43:02 |
| **Labels** | license-master, user, faq-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

## Purpose

This article explains how to check whether licensing checks are configured for a queue using License Master (LM).

### Step 1: Open a terminal

Connect to the Linux environment where the queue commands are available.

### Step 2: Run the command

```
bqueues
```

![image-20261211-034236.png](../../../assets/337281740/image-20261211-034236.png)

### Step 3: Review the results

!!! info
    Check the queue information for license-related entries.

    If license names are displayed, this indicates that the queue is configured to use license-related checks.

### Step 4: Confirm the result

!!! info
    If the expected license information is not visible, contact Engineering IT for assistance.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1334007"></span>

|  |  |
| --- | --- |
| **Audience** | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| **Document Type** | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| **Related tool or process** | Which tool or process is this article related to? Select from the list of options. |
| **UDE Function** | Which UDE Functional area does this relate to? |
| **Author** |  |
| **Contributors** | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| **Date updated** | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this pageRelated articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
