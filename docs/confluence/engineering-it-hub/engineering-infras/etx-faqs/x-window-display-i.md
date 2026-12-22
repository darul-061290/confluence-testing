# X Window Display Initialization failure WARNING DISPLAY "<not defined>"

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="x-window-display-i.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109842736/X+Window+Display+Initialization+failure+WARNING+DISPLAY+not+defined</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109842736</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2022-02-24T08:22:18.611Z</td></tr><tr><th>Created by</th><td>Abhinav Verma</td></tr><tr><th>Last updated</th><td>2025-02-27T07:24:10.251Z</td></tr><tr><th>Last updated by</th><td>Former user (Deleted)</td></tr><tr><th>Version</th><td>7</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, troubleshooting-article, custom-design-flows, engineering-infrastructure, etx, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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

<table class="relative-table" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
