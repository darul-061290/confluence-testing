# Does a reconfiguration of RS impact licenses alloted and running jobs?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847227/Does+a+reconfiguration+of+RS+impact+licenses+alloted+and+running+jobs](does-a-reconfigura.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| **Source system** | Confluence |
| **Source page ID** | 109847227 |
| **Space** | EEKMS |
| **Created** | 2024-10-03T12:06:21.182Z |
| **Created by** | Sidhartha Mohanty |
| **Last updated** | 2024-11-25T09:40:08.467Z |
| **Last updated by** | Sidhartha Mohanty |
| **Version** | 2 |
| **Placed under** | Engineering |
| **Copied at** | 2026-10-07T11:43:02 |
| **Labels** | user, faq-article, engineering-infrastructure, license, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

## Answer:

Running jobs are generally unaffected by RS reconfiguration.

The impact depends on whether the reconfiguration involves License Manager (LM) settings.

### 1. Reconfiguration unrelated to License Manage

If the changes do not involve License Manager settings, the following remain unaffected:

- Allocated licenses
- Licenses currently in use
- Running jobs

### 2. Reconfiguration involving License Manager

If the reconfiguration changes any of these settings:

- `LICENSE_MANAGER_URL`
- `LICENSES`
- License checks configured in queues

Pending jobs that have not yet been placed will follow the updated configuration.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1333999"></span>

|  |  |
| --- | --- |
| **Audience** | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| **Document Type** | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| **Related tool or process** | Which tool or process is this article related to? Select from the list of options. |
| **UDE Function** | Which UDE Functional area does this relate to? |
| **Author** |  |
| **Contributors** | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| **Date updated** | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this pageRelated articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
