# [svn] MBD Hosts on RS

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011545">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011545</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011545</td></tr><tr><th>Sys ID</th><td>23f78b322f4a0f9021feb86e8ea4e38d</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Compute Servers (CLLs)</td></tr><tr><th>Service</th><td>Engineering Infrastructure</td></tr><tr><th>Service offering</th><td>Other - Engineering Development Environment</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-07-17T00:00:00</td></tr><tr><th>Valid to</th><td>2027-07-17T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>1.0 / 6.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Compute Servers (CLLs), Engineering Infrastructure, Other - Engineering Development Environment, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

MBD Hosts on RS

Context : An user at csdesign was trying to submit RS jobs targeting couple of machines at csdesign sites ie cfl10014 and cfl10015 using -m <cflname> option with bsub command however inspite of no jobs executing on them and they showing up with + status on bload output , the jobs targeted on them were moving to PEND state.

Troubleshooting Approach:

We observed that even simple job like "echo hello" which didn't had any license requirement was also moving into "PEND" state.

The very obvious first move in such cases would be to enumerate the 'pending reason' (RP) of jobs in PEND state, it can be revealed using bjobs command with -l option .On executing it we found that RP reason was showing up as 'cY' in above case.

When we find multiple characters showing up as RP we should try deduce the meaning by seeing it in totality  reading from right to left rather than in isolation.

Though the rightmost character would be very near apt reason but not necessarily complete

            1. Y: A host was excluded by "bsub -m" and/or HOSTS on the queue.

Inference: Its valid point, since we have used a -m option and have mentioned a specific target execution host we have potentially excluded other host(s) where the job could have completed successfully if we were not specific about the host ie without using -m option.

            2.c: A potential host may be dedicated to a single job. See the section on this topic on the RS administrators documentation page.

Inference: This could be a possible reason as it speaks about host being dedicated , I was not very acquainted with term MBD (May Be Dedicated) hosts to be frank at point.

                   I decided to dig deeper by looking at rs\_admin man page .

 Note -; I must admit that man page rs\_admin has wealth of knowledge on almost all aspects of RS , well written and good read to understand intricacies of RS.

How to identify a MBD host:

We can check rs config  at following location at  : '/home/rs/config/servers', we can see 'MAY\_BE\_DEDICATED = 1' on config for the cfl in question.

HOST cfl10014 {

MAY\_BE\_DEDICATED = 1;

CPU\_EXCLUDE\_THRESHOLD = 90;

OWNED = 0;

TOTAL\_SLOTS = 12;

}

HOST cfl10015 {

MAY\_BE\_DEDICATED = 1;

CPU\_EXCLUDE\_THRESHOLD = 90;

OWNED = 0;

TOTAL\_SLOTS = 12;

}

Jobs on MBD Hosts:

MBD machines were meant to allow folks to run large jobs on RS machines without having to reserve them as RAB systems so that they can run impeded from other jobs squashing them.

Jobs should meet following set criteria to be eliigible to run on MBD machine.

 i. A job must specify a resource expression which references the MBD resource and request half or more of the cores

             bsub -R "MBD==1" -nproc 6:12 …

Ii. If one of these hosts is not currently in use by a qualified job, it is free to run dispensable jobs.

Iii. A dispensable job is defined as a job that was submitted as part of a multi-job bsub statement (see the  bsub -a option) where the number of submitted jobs was greater than 2\*IMBALANCE\_MIN\_RUN (default: 20.)

Iv. Jobs with a priority < 3 are also considered to be dispensable.

v.If a qualified job is granted access to an MBD host, all dispensable jobs will be migrated away.
