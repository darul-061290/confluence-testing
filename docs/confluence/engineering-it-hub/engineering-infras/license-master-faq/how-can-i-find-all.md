# How can I find all the licenses configured in RS system?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843855/How+can+I+find+all+the+licenses+configured+in+RS+system](how-can-i-find-all.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| **Source system** | Confluence |
| **Source page ID** | 109843855 |
| **Space** | EEKMS |
| **Created** | 2024-10-03T12:11:18.801Z |
| **Created by** | Sidhartha Mohanty |
| **Last updated** | 2024-10-03T12:12:12.997Z |
| **Last updated by** | Sidhartha Mohanty |
| **Version** | 1 |
| **Placed under** | Engineering |
| **Copied at** | 2026-10-07T11:43:02 |
| **Labels** | license-master, user, faq-article, engineering-infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

## Purpose:

This article explains how to view the licenses reported by the RS system.

## Prerequisites:

- Access to an approved Engineering Linux environment.
- Permission to execute RS commands.

## Procedure:

### Step 1.

Open a terminal.

### Step 2.

Run the following command:

```
  badmin licenses
```

### Step 3.

Review the displayed license information.

Example:

![image-20261215-080146.png](../../../assets/337281389/image-20261215-080146.png)

!!! info
    Output explanation:

    - **allotment:** Number of licenses allocated to the scheduler.
    - **in-use:** Number of licenses currently being used.

<span id="a-udience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1334011"></span>

|  |  |
| --- | --- |
| **A**  **udience** | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| **Document Type** | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| **Related tool or process** | Which tool or process is this article related to? Select from the list of options. |
| **UDE Function** | Which UDE Functional area does this relate to? |
| **Author** |  |
| **Contributors** | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| **Date updated** | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this pageRelated articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
