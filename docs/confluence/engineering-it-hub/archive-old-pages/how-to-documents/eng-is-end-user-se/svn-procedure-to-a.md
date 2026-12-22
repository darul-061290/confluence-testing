# [svn] Procedure to add new user to reservation for an Intercative CFL using mreserve in ADBL.

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011204>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011204 |
| Sys ID | 45d462e69339d614f669377efaba103e |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | ENG IS End User Self-Help |
| Workflow state | Published |
| Published | 2024-11-25T00:00:00 |
| Valid to | 2025-11-14T00:00:00 |
| Author | Pragul Rajendran |
| Views / uses | 0.0 / 9.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, ENG IS End User Self-Help, Published |

*This page is a read-only copy. Edits belong on the original.*

**Procedure to add new user to reservation for an Interactive CFL using mreserve in ADBL.**

Mreserve is an automated script used to add users to reservation list for a CFL machines at ADBL site.

Following is the procedure to add user using mreserve.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

New Server Reservation:

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Login to rab user

**sudo su - rab** and **ssh** **adblrs**

- Take a backup of reservation config

**cp /cad/local/apps/adi/mreserve/config/reservation.config /cad/local/rab/backup\_limits/reservation.config\_21Jun2021**

- To start the reservation

**/cad/local/apps/adi/mreserve/bin/mreserve**

The following fields you need to enter

**Enter Machine Name :**

**Users List :<<UIDs separated by space or +>>**

**Start Date/Time (DD/MM/YYYY hh:mm) :**

**End Date/Time (DD/MM/YYYY hh:mm) :**

**Reason for reserving cfl07050 machine : *<<Mention project, tool, team lead>>***

**Group name: *<<*use from the existing list>>**

**Do you want to enable CPU Steal feature on this machine [y/n]:*<<* by default yes, unless a team demands full system access and disable cpu steal>>**

**Do you want to commit the above changes to the config file [y/n] : y**

**Please try again, Inputs should be [y/n] :y**

- By default servers will be opened in RS. After reserving the server if you want to close from RS

**badmin hclose servername**

*<< This is ONLY for systems for which CPU steal has to be DISABLED>>*

- After reservation completed also take backup of reservation config

**Example:**

**[rab@adblrs]> /cad/local/apps/adi/mreserve/bin/mreserve**

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*

Reserve a machine or update existing reservation       21/06/2021 12:38 

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*

**Enter Machine Name : cfl07050**

**Users List :bvarghes+pravind2+schopra+spujar+kunni**

**Start Date/Time (DD/MM/YYYY hh:mm) :21/06/2021**

**End Date/Time (DD/MM/YYYY hh:mm) :30/08/2021 11:59**

**Reason for reserving cfl07050 machine : GLS debug for Apollo (Raman)**

**Group name: WLSG-MPG**

NOTE   : CPU steal feature allows RS to dynamically unlock (allow pending jobs) when the utilization goes below threshold

**Do you want to enable CPU Steal feature on this machine [y/n]:  n**

        \*\*INFO   : Please wait while we check the RS configuration of "cfl07050" machine

available rs hosts: rs

        \*\*INFO   : Please review the below details that you have entered for reservation

    ###########################################################

          Name        :   cfl07050

          Users       :   bvarghes+pravind2+schopra+spujar+kunni

          Reason      :   "GLS debug for Apollo (Raman)"

          Start date  :   "21/06/2021 12:39"

          End date    :   "30/08/2021 11:59"

          RS Module   :   rs

          Group       :   WLSG-MPG

          CPU Steal   :   no

    ############################################################

**Do you want to commit the above changes to the config file [y/n] :**

**y**

        \*\*INFO   : Reservation config file "/cad/local/apps/adi/mreserve/config/reservation.config" is updated !!

        \*\*INFO   : Restricting RS job submission on "cfl07050" in "rs" cluster

        \*\*INFO   : Updating SuperRS configuration to enable/disable CPU Steal feature ...

Do you want to commit the changes to RS config file [y/n] : application-specific initialization failed: no display name and no $DISPLAY environment variable

Error in startup script: no display name and no $DISPLAY environment variable

    while executing

"load /cad/adi/apps/gnu/linux/x86\_64/6/lib/tk8.6/../libtk8.6.so Tk"

    ("package ifneeded Tk 8.6.0" script)

    invoked from within

"package require Tk 8.0"

    (file "/cad/adi/apps/gnu/linux/x86\_64/6/bin/tkdiff" line 32)

**Please try again, Inputs should be [y/n] :y**

        \*\*INFO   : Creating a backup file, Updating the RS config file

