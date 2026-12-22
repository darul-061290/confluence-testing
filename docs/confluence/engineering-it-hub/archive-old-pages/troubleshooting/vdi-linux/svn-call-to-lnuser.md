# [svn] Call to lnusertemp failed (temporary directories full?)

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012471>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0012471 |
| Sys ID | 6f6152830fac8bd0f6e733d300d1b2d8 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | VDI/Linux |
| Service | Engineering Infrastructure |
| Workflow state | Published |
| Published | 2026-05-19T00:00:00 |
| Valid to | 2027-05-04T00:00:00 |
| Author | Govardhan Mallangi |
| Views / uses | 2.0 / 4.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, VDI/Linux, Engineering Infrastructure, Published |

*This page is a read-only copy. Edits belong on the original.*

# Issue

When a user tries to launch the Linux VDI in either Window Mode or Multi-Monitor Mode, we generally encounter an error message as "**Call to lnusertemp failed (temporary directories full?) "**

**![736192c3-Error_1.png](../../../../assets/337281344/736192c3-Error_1.png)**

# Cause

The possible cause for this issue is either that the home directory does not exist at the site, or, on the other hand, the issue may also be related to Kerberos even if the home directory exists.

# Solution

To resolve this issue, check the following solutions:

## Solution 1: (Resolution from support team)

1. Verify the home directory exists at the site or not for the user using following command:  
   # **df -kh /home/username**
2. If home does not exist, create a home from Ansible Template for the user.  
   **Template:** [L1.5: Propagate account in NIS region (script only configured for certain regions)](https://ansibletower.adsdesign.analog.com/#/templates/job_template/209?template_search=page_size%3A20%3Border_by%3Aname%3Btype%3Aworkflow_job_template%2Cjob_template)  
   **Note:** if site is not available, reach out to Storage support (L2 team - Engineering Development Environment Support) for creation of home.
3. Once home was created, we can suggest user to terminate the old session and start the fresh one.

## Solution 2: (Resolution from support team)

In some cases, the user's home directory may exist, but they still encounter an error. This is due to the ownership of the home directory being 'root'. In such situations, it is advisable to change the ownership of the home directory to a user other than 'root' using the Ansible temple. [L1.5 : Home and nobackup dir ownership change](https://ansibletower.adsdesign.analog.com/#/templates/job_template/501?template_search=page_size:20;order_by:name;type:workflow_job_template,job_template)

# **ls -ld /home/username**

## Solution 3: (Resolution from end user)

If home directory exist support team can suggest (OR) user can follow the below steps to fix the issue.

1. Open the windows PowerShell and try to ssh to the Linux machine.  
   # ssh username@hostname   (ex: ssh [gmallang@gmallang-lx01.adbldesign.analog.com](mailto:gmallang@gmallang-lx01.adbldesign.analog.com) )
2. Run the following steps to generate a Kerberos ticket.  
   # **kdestroy**     ( it will help to delete the existing Kerberos ticket)  
   # **kinit**            ( it will help to create a new Kerberos ticket)  
   **Note**: Provide Linux password in the prompt given by kinit.
3. Now, try to launch a fresh profile from ETX page.
