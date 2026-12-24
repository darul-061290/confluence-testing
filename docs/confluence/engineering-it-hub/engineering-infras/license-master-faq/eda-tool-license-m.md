# EDA Tool License Management

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="79cd9ff28a18"><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843748/EDA+Tool+License+Management</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="82d9c64b36d8" data-layout="align-start"><tbody><tr ac:local-id="d93807d47ce6"><th ac:local-id="7b47151631ed"><p local-id="161de0dbd819"><strong>Source system</strong></p></th><td ac:local-id="3320626efcbe"><p local-id="70ca79ac5bb4">Confluence</p></td></tr><tr ac:local-id="ea909ee82ea8"><th ac:local-id="03c2c6aca7da"><p local-id="df383da5b12f"><strong>Source page ID</strong></p></th><td ac:local-id="89c8391f9131"><p local-id="815b6e7c999a">109843748</p></td></tr><tr ac:local-id="bdaca8d3002a"><th ac:local-id="1bdaa7603b29"><p local-id="85f9c5cf1d00"><strong>Space</strong></p></th><td ac:local-id="91a2ef9010de"><p local-id="92ab1b97c353">EEKMS</p></td></tr><tr ac:local-id="8b24987e2776"><th ac:local-id="80b57fa6cc95"><p local-id="9611876d6b7b"><strong>Created</strong></p></th><td ac:local-id="bb4d5f79c7e3"><p local-id="f3ec5fe36466">2023-03-10T21:22:48.579Z</p></td></tr><tr ac:local-id="fa83ec5b51d7"><th ac:local-id="01a28e9a5640"><p local-id="625050fad899"><strong>Created by</strong></p></th><td ac:local-id="7510e317e464"><p local-id="47e8e4c0c8c7">Jerry Hershkowitz</p></td></tr><tr ac:local-id="59758c6de56c"><th ac:local-id="7634a4510dd7"><p local-id="e749cb238ae7"><strong>Last updated</strong></p></th><td ac:local-id="3b8692ffda63"><p local-id="bea3b7312429">2025-03-06T14:24:13.202Z</p></td></tr><tr ac:local-id="92a7c6aa1274"><th ac:local-id="f458e4314efd"><p local-id="f89e3bc158ac"><strong>Last updated by</strong></p></th><td ac:local-id="603e9b2e34a2"><p local-id="9717339901c9">Jerry Hershkowitz</p></td></tr><tr ac:local-id="dc4e29cff1a6"><th ac:local-id="3b001f024cf3"><p local-id="b198bc8bab70"><strong>Version</strong></p></th><td ac:local-id="ed0743e4ed05"><p local-id="06ba08dbb33a">14</p></td></tr><tr ac:local-id="5bc888a8e7f3"><th ac:local-id="b6464f7df3df"><p local-id="1231e1408560"><strong>Placed under</strong></p></th><td ac:local-id="873dfe633a4b"><p local-id="4ee04755b988">Engineering</p></td></tr><tr ac:local-id="64feb95e78fb"><th ac:local-id="b88e5078ad7e"><p local-id="b515fee5ac08"><strong>Copied at</strong></p></th><td ac:local-id="dfb82c7c5301"><p local-id="55e55e566f65">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="1f49d41472ed"><th ac:local-id="ec634b9d98b6"><p local-id="5e4250d4c69f"><strong>Labels</strong></p></th><td ac:local-id="056f9afa8cad"><p local-id="fd33d1fa6a7a">user, informational-article, license, engineering-infrastructure, eekms-kb-article</p></td></tr></tbody></table><p local-id="d4350b3bf4f1"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Introduction

This article explains how to check EDA tool license availability, use licenses efficiently, release licenses that are no longer needed, and request licensing assistance.

# A. Check License Status

1. Open the ADI License Status webpage.
2. Select the vendor.
3. Select the license feature you want to check.
4. Review the available license information.

**Expected result:** The webpage displays license information for the selected vendor and feature, where supported.

**Screenshot needed:** License Status webpage showing the vendor and license-feature selections.

# B. View Historical License Statistics