mv: try to overwrite `/home/rs/config/hosts', overriding mode 0644 (rw-r--r--)?

badmin hcl

        \*\*INFO   : Enabling  "cfl07050" for RS job submission with CPU Steal

ose cfl07050

[rab@adblrs]> **badmin hclose cfl07050**

\*INFO\*, host cfl07050 state change to CLOSED.

[rab@adblrs]> **cp /cad/local/apps/adi/mreserve/config/reservation.config /cad/local/rab/backup\_limits/reservation.config\_21Jun2021**

-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

**EXISTING SERVER RESERVATIION**

-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Login to rab user

**sudo su - rab** and **ssh** **adblrs**

- Verify server is closed or opened in RS, In case if you are reserving closed server, after reserving it will open in RS so you need to close again.

**bload | grep servername**

- Take a backup of reservation config
- To start the reservation

**/cad/local/apps/adi/mreserve/bin/mreserve**

- After reserving the server if you want to close from RS

**badmin hclose servername**

- After closing the server verify once, are there any new jobs submitted or not If jobs are submitted newly please migrate

To Verify Jobs

**bjobs -u ALL -m servername -r -l**

To Migrate Jobs

**bmig jobid1 jobid2 jobid3 …..**

- After reservation completed also take backup of reservation config
- **cp /cad/local/apps/adi/mreserve/config/reservation.config /cad/local/rab/backup\_limits/reservation.config\_21Jun2021**

**Example:**

**[rab@adblrs]> /cad/local/apps/adi/mreserve/bin/mreserve**

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*

Reserve a machine or update existing reservation       21/06/2021 12:36 

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*

**Enter Machine Name : cfl10009**

        \*\*INFO   : Machine "cfl10009" is already reserved for privileged users 

         **bvarghes pravind2 rnoolu sevani schopra spujar kunni nrathod2**

**Do you want to update users list [y/n] : y**

**Provide the complete list of users: sevani+nrathod2**

        \*\*INFO   : This machine is reserved upto "30/06/2021 11:59"

**Do you want to modify the End Date [y/n] : n**

        \*\*INFO   : The reason for reserving this machine is "Top level GLS RX GLS TX GLS (Raman)"

**Do you want to update reason [y/n] : n**

NOTE   : CPU steal feature allows RS to dynamically unlock (allow pending jobs) when the utilization goes below threshold

        \*\*INFO   : Current status of CPU Steal feature is no

**Do you want to update CPU Steal status [y/n] : n**

        \*\*INFO   : Please wait while we check the RS configuration of "cfl10009" machine

available rs hosts: rs

        \*\*INFO   : Please review the below details that you have entered for reservation

    ###########################################################

          Name        :   cfl10009

          Users       :   sevani+nrathod2

          Reason      :   "Top level GLS RX GLS TX GLS (Raman)"

          Start date  :   "09/11/2020 22:25"

          End date    :   "30/06/2021 11:59"

          RS Module   :   rs

          Group       :   WLSG-MPG

          CPU Steal   :   no

    ############################################################

**Do you want to commit the above changes to the config file [y/n] :**

**y**

        \*\*INFO   : Reservation config file "/cad/local/apps/adi/mreserve/config/reservation.config" is updated !!

        \*\*INFO   : Restricting RS job submission on "cfl10009" in "rs" cluster

        \*\*INFO   : Updating SuperRS configuration to enable/disable CPU Steal feature ...

Do you want to commit the changes to RS config file [y/n] : application-specific initialization failed: no display name and no $DISPLAY environment variable

Error in startup script: no display name and no $DISPLAY environment variable

    while executing

"load /cad/adi/apps/gnu/linux/x86\_64/6/lib/tk8.6/../libtk8.6.so Tk"

    ("package ifneeded Tk 8.6.0" script)

    invoked from within

"package require Tk 8.0"

    (file "/cad/adi/apps/gnu/linux/x86\_64/6/bin/tkdiff" line 32)

**Please try again, Inputs should be [y/n] :y**

        \*\*INFO   : Creating a backup file, Updating the RS config file

mv: try to overwrite `/home/rs/config/hosts', overriding mode 0644 (rw-r--r--)?

badmin hc

        \*\*INFO   : Enabling  "cfl10009" for RS job submission with CPU Steal

lose cfl10009

[rab@adblrs]> **badmin hclose cfl10009**

[rab@adblrs]> **cp /cad/local/apps/adi/mreserve/config/reservation.config /cad/local/rab/backup\_limits/reservation.config\_21Jun2021**
