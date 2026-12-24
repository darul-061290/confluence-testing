# Does a reconfiguration of RS impact licenses alloted and running jobs?

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="82bd3aa2f911"><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847227/Does+a+reconfiguration+of+RS+impact+licenses+alloted+and+running+jobs</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="2fdf10c361a6" data-layout="align-start"><tbody><tr ac:local-id="7c3211b9e824"><th ac:local-id="026fa1d1f8bd"><p local-id="db1ca5a352a0"><strong>Source system</strong></p></th><td ac:local-id="507090fe1902"><p local-id="f635ebf3725b">Confluence</p></td></tr><tr ac:local-id="becccd60513f"><th ac:local-id="a7de8cac3af5"><p local-id="33249c51f356"><strong>Source page ID</strong></p></th><td ac:local-id="20a3982777eb"><p local-id="2b1928b7a8b3">109847227</p></td></tr><tr ac:local-id="bfc994c4d6bb"><th ac:local-id="e5fcc607767f"><p local-id="1a520d70f5be"><strong>Space</strong></p></th><td ac:local-id="7243db0a4243"><p local-id="bfb49c0547f5">EEKMS</p></td></tr><tr ac:local-id="7bd153b60c7a"><th ac:local-id="19e8b26955d0"><p local-id="5823ba5196b2"><strong>Created</strong></p></th><td ac:local-id="8d68aa454072"><p local-id="d4ad6a4e70c2">2024-10-03T12:06:21.182Z</p></td></tr><tr ac:local-id="e7ece872786a"><th ac:local-id="a039dde5940d"><p local-id="819679fd7f3b"><strong>Created by</strong></p></th><td ac:local-id="8b0fc5da626b"><p local-id="2c6351a8ac2d">Sidhartha Mohanty</p></td></tr><tr ac:local-id="3567cb5e6966"><th ac:local-id="652a524f4583"><p local-id="02402e15a32f"><strong>Last updated</strong></p></th><td ac:local-id="f5889a30cf32"><p local-id="18ea325befc6">2024-11-25T09:40:08.467Z</p></td></tr><tr ac:local-id="906af794ee98"><th ac:local-id="da937a06505c"><p local-id="84ab6527205b"><strong>Last updated by</strong></p></th><td ac:local-id="fcf3c095ee7a"><p local-id="44f77cfa9d9e">Sidhartha Mohanty</p></td></tr><tr ac:local-id="995b37a72001"><th ac:local-id="fe8c6cc483dc"><p local-id="b34cfe8c13c1"><strong>Version</strong></p></th><td ac:local-id="dfa06c1d9d1d"><p local-id="e4b992ff1bec">2</p></td></tr><tr ac:local-id="2f28f2132422"><th ac:local-id="200291997141"><p local-id="857675175c62"><strong>Placed under</strong></p></th><td ac:local-id="3fda1698fef5"><p local-id="7c13c0186c26">Engineering</p></td></tr><tr ac:local-id="16a5a2b59265"><th ac:local-id="b92bcdd8406c"><p local-id="6a98af98c93f"><strong>Copied at</strong></p></th><td ac:local-id="a8dbd5f9e5b5"><p local-id="79c3c2d87287">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="597253981902"><th ac:local-id="eda7c7f19758"><p local-id="1d226b084fb5"><strong>Labels</strong></p></th><td ac:local-id="7909bc352629"><p local-id="4eb0cef461da">user, faq-article, engineering-infrastructure, license, eekms-kb-article</p></td></tr></tbody></table><p local-id="2a5908ac8d3f"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

## Answer:

Running jobs are generally unaffected by RS reconfiguration.

The impact depends on whether the reconfiguration involves License Manager (LM) settings.

### 1. Reconfiguration unrelated to License Manage

If the changes do not involve License Manager settings, the following remain unaffected:

- Allocated licenses
- Licenses currently in use
- Running jobs

### 2. Reconfiguration involving License Manager

If the reconfiguration changes any of these settings:

- `LICENSE_MANAGER_URL`
- `LICENSES`
- License checks configured in queues

Pending jobs that have not yet been placed will follow the updated configuration.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1333999"></span>

<table ac:local-id="6e24abead6e5" data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 66.0px;"/><col style="width: 183.0px;"/></colgroup><tbody><tr ac:local-id="16229733f813"><th ac:local-id="bd14fbe91098"><p local-id="d30b192758a8"><strong>Audience</strong></p></th><td ac:local-id="b9b0649faea1"><p local-id="5aca8108ca6b"></p><p local-id="839fdad20b23"></p></td></tr><tr ac:local-id="0c69ff5e791c"><th ac:local-id="b66b714d0371"><p local-id="8b2c6d838594"><strong>Document Type</strong></p></th><td ac:local-id="693992843b12"><p local-id="730c00ce184c"></p><p local-id="5728ee45a667"></p></td></tr><tr ac:local-id="155c7079106f"><th ac:local-id="4f48a18694cc"><p local-id="f655bc8f005f"><strong>Related tool or process</strong></p></th><td ac:local-id="db77bdb2bec1"><p local-id="36731c2d45da"></p><p local-id="d8a91a42b87d"></p></td></tr><tr ac:local-id="cd032f5406fe"><th ac:local-id="5eab1a53ae95"><p local-id="3bb8f642a1e9"><strong>UDE Function</strong></p></th><td ac:local-id="c54c244d9e48"><p local-id="b6417f809656"></p><p local-id="c85c97bfd83f"></p></td></tr><tr ac:local-id="45352177687f"><th ac:local-id="a28c63d29fbb"><p local-id="d5183f230afe"><strong>Author</strong></p></th><td ac:local-id="4857c1460cda"><p local-id="bff41ce39171"></p></td></tr><tr ac:local-id="bd4c82f4a263"><th ac:local-id="74c2f51835a2"><p local-id="b45feed5ae14"><strong>Contributors</strong></p></th><td ac:local-id="ae36ec10b34b"><p local-id="a5a1fdc92f23"></p><p local-id="136ea136814c"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="f6b4861730ea"></p></td></tr><tr ac:local-id="6549ba79d595"><th ac:local-id="9b1f89e7ea2d"><p local-id="a9e39f94e039"><strong>Date updated</strong></p></th><td ac:local-id="3a98847bc76f"><p local-id="fd6011529531"></p><p local-id="be40e85ceff7"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3 local-id="9997300e79d1">On this page</h3><ul><li><a href="#answer">Answer:</a></li></ul><h3 local-id="4336129319ba">Related articles</h3><p local-id="b372ac65214b"></p><p local-id="276c5dff64e8"></p><p local-id="880099264542"><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p local-id="33ac4b1f6c60"></p><p local-id="e0577effe51e"></p></td></tr></tbody></table>
