# [svn] User Management Guidelines for CICPI Project(s)

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011508">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011508</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011508</td></tr><tr><th>Sys ID</th><td>f702dd309328f290f669377efaba1097</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>CICPI</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2025-10-27T00:00:00</td></tr><tr><th>Valid to</th><td>2026-10-10T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>1.0 / 22.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, CICPI, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**User Management Guidelines for CICPI Project(s)**

<span id="escalation"></span><span id="categorization"></span>

<table border="1" style="height: 130.672px;width: 100.0%;border-collapse: collapse;margin-left: auto;margin-right: auto;"><thead><tr style="text-align: center;height: 26.1406px;"><td colspan="2" style="background-color: rgb(35,111,161);height: 26.1406px;width: 46.6414%;"><span style="font-size: 14.0pt;color: rgb(255,255,255);"><strong>Escalation</strong></span><strong><span style="font-size: 12.0pt;"><br/></span></strong></td><td colspan="2" style="background-color: rgb(35,111,161);height: 26.1406px;width: 53.264%;"><span style="font-size: 14.0pt;color: rgb(255,255,255);"><strong>Categorization</strong></span><strong><span style="font-size: 12.0pt;"><br/></span></strong></td></tr></thead><tbody><tr style="height: 52.2812px;"><td style="width: 13.3396%;text-align: center;height: 52.2812px;"><span style="font-size: 12.0pt;"><strong>L1</strong><strong><br/></strong></span></td><td style="width: 33.3018%;text-align: center;height: 52.2812px;"><span style="font-size: 12.0pt;">IT Service Desk <br/></span></td><td style="text-align: center;width: 19.9622%;height: 52.2812px;"><span style="font-size: 12.0pt;"><strong>Service</strong><strong><br/></strong></span></td><td style="width: 33.3018%;text-align: center;height: 52.2812px;"><span style="font-size: 12.0pt;">Engineering Design Infrastructure &amp; HPC </span></td></tr><tr style="height: 52.25px;text-align: center;"><td style="height: 52.25px;text-align: center;width: 13.3396%;"><span style="font-size: 12.0pt;"><strong>L2</strong><strong><br/></strong></span></td><td style="width: 33.3018%;height: 52.25px;">
<p><span style="font-size: 14.0pt;"><span style="font-size: 12.0pt;">Eng IS Support </span><br/></span></p>
</td><td style="height: 52.25px;text-align: center;width: 19.9622%;"><span style="font-size: 12.0pt;"><strong>Service Offering</strong><strong><br/></strong></span></td><td style="width: 33.3018%;height: 52.25px;"><span style="font-size: 12.0pt;">CICPI </span></td></tr></tbody></table>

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

<table border="0" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="width: 99.0%;border-collapse: collapse;"><tbody><tr style="height: 58.0pt;"><td style="width: 45.82%;border: solid windowtext 1.0pt;background: rgb(53,152,219);padding: 0.0in 5.4pt 0.0in 5.4pt;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"> </p>
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: white;">Related KBs</span></strong></p>
</td><td style="width: 54.16%;border: solid windowtext 1.0pt;border-left: none;background: rgb(53,152,219);padding: 0.0in 5.4pt 0.0in 5.4pt;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"> </p>
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: white;">Version History</span></strong></p>
<p style="margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style='font-size: 12.0pt;font-family: "Times New Roman" , serif;color: black;'> </span></p>
</td></tr><tr style="height: 82.7pt;"><td style="width: 45.82%;border: solid windowtext 1.0pt;border-top: none;padding: 0.0in 5.4pt 0.0in 5.4pt;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: black;"> </span></strong></p>
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: black;">N/A</span></strong></p>
</td><td style="width: 54.16%;border-top: none;border-left: none;border-bottom: solid windowtext 1.0pt;border-right: solid windowtext 1.0pt;padding: 0.0in 5.4pt 0.0in 5.4pt;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"> </p>
<ul style="margin-bottom: 0.0in;margin-top: 0.0px;list-style-position: inside;"><li style="font-size: 10.0pt;font-family: Verdana , sans-serif;color: black;font-style: italic;"><em><span style="font-size: 10.0pt;">ML - 1/11/24 - Update and standardize the Knowledge Base article format, including adding Meta.</span></em></li><li style="font-size: 10.0pt;font-family: Verdana , sans-serif;color: black;font-style: italic;"><em><span style="font-size: 10.0pt;">JA - 10/10/25 - Republished</span></em></li></ul>
<p style="margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"> </p>
</td></tr></tbody></table>
