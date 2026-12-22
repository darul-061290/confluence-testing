# Firefox in UNIX not working

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="firefox-in-unix-no.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840436/Firefox+in+UNIX+not+working</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109840436</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2018-11-07T09:58:39.928Z</td></tr><tr><th>Created by</th><td>Former user (Deleted)</td></tr><tr><th>Last updated</th><td>2024-05-27T10:44:49.781Z</td></tr><tr><th>Last updated by</th><td>Poornauday Gurijala</td></tr><tr><th>Version</th><td>10</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, troubleshooting-article, engineering-infrastructure, unix, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

Firefox in UNIX is not working

# Cause

The possible causes for this issue are as follows:

**Cause 1**: Your Firefox profile cannot be loaded. It may be missing or inaccessible.

**Cause 2**: Firefox is already running, but is not responding

# Solution

To resolve this issue, see the following:

**Note**: The `Monospace` font are UNIX command.

## Solution to cause 1

To resolve this issue, do the following:

1. Find your profile at ~/.mozilla/firefox/profiles.ini
2. Remove profiles.ini
3. `rm-rf profiles.ini`
4. Restart firefox
5. `firefox &`

## Solution to cause 2

To resolve this issue, do the following:

1. Go to following path:  
   cd /home/**userid**/.mozilla/firefox/XXXXX.default or cd ~/.mozilla/firefox/XXXXX.default
2. remove “lock” and “.parentlock” files.  
   a) `rm -rf lock`  
   b) `rm -rf .parentlock`
3. `firefox &`

[EEHELP-3188](https://jira.analog.com/browse/EEHELP-3188)

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1043964"></span>

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
