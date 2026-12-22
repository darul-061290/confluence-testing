# X Window Display Initialization failure WARNING DISPLAY "<not defined>"

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109842736/X+Window+Display+Initialization+failure+WARNING+DISPLAY+not+defined](x-window-display-i.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109842736 |
| Space | EEKMS |
| Created | 2022-02-24T08:22:18.611Z |
| Created by | Abhinav Verma |
| Last updated | 2025-02-27T07:24:10.251Z |
| Last updated by | Former user (Deleted) |
| Version | 7 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, custom-design-flows, engineering-infrastructure, etx, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

X Window Display Initialization failure while launching the virtuoso.

Unable to run virtuoso and getting **\*WARNING\* X Window Display Initialization failure \*WARNING\* (DISPLAY "<not defined>")** message on terminal.

# Solution

To resolve this issue, see the following two methods:

## Method 1

Clean the ETX cache.

## Method 2

1. Open a new Terminal/Konsole window and execute this:  
   echo $DISPLAY
2. Remember the exact output of that command.
3. Then back in your original terminal session, run this:  
   setenv DISPLAY :1
4. In my example, the output of the first command was :1
5. Yours might be :1.0 or :2 etc. - use the exact output of the first command.  
   setenv DISPLAY hostname:sessionid  
   setenv DISPLAY [gmallang-lx01.adbldesign.analog.com](http://gmallang-lx01.adbldesign.analog.com):1

[EEHELP-92501](https://jira.analog.com/browse/EEHELP-92501)  
[SCTASK0254547 | Catalog Task | ServiceNow (service-now.com)](https://analogdevicesprod.service-now.com/sc_task.do?sys_id=b448dc0a87c5f1d0587c31573cbb358b&sysparm_record_target=task&sysparm_record_row=1&sysparm_record_rows=13&sysparm_record_list=assignment_groupDYNAMICd6435e965f510100a9ad2572f2b47744%5Eassigned_toDYNAMIC90d1921e5f510100a9ad2572f2b477fe%5Eactive%3Dtrue%5Estate%21%3D6%5Esys_class_name%21%3Dsc_req_item%5EORDERBYDESCopened_at)

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1408169"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
