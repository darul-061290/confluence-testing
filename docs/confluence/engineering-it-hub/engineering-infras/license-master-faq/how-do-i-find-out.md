# How do I find out who is using a license I need?

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="46b8ff5c3fab"><strong>Original:</strong> <a href="how-do-i-find-out.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109850252/How+do+I+find+out+who+is+using+a+license+I+need</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="155cc2b19a3a" data-layout="align-start"><tbody><tr ac:local-id="328c2b23b2c1"><th ac:local-id="56b5a2b80ed3"><p local-id="881b06ec09d1"><strong>Source system</strong></p></th><td ac:local-id="cb87a919ac46"><p local-id="44cce4ff1b9a">Confluence</p></td></tr><tr ac:local-id="0d32bbaab3e3"><th ac:local-id="782d3209e130"><p local-id="c4e2666a1a84"><strong>Source page ID</strong></p></th><td ac:local-id="9fda79d02a3c"><p local-id="c3304b9dd0bd">109850252</p></td></tr><tr ac:local-id="d56f0791fefe"><th ac:local-id="692113243a88"><p local-id="312bea81ade9"><strong>Space</strong></p></th><td ac:local-id="046b96f976fc"><p local-id="078b95b6bd81">EEKMS</p></td></tr><tr ac:local-id="346b04b718ad"><th ac:local-id="8c675c18728a"><p local-id="c11f61493542"><strong>Created</strong></p></th><td ac:local-id="89678a22d8aa"><p local-id="0006794a750b">2024-11-25T09:02:16.861Z</p></td></tr><tr ac:local-id="138246c4010e"><th ac:local-id="e8f2e5d36aae"><p local-id="83a038a33978"><strong>Created by</strong></p></th><td ac:local-id="69b1a023782b"><p local-id="9ace93dd5a52">Sidhartha Mohanty</p></td></tr><tr ac:local-id="a888a135e913"><th ac:local-id="7b0f20a63c54"><p local-id="2c4947abffc0"><strong>Last updated</strong></p></th><td ac:local-id="b8f3a7a40209"><p local-id="2291ec654732">2025-02-12T07:45:01.083Z</p></td></tr><tr ac:local-id="7245e05b719b"><th ac:local-id="582cbea1d213"><p local-id="591000861548"><strong>Last updated by</strong></p></th><td ac:local-id="8fb11fc53e63"><p local-id="550a00505fb7">Sidhartha Mohanty</p></td></tr><tr ac:local-id="8a4030d2cbbf"><th ac:local-id="b22363bf9b30"><p local-id="07bfd68d7726"><strong>Version</strong></p></th><td ac:local-id="4567cc3912a6"><p local-id="e8d62594dde6">2</p></td></tr><tr ac:local-id="d60ea5c7c7c0"><th ac:local-id="2b9204247cf6"><p local-id="bee633d964cf"><strong>Placed under</strong></p></th><td ac:local-id="30c127ffff0f"><p local-id="5c1fb3ff56e0">Engineering</p></td></tr><tr ac:local-id="6900223712f6"><th ac:local-id="249a2a6a7717"><p local-id="5885dd22a5fc"><strong>Copied at</strong></p></th><td ac:local-id="aa5ff878e7b1"><p local-id="e90108182a74">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="cb775f9b0251"><th ac:local-id="28df7aa799e7"><p local-id="bdf3d8e6a088"><strong>Labels</strong></p></th><td ac:local-id="fdc062011ad0"><p local-id="6594c61b26cd">user, license, engineering-infrastructure, faq-article, eekms-kb-article</p></td></tr></tbody></table><p local-id="ddc46d1b9fc5"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

## Purposes

Identify which users currently have an engineering software license checked out.

### Option 1: Using the License Portal

1. Open [Engineering Enablement Learning and Support - EE Learning and Support - EE Documentation](https://analog-ee.atlassian.net/wiki/spaces/EEKMS/overview)

![image-20261211-035349.png](../../../assets/337281493/image-20261211-035349.png)

2. Locate the software license or feature you need.
3. Review the available license usage information.
4. Identify the username associated with the checked-out license.

![image-20261211-050347.png](../../../assets/337281493/image-20261211-050347.png)

!!! info
    **Expected result:** The license usage information identifies users currently holding licenses, where that information is available.

### Option 2: Using Command Line

1. Open a terminal in your engineering Linux environment.
2. Run:

```
licenses
```

3. Locate the required license feature.
4. Review the usernames associated with the checked-out licenses.

![image-20261211-050610.png](../../../assets/337281493/image-20261211-050610.png)

!!! info
    **Expected result:** License usage information is displayed.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1356827"></span>

<table ac:local-id="40501c957a44" data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 162.0px;"/><col style="width: 439.0px;"/></colgroup><tbody><tr ac:local-id="7e40bad62937"><th ac:local-id="2e033e2ac74e"><p local-id="8ab47d63f1d8"><strong>Audience</strong></p></th><td ac:local-id="8d8503848136"><p local-id="023eda25fb45"><ac:placeholder ac:local-id="55fbd1c44c95">Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p local-id="055365ecea4f"></p></td></tr><tr ac:local-id="09e4f4356fbd"><th ac:local-id="15f131a37611"><p local-id="3835941e1dd3"><strong>Document Type</strong></p></th><td ac:local-id="c9963b1301a5"><p local-id="987f7d408632"><ac:placeholder ac:local-id="67e30ebdd4da">What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p local-id="c640953737d3"></p></td></tr><tr ac:local-id="d2a6f7f0ba8c"><th ac:local-id="f4e7536837a2"><p local-id="e773af306c06"><strong>Related tool or process</strong></p></th><td ac:local-id="fbe94236f31a"><p local-id="d0159bd98ff2"><ac:placeholder ac:local-id="562eadfcab2d">Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p local-id="69d90f65310a"></p></td></tr><tr ac:local-id="7275e4ce4d86"><th ac:local-id="880832c5f0e8"><p local-id="9bc6b9b0d912"><strong>UDE Function</strong></p></th><td ac:local-id="d83684977622"><p local-id="555e0dcf73bc"><ac:placeholder ac:local-id="f5ae4cffbba5">Which UDE Functional area does this relate to?</ac:placeholder></p><p local-id="4df9234b4351"></p></td></tr><tr ac:local-id="eee24ac0a13f"><th ac:local-id="837612ae659c"><p local-id="59099ceaac52"><strong>Author</strong></p></th><td ac:local-id="91f6825bc5a3"><p local-id="e99b240437a9"></p></td></tr><tr ac:local-id="6c6e114ccfdf"><th ac:local-id="194121b6ec1e"><p local-id="4e566b9c5fc0"><strong>Contributors</strong></p></th><td ac:local-id="315859fada25"><p local-id="bdd6d02cddbf"></p><p local-id="9eaebfe159ed"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="da8af3c2ccc4"></p></td></tr><tr ac:local-id="b2726b57bb08"><th ac:local-id="5592a0e23eac"><p local-id="b893bf7ef864"><strong>Date updated</strong></p></th><td ac:local-id="f8ac907db6fb"><p local-id="fe3d214f075e"></p><p local-id="ebb6d838d497"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3 local-id="850d1089cced">On this page</h3><h3 local-id="2605a2942e6a">Related articles</h3><p local-id="e0b97533a59e"><ac:placeholder ac:local-id="ca1413d1bc8c">OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p local-id="e394a9a2ec5a"></p><p local-id="ed19e13eda1a"><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p local-id="8d9668eafa96"></p><p local-id="b9ce2b7443fe"></p></td></tr></tbody></table>
