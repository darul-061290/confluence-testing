# Firefox in UNIX not working

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840436/Firefox+in+UNIX+not+working](firefox-in-unix-no.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840436 |
| Space | EEKMS |
| Created | 2018-11-07T09:58:39.928Z |
| Created by | Former user (Deleted) |
| Last updated | 2024-05-27T10:44:49.781Z |
| Last updated by | Poornauday Gurijala |
| Version | 10 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, engineering-infrastructure, unix, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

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

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
