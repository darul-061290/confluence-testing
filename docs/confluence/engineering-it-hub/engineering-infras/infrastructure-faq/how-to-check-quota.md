# How to check Quota for Home and Nobackup folders

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="1ef511be7c7a"><strong>Original:</strong> <a href="how-to-check-quota.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840438/How+to+check+Quota+for+Home+and+Nobackup+folders</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="9b00c30fe323" data-layout="align-start"><tbody><tr ac:local-id="9157dad02609"><th ac:local-id="18d26b169b3d"><p local-id="d1b39b1a809e"><strong>Source system</strong></p></th><td ac:local-id="119e9b3761b4"><p local-id="d9aa4aeb3c4d">Confluence</p></td></tr><tr ac:local-id="d49e2146140f"><th ac:local-id="56afb0e94680"><p local-id="bbc574ed5dca"><strong>Source page ID</strong></p></th><td ac:local-id="470648d003cc"><p local-id="8a2ce0386d44">109840438</p></td></tr><tr ac:local-id="5ef77ba369c7"><th ac:local-id="a025f55b3589"><p local-id="8e1263a3c827"><strong>Space</strong></p></th><td ac:local-id="4468617c6f24"><p local-id="9dbe3171bc18">EEKMS</p></td></tr><tr ac:local-id="bb71f0d862d9"><th ac:local-id="ba4cb3a21940"><p local-id="560ef6d3a2c5"><strong>Created</strong></p></th><td ac:local-id="a6181c81cf5e"><p local-id="42e98d729632">2018-11-07T06:31:14.883Z</p></td></tr><tr ac:local-id="35cd529c8c5d"><th ac:local-id="266b8d188594"><p local-id="5ebf415423cc"><strong>Created by</strong></p></th><td ac:local-id="66d94fcd6954"><p local-id="ff1a0bbf4517">Former user (Deleted)</p></td></tr><tr ac:local-id="a91d47372d04"><th ac:local-id="2098b7adc40e"><p local-id="8b688bb35a6a"><strong>Last updated</strong></p></th><td ac:local-id="b758547a7369"><p local-id="3e77de9ba8f8">2024-05-27T10:44:46.591Z</p></td></tr><tr ac:local-id="9ac8e45289df"><th ac:local-id="7369c3f645e0"><p local-id="466c9baf7043"><strong>Last updated by</strong></p></th><td ac:local-id="9abbf33ca06a"><p local-id="a6310e5e1568">Poornauday Gurijala</p></td></tr><tr ac:local-id="ab09416579aa"><th ac:local-id="b4a042c3371a"><p local-id="3722142ce7d6"><strong>Version</strong></p></th><td ac:local-id="7312b92cdc80"><p local-id="7b727eda9964">8</p></td></tr><tr ac:local-id="4ce28b870b47"><th ac:local-id="eff8e69fac31"><p local-id="53562539f30d"><strong>Placed under</strong></p></th><td ac:local-id="b4b725534829"><p local-id="fa803aba183f">Engineering</p></td></tr><tr ac:local-id="5aba996465c5"><th ac:local-id="f78f24da0ac4"><p local-id="07804e5fa147"><strong>Copied at</strong></p></th><td ac:local-id="bbcd636525d6"><p local-id="3f788dc4fc95">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="1c10bbe70426"><th ac:local-id="122449ec927e"><p local-id="33d9c9baab14"><strong>Labels</strong></p></th><td ac:local-id="b5fd738851e3"><p local-id="ad2d7d629259">user, how-to-article, engineering-infrastructure, infrastructure, eekms-kb-article</p></td></tr></tbody></table><p local-id="2e9180688de9"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Overview

Use a Linux terminal to check Home folder usage. Use Quota Manager to view  
supported Nobackup quota details.

## 1. Check home folder usage in Linux

Open a terminal and enter the following command:

du -h --max-depth=1 "$HOME" --exclude=.snapshot | sort -h

![image-20261204-034200.png](../../../assets/337281776/image-20261204-034200.png)

## 2. Check Nobackup quota in Quota Manager

1. Open <https://qm.eng.analog.com/login>
2. Sign in using your Linux username and password.

   ![image-20261204-034924.png](../../../assets/337281776/image-20261204-034924.png)
3. After signing in, review your Nobackup quota details:  
   Location: the selected site or location.  
   Size: the quota size assigned to your Nobackup folder.  
   Time Remaining: the remaining duration of a special quota, if shown.  
   *Note: Size does not necessarily mean available free space.*

![image-20261204-045302.png](../../../assets/337281776/image-20261204-045302.png)

## 3. Need help?

Contact Engineering IT if your quota details are missing, the portal does not open,  
your folder is full, or you receive an error.  
Include your Linux username, site, affected folder, error and a screenshot  
when submitting a support ticket.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1043997"></span>

<table ac:local-id="91a4b30a3ff6" data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 163.0px;"/><col style="width: 455.0px;"/></colgroup><tbody><tr ac:local-id="a19f34e94da6"><th ac:local-id="9d51ad85e01b"><p local-id="5202cf49b85f"></p><p local-id="7fb0842011bf"><strong>Audience</strong></p></th><td ac:local-id="36219162ad39"><p local-id="f59f5e45a2cc"><ac:placeholder ac:local-id="d8de4ab050ee">Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p local-id="7979c40227bf"></p></td></tr><tr ac:local-id="b1e336abf3da"><th ac:local-id="8c7df0b033a2"><p local-id="3db958dca65a"><strong>Document Type</strong></p></th><td ac:local-id="1c4949ca67ff"><p local-id="a43e65ab0acd"><ac:placeholder ac:local-id="8005a145441c">What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p local-id="d043285f62fa"></p></td></tr><tr ac:local-id="9a1af53abeee"><th ac:local-id="500d845db32c"><p local-id="8832fe19b541"><strong>Related tool or process</strong></p></th><td ac:local-id="92d875757abc"><p local-id="578782e92416"><ac:placeholder ac:local-id="f5258dd9ee96">Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p local-id="84972526414f"></p></td></tr><tr ac:local-id="783f67b1a031"><th ac:local-id="49e0128adbb3"><p local-id="e311b8f55a6d"><strong>UDE Function</strong></p></th><td ac:local-id="1c033303db59"><p local-id="114e71cb0d30"><ac:placeholder ac:local-id="900f9d242c87">Which UDE functional area does this relate to? </ac:placeholder></p><p local-id="e5e9f06163b7"></p></td></tr><tr ac:local-id="d65ce95445d9"><th ac:local-id="50bdd4045448"><p local-id="ac280bd3da31"><strong>Author</strong></p></th><td ac:local-id="cd28b31e496b"><p local-id="d24256895204"></p></td></tr><tr ac:local-id="45f43f6c26cd"><th ac:local-id="b1ace2118c5b"><p local-id="bed5dbafbd09"><strong>Contributors</strong></p></th><td ac:local-id="fb3f2b45f1ea"><p local-id="0050a44356b4"></p><p local-id="171bf511aa2b"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="f664b9c8fe5f"></p></td></tr><tr ac:local-id="10f1545aa865"><th ac:local-id="4236b20c5ba7"><p local-id="bc568f0474e5"><strong>Date updated</strong></p></th><td ac:local-id="f7eb65f9fc74"><p local-id="a6911d458b15"></p><p local-id="fe176e333521"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="277b96be1494"></p></td></tr></tbody></table>
