# Percipient/ pi: 403 client error, no license

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="percipient-pi-403.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840482/Percipient+pi+403+client+error+no+license</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840482</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2021-03-10T15:33:31.356Z</td></tr><tr><th>Created by</th><td>Former user (Deleted)</td></tr><tr><th>Last updated</th><td>2024-05-27T10:48:04.756Z</td></tr><tr><th>Last updated by</th><td>Poornauday Gurijala</td></tr><tr><th>Version</th><td>9</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, engineering-infrastructure, troubleshooting-article, virtuoso, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

None of the *pi* and *adv* commands work and VersIc seemed to be disabled in Virtuoso.

 It visible in the following command line:

`> pi up`

ERROR:Workspace Error.

Client error : 403 Client Error.

No available license.

# Cause

The possible cause of this issue is  that Methodics Percipient client specification got messed up.

# Solution

To resolve this issue, use the following command:

`pi ws refresh --reset`

Then test if this fixed thigns by running a pi command such as "`pi ws st -v`" or "`pi up`" ...

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1047024"></span>

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
