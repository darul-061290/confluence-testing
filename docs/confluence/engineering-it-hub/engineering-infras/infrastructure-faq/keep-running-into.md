# Keep running into swap and crashing

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="568fd9ffe9ad"><strong>Original:</strong> <a href="keep-running-into.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840451/Keep+running+into+swap+and+crashing</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="cfe16208aa1a" data-layout="align-start"><tbody><tr ac:local-id="a5672fdc9d4c"><th ac:local-id="445431b9be27"><p local-id="8d34965e4935"><strong>Source system</strong></p></th><td ac:local-id="bcd8d8b2db9c"><p local-id="c4249ebd3ec3">Confluence</p></td></tr><tr ac:local-id="693ca6236adb"><th ac:local-id="761e36cae112"><p local-id="5344fb2aa650"><strong>Source page ID</strong></p></th><td ac:local-id="012b52de6ac4"><p local-id="27717a54a995">109840451</p></td></tr><tr ac:local-id="8cd1f3958d31"><th ac:local-id="5bb3944b2e97"><p local-id="d6ec6b8309b9"><strong>Space</strong></p></th><td ac:local-id="90c6abbeeded"><p local-id="f304b3013ccf">EEKMS</p></td></tr><tr ac:local-id="98c601d5c831"><th ac:local-id="bae6a32378b9"><p local-id="9efb1112a4b3"><strong>Created</strong></p></th><td ac:local-id="f277ee5e2b7a"><p local-id="21e06cba7192">2019-03-07T14:51:44.172Z</p></td></tr><tr ac:local-id="fee6a6564f61"><th ac:local-id="344eb5fb1384"><p local-id="48489e94af5f"><strong>Created by</strong></p></th><td ac:local-id="03d937fbde63"><p local-id="c814fcdf66c8">Anonymous</p></td></tr><tr ac:local-id="49a9a32e217d"><th ac:local-id="8a5efaa48382"><p local-id="9bd16b64287f"><strong>Last updated</strong></p></th><td ac:local-id="d9137e7e15f9"><p local-id="de8624466f66">2024-05-27T10:45:13.558Z</p></td></tr><tr ac:local-id="01e8e2861b73"><th ac:local-id="298fac8ae0ec"><p local-id="106dcce7f295"><strong>Last updated by</strong></p></th><td ac:local-id="3b6dca63b0c2"><p local-id="5ac45c15961b">Poornauday Gurijala</p></td></tr><tr ac:local-id="73793c9851c7"><th ac:local-id="26f8e2517e82"><p local-id="b9405023bca4"><strong>Version</strong></p></th><td ac:local-id="016386049a7d"><p local-id="ff8020991361">8</p></td></tr><tr ac:local-id="dd63cc1ed688"><th ac:local-id="8bc7c86964d9"><p local-id="115731328162"><strong>Placed under</strong></p></th><td ac:local-id="6ea208e553a7"><p local-id="f0d100152672">Engineering</p></td></tr><tr ac:local-id="8c72003970f4"><th ac:local-id="3e37078a95c3"><p local-id="70000fd5a514"><strong>Copied at</strong></p></th><td ac:local-id="fd1aa5265376"><p local-id="ddf274a48eae">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="e91829ddbb95"><th ac:local-id="4110274e02ae"><p local-id="2e4625bf0094"><strong>Labels</strong></p></th><td ac:local-id="7c9a8f0b9387"><p local-id="98b6b0611d74">user, infrastructure, troubleshooting-article, engineering-infrastructure, eekms-kb-article</p></td></tr></tbody></table><p local-id="2da86b3a3dcc"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

Your virtual machine is running low on memory, causing slow performance, swapping, crashes, or failed simulations.

## Step 1: Check Available Memory

Open a terminal on your Linux virtual machine.

```
free -h
```

![image-20261210-051946.png](../../../assets/337281269/image-20261210-051946.png)

!!! info
    This displays:

    - **total:** Total system memory
    - **used:** Memory currently used
    - **available:** Memory available for applications
    - **Swap:** Swap space usage

## Step 2: Check Memory Usage

```
top
```

![image-20261210-052147.png](../../../assets/337281269/image-20261210-052147.png)

!!! info
    This displays running processes and their memory usage.

    To exit, press `q`.

!!! note
    **Important:** Do not terminate processes unless you know they are safe to stop.

## Step 3: Check Your Virtual Machine Memory

1. Open [AutoVM](https://autovm.eng.analog.com/).
2. Sign in using your approved credentials.
3. Locate your virtual machine.
4. Check its allocated memory.
5. If an approved memory-increase option is available, follow the portal instructions.

!!! note
    Do not change memory settings while important simulations are running.

![image-20261210-052517.png](../../../assets/337281269/image-20261210-052517.png)

### Step 4: Verify the Issue

After an approved memory adjustment, run:

```
  free -h
```

!!! info
    Confirm that the expected memory allocation is displayed.

    If appropriate, retry the affected application or simulation.

    If the issue continues, contact Engineering IT.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1044702"></span>

<table ac:local-id="32a3754697ce" data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 107.0px;"/><col style="width: 298.0px;"/></colgroup><tbody><tr ac:local-id="f66cbfe19646"><th ac:local-id="97227ae2cf48"><p local-id="51234758537f"><strong>Audience</strong></p></th><td ac:local-id="d672b867c38b"><p local-id="0dc2cf692b86"><ac:placeholder ac:local-id="c593ab105153">Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p local-id="921a521db6bc"></p></td></tr><tr ac:local-id="c4d493efcc20"><th ac:local-id="b252050371d8"><p local-id="8f4fead14bd0"><strong>Document Type</strong></p></th><td ac:local-id="0d9f7c5b7d9b"><p local-id="f99b62b04df9"><ac:placeholder ac:local-id="bd51170a5d06">What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p local-id="c5e0a4a3af9f"></p></td></tr><tr ac:local-id="316185a5ae44"><th ac:local-id="6f29a1862bda"><p local-id="d415fbd109fb"><strong>Related tool or process</strong></p></th><td ac:local-id="0c38e959e259"><p local-id="145851f85667"><ac:placeholder ac:local-id="4d41210d375b">Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p local-id="7ebddf5da344"></p></td></tr><tr ac:local-id="652f059f9e29"><th ac:local-id="026e6ceae40c"><p local-id="7374dfc4c890"><strong>UDE Function</strong></p></th><td ac:local-id="3bd5c0484817"><p local-id="ecb1fe95ff44"><ac:placeholder ac:local-id="3cf93a164043">Which UDE Functional area does this relate to? </ac:placeholder></p><p local-id="52a518d62318"></p></td></tr><tr ac:local-id="d61ebfeae6cf"><th ac:local-id="b4e3e5c105bb"><p local-id="ddbc8245952e"><strong>Author</strong></p></th><td ac:local-id="a0f52da27382"><p local-id="61e8175616f0"></p></td></tr><tr ac:local-id="d01b13f18c18"><th ac:local-id="5da8cab48791"><p local-id="853ada52dd2a"><strong>Contributors</strong></p></th><td ac:local-id="8cf4326acff1"><p local-id="52f89f203c45"></p><p local-id="3a172f56d881"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="15304551f5ea"></p></td></tr><tr ac:local-id="699b204500c1"><th ac:local-id="cc290ed5f28b"><p local-id="3677c7db2638"><strong>Date updated</strong></p></th><td ac:local-id="850c84f8bf8a"><p local-id="3efc1a4a4da3"></p><p local-id="dd8621ccbd32"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="4a57772c10d8"></p></td></tr></tbody></table>
