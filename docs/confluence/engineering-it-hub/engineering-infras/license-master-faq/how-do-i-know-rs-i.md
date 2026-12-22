# How do I know RS is connected to LM?

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="c1ecc76add39"><strong>Original:</strong> <a href="how-do-i-know-rs-i.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109843960/How+do+I+know+RS+is+connected+to+LM</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="e647c9dc21d6" data-layout="default"><tbody><tr ac:local-id="b7812afac81a"><th ac:local-id="789cef406e9c"><p local-id="e76d92b910af">Source system</p></th><td ac:local-id="0a45777bb96f"><p local-id="a539e6ee4b4f">Confluence</p></td></tr><tr ac:local-id="eb5e34810f2b"><th ac:local-id="74eef9928b68"><p local-id="f598ddc5b73e">Source page ID</p></th><td ac:local-id="8e9dfa324921"><p local-id="6fbdb365745b">109843960</p></td></tr><tr ac:local-id="0efd8766b5ef"><th ac:local-id="078c6a268ba8"><p local-id="96c9115b5594">Space</p></th><td ac:local-id="14d10dbc3a72"><p local-id="9ffd6f2edd56">EEKMS</p></td></tr><tr ac:local-id="01d19d454049"><th ac:local-id="79ea56298928"><p local-id="61c43e643bfa">Created</p></th><td ac:local-id="21848dcf15d6"><p local-id="03d687f82680">2024-10-03T12:12:30.676Z</p></td></tr><tr ac:local-id="e4911099f87d"><th ac:local-id="923c588a89d5"><p local-id="52678b7391a7">Created by</p></th><td ac:local-id="6365fed4229c"><p local-id="feb01c92d11e">Sidhartha Mohanty</p></td></tr><tr ac:local-id="8d7a33c50ad3"><th ac:local-id="a11b3921786b"><p local-id="f2850231bcdd">Last updated</p></th><td ac:local-id="af8d7d1159df"><p local-id="82f1f0e2025a">2024-10-04T04:55:32.214Z</p></td></tr><tr ac:local-id="111014a321e3"><th ac:local-id="de6af2321581"><p local-id="366e9bc2b45b">Last updated by</p></th><td ac:local-id="c2539c748b57"><p local-id="7f2f70401957">Former user (Deleted)</p></td></tr><tr ac:local-id="65a0b551460d"><th ac:local-id="d3350844ceec"><p local-id="697a6db51039">Version</p></th><td ac:local-id="324442d0c3e0"><p local-id="9e3fcd25752e">2</p></td></tr><tr ac:local-id="7353e667f59e"><th ac:local-id="a0a32b7d595b"><p local-id="1814a257ac77">Placed under</p></th><td ac:local-id="e8ff2f089b45"><p local-id="3aef1570ae5c">Engineering</p></td></tr><tr ac:local-id="f486841dce49"><th ac:local-id="cdbcc5045780"><p local-id="4d5264a3a64a">Copied at</p></th><td ac:local-id="14bfe3ee9b3e"><p local-id="5693f1a6c362">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="f9f0c94d0ebd"><th ac:local-id="da7be500b8dc"><p local-id="fb883521b440">Labels</p></th><td ac:local-id="5d11a0c259b3"><p local-id="878b1a1a47d2">engineering-infrastructure, lm-faq, support-agent, how-to-article, eekms-kb-article</p></td></tr></tbody></table><p local-id="ca1a63e9f037"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

## Purpose

Check whether RS is connected to License Manager (LM).

### Step 1:

Open a terminal in your authorized RS-enabled Linux environment.

### Step 2:

Run the following command:

```
binfo | grep License
```

![image-20261211-033647.png](../../../assets/337281467/image-20261211-033647.png)

!!! info
    **Expected Result:**

    If the output displays `License Manager connected`, RS reports an LM connection.

    The IP address and port may differ depending on the environment.

    **If no connection information appears:**

    Contact Engineering IT Support for assistance.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-support-agent-1108695"></span>

<table ac:local-id="35de823c0319" data-layout="full-width"><colgroup><col style="width: 159.0px;"/><col style="width: 442.0px;"/></colgroup><tbody><tr ac:local-id="03d7ab294178"><th ac:local-id="86d0e5957afe"><p local-id="de137e4e08ab">Audience</p></th><td ac:local-id="44254b62e6a1"><p local-id="83cb53e23876"><ac:placeholder ac:local-id="de71e5cd4388">Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p local-id="4d5f73f13d02"></p></td></tr><tr ac:local-id="34f8ef671324"><th ac:local-id="b1e31717d4aa"><p local-id="3121ad5b81d2">Document Type</p></th><td ac:local-id="9c1b844dc65c"><p local-id="257a62e3cc74"><ac:placeholder ac:local-id="f404de3ba5d2">What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p local-id="4ae63411489f"></p></td></tr><tr ac:local-id="4757ecac706b"><th ac:local-id="86fd3972d8b3"><p local-id="e1ad8221c224">Related tool or process</p></th><td ac:local-id="73454929b3df"><p local-id="d9b2d36f607f"><ac:placeholder ac:local-id="c5c84bc8a452">Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p local-id="2e78e32c5976"></p></td></tr><tr ac:local-id="c2898f639e4f"><th ac:local-id="3e285e16d60c"><p local-id="0d82adaebdbd">UDE Function</p></th><td ac:local-id="53a419ed78e3"><p local-id="b3d1e2c55de5"><ac:placeholder ac:local-id="4c2c7babf7bd">Which UDE Functional area does this relate to?</ac:placeholder></p><p local-id="c801b9a60cbe"></p></td></tr><tr ac:local-id="2e3a7b9655a3"><th ac:local-id="36169bb95911"><p local-id="e97ba273b9d9">Author</p></th><td ac:local-id="72f34ba016e7"><p local-id="939f40054ee5"></p></td></tr><tr ac:local-id="4f382476e979"><th ac:local-id="33ae5e034974"><p local-id="3fe859c60061">Contributors</p></th><td ac:local-id="4728b9baa908"><p local-id="61beb9f3ffb4"></p><p local-id="86502eaf5c54"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="bf420484704b"></p></td></tr><tr ac:local-id="1ad2ea93fa99"><th ac:local-id="93009f377981"><p local-id="88db8796ebe9">Date updated</p></th><td ac:local-id="124831926405"><p local-id="515b954b06ef"></p><p local-id="0a4dcd7170cc"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3 local-id="0778a5fd9aa0">On this page</h3><h3 local-id="8dedfcf538e2">Related articles</h3><p local-id="6438b9756599"><ac:placeholder ac:local-id="2fd9d9dcdbe8">OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p local-id="213ac4351754"></p><p local-id="f29e055aaa90"><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p local-id="233fe1ac4184"></p><p local-id="2b96c44e2f15"></p></td></tr></tbody></table>
