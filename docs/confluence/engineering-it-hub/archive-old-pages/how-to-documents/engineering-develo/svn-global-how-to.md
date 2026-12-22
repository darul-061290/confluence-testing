# [svn] Global - How to unload an ICM workspace?

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0013143>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0013143 |
| Sys ID | f121da2d83c2be5002cb9ff16daad3aa |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Service | Engineering Infrastructure |
| Service offering | Engineering Applications |
| Workflow state | Published |
| Published | 2026-01-21T00:00:00 |
| Valid to | 2026-12-26T00:00:00 |
| Author | Jonathan Angeles |
| Views / uses | 0.0 / 0.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Engineering Infrastructure, Engineering Applications, Published |

*This page is a read-only copy. Edits belong on the original.*

**How to unload an ICM workspace?**

<span id="escalation"></span><span id="categorization"></span>

|  |  |  |  |
| --- | --- | --- | --- |
| **Escalation** | | **Categorization** | |
| **L1** | IT Service Desk | **Service** | Engineering Development Environment |
| **L2** | Raise [EEHELP ticket](https://jira.analog.com/servicedesk/customer/portal/15/group/38) | **Service Offering** | Engineering Applications |

### Issue

After a long period of inactivity, an ICM workspace may be unloaded automatically. When this happens, you may see the following message:

> *Client `<client_name>` has been unloaded, and must be reloaded to be used.*

### Cause

ICM unloads inactive client workspaces to free up system resources.

### Resolution

Reload the ICM workspace using the following command:

```
icmp4 reload -c <client_name>
```

### Example

```
icmp4 reload -c kathy.zhao+hs97+hs97a+269
```

### Notes

> Ensure you have the required permissions to reload the client.

> Once reloaded, the workspace should be available for normal use.

<span id="related-kbs"></span><span id="version-history"></span>

|  |  |
| --- | --- |
| **Related KBs** | **Version History** |
| **N/A** | - *JLA - 12/26/2025 - Created KBA.* |
