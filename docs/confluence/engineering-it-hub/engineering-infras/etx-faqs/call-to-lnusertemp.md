# Call to lnusertemp failed (temporary directories full?)

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="call-to-lnusertemp.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109839465/Call+to+lnusertemp+failed+temporary+directories+full</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109839465</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2023-10-26T22:02:49.932Z</td></tr><tr><th>Created by</th><td>Govardhan Mallangi</td></tr><tr><th>Last updated</th><td>2024-05-27T12:13:50.364Z</td></tr><tr><th>Last updated by</th><td>Poornauday Gurijala</td></tr><tr><th>Version</th><td>9</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, engineering-infrastructure, troubleshooting-article, linux, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

When a user tries to launch the Linux VDI in either Window Mode or Multi-Monitor Mode, we generally encounter an error message as  **" Call to lnusertemp failed (temporary directories full?) "**

![Error.PNG](../../../assets/109839465/Error.PNG)

# Cause

The possible cause for this issue is either that the home directory does not exist at the site, or, on the other hand, the issue may also be related to Kerberos even if the home directory exists.

# Solution

To resolve this issue, check the following solutions:

## Solution 1: (Resolution from support team)

1. Verify the home directory exists at the site or not for the user using following command:  
   # df -kh /home/username
2. If home does not exist, create a home from Ansible Template for the user.  
   **Template:** [L1.5: Propagate account in NIS region (script only configured for certain regions)](https://ansibletower.adsdesign.analog.com/#/templates/job_template/209?template_search=page_size%3A20%3Border_by%3Aname%3Btype%3Aworkflow_job_template%2Cjob_template)  
   **Note:** if site is not available, reach out to Storage support (L2 team) for creation of home.
3. Once home was created, we can suggest user to terminate the old session and start the fresh one.

## Solution 2: (Resolution from support team)

In some cases, the user's home directory may exist, but they still encounter an error. This is due to the ownership of the home directory being 'root'. In such situations, it is advisable to change the ownership of the home directory to a user other than 'root' using the Ansible temple. [L1.5 : Home and nobackup dir ownership change](https://ansibletower.adsdesign.analog.com/#/templates/job_template/501?template_search=page_size:20;order_by:name;type:workflow_job_template,job_template)

# ls -ld /home/username

## Solution 3: (Resolution from end user)

If home directory exist support team can suggest (OR) user can follow the below steps to fix the issue.

1. Open the windows PowerShell and try to ssh to the Linux machine.  
   # ssh username@hostname   (ex: ssh [gmallang@gmallang-lx01.adbldesign.analog.com](mailto:gmallang@gmallang-lx01.adbldesign.analog.com) )
2. Run the following steps to generate a Kerberos ticket.  
   # kdestroy     ( it will help to delete the existing Kerberos ticket)  
   # kinit               ( it will help to create a new Kerberos ticket)  
   **Note**: Provide Linux password in the prompt given by kinit.
3. Now, try to launch a fresh profile from ETX page.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1043277"></span>

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