1. Open the [Grafana dashboard](https://grafana.adbldesign.analog.com/).
2. Navigate to the available EDA license statistics dashboard.
3. Select the vendor and license feature.
4. Review the historical usage information.

**Expected result:** Historical license usage information is displayed for the selected feature, where available.

**Screenshot needed:** Grafana dashboard showing the vendor and license-feature selections.

# C. Use EDA Licenses Efficiently

To help maintain license availability:

1. Close EDA applications when they are no longer needed.
2. Release licenses by properly exiting applications.
3. Review automated license-usage warning emails when received.
4. Avoid leaving unnecessary EDA sessions running.

# D. Release a Stuck License

A stuck license may occur when an EDA application continues holding a license after it is no longer needed.

## Option 1: Close the EDA application

1. Return to the EDA application.
2. Save your work.
3. Exit the application normally.
4. Check whether the license has been released.

## Option 2: Check your Linux processes

If the application is no longer visible but may still be running, open a terminal.

**Step 1. Display your processes.**

```
ps -u "$USER" -o pid,ppid,stat,cmd
```

Identify the process associated with the EDA application.

**Step 2. Terminate the identified process gracefully.**

Only after confirming that the process belongs to your application:

```
kill <PID>
```

Replace `<PID>` with the actual process ID.

**Step 3. Verify whether the process stopped.**

```
ps -p <PID> -o pid,stat,cmd
```

If the process no longer appears, check whether the license has been released.

!!! note
    **Important safeguards for end users:**

    - Do not terminate processes you cannot identify.
    - Save your work before terminating an application.
    - Use `kill <PID>` first so the application can shut down cleanly.
    - If the process does not stop, contact IT Support rather than immediately using `kill -9`.
    - Do not run commands that terminate all processes on a host.

**Screenshots needed:**

1. Terminal showing the user's processes.
2. Terminal showing the identified EDA process.
3. Terminal showing the process verification result.

# E. Stuck Licenses on HyperScheduler/RS Hosts

If an EDA license remains checked out by a job running on a HyperScheduler/RS execution host:

1. Check whether the associated job is still running.
2. Use the supported scheduler interface to end your own job, if permitted.
3. Check whether the license is released.
4. If the license remains checked out, submit an EEHELP ticket.

Include the following information:

- EDA tool name
- License feature
- RS execution host
- Job ID, if available
- Description of the issue

note13ffdf8cpanel\_c1

**Note:** Do not use commands that terminate all processes on an execution host. IT Support should investigate unresolved processes.

**Note:** Do not use commands that terminate all processes on an execution host. IT Support should investigate unresolved processes.

# F. Common License Questions

1. **How can I check who is using a license?**

   Use the ADI License Status webpage.

   If the license is not listed, contact Engineering Enablement. The `lmstat` utility may provide additional information when the appropriate license-server details are available.
2. **How can I request additional licenses?**

   Submit an EEHELP ticket explaining which license is required and why additional capacity is needed.
3. **How can I request a license that ADI does not currently have?**

   Submit an EEHELP ticket. Engineering Enablement will evaluate the request and possible alternatives.
4. **How can I request a license from a new vendor?**

   Submit an EEHELP ticket describing the required tool and business need.

   Engineering Enablement will review the request and any vendor-onboarding requirements.
5. **What if another user appears to be consuming too many licenses?**

   There may be a legitimate reason for the usage.

   You may politely contact the user for clarification or submit an EEHELP ticket if assistance is needed.
6. **What should I do if my license is expiring?**

   License files require periodic renewal.

   If you receive an expiration warning, particularly when the expiration date is approaching, submit an EEHELP ticket if you need confirmation of renewal status.
7. **Why are some license statistics unavailable?**

   Not all vendors and license features are included in the available monitoring tools.

   Contact Engineering Enablement if you need assistance obtaining license information.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1408145"></span>

<table ac:local-id="0a3993f2e44f" data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 92.0px;"/><col style="width: 254.0px;"/></colgroup><tbody><tr ac:local-id="950c7ec72d02"><th ac:local-id="ee84c46f5731"><p local-id="77024540f33c"><strong>Audience</strong></p></th><td ac:local-id="21a5dc20ee7e"><p local-id="44a93ecfd067"><ac:placeholder ac:local-id="fd6f15e4d779">Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p local-id="6b8e640293b1"></p></td></tr><tr ac:local-id="bb5e24bee4a0"><th ac:local-id="6d9e2af7a165"><p local-id="c866552e841a"><strong>Document Type</strong></p></th><td ac:local-id="94465d32f099"><p local-id="0d8dfe9480ec"><ac:placeholder ac:local-id="dd95c8177304">What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p local-id="f93e3b92b215"></p></td></tr><tr ac:local-id="db439a788a31"><th ac:local-id="b9b2d4cd6db6"><p local-id="fd895ea36e00"><strong>Related tool or process</strong></p></th><td ac:local-id="be400340ddd4"><p local-id="06c2a60d761d"><ac:placeholder ac:local-id="4b42bdf90ece">Which tool or process is this article related to? Select from the list of options. </ac:placeholder></p><p local-id="ae9a0c720548"></p></td></tr><tr ac:local-id="ed000d07fcfd"><th ac:local-id="3e107cdd9c72"><p local-id="47812a327287"><strong>UDE Function</strong></p></th><td ac:local-id="a8283684a85e"><p local-id="c78c2cadf782"><ac:placeholder ac:local-id="6e76f5377efa">Which UDE functional area does this relate to? </ac:placeholder></p><p local-id="36e38594632b"></p></td></tr><tr ac:local-id="2ab3ee882cd3"><th ac:local-id="008a005518d8"><p local-id="c5d4948cda83"><strong>Author</strong></p></th><td ac:local-id="24dd49f263c3"><p local-id="8ccc75b9a403"></p></td></tr><tr ac:local-id="362fc0e4c2a0"><th ac:local-id="7649f2c28a63"><p local-id="ca5547aa1737"><strong>Contributors</strong></p></th><td ac:local-id="66dacad0f9b5"><p local-id="5b59cdfc5de4"></p><p local-id="d1245f20bd3c"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="3c3792abab44"></p></td></tr><tr ac:local-id="7a6549a83c5d"><th ac:local-id="b6d8e21b2e03"><p local-id="0805777e60bc"><strong>Date updated</strong></p></th><td ac:local-id="0db66edd3ce3"><p local-id="6e42b666c756"></p><p local-id="26510d6f8b8a"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="34134f9d4683"></p></td></tr></tbody></table>
