# How can I check the availability of compute farm resources?

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="ca6a3affea6a"><strong>Original:</strong> <a href="how-can-i-check-th.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109839040/How+can+I+check+the+availability+of+compute+farm+resources</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="75f11dec878a" data-layout="align-start"><tbody><tr ac:local-id="5ffbc1150077"><th ac:local-id="1dd1c6b6cad5"><p local-id="16e46bfc6887"><strong>Source system</strong></p></th><td ac:local-id="ab54dbd0cb7c"><p local-id="357edbd77071">Confluence</p></td></tr><tr ac:local-id="80d27289efd6"><th ac:local-id="a20d9443c4f0"><p local-id="f765752401d2"><strong>Source page ID</strong></p></th><td ac:local-id="e8f34cdc5ed8"><p local-id="0804ca435d8c">109839040</p></td></tr><tr ac:local-id="76219f34ee42"><th ac:local-id="fb2030e588d0"><p local-id="386ead09acd0"><strong>Space</strong></p></th><td ac:local-id="ab7466d5f3cc"><p local-id="5a7b506460ca">EEKMS</p></td></tr><tr ac:local-id="6cb4fa1780c2"><th ac:local-id="02f9fc766078"><p local-id="ae194a80c619"><strong>Created</strong></p></th><td ac:local-id="56eb5731c8e7"><p local-id="f970551bf225">2023-05-04T09:21:14.114Z</p></td></tr><tr ac:local-id="0010c919a44d"><th ac:local-id="5c8d00d357ca"><p local-id="a37735d7c92d"><strong>Created by</strong></p></th><td ac:local-id="0971cb8971f5"><p local-id="a4f3bfb145b7">Prarthana Ajith</p></td></tr><tr ac:local-id="c5e4816f0caa"><th ac:local-id="5d71484857d0"><p local-id="db66f1dfac97"><strong>Last updated</strong></p></th><td ac:local-id="c63e0b2bbcf0"><p local-id="ce63efa57657">2024-05-27T10:50:57.577Z</p></td></tr><tr ac:local-id="be97757d8960"><th ac:local-id="01ed24ee8b04"><p local-id="39de68c43ba9"><strong>Last updated by</strong></p></th><td ac:local-id="05b47b8de091"><p local-id="251c58943d37">Poornauday Gurijala</p></td></tr><tr ac:local-id="da443c731c55"><th ac:local-id="cc5a5cd41639"><p local-id="f9ce7ea8ddd7"><strong>Version</strong></p></th><td ac:local-id="9f3b989e5a66"><p local-id="137c3c9912b7">12</p></td></tr><tr ac:local-id="c43056b6ad2f"><th ac:local-id="59a4286c2fe8"><p local-id="c19e6aa26539"><strong>Placed under</strong></p></th><td ac:local-id="b19e0d8a9fd4"><p local-id="410f6d7a3a6f">Engineering</p></td></tr><tr ac:local-id="969a901be178"><th ac:local-id="fddb86e1807c"><p local-id="a6c2d94d33fb"><strong>Copied at</strong></p></th><td ac:local-id="d34f6bcc02c7"><p local-id="0413e038f39b">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="13e1321bb9b5"><th ac:local-id="ac99b109fe4e"><p local-id="f02d91084ae4"><strong>Labels</strong></p></th><td ac:local-id="b6c030beb518"><p local-id="d7974a99f5dd">infrastructure, user, faq-article, engineering-infrastructure, eekms-kb-article</p></td></tr></tbody></table><p local-id="1a0964ee1208"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

## Overview

Use this guide to check whether compute hosts and job queues are reporting available resources before submitting a job. You do not need administrator access to perform these read-only checks in an approved scheduler environment.

Audience: Engineering users with access to the approved Linux / HyperScheduler (RS) environment.

*Note: Command output varies by site and scheduler version. The examples below are illustrations, not actual screenshots. This guide is pending final validation by Engineering IT.*

## Before you begin

- Sign in to your approved Engineering Linux environment and open a terminal.
- Use the environment associated with your project or site. Results may differ by cluster.
- If a command is unavailable or you are unsure which environment to use, stop and contact Engineering IT. Do not use sudo.

### Step 1. Check compute host load

In the terminal, enter: bload

**What to look for:** Find the host name and status. If a host is shown as unavailable or dashed out, do not use it as available capacity. A listed host does not guarantee your job can run.

![image-20261204-051136.png](../../../assets/337281613/image-20261204-051136.png)

### Step 2. Check queue status

In the terminal, enter: bqueues

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1082762"></span>

