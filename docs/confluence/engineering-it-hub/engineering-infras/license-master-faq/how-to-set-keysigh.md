# How to Set Keysight License Server?

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="c226be7ba0d9"><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840455/How+to+Set+Keysight+License+Server</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="0ae85def62db" data-layout="align-start"><tbody><tr ac:local-id="3e37595359a0"><th ac:local-id="46cfd09899ff"><p local-id="5937658b3d35"><strong>Source system</strong></p></th><td ac:local-id="d564f947ba0b"><p local-id="752e1a9b6ab1">Confluence</p></td></tr><tr ac:local-id="630fbe551729"><th ac:local-id="1cb26a572004"><p local-id="dc8c4cee2266"><strong>Source page ID</strong></p></th><td ac:local-id="41f07873ae05"><p local-id="e32f52fb56b5">109840455</p></td></tr><tr ac:local-id="150feece6871"><th ac:local-id="c9470388e891"><p local-id="3115e364e251"><strong>Space</strong></p></th><td ac:local-id="851ad61800b8"><p local-id="3f4e267b6055">EEKMS</p></td></tr><tr ac:local-id="1faca01d88b8"><th ac:local-id="b169f2f26862"><p local-id="53e570c4be14"><strong>Created</strong></p></th><td ac:local-id="ca897d0e8753"><p local-id="7028c6d7f8e7">2022-11-04T16:30:19.696Z</p></td></tr><tr ac:local-id="65e2c5852edf"><th ac:local-id="b6915e838510"><p local-id="5ac718182ba4"><strong>Created by</strong></p></th><td ac:local-id="ff0e8a454069"><p local-id="77af66217ab2">Anartya Mandal</p></td></tr><tr ac:local-id="7b39e4e848b7"><th ac:local-id="7ca721f67bbd"><p local-id="3bc5690512ad"><strong>Last updated</strong></p></th><td ac:local-id="0e3ab2ca80c1"><p local-id="1ef5e2c177b9">2025-06-05T20:08:27.342Z</p></td></tr><tr ac:local-id="7d41e5eb12cb"><th ac:local-id="79c369412043"><p local-id="f85c55a3e171"><strong>Last updated by</strong></p></th><td ac:local-id="3dc31701f65b"><p local-id="2163c72cde2d">Anartya Mandal</p></td></tr><tr ac:local-id="977e62e59882"><th ac:local-id="88072e39d894"><p local-id="95f05a5620ea"><strong>Version</strong></p></th><td ac:local-id="a733abe21968"><p local-id="eeae3caa2031">13</p></td></tr><tr ac:local-id="bce4b3b7f3f3"><th ac:local-id="479ba38a7347"><p local-id="0f6b33a2287d"><strong>Placed under</strong></p></th><td ac:local-id="2be542e9bcb9"><p local-id="865205552418">Engineering</p></td></tr><tr ac:local-id="5c811dbaf56a"><th ac:local-id="8ce4b6b29197"><p local-id="d9f3c41958b8"><strong>Copied at</strong></p></th><td ac:local-id="3aacb3c44996"><p local-id="4855af6563a2">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="12d71ae3bb2a"><th ac:local-id="faa270792e27"><p local-id="80faf6bcdff1"><strong>Labels</strong></p></th><td ac:local-id="d5a9027de3f2"><p local-id="a9db61aa9975">user, license, troubleshooting-article, engineering-infrastructure, eekms-kb-article</p></td></tr></tbody></table><p local-id="f43b71bf3979"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

This article explains how to configure a network license server for Keysight software.

# Solution

Follow these steps to configure your Keysight license server.

## Step 1: Connect to the ADI network

If working remotely, connect to the SDC Remote VPN.

If working in the office, ensure you are connected to the appropriate ADI network or VPN.

**Reference:** [Secure Development Cloud VPN](../../archive-old-pages/how-to-documents/engineering-infras/vpn-faqs/secure-development.md)

## Step 2: Open Keysight License Manager

1. Click the Windows **Start** button.
2. Find your installed Keysight application:

   - ADS
   - SystemVue
   - EMPro
3. Open **License Manager**.

![image-20261229-071131.png](../../../assets/337281512/image-20261229-071131.png){ width="304" }

## Step 3: Configure the network license server

1. Open the **Configure** tab.
2. Select **Add/Replace a network license server**.

![image-20261229-071158.png](../../../assets/337281512/image-20261229-071158.png){ width="372" }

## Step 4: Enter the license server

1. Open the Keysight Licenses at ADI page.
2. Find the appropriate license server for your region.
3. Copy the license server name.
4. Paste it into the network license server field.
5. Follow the prompts to complete the configuration.

![image-20261229-071224.png](../../../assets/337281512/image-20261229-071224.png){ width="277" }

## Expected Result

The network license server is added to the Keysight License Manager.

If the application still cannot obtain a license, contact IT Support.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1044729"></span>

<table ac:local-id="4ad49d21e675" data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 144.0px;"/><col style="width: 396.0px;"/></colgroup><tbody><tr ac:local-id="4c684ea5750a"><th ac:local-id="1301cb17088e"><p local-id="6b8e982a4f32"><strong>Audience</strong></p></th><td ac:local-id="70ccf31ba2ee"><p local-id="ba4095549239"></p><p local-id="109013abcc5b"></p></td></tr><tr ac:local-id="0cd23dc86889"><th ac:local-id="6094ef4a3f78"><p local-id="da8ab0229794"><strong>Document Type</strong></p></th><td ac:local-id="9fc56bac12cc"><p local-id="ae2df0d2b560"></p><p local-id="ac2377b74ddb"></p></td></tr><tr ac:local-id="06d8e8d1858c"><th ac:local-id="f7073fb0429f"><p local-id="38ce127472af"><strong>Related tool or process</strong></p></th><td ac:local-id="b886b866f1bf"><p local-id="3c4d41284b14"></p><p local-id="4fc863e67fad"></p></td></tr><tr ac:local-id="7bc8761d29db"><th ac:local-id="15d5e8758ea5"><p local-id="b460e96b3731"><strong>UDE Function</strong></p></th><td ac:local-id="bb273fe23288"><p local-id="5b53d5da9895"></p><p local-id="696d364493cc"></p></td></tr><tr ac:local-id="9c4e8ad7917a"><th ac:local-id="79481380a11e"><p local-id="e582a876fff4"><strong>Author</strong></p></th><td ac:local-id="2a35c5132ade"><p local-id="054f4ddaf48f"></p></td></tr><tr ac:local-id="ae49b9edf139"><th ac:local-id="4664aa8f8699"><p local-id="9c21876d8145"><strong>Contributors</strong></p></th><td ac:local-id="3fd08fccfa86"><p local-id="9d2387627d7f"></p><p local-id="d3fbbcc81faa"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="a9eac0692785"></p></td></tr><tr ac:local-id="266d9259e20b"><th ac:local-id="6c8dce29fa66"><p local-id="34a949b93fef"><strong>Date updated</strong></p></th><td ac:local-id="ed32d55a46c7"><p local-id="ac749a863008"></p><p local-id="a5f7f81c9441"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="8985891d66fa"></p></td></tr></tbody></table>
