# [svn] User Management Guidelines for CICPI Project(s)

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011508>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011508 |
| Sys ID | f702dd309328f290f669377efaba1097 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | CICPI |
| Workflow state | Published |
| Published | 2025-10-27T00:00:00 |
| Valid to | 2026-10-10T00:00:00 |
| Author | Pragul Rajendran |
| Views / uses | 1.0 / 22.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, CICPI, Published |

*This page is a read-only copy. Edits belong on the original.*

**User Management Guidelines for CICPI Project(s)**

<span id="escalation"></span><span id="categorization"></span>

| **Escalation** | | **Categorization** | |
| --- | --- | --- | --- |
| **L1** | IT Service Desk | **Service** | Engineering Design Infrastructure & HPC |
| **L2** | Eng IS Support | **Service Offering** | CICPI |

**Purpose:**

This document outlines procedure to determine whether a CICPI project is in shutdown and locked status or conversely, if it's in unlocked and running status and accordingly guide you through the steps required to be undertaken by an Admin to do member management to a CICPI project.

Status of a SOS project   
In order to check the status of the project we can execute the command 'module load sos' followed by  'sosadmin ping <project-name>' in case it returns command port and data port info , it implies that the project is up and running , in case where the project is in shutdown state , you will see an error saying '\*\* Error: Server 'adg1408' does not exist.

Note - CICPI admin can check the project page in cicpi portal and can tell where is the primary and cache location of the project is.

1. Shutdown + Locked project

![77029170-Pasted-image.png](../../../../assets/337281368/77029170-Pasted-image.png)

         2. Up and running project

![37029170-Pasted-image.png](../../../../assets/337281368/37029170-Pasted-image.png)

**Case 1 :- Project is in locked and shutdown state**

For an user  to have just a read only access to project it's not mandatory that the project should be in running state , an user can see the design data of the project if the project is available as archive under /proj/proj\_archive directory , provided he is added to LDAP group of the project .Following steps are to be followed to provide the user read only access to project.

   1.  Confirm the project is in shutdown state by executing command 'sosadmin ping <proj-name>',In case it returns ''\*\* Error: Server '<proj\_name>' does not exist.' , it implies            that the project is in shutdown state and we can proceed with further steps .

 Note:- sosadmin ping <proj\_name> should be executed from the site required by the user ,it will fail if done from som other site.

 Eg. for adg1408,  it pings from GT but fails from ADBL as cache does not exist at ADBL

   2.     Engage one of the cicpi admin (ie Sajan/Anne) to check the project admin info from the CICPI member management page for the project.

            i. In case where project admin is still in ADI , tag the concerned  project admin on ticket and ask them to update the CICPI member management             

               page of the project with new user info.

            ii.In case the project admin is no more with the company , ask user to get approval from his manager, once approval is in place ask cicpi admin  (Sajan/Anne) 

                to update CICPI project member management with userid for read only access.

 

   3      Once the project member management area of the project is updated , please run ansible template to update uid to LDAP group

            [L1.5 SOS - Add User to Shutdown+Locked Project Group](https://ansibletower.adsdesign.analog.com/#/templates/job_template/163?template_search=page_size%3A20%3Border_by%3Aname%3Btype%3Aworkflow_job_template%2Cjob_template)

   4. Once the user is added to the LDAP group the user should be able to invoke view\_project <proj\_name> to view the project from proj\_archive space.

Case 2 :- Project is in up and running state

In case a project is up and running ie if the 'sosadmin ping <proj-name>' returns primary and cache site info along with command and data port info as shown in above snippet ,we need to follow below steps to add a member to the project.

   1. log to specific location of requestor

   2. module load sos  
   3. sosadmin ping <project> (if project is active it will show proj running, if it is not pinging contact Pragul/Venkat/Sajan/Anne)

   4.if it is pinging get member info

            sosadmin getcfg <proj\_name> <server\_name> unix server proj-config.txt

   sosadmin getcfg adg1408 adg1408 unix server proj-config.txt

   5.cat proj-config.txt and look for ADMIN line

i.If there are active user id's , add them to the ticket and request to add to group from CICPI portal

1. Once CICPI addition is done , verify unix group is updated. If not, ask Sajan/Pragul/Anne to add the user to LDAP group

Ii.if there are no user id's or only sosadmin is there or all user id's are expired, ask user to get manager approval 

1. After approval, ask Sajan/Pragul/Anne to add the user to LDAP group , and then ask  cicpi admin  Sajan/Anne to update CICPI page

  6.Once the user is added to a running project they can execute project -p <proj\_name> to setup the workarea within /proj/<proj> space.

 

<span id="related-kbs"></span><span id="version-history"></span>

|  |  |
| --- | --- |
| **Related KBs** | **Version History** |
| **N/A** | - *ML - 1/11/24 - Update and standardize the Knowledge Base article format, including adding Meta.* - *JA - 10/10/25 - Republished* |
