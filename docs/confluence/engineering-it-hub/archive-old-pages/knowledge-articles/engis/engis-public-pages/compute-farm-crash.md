# Compute Farm crashing by Digital Guardian

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337019470/Compute+Farm+crashing+by+Digital+Guardian](compute-farm-crash.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1352046735 |
| Space | ENGIS |
| Created | 2025-03-05T10:27:03.369-05:00 |
| Created by | Unknown User (mbauldry) |
| Last updated | 2025-05-20T20:42:17.289-04:00 |
| Last updated by | Sajan Varier |
| Version | 69 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

**Recurring Linux system crashes (DG Case : CAS-0010726038)**

We see a large number of systems becoming unresponsive making an entire site almost unusable for design engineers to submit jobs. The issue appears suddenly and then vanishes in couple of days after multiple restarts. The issue is repeating very prominently at Bangalore in every 2-3 weeks; we had similar cases reported from Milan and San Jose as well. Issue is seen across multiple DG versions and different hardware models.

***Issue is still seen randomly, and investigation is on-going with Fortra - Digital Guardian vendor***

<span id="date"></span><span id="major-sites-hosts-affected"></span><span id="observations"></span><span id="actions-taken"></span><span id="remarks"></span>

| Date | Major Sites/ Hosts Affected | Observations | Actions taken | Remarks |
| --- | --- | --- | --- | --- |
| 5/13/2025 | ADBL 5-8 hosts | - DG crash observed at ADBL for 5-8 systems around 5/12 8PM and 5/13 6PM. Impact was low as number of systems were small and support team restarted them - DG team analysis observed a certificate issue and DG Management server load as previous cases   - high number of communication from certain hosts even after the sync threshold increased to 30 min | 5/14 review meeting with DG :   - DG Management server  team to continue to monitor issues and analyze new logs - DG Engg team to create new debug build with more tolerance in the Agent for ACI Scans (ENG IT to installed on 10 - 15 machines and monitor if those systems stay stable.)   Update 5/20   - New DG debug version is installed on 15 hosts at ADBL and monitored for crashes |  |
| 4/26/2025 | ADBL & San Jose ~15 hosts  Milan, BDC (<10) | - Reoccurrence of the crash at Bangalore, Milan,  SJ - Few systems in other locations like BDC and ADGT - Majority of the failures occurred between 9 & 11 ET on 4/26 - Lower user impact as affected systems were small. - DG team noticed high volume of policy update requests during this time loading the system. - Majority of these incidents are close to weekends - Netskope does not support RHEL 8 | - Previous suspicion of periodic DB clean up is ruled out as issue repeated after disabling that - DG team enabled monitoring to alert the development team when the high-volume request occurs - DG team to provide another patch - with an option to reduce client-server communication - Review actions / compliance requirement in case of temporary disablement of DG has to be done. - Continue Netskope engagement   Update 5/5   - DG Client-Server  handshake parameters :  presently set low values are for a complex environment – these are changed to DG recommended values– to reduce high volume of communication and load on the server on 5/2 - DG Patch version is installed for additional logs on cfl11054, cfl11055 at ADBL |  |
| 4/21/2025 | Bangalore (~30)  Milan, SJ (~15) | - Reoccurrence of the crash at Bangalore, Milan,  SJ - Some RAB's in AWS Hyd , and few user VD in Bangalore also reported similar issue - A long running database clean up job was observed on DG management system - which should be ideally run in short time, and also not a mandatory one - Custom binary to fix the issue was tested | - Long running database cleanup jobs on DG management server were terminated and disabled as part of isolating the issue - A custom binary was provided to fix the issue, and installed on 10 systems   - Issue reoccurred with the new binary as well - Explore Netskope capabilities as end point DLP as a long term solution in place of DG |  |
| 4/4/2025 | Bangalore (50)  Limk/Milan/SV (~20 each) | - Another major system hand reported from multiple locations - Escalated issue withing DG and IT Management - DG team noticed communication issues from Linux clients to DG management server | - DG Engineering / development team is engaged as support is unable to root-cause - DG team worked through the week to replicate the issue in their environment, but unsuccessful |  |
| 22/3/2025 | Bangalore (~15) | - Another incident of small set of system crashes reported from Bangalore - System abrt, messages and dg logs were updated to DG Support | - DG support team updated policy to bypass libz.so from all locations |  |
| 4/3/2025 | Bangalore (~30)  Limerick (15) | - Bangalore started experiencing large number of crashes  from 1 April again - MDE is ruled out since it is disabled , issue occurred on non-MDE running systems - RS service hung repeatedly - Case is open with DG on 3/4 - DG crash issues observed while installing on new Palladium hardware at Wilmington | - A DG policy update is pushed to all clients to bypass /usr/lib64/[libz.so](http://libz.so).1.2.1 | System crash issues subsided again |
| 20/2/2025 | Bangalore, Milan (50+)  San Jose & Limk (~20) | 50+ systems were dashed out repeatedly between 19-23 Feb, with similar errors   - RS issues noticed during the issue   - As number of hung systems exceed 30, RS performance degrades and becomes unresponsive needing restart, multiple times   - Even when the system is not reachable, some systems are not shown as dashed out. Also , bjobs shows status as RUN. State changes only after CFL restart. - Started impacting few projects in critical phase as users were not getting proper status from RS and many jobs have to be rerun due to system crash | - Further modification done on MDE configurations to expand exclusion for DG related files and processes. DG is configured to skip MDE inspection - Few systems were kept with only DG , few with only Defender for monitoring stability - MDE was fully disabled as issues continue to repeat | Systems back to stable mode by 2/23 |
| 6/2/2025 | Bangalore, Milan | 70+ systems hung at these locations.  Console, /var/log/messages errors pointed out to security tools DG and MDE  Many systems failed again after reboot and needed multiple restarts MDE was introduced in December for enhanced security requirements , and became potential suspect as it is a new tool in Linux Env  *Feb  6 14:23:04 cfl07044 kernel: dgdaemon[3238]: segfault at 1c ip 00007faa56a23cec sp 00007fa87bffe6b0 error 4 in [libz.so](http://libz.so).1.2.11[7faa56a1a000+16000]*  *Feb  6 14:23:04 cfl07044 kernel: Code: 48 01 d1 e9 69 fc ff ff 83 fb 0f 77 36 85 ed 0f 84 89 f2 ff ff 89 d9 eb 0d 0f 1f 44 00 00 85 ed 0f 84 88 f2 ff ff 49 83 c4 01 <41> 0f b6 44 24 ff 83 ed 01 48 d3 e0 83 c1 08 49 01 c6 83 f9 0f 76*  *Feb  6 14:25:48 cfl07044 kernel: INFO: task wdavdaemon:3242074 blocked for more than 120 seconds.* | Consulted with Info Sec, MDE was configured not to inspect DG serviese | After two days issues, environment looked stabilized. |

Responces:Actions

- <action>
- <action>
- <action>
- When system fails we either turn on DG Debug to collect dg\_getinfo.sh and dump files submit to DG Ticket
- Alternately, we may disable DG to test if issue reoccurs
- 4/8 request increased priority
- 4/9 more aggressive wildcarding
- 4/21 : 50+ systems at Bangalore got hung. Follow up with DG. DG - DGMC team suspects long running database clean up could be causing time outs and triggering the issue. They have terminated the job and systems were stable through the week (Updated by Sajan)
- 4/26 : around 15 systems each were hung at Bangalore and San Jose. Errors are same. Logs are updated (Updated by Sajan)

Current Plan

- Track systems here to coordinate efforts and visibility and track disabled DG instances
- Open rhel ticket after collect a few good dumps
- Continue to provide examples to DG
- Mitigation is achieve by monitoring, temp removal of DG, increased debugging.
