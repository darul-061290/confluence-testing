# [svn] Adding a New User to the Design Checklist Access List

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011202">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011202</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011202</td></tr><tr><th>Sys ID</th><td>e780f16f83f1021402cb9ff16daad306</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>ENG IS Technical KBs</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-05-02T00:00:00</td></tr><tr><th>Valid to</th><td>2025-05-02T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>3.0 / 22.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, ENG IS Technical KBs, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**History**

The Design Access List is hosted on the Limerick Web Server ‘https://www.adbvdesign.analog.com/design\_checklist’. This App was written in PHP by a COOP many years ago and is no longer supported i.e. no enhancements or bug fixes are carried out. A few years back the Design Checklist was replaced by the ‘Design Guide’ App and not so long ago Dave Brownell ported the original Design Checklist data onto Jira/Confluence but it appears neither of them are used.  The [Original Design Checklist](https://www.adbvdesign.analog.com/design_checklist/) continues to be used by a dozen users or so and occasionally a new user needs access to it.

**Granting Access to New Users**

Access to the Design Checklist is requested by users after completing a registration form presented to all new users.  The request is then automatically forwarded by Email to ‘[design\_checklist\_approvers@adbvdesign.analog.com](https://limksmtp.adbvdesign.analog.com/sympa/info/design_checklist_approvers)’ mail alias (Josh Grenfell, Conor Hayes and Sotirios Magoufis). With support transitioning over to Eng Coe L1.5 this alias will need to be modified to include the correct emails of the staff that will be supporting this Application.

Once a registration request is received a number of files need to be manually updated so that the user can gain access to Design Checklist. This step was in the past done automatically, however, after a number of transitions and reiterations this feature no longer works so this work needs to be carried manually.

**Note- In case we are adding any comment on the files , please ensure that its starting with a hash '#'**

**for eg** -

#User moshea added manually by Cheruku Udayasri on 22-Mar-2024

**VERY IMPORTANT**

After making changes ensure that the site is  NOT giving "500 Internal Server error" <https://www.adbvdesign.analog.com/design_checklist>

In case you are prompted for a password , it means site is okay.

**Files to be changed are:**

- /design/www/design\_checklist/.htaccess  
  - On this file append the line ‘**require ldap-user $USERNAME’** where $USERNAME is the user’s username
- /design/www/design\_checklist/access.list  
  - On this file append **‘$USERNAME=user**’ where $USERNAME is the user’s username
- /design/www/design\_checklist/userlist  
  - On this file append the **‘$USERNAME**’ where $USERNAME is the user’s username
- /design/www/design\_checklist/register/accounts  
  - On this directory ensure the file **‘$USERNAME**’   exists (normally it is created by the registration script) and contains the correct user info, if it does not exist create it and add the following contents.

status=authorize

name=**User’s Full Name**

department=**cad**

[mail=**firstname.surename@analog.com**](mailto:mail=firstname.surename@analog.com)

date=2013-02-05

**Note -**

- Based on code for archived projects revisions need grant access under project level. Code: /design/www/design\_checklist/select-revision.inc Path: /design/www/design\_checklist/projects/Catamount/1 For this issue added a user under the guest.list, there are other access lists under that path so adding a user to any one of the lists should work. Ref: RITM0203143
