# *F,NOLICN: Unable to checkout license for the simulation

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="f-nolicn-unable-to.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109838341/F+NOLICN+Unable+to+checkout+license+for+the+simulation</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109838341</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2019-08-26T12:49:38.388Z</td></tr><tr><th>Created by</th><td>Anonymous</td></tr><tr><th>Last updated</th><td>2026-02-13T15:50:51.803Z</td></tr><tr><th>Last updated by</th><td>Jerry Hershkowitz</td></tr><tr><th>Version</th><td>12</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>xcelium, user, engineering-infrastructure, troubleshooting-article, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

Xcelium simulation fails to execute with a 'NOLICN' fatal present in the simulation log file.

The Xcelium NOLICN fatal message indicates that the Xcelium application was unable to check out a license from the license server.

# Cause

The possible causes for this issue are as follows:

1. **Incorrect/Invalid queue**:  
   Your job was run on RS and was denied a licence since it was run on an invalid queue, i.e., a queue that isn't sanctioned for Xcelium licence checkouts.
2. **Machine issue:**This happens when RS jobs land on machines that are not configured correctly.
3. **Network latency or network issues:**If the reason for \*F,NOLICN is due to issues communicating with the license server or issues related to the server making licenses available, most likely a subsequent run will not encounter this issue and pass successfully.

# Solution

To resolve this issue, do the following:

## Solution for incorrect/invalid queue

 For this type of issues, if your job runs via RS, look in the RS job<id>.out file for an earlier message in the form of:

ADI Error: Invalid Xcelium RS request (Queue: q1, License: Xcelium\_Single\_Core). Please rerun on valid queue (valid\_q\_1 valid\_q\_2)

This message indicates that a license pre-check has determined that your current RS queue (‘q1’ in this example) is not a valid queue for requesting Xcelium licenses and thus has blocked your access. If you are unsure as to the most appropriate queue for your job type, submit an [EE Helpdesk](http://eehelp.web.analog.com/) ticket under the verification category.

**Note**: The main difference between this cause and the next one for the NOLICN error message is that invalid/incorrect queue-related failures are always reliably reproduced, whereas the next one cannot be reliably reproduced.

## Solution for machine issue

Look at your Adsim regression HTML report and see if all jobs that failed due to the license issues landed on a particular machine or a set of machines.

## Solution for intermittent network latency or network issues

*(We fixed an underlying network and license server issue on Feb. 4, 2026.   We strongly believe that underlying issue was the root cause which the workaround below helped with.  Since that underlying problem appears to be gone, this workaround is less likely to be helpful now.   The workaround is not harmful, and perhaps there will be rare cases it can help in, so we are keeping it documented here.)*

Simply get Adsim & RS to resubmit such failures. This is achieved by utilizing the resubmit mechanism of RS in the following way:

Add the following code to the Adsim sim.setup file, which eventually controls this RS behaviour when it sees a license issue.

`NC_POST_SIM_COMMANDS : grep -P "Xcelium_Single_Core \d+\.\d+, 1 copy - Successful" $logfile`  
`NC_POST_SIM_COMMANDS : if (! $?) then`  
`NC_POST_SIM_COMMANDS :   echo "ADSIM INFO: Xcelium License Was Acquired Successfully" >> $logfile`  
`NC_POST_SIM_COMMANDS :   echo "ADSIM INFO: Xcelium License Was Acquired Successfully"`  
`NC_POST_SIM_COMMANDS : endif  
NC_POST_SIM_COMMANDS : sleep 60``NC_SIM_RS_USER_OPTS  : -expect "ADSIM INFO: Xcelium License Was Acquired Successfully"`

This effectively tells RS to expect a certain string in the job<id>.out file. If RS doesn't find it, it puts the job back in the PEND state and reruns. It attempts to do so three times before killing the job and putting it in an exit state.
