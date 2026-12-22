# Node 'User-lx01.adbldesign.analog.com:5510',specified as 'Node targeting', is not available (user-id entered in varying case)

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840478/Node+User-lx01.adbldesign.analog.com+5510+specified+as+Node+targeting+is+not+available+user-id+entered+in+varying+case](node-user-lx01-adb.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840478 |
| Space | EEKMS |
| Created | 2021-01-31T11:38:35.133Z |
| Created by | Pragul Rajendran |
| Last updated | 2025-02-27T07:18:05.783Z |
| Last updated by | Former user (Deleted) |
| Version | 12 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, engineering-infrastructure, etx, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

When user attempts to launch ETX session, the user is encountered with an error message saying "**Node '[User-lx01.adbldesign.analog.com](http://User-lx01.adbldesign.analog.com):5510', specified as 'Node targeting', is not available**" as follows:

(note the userid appearing in varying case for the VDI hostname in error message.)

*[attachment not copied: image2021-1-31\_17-21-8.png]* [open the file](../../../assets/109840478/image2021-1-31_17-21-8.png)

# Cause

ETX uses the userid entered by the user on the initial login page **exactly** as it was entered to formulate the hostname (general naming convention for VDI hosts is <uid>-[lx01.adbldesign.analog.com](http://lx01.adbldesign.analog.com)) of the VDI for the user by virtue of the following entry on the template profile.

However, as all VDI hostnames are configured in lower case, ETX fails to find the user's VDI due to its case-sensitive nature, resulting in the error message mentioned above.

*[attachment not copied: image2021-1-31\_17-37-0.png]* [open the file](../../../assets/109840478/image2021-1-31_17-37-0.png)

# Solution

To resolve this issue, do the following:

1. Launch a fresh etx webpage <https://etx.adbldesign.analog.com> (for example, bangalore)
2. Enter userid in all small cases (e.g "**prajendr**" as username is correct usage \*\***NOT\*\***  **PRajendr ) and** click on **Sign in**

*[attachment not copied: image2021-1-31\_17-49-55.png]* [open the file](../../../assets/109840478/image2021-1-31_17-49-55.png)

*[attachment not copied: image2021-1-31\_17-52-35.png]* [open the file](../../../assets/109840478/image2021-1-31_17-52-35.png)

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1408155"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
