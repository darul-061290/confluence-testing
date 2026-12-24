# Node 'User-lx01.adbldesign.analog.com:5510',specified as 'Node targeting', is not available (user-id entered in varying case)

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840478/Node+User-lx01.adbldesign.analog.com+5510+specified+as+Node+targeting+is+not+available+user-id+entered+in+varying+case</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840478</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2021-01-31T11:38:35.133Z</td></tr><tr><th>Created by</th><td>Pragul Rajendran</td></tr><tr><th>Last updated</th><td>2025-02-27T07:18:05.783Z</td></tr><tr><th>Last updated by</th><td>Former user (Deleted)</td></tr><tr><th>Version</th><td>12</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, troubleshooting-article, engineering-infrastructure, etx, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

When user attempts to launch ETX session, the user is encountered with an error message saying "**Node '[User-lx01.adbldesign.analog.com](http://User-lx01.adbldesign.analog.com):5510', specified as 'Node targeting', is not available**" as follows:

(note the userid appearing in varying case for the VDI hostname in error message.)

![image2021-1-31_17-21-8.png](../../../assets/109840478/image2021-1-31_17-21-8.png)

# Cause

ETX uses the userid entered by the user on the initial login page **exactly** as it was entered to formulate the hostname (general naming convention for VDI hosts is <uid>-[lx01.adbldesign.analog.com](http://lx01.adbldesign.analog.com)) of the VDI for the user by virtue of the following entry on the template profile.

However, as all VDI hostnames are configured in lower case, ETX fails to find the user's VDI due to its case-sensitive nature, resulting in the error message mentioned above.

![image2021-1-31_17-37-0.png](../../../assets/109840478/image2021-1-31_17-37-0.png)

# Solution

To resolve this issue, do the following:

1. Launch a fresh etx webpage <https://etx.adbldesign.analog.com> (for example, bangalore)
2. Enter userid in all small cases (e.g "**prajendr**" as username is correct usage \*\***NOT\*\***  **PRajendr ) and** click on **Sign in**

![image2021-1-31_17-49-55.png](../../../assets/109840478/image2021-1-31_17-49-55.png)

![image2021-1-31_17-52-35.png](../../../assets/109840478/image2021-1-31_17-52-35.png)

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1408155"></span>

<table class="relative-table" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