<table ac:local-id="87613d455824" data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 163.0px;"/><col style="width: 455.0px;"/></colgroup><tbody><tr ac:local-id="9ba8cc49a073"><th ac:local-id="6bc163a17daf"><p local-id="8416a65b4c0e"><strong>Audience</strong></p></th><td ac:local-id="8f34d701fc0d"><p local-id="eeff3644d06b"><ac:placeholder ac:local-id="d144eb9d4867">Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p local-id="f54a03054862"></p></td></tr><tr ac:local-id="f36374705d8e"><th ac:local-id="b93f5c420e04"><p local-id="52fad6fe6ac0"><strong>Document Type</strong></p></th><td ac:local-id="e27a1054c316"><p local-id="f53995206437"><ac:placeholder ac:local-id="5a4903c9d839">What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p local-id="e978cf25d4fb"></p></td></tr><tr ac:local-id="784ba153f4dd"><th ac:local-id="db1b58bc66ae"><p local-id="b126da004ae9"><strong>Related tool or process</strong></p></th><td ac:local-id="9f89501be130"><p local-id="51643fb9a59f"><ac:placeholder ac:local-id="c970e9f48935">Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p local-id="95aa31dd0a06"></p></td></tr><tr ac:local-id="dee9545e200a"><th ac:local-id="a5c6df5dc6b1"><p local-id="c04bee03402d"><strong>UDE Function</strong></p></th><td ac:local-id="2902a57f1775"><p local-id="f0fcd0645c29"><ac:placeholder ac:local-id="3f805f314778">Which UDE Functional area does this relate to? </ac:placeholder></p><p local-id="cf6ae8d4ca29"></p></td></tr><tr ac:local-id="7d91ad8e4a3c"><th ac:local-id="351d62ec27ec"><p local-id="aa4adcf448a9"><strong>Author</strong></p></th><td ac:local-id="9d61011d450a"><p local-id="fb3756a2b3b9"></p></td></tr><tr ac:local-id="3c8e30ac3548"><th ac:local-id="67c0f1c72c5c"><p local-id="6caa4f654760"><strong>Contributors</strong></p></th><td ac:local-id="515117dd6000"><p local-id="3fc909cc4578"></p><p local-id="d8ed44a7af70"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="da6bd5d188ed"></p></td></tr><tr ac:local-id="141b13da9546"><th ac:local-id="9da42faa45d6"><p local-id="c6c2f05fc07a"><strong>Date updated</strong></p></th><td ac:local-id="084f8d0b8c20"><p local-id="380d2573d90c"></p><p local-id="00c917ff0aa3"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="043da294a049"></p></td></tr></tbody></table>

**What to look for:** Find the queue you normally use. Check whether it is open/active and whether jobs are running or pending. Even an open queue may have waiting jobs.

![image-20261204-051330.png](../../../assets/337281613/image-20261204-051330.png)

### Step 3. (Optional): Check your jobs

If you already submitted a job, enter: bjobs

**What to look for:** RUN means your job is running; PEND means it is waiting. A pending job does not always mean the compute farm is down.

![image-20261204-051515.png](../../../assets/337281613/image-20261204-051515.png)

## How to interpret the results

<span id="what-you-see"></span><span id="what-it-means-next-step"></span>

<table ac:local-id="090b3742-dfcd-412b-b749-e8bc184a5d87" data-layout="align-start" data-table-width="760"><tbody><tr ac:local-id="4c684a5c-8890-4efe-885c-1120a4c9177b"><td ac:local-id="32c03188-077b-478c-b030-a51ee8659856"><p local-id="945001ce4eff"><strong>What you see</strong></p></td><td ac:local-id="96ad7c66-01eb-450d-a4bd-1278cbaf0d70"><p local-id="eef4f131c463"><strong>What it means / next step</strong></p></td></tr><tr ac:local-id="cab8640f-41a4-4dac-80c9-a6893fe7a341"><td ac:local-id="f87444f6-607a-46fd-ad64-9e2cef35f618" data-highlight-colour="#d3dfee"><p local-id="a8a0efba4ae6"><strong>Hosts listed with normal load</strong></p></td><td ac:local-id="03358720-8c37-4481-932f-20376dbf5bca" data-highlight-colour="#d3dfee"><p local-id="1323fa279851">The farm is reporting hosts. Check the queue and your job requirements too.</p></td></tr><tr ac:local-id="220fb35a-6853-47ed-aca8-a58ca3c6821a"><td ac:local-id="bf1332fa-c160-4056-8c2d-110dc9c24b41"><p local-id="28a458082e65"><strong>Host marked D / dashed out</strong></p></td><td ac:local-id="58f20ce5-d413-4842-823f-af1c5a7a18ee"><p local-id="62f5742aab5d">That host is not currently usable by the scheduler. Do not restart it.</p></td></tr><tr ac:local-id="885a0525-5925-45b8-8b77-1a0f653f1105"><td ac:local-id="b73309fc-64f1-4e9c-a5b6-36a9aaacc97d" data-highlight-colour="#d3dfee"><p local-id="9bc1d8789504"><strong>Queue closed or inactive</strong></p></td><td ac:local-id="84cf9138-a3ca-4e4e-af8e-75aadecfe686" data-highlight-colour="#d3dfee"><p local-id="5138432ae71e">Jobs may not be accepted or dispatched. Contact Engineering IT if unexpected.</p></td></tr><tr ac:local-id="c64f5a5a-8982-4708-95b8-aca8a4cc16e2"><td ac:local-id="3906d5c9-33b8-43ba-832a-dddcb1259ba5"><p local-id="5e554599ce9a"><strong>Job in PEND</strong></p></td><td ac:local-id="ab061e6f-db61-49f4-b372-3ee8c06911a6"><p local-id="c78f34fb0b0f">Resources, licenses, limits or policy may be preventing placement. Record the job ID.</p></td></tr><tr ac:local-id="c14a3f2b-a7cf-4ac6-8681-ade41fd68af3"><td ac:local-id="01d68881-534f-4bee-966c-e903c476df2c" data-highlight-colour="#d3dfee"><p local-id="7cb50e6934e3"><strong>Command not found / no response</strong></p></td><td ac:local-id="d9dc8f0e-e525-4a2b-ab41-abbad29cd0ac" data-highlight-colour="#d3dfee"><p local-id="3eba1813b9bb">Check your approved login environment, then contact Engineering IT if it persists.</p></td></tr></tbody></table>

## When to contact Engineering IT

Raise a ticket through your normal IT support channel when commands fail, the expected queue is missing or inactive, or your job remains pending unexpectedly. Include:

- Your username and site / compute environment
- Queue name, host name (if known) and job ID (if applicable)
- The exact command, error message or screenshot
- Date/time (including time zone) and business impact

Safety: Do not run service restart, host reboot, scheduler configuration or administrative commands. Engineering IT will investigate and escalate to the compute/scheduler support team as required.
