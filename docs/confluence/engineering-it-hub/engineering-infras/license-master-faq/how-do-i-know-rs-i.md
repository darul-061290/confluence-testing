# How do I know RS is connected to LM?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843960/How+do+I+know+RS+is+connected+to+LM](how-do-i-know-rs-i.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109843960 |
| Space | EEKMS |
| Created | 2024-10-03T12:12:30.676Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-10-04T04:55:32.214Z |
| Last updated by | Former user (Deleted) |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | engineering-infrastructure, lm-faq, support-agent, how-to-article, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

## Purpose

Check whether RS is connected to License Manager (LM).

### Step 1:

Open a terminal in your authorized RS-enabled Linux environment.

### Step 2:

Run the following command:

```
binfo | grep License
```

![image-20261211-033647.png](../../../assets/337281467/image-20261211-033647.png)

!!! info
    **Expected Result:**

    If the output displays `License Manager connected`, RS reports an LM connection.

    The IP address and port may differ depending on the environment.

    **If no connection information appears:**

    Contact Engineering IT Support for assistance.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-support-agent-1108695"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this pageRelated articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
