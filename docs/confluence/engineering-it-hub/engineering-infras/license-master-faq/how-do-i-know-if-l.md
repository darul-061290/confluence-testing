# How do I know if licensing checks are enabled using LM for queue?

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="9925144097c2"><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843958/How+do+I+know+if+licensing+checks+are+enabled+using+LM+for+queue</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="b3d309290322" data-layout="align-start"><tbody><tr ac:local-id="2f0b9390dfca"><th ac:local-id="d71c809529a2"><p local-id="14d3af3593a4"><strong>Source system</strong></p></th><td ac:local-id="8db51bb64ea6"><p local-id="a753aade271e">Confluence</p></td></tr><tr ac:local-id="85d0c6d267f4"><th ac:local-id="9f87bf3ec4a3"><p local-id="6ee0add234d2"><strong>Source page ID</strong></p></th><td ac:local-id="651fb37eea49"><p local-id="3615ead53524">109843958</p></td></tr><tr ac:local-id="0830b5bb4d78"><th ac:local-id="c33146070e35"><p local-id="f5a7e03dcbb4"><strong>Space</strong></p></th><td ac:local-id="cc9dcec298df"><p local-id="268a16528188">EEKMS</p></td></tr><tr ac:local-id="705854ac58dc"><th ac:local-id="236c7e64ed80"><p local-id="de4b32baecab"><strong>Created</strong></p></th><td ac:local-id="c4f9b3984a4b"><p local-id="512767517766">2024-10-03T12:09:40.495Z</p></td></tr><tr ac:local-id="0d9b3b6bc5c1"><th ac:local-id="502c3d1cc2f4"><p local-id="6463f2c53b37"><strong>Created by</strong></p></th><td ac:local-id="029c5f4aaf94"><p local-id="38808c9510f3">Sidhartha Mohanty</p></td></tr><tr ac:local-id="eedc774c6558"><th ac:local-id="c496185c0f3d"><p local-id="4338001feaa1"><strong>Last updated</strong></p></th><td ac:local-id="d927206f278d"><p local-id="55ae9f625b5c">2024-10-03T12:10:34.592Z</p></td></tr><tr ac:local-id="6e1c20c1725b"><th ac:local-id="69aedcdc3724"><p local-id="e6c2700346a0"><strong>Last updated by</strong></p></th><td ac:local-id="941ffe36f26b"><p local-id="c188d50b8d9c">Sidhartha Mohanty</p></td></tr><tr ac:local-id="575bd72d4777"><th ac:local-id="37337c555220"><p local-id="183914402901"><strong>Version</strong></p></th><td ac:local-id="5bb52e70004b"><p local-id="67f387a6a82d">1</p></td></tr><tr ac:local-id="341c758ec5be"><th ac:local-id="dd151bf91e18"><p local-id="dcf501acf894"><strong>Placed under</strong></p></th><td ac:local-id="45b3e8dc5491"><p local-id="0a850384e40e">Engineering</p></td></tr><tr ac:local-id="fb2052f1e5f0"><th ac:local-id="c2303195f448"><p local-id="48bf5fe36bae"><strong>Copied at</strong></p></th><td ac:local-id="b0c123722aa2"><p local-id="9d555fdf5b9e">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="2a70931db493"><th ac:local-id="2b116fd1d9dd"><p local-id="1a303e7d8bd2"><strong>Labels</strong></p></th><td ac:local-id="853d219e945d"><p local-id="4403e60f4b54">license-master, user, faq-article, engineering-infrastructure, eekms-kb-article</p></td></tr></tbody></table><p local-id="fd5b1e620e97"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

## Purpose

This article explains how to check whether licensing checks are configured for a queue using License Master (LM).

### Step 1: Open a terminal

Connect to the Linux environment where the queue commands are available.

### Step 2: Run the command

```
bqueues
```

![image-20261211-034236.png](../../../assets/337281740/image-20261211-034236.png){ width="556" }

### Step 3: Review the results

!!! info
    Check the queue information for license-related entries.

    If license names are displayed, this indicates that the queue is configured to use license-related checks.

### Step 4: Confirm the result

!!! info
    If the expected license information is not visible, contact Engineering IT for assistance.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1334007"></span>

<table ac:local-id="a1b9dee74748" data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 159.0px;"/><col style="width: 442.0px;"/></colgroup><tbody><tr ac:local-id="c1dcd9c46c27"><th ac:local-id="60b9bd3b3147"><p local-id="d13baebae489"><strong>Audience</strong></p></th><td ac:local-id="b8bc3203423c"><p local-id="7d1c38a64d09"></p><p local-id="82e81b099360"></p></td></tr><tr ac:local-id="ddb37983f441"><th ac:local-id="542e401dd7a2"><p local-id="b7d39181fba1"><strong>Document Type</strong></p></th><td ac:local-id="3c553b985974"><p local-id="7a196718e3e8"></p><p local-id="b0c69e1af6f2"></p></td></tr><tr ac:local-id="300680e54f15"><th ac:local-id="a4b4fab08452"><p local-id="34c1acdc843a"><strong>Related tool or process</strong></p></th><td ac:local-id="bae40164bbd3"><p local-id="fe549648385e"></p><p local-id="08c72fba0b68"></p></td></tr><tr ac:local-id="56445f955921"><th ac:local-id="83bf7557dc1c"><p local-id="4247b5d9d385"><strong>UDE Function</strong></p></th><td ac:local-id="0e93891ae781"><p local-id="61e919bb8aec"></p><p local-id="8e07c15dddd0"></p></td></tr><tr ac:local-id="a71d69c7255b"><th ac:local-id="97d8712f0be5"><p local-id="3092c2be84bb"><strong>Author</strong></p></th><td ac:local-id="e640055c8302"><p local-id="7cf402aac819"></p></td></tr><tr ac:local-id="7a527816c1a6"><th ac:local-id="b955900d0098"><p local-id="397c1890439b"><strong>Contributors</strong></p></th><td ac:local-id="921056b1dfe7"><p local-id="965ddade461f"></p><p local-id="16a85c302e94"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="0ca00093cf92"></p></td></tr><tr ac:local-id="a99fa5bb1411"><th ac:local-id="2fa84e9a519f"><p local-id="bdaccaba40aa"><strong>Date updated</strong></p></th><td ac:local-id="6a48a87a2bf3"><p local-id="a2278f5dd18a"></p><p local-id="22503f8bcdef"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3 local-id="22f8f7eefa28">On this page</h3><ul><li><a href="#purpose">Purpose</a></li></ul><h3 local-id="cd175004baec">Related articles</h3><p local-id="3efae1c5a3ae"></p><p local-id="a72713574de8"></p><p local-id="564079c9fe7f"><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p local-id="d38fbe5ffb46"></p><p local-id="839436f2b24c"></p></td></tr></tbody></table>
