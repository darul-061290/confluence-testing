# How can I find all the licenses configured in RS system?

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="23137d2d5557"><strong>Original:</strong> <a href="how-can-i-find-all.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843855/How+can+I+find+all+the+licenses+configured+in+RS+system</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="c8a64a5539d4" data-layout="align-start"><tbody><tr ac:local-id="cf50112fe921"><th ac:local-id="c863bea8eea3"><p local-id="b0a5d7b94006"><strong>Source system</strong></p></th><td ac:local-id="4f204138154b"><p local-id="4dd38bbd8cf4">Confluence</p></td></tr><tr ac:local-id="aaf4f9003c42"><th ac:local-id="05965b5c56e7"><p local-id="4b310a043493"><strong>Source page ID</strong></p></th><td ac:local-id="3732941f1ae7"><p local-id="0ef0b028e2f9">109843855</p></td></tr><tr ac:local-id="ed44a9d96f6e"><th ac:local-id="0d7f21ba5f29"><p local-id="a427225cef39"><strong>Space</strong></p></th><td ac:local-id="acfb4bea03d2"><p local-id="fb45d5753061">EEKMS</p></td></tr><tr ac:local-id="0b8f185e7bcb"><th ac:local-id="702c5392c2ab"><p local-id="eb16b6c93d4e"><strong>Created</strong></p></th><td ac:local-id="560e78a82d48"><p local-id="7b8a1ab2624a">2024-10-03T12:11:18.801Z</p></td></tr><tr ac:local-id="d44769ba421e"><th ac:local-id="1cbf5b9d3d0f"><p local-id="2eaf5a33fd80"><strong>Created by</strong></p></th><td ac:local-id="0382e4531f87"><p local-id="da23db7a9a8e">Sidhartha Mohanty</p></td></tr><tr ac:local-id="3c55ad3b4d00"><th ac:local-id="503e19cf15ef"><p local-id="e7a31438bd2b"><strong>Last updated</strong></p></th><td ac:local-id="2b9c7c7c91f7"><p local-id="0a4223f6d110">2024-10-03T12:12:12.997Z</p></td></tr><tr ac:local-id="3ea3d7188612"><th ac:local-id="1870f829d11e"><p local-id="e5f23f66dd22"><strong>Last updated by</strong></p></th><td ac:local-id="c43c1e1233cd"><p local-id="a72a3980076a">Sidhartha Mohanty</p></td></tr><tr ac:local-id="d89049cd896e"><th ac:local-id="cff6c5c48d55"><p local-id="83debded8194"><strong>Version</strong></p></th><td ac:local-id="fe25c149a709"><p local-id="7eb6a74fc7ef">1</p></td></tr><tr ac:local-id="47464d266206"><th ac:local-id="325e87c21550"><p local-id="e7f5a6e8f86c"><strong>Placed under</strong></p></th><td ac:local-id="813ca1bb1f84"><p local-id="141f466cbb42">Engineering</p></td></tr><tr ac:local-id="9be4f65c0ccf"><th ac:local-id="afdc68f6fa3a"><p local-id="20b2073dcd71"><strong>Copied at</strong></p></th><td ac:local-id="13a91e75c28f"><p local-id="2845c1e6ed60">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="67ce8e803a64"><th ac:local-id="e6b54b3b96a8"><p local-id="52138658312e"><strong>Labels</strong></p></th><td ac:local-id="bdeece5c63ff"><p local-id="6a9e78778d4c">license-master, user, faq-article, engineering-infrastructure, eekms-kb-article</p></td></tr></tbody></table><p local-id="688441f1ea82"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

## Purpose:

This article explains how to view the licenses reported by the RS system.

## Prerequisites:

- Access to an approved Engineering Linux environment.
- Permission to execute RS commands.

## Procedure:

### Step 1.

Open a terminal.

### Step 2.

Run the following command:

```
  badmin licenses
```

### Step 3.

Review the displayed license information.

Example:

![image-20261215-080146.png](../../../assets/337281389/image-20261215-080146.png)

!!! info
    Output explanation:

    - **allotment:** Number of licenses allocated to the scheduler.
    - **in-use:** Number of licenses currently being used.

<span id="a-udience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1334011"></span>

<table ac:local-id="b2dae98d22c8" data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 159.0px;"/><col style="width: 442.0px;"/></colgroup><tbody><tr ac:local-id="ad4184b6a0f0"><th ac:local-id="1b77066cace4"><p local-id="e768b71a0135"><strong>A</strong></p><p local-id="001e2bdf6c33"><strong>udience</strong></p></th><td ac:local-id="c86c9de34683"><p local-id="36f9bad5f55e"><ac:placeholder ac:local-id="2b0ea6f26db6">Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p local-id="c09ead6fefa5"></p></td></tr><tr ac:local-id="d24a3b0f3e3d"><th ac:local-id="0a4548098a5a"><p local-id="a9b3869fa007"><strong>Document Type</strong></p></th><td ac:local-id="f8fc21c2a940"><p local-id="f102e8182a86"><ac:placeholder ac:local-id="95a7bf1a79ef">What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p local-id="a71f70db04e1"></p></td></tr><tr ac:local-id="f85027cc169a"><th ac:local-id="221b9d989877"><p local-id="65108738881e"><strong>Related tool or process</strong></p></th><td ac:local-id="13d9abc24bdf"><p local-id="bf478b4f6605"><ac:placeholder ac:local-id="903e66ffcc70">Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p local-id="9b2d0e17da27"></p></td></tr><tr ac:local-id="0e986498e8f9"><th ac:local-id="a9596ed8a29c"><p local-id="f15d1d743762"><strong>UDE Function</strong></p></th><td ac:local-id="5a97ea7c400a"><p local-id="ff49e0969a87"><ac:placeholder ac:local-id="6b39cbc16e7c">Which UDE Functional area does this relate to?</ac:placeholder></p><p local-id="032aaabe7a2e"></p></td></tr><tr ac:local-id="0deac50a7e07"><th ac:local-id="86f60c9173d6"><p local-id="a74035417c7f"><strong>Author</strong></p></th><td ac:local-id="4f5998e2da20"><p local-id="17b8334380d0"></p></td></tr><tr ac:local-id="a846ea1e0d79"><th ac:local-id="deec27bb9c90"><p local-id="f5938a083e00"><strong>Contributors</strong></p></th><td ac:local-id="b9ef0776cfba"><p local-id="91f9ffefffc5"></p><p local-id="d9a1a82001c2"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="19f38d207db9"></p></td></tr><tr ac:local-id="88d3e8d27d05"><th ac:local-id="d61f1587f6d2"><p local-id="dddab7d18c6b"><strong>Date updated</strong></p></th><td ac:local-id="b9d03f3161a9"><p local-id="3f0a44069e9c"></p><p local-id="a3e3e3490f00"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3 local-id="a7cbf0c552db">On this page</h3><h3 local-id="f41854300022">Related articles</h3><p local-id="19db396d7a78"><ac:placeholder ac:local-id="0489fa8408f6">OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p local-id="2e918decf330"></p><p local-id="268797a25e0a"><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p local-id="a25c1a0474bc"></p><p local-id="891e2cd98938"></p></td></tr></tbody></table>
