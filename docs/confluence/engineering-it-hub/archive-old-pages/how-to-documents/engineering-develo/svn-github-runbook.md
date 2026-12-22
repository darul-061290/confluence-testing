# [svn] Github Runbook

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012788>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0012788 |
| Sys ID | 97c1cf992fc7fa500b23017e8ea4e36a |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Workflow state | Published |
| Published | 2026-06-10T00:00:00 |
| Valid to | 2027-02-13T00:00:00 |
| Author | Aprill DelosSantos |
| Views / uses | 52.0 / 483.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Published |

*This page is a read-only copy. Edits belong on the original.*

**Github Runbook**

<span id="escalation"></span><span id="categorization"></span>

|  |  |  |  |
| --- | --- | --- | --- |
| **Escalation** | | **Categorization** | |
| **L1** | IT Service Desk | **Service** | Device Apps Store |
| **L2** | N/A | **Service Offering** | Other - Device Apps Store |

**Purpose**: Guidance of Github for IT logged support requests.

**Procedure**: Follow the FAQ's below. See reference link for further queries [GitHub - Runbook for IT logged support requests](https://confluence.analog.com/pages/viewpage.action?spaceKey=~awhooley&title=GitHub+-+Runbook+for+IT+logged+support+requests "GitHub - Runbook for IT logged support requests")

**Note:** For creating Eehelp tickets, ITSD should use create Jira ticket from ServiceNow 'ticket transfer to Eehelp button'

<span id="question"></span><span id="response"></span>

