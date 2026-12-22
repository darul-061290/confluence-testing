# [svn] Nobackup management at ADBL

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011991>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011991 |
| Sys ID | c3d4536f83a6b25002cb9ff16daad3a1 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Quota Manager |
| Workflow state | Published |
| Published | 2026-01-30T00:00:00 |
| Valid to | 2027-01-26T00:00:00 |
| Author | Pragul Rajendran |
| Views / uses | 1.0 / 186.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Quota Manager, Published |

*This page is a read-only copy. Edits belong on the original.*

**Nobackup management at ADBL**

There are two sets of nobackup Volumes in Bangalore -**1**.**Legacy nobackup volume**s , these set of nobackup volumes can indentified by '**nbkpcon**\*'  and '**nbkp\***' keyword in df -h output, since they are from legacy volumes on netapp at ADBL , they are **NOT** managed via QM hence tickets, hence tickets requesting nobackup extension for such volumes should be brought up with L2 support  
Note - To know the quota allocation/utilization  individual users of such volumes ,we should use **quota -s** <userid> commandEg- [prajendr@adblutils-lx01]> df -h /nobackup/pbhise  
Filesystem                      Size  Used Avail Use% Mounted on  
10.121.200.22:/**nbkpcon5**/pbhise  7.0T  4.8T  2.3T  68% /nobackup/pbhise[prajendr@adblutils-lx01]> sudo quota -s pbhise  
Disk quotas for user pbhise (uid 55443):  
     Filesystem   space   quota   limit   grace   files   quota   limit   grace  
10.121.200.22:/nbkpcon5/pbhise  
                   344G    500G    500G            105k   4295m   4295m**2**.**Modern nobackup volumes** , these set of nobackup volumes are identified with 'adbl\_nbkp' keyword in df -h output, they are managed by QM hence QM can be used to extend the nobackup space.  
[prajendr@adblutils-lx01]> df -h /nobackup/prajendr  
Filesystem                         Size  Used Avail Use% Mounted on  
10.121.200.27:/**adbl\_nbkp**/prajendr  200G   13G  188G   7% /nobackup/prajendr**QM feature -****QM profile for a given user would be available only when the user logins , for users who have never logged into QM , it wouldn't list thier nobackups and admins wouldn't be able to manage them unless the user logs in which in turn sets up the profile for the user on QM.****From user end  QM can be used to extend the nobackup space once in 120 days , size limitation is maximum upto 1TB****( in 30 days increament) however the size can be adjust just one time.**
