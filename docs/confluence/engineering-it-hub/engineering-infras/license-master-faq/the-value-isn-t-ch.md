# The value isn’t changing, and jobs in LM queues are PEND, Is LALLOT stuck?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847188/The+value+isn+t+changing+and+jobs+in+LM+queues+are+PEND+Is+LALLOT+stuck](the-value-isn-t-ch.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109847188 |
| Space | EEKMS |
| Created | 2024-10-03T12:02:36.938Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-11-25T06:29:06.109Z |
| Last updated by | Sidhartha Mohanty |
| Version | 4 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, engineering-infrastructure, infrastructure, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

To know more, see:

1. Check the LALLOT couple of times to see if it's stuck.  
   > bqueues (run multiple times with few seconds gap).
2. Check to see if LALLOT is stuck because RS cannot make use of available licenses.  
   > badmin licenses  
   If allotment > in-use then LALLOT being stuck doesn't matter.  
   Your jobs are in PEND due to other reasons.  
   Debug using: bjobs -l and RP codes.  
   There is no issue with LM or LALLOT for that matter.
3. If you see allotment < in-use as reported by "badmin licenses" and you also see the jobs are in PEND with RP "l" (license not available) then check to see if licenses are available using: <http://license-master.spd.analog.com/lm/bin/lm.cgi?view=2>OR Your traditional way of finding out if licenses are available.
4. If lot of licenses are available as reported by above page and yet you see "badmin licenses" reporting allotments < in-use then there could be network issue.  
   This issue can be resolved by admin running "badmin reconfig".
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1333995"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]*   On this page  Related articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