|  | Question | Response |
| --- | --- | --- |
| GitHub | User requesting access (license) to GitHub | Ask user to review <https://hub.analog.com/@/tools/github/getting-started/#1-set-up-an-account> and to submit a ticket to [Request Github Account](https://jira.analog.com/servicedesk/customer/portal/15/create/1143) on EE Helpdesk if they still have questions. |
| User has a license for GitHub but is unable to log in to GitHub | Ask the user to review <https://hub.analog.com/@/tools/github/getting-started/#1-set-up-an-account> and to ensure that they are using the right GitHub account to access the resource they are trying to access. Ask the user to create a ticket with EE Helpdesk if the documentation does not answer their questions: [GitHub Support Request](https://jira.analog.com/servicedesk/customer/portal/15/create/1169) |
| User is requesting access to a specific repo (repository) on GitHub | Ask user to review the following:   - [How do I find out who my team maintainer is?](https://hub.analog.com/@/tools/github/faq/#how-do-i-find-out-who-my-team-maintainer-is) - [How can my team get access to a repository?](https://hub.analog.com/@/tools/github/faq/#how-can-my-team-get-access-to-a-repository)   Otherwise have them log a support ticket at  [GitHub Support Request](https://jira.analog.com/servicedesk/customer/portal/15/create/1169) |
| User wants to connect GitHub to ADI Jira | Ask user to submit a ticket to [Request Jira - GitHub integration](https://jira.analog.com/servicedesk/customer/portal/15/create/1227) on EE Helpdesk |
| User requesting removal of GitHub account | GitHub accounts for users who leave ADI are automatically suspended once their ADI accounts are disabled.  If a user wishes to remove access for a user to a specific repo they need to work with the administrator of that repo in GitHub.  If they need futher assistance or don't know their repo's administrator they should submit a [GitHub Support Request](https://jira.analog.com/servicedesk/customer/portal/15/create/1169). |
| User access to GitHub is blocked by DG | IT needs to work with the user and their manager to have DG unblcoked, if appropriate. Engineering Enablement does not play a role in managing DG. |
| Clone GitHub repository | They user needs to have permissions to the repository in order to clone it. They should work with the repository's admin to get the required read access. Share the following links:   - [How do I find out who my team maintainer is?](https://hub.analog.com/@/tools/github/faq/#how-do-i-find-out-who-my-team-maintainer-is) - [How can my team get access to a repository?](https://hub.analog.com/@/tools/github/faq/#how-can-my-team-get-access-to-a-repository)   If they have access bu don't know how to clone a repo share the following link:  <https://hub.analog.com/@/tools/github/how-tos/using-submodules/>  Otherwise have them log a support ticket at  [GitHub Support Request](https://jira.analog.com/servicedesk/customer/portal/15/create/1169) |
| The user does not know their GitHub credentials | If they are trying to access the Enterprise Managed instance and they have already requested a GitHub licnese, their username can be created from tehir email by replaing the dot (.) witha  hyphen (-) and @analog.com with \_adi.  e.g., John.Smith@analog.com → John-Smith\_adi  If they are still having trouble, have them log a support ticket at  [GitHub Support Request](https://jira.analog.com/servicedesk/customer/portal/15/create/1169) |
| Add an external user to GitHub | Send them the following link: [How do I invite outside collaborators to contribute to our repository?](https://hub.analog.com/@/tools/github/faq/#how-do-i-invite-outside-collaborators-to-contribute-to-our-repository)  If they are still having trouble, have them log a support ticket at  [GitHub Support Request](https://jira.analog.com/servicedesk/customer/portal/15/create/1169) |
| GitHub Copilot | User is requesting access to GitHub Copilot | Ask user to review to submit a ticket to [Request GitHub Copilot Account](https://jira.analog.com/servicedesk/customer/portal/15/create/1317) on EE Helpdesk. The license assignment is automated via the submission of that ticket. |
| User is requesting support in relation to GitHub Copilot | Ask the user to submit a ticket to [GitHub Copilot Support Request](https://jira.analog.com/servicedesk/customer/portal/15/create/1257) in EE Helpdesk |

<span id="related-kbs"></span><span id="version-history"></span>

|  |  |
| --- | --- |
| **Related KBs** | **Version History** |
| [How do I request GitHub License/Subscription?](https://analogdevicesprod.service-now.com/now/nav/ui/classic/params/target/kb_knowledge.do%3Fsys_id%3D2affdc3d93969614f669377efaba10cd%26sysparm_record_target%3Dkb_knowledge%26sysparm_record_row%3D2%26sysparm_record_rows%3D7%26sysparm_record_list%3D123TEXTQUERY321%253DGithub%255Eworkflow_state%253Dpublished%255Eactive%253Dtrue%255Evalid_to%253Ejavascript%253Ags.daysAgoEnd%25281%2529%255Ekb_knowledge_base.active%253Dtrue%255EORDERBYnumber)  [How to Request for Microsoft Visual Studio Pro Older version with MSDN + GITHUB?](https://analogdevicesprod.service-now.com/kb_knowledge.do?sys_id=81469e5887b01e58aef9db573cbb35fb&sysparm_view=&sysparm_record_target=kb_knowledge&sysparm_record_row=3&sysparm_record_list=123TEXTQUERY321%3DGithub%5Eworkflow_state%3Dpublished%5Eactive%3Dtrue%5Evalid_to%3Ejavascript%3Ags.daysAgoEnd%281%29%5Ekb_knowledge_base.active%3Dtrue%5EORDERBYnumber&sysparm_record_rows=7)  [ADGT - Approved 3rd Party Software](https://analogdevicesprod.service-now.com/kb_knowledge.do?sys_id=abcd102a938552d0f669377efaba1044&sysparm_view=&sysparm_record_target=kb_knowledge&sysparm_record_row=1&sysparm_record_list=123TEXTQUERY321%3DGithub%5Eworkflow_state%3Dpublished%5Eactive%3Dtrue%5Evalid_to%3Ejavascript%3Ags.daysAgoEnd%281%29%5Ekb_knowledge_base.active%3Dtrue%5EORDERBYnumber&sysparm_record_rows=7 "ADGT - Approved 3rd Party Software") | - *AD - 2/10/25 - created KBA* |
