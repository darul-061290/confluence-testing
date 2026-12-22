# EDA Tool License Management

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="eda-tool-license-m.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843748/EDA+Tool+License+Management</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109843748</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2023-03-10T21:22:48.579Z</td></tr><tr><th>Created by</th><td>Jerry Hershkowitz</td></tr><tr><th>Last updated</th><td>2025-03-06T14:24:13.202Z</td></tr><tr><th>Last updated by</th><td>Jerry Hershkowitz</td></tr><tr><th>Version</th><td>14</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, informational-article, license, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Introduction

This article provides an overview of the current status and statistics, the proper use of the license, and the FAQs related to the licenses utilized within the EDA Tool.

# License status and statistics

This section provides the path and procedures to check the status and statistics.

- [View Current License Status (ADI Licenses web page)](http://www.wilmeng.analog.com/cad/licenses/current/adiLicenses.html)
  - Select vendor and license feature of interest.
- [View Historical License Statistics](https://grafana.adbldesign.analog.com/)
  - Click on

    ![image-2023-9-28_14-51-47.png](../../../assets/109843748/image-2023-9-28_14-51-47.png)
  - Select vendor and license feature of interest.

# Effective use of EDA licenses

This section provides information on how to use the EDA licenses effectively.

- Releasing licenses when you are not using them
  - Always try to free up licenses when not actively using them. This keeps license costs down and profits up.
  - Sometimes licenses are held by users unknowingly; EE issues automated warning emails for some licenses when users hold these for longer than a certain time.
- Using effective computer power, to use licenses appropriately
  - [License Contention](license-contention.md)

# Removing Stuck Licenses

If you have a license for an EDA tool that is "stuck" (it is checked out in your name, but you don't need it any more and you don't know to cause it to be checked back in), in most cases, the process that checked it out is still active.   You generally need to end the process in order to release the license.   (There is a theoretical way for administrators to remove the checkout for you, but if the process is still active, the process will just check the license out again for you within a few minutes.)

## Stuck Licenses on a Computer You Can Log Into

If you see a GUI for the EDA tool, or know the terminal where a command-line EDA tool is running, use the appropriate commands for that tool to exit.

You can also us the Linux "ps" command, if you are on Linux and you are logged into the computer.   Find the process that is probably the one with the license checkout, and kill that process.   First try

`kill <process-id>`

to terminate the process in a controlled way, giving the process a chance to clean itself up.   Then check again with "ps".   If the process is still there, you can force the kill

`kill -9 <process-id>`

This will terminate the process in a less controlled way, but nearly always works.   Check again with "ps".   The process should be gone.   And if you've killed the appropriate process(es), the license(s) should now be released.

## Stuck Licenses from an HyperScheduler/RS Job

When you've run a job via HyperScheduler/RS, you can generally not log into the execution host (the machine your job was running on).   So, you cannot directly kill the process as in the above section.   You need to try to do it in an indirect way.

In most cases, if you have stuck licenses on an RS host, you won't have anything else running on that host.   In that case, the easiest thing to try, is submitting to just that same host in RS, a new job to kill all your processes on that machine

`bsub -m <RS-host>  "kill -9 -1"`

You'll need to wait until RS finds an open slot on that machine to place your job onto it.   But, once it does, the "-1" option to kill will direct kill to terminate all of your processes on that host.

So, for example

`bsub -m cfl10039 "kill -9 -1"`

If this doesn't work to kill your processes on that host (and thus the license(s) is still not released), you'll need to have IT use their root privileges to kill your process. 

# Common license questions

This section provides the most common questions related to EDA licenses.

1. **How do I find out who has a license that I need?**
   - See [View Current License Status (ADI Licenses web page)](http://www.wilmeng.analog.com/cad/licenses/current/adiLicenses.html) link.
   - Unfortunately, this tool does not cover all vendors and tools, if your license is not covered, run "**lmstat**" on **port@host** of the license server.
   - Open an EE ticket if you need help.
2. **How do I request more of a license that we already have?**
   - Submit an EEHELP ticket.
   - EE will determine if indeed an additional license purchase can be justified. For some vendors, we can fairly easily purchase extra licenses within a day or two.   But, for other vendors, this may be a difficult process, involving availability of money that may not be budgeted for this.
3. **How do I request a license that we don't have?**
   - Submit an EEHELP ticket.
   - EE will advise if alternative tools that could meet your needs are available. For some vendors, we can fairly easily purchase extra licenses within a day or two.  But, for other vendors, and if a new vendor, this may be a difficult process, involving evaluation of this new license/tool before a full purchase.
4. **How do I request a license from a new vendor, that we don't currently do business with?**
   - Submit an EEHELP ticket.
   - EE will advise if alternative tools that could meet your needs are available. If EE agree that a new vendor should be onboarded (based on evaluation), this will most likely be a long process, involving availability of money that may not be budgeted for this.
5. **Why does it look like a specific colleague is using "too many" of a certain license?**
   - Sometimes this happens for good reasons.  There may be some specific need that they've discussed with Engineering Enablement. If something does appear unusual to you, please feel free to send a polite email to the colleague to ask them.   We in EE don't have the resources to track down all such occurrences. If the colleague doesn't understand it, or if you've tried, but the colleague doesn't respond to you in a reasonable period of time, please then feel free to submit an EEHELP ticket.
6. **I'm getting a message that a license I use will be expiring soon.  What should I do?**
   - We generally have periodic renewals of license file with our vendors, so licenses do expire, and need to be renewed.   EE gets reminders of expiring licenses 14-days prior, and we often don't get the new license files, and get them installed, until a day or two before the old licenses expire.   Some tools start to generate notifications to you, as you use the tool, a month prior to the expiration.   You can probably ignore any such messages that you get well ahead of time. If you are getting this message for a less-heavily-used license, within 1 week of the license's expiration, please let us know, via an EEHELP ticket.
7. **Why is status/statistics for certain licenses and vendors not available?**
   - We focus our efforts on providing visibility of the most heavily used vendors and tools. There are several different reasons why we can't provide statistics for other vendors or tools.   We apologize for this and continually look for ways to improve this.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1408145"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options. </ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
