# How to Set Up Pidgin on Linux – Updated

## Overview

Pidgin is an instant messaging client available on Linux desktops and VDIs. On RHEL 8 you add your ADI account using the **Bonjour** protocol. This guide walks through the setup from start to finish.

!!! info
    Bonjour is a local-network chat protocol. It lets you chat with other Pidgin users on the same network. It does not use a password.

## What You Need

- Access to a RHEL 8 Linux machine or VDI.
- Your ADI email address.

## Set Up Pidgin

1. Open a terminal on your RHEL 8 machine and run `pidgin`. The **Welcome to Pidgin** window opens. If it does not, open the Buddy List and select **Accounts > Manage Accounts**.
2. Click **Add...**.
3. On the **Basic** tab, enter the values in the table below.

<span id="field"></span><span id="what-to-enter"></span>

<table ac:local-id="2e3a4f9d-1264-3ce0-943c-f6414811c640" data-layout="default"><tbody><tr ac:local-id="b94e58e8-84c3-3811-9e84-d73098f21353"><th ac:local-id="da259fb3-1a74-3390-b6c8-06431250fe3a"><p local-id="4550588e-8046-3e69-a678-b154f76ad84f">Field</p></th><th ac:local-id="09056e26-b1a7-3070-8414-5026ce24f298"><p local-id="804e6d1e-bcab-3ec2-a622-600fd5377fb0">What to enter</p></th></tr><tr ac:local-id="f20bed3f-139a-3ba3-b387-db10da455ece"><td ac:local-id="5e9e6cdf-d82f-308d-a04e-1f45bb8d231c"><p local-id="f84bde43-6ca5-3a01-9c57-38d8b3bfc77a">Protocol</p></td><td ac:local-id="d049743b-de69-332f-9e61-509cfdf30f7e"><p local-id="99093984-381e-3fc3-bd74-12e5a1b909ae"><strong>Bonjour</strong></p></td></tr><tr ac:local-id="87943c79-910b-384a-a643-72c0d9a54050"><td ac:local-id="8c4cfbcf-9b7a-3ff0-889b-75f8354d8896"><p local-id="93f58130-fe4a-342c-a355-c84cd663dc72">Username</p></td><td ac:local-id="6b1228da-e05c-3d9c-8974-e1bd681cb5e6"><p local-id="a4e9623f-f55d-3e15-b8dc-90c4458b324d">Your ADI email address, for example <code>first.last@analog.com</code></p></td></tr><tr ac:local-id="28118ddc-5e33-33a0-8981-a81bf0ed136b"><td ac:local-id="7de52a50-3bea-308f-8600-251b904fa712"><p local-id="d03aa801-454a-3925-b2f2-cc9250dd8ce8">Local alias</p></td><td ac:local-id="88109817-b23f-399f-8560-654f057a831f"><p local-id="1843b4b7-4bd0-3072-83a6-b9ed076318bc">The name you want others to see, for example your first name</p></td></tr><tr ac:local-id="a4c37537-6ec4-37b5-9a31-d0695a3cac59"><td ac:local-id="79c6d599-2863-38ac-ba2f-e3e165387f87"><p local-id="3f6a392e-2ae9-39c0-a456-8c688b2cb90f">Use this buddy icon for this account</p></td><td ac:local-id="e41e8b0e-180d-3c67-b62e-f67408347160"><p local-id="401767aa-9b5f-31ff-bc96-aefe11b4f7c2">Optional. Select it to show a picture next to your name.</p></td></tr></tbody></table>

**Screenshot:** Add Account window with Bonjour selected.

4. Click **Add**.
5. Your account is now enabled. The **Buddy List** window shows your status as **Available**.

**Screenshot:** Buddy List window showing the Buddies menu and the Available status.

## Use Pidgin

Use the menus in the Buddy List window:

<span id="menu"></span><span id="what-you-can-do"></span>

<table ac:local-id="7f48ade9-f1f8-359c-a4f9-71a3310305ab" data-layout="default"><tbody><tr ac:local-id="c428ace4-9f52-3612-a2bd-d1b755f58743"><th ac:local-id="e0ec80c5-5074-312d-b1fa-ab34a66af166"><p local-id="dfe02d1d-5ab1-3efc-8a3d-5e207b985109">Menu</p></th><th ac:local-id="5b584c30-5436-31bc-a3bb-0ff6d63ae984"><p local-id="545a8f02-a721-3d1d-980f-51d5118a978a">What you can do</p></th></tr><tr ac:local-id="c2ecb65c-39e2-3973-aa5d-6b2f0e12860f"><td ac:local-id="06047d2c-871b-355c-843d-bfce758bdea1"><p local-id="c7fe7cee-723b-39fb-81c7-cc82df5a9995"><strong>Buddies &gt; New Instant Message</strong> (Ctrl+M)</p></td><td ac:local-id="790ce4b1-6bb2-381a-a9e9-b0c885618f70"><p local-id="6b5afb89-dd66-37fb-91b7-feacca3a871a">Start a chat with a person.</p></td></tr><tr ac:local-id="2fcf7854-2bb7-3c08-9a1f-2329df8bb263"><td ac:local-id="5e4784dd-8921-381a-ad9a-6b73550769f8"><p local-id="e6f0d56a-27ef-3975-917f-a3a16ddb94cc"><strong>Buddies &gt; Add Buddy</strong> (Ctrl+B)</p></td><td ac:local-id="1f5922cb-2b66-3ad7-aead-e1acc0c8926a"><p local-id="cb799423-b5e8-3222-81b7-5512b58dd31c">Add a person to your buddy list.</p></td></tr><tr ac:local-id="cb1c4cc9-8e4e-33e4-8d93-8ba7312b935d"><td ac:local-id="d319b5c9-12d1-3710-88a4-93088f480d7d"><p local-id="c23421a2-c854-3d13-81d3-6dfe2f0165ae"><strong>Buddies &gt; Add Group</strong></p></td><td ac:local-id="9b74a145-96f2-37d1-89f1-5841d1978c10"><p local-id="76f5ac6d-9a0a-3df0-bd6a-cbf30fe2b0ea">Create a group to organize your buddies.</p></td></tr><tr ac:local-id="819f0088-8213-368e-8e6c-10f4efd21924"><td ac:local-id="8d7cb211-e1b1-36d4-91c9-fdd2de9d0805"><p local-id="423022ba-e5ee-35b8-a736-56832a935993"><strong>Buddies &gt; Quit</strong> (Ctrl+Q)</p></td><td ac:local-id="bbd17bf0-f792-3389-89a0-0b9779bb7782"><p local-id="511d3da6-746d-3727-af04-69dd86f2ad17">Close Pidgin.</p></td></tr><tr ac:local-id="3e700e93-b857-3f39-a928-1d21e15d3ae4"><td ac:local-id="b146e880-7965-3002-b06c-ff7bcc240955"><p local-id="b468e850-fd13-3750-af3f-db1e81b7755b">Status box</p></td><td ac:local-id="196c838e-21a5-3e6d-be2c-26d713d9df66"><p local-id="167bd181-e18a-37b9-b29e-46b1333939ac">Set your status, such as <strong>Available</strong>, and enter a status message.</p></td></tr></tbody></table>

## Change or Remove an Account

1. In the Buddy List, select **Accounts > Manage Accounts**.
2. Select your account, then click **Modify...** to change it or **Delete** to remove it.

## Troubleshooting

<span id="what-you-see"></span><span id="what-to-do"></span>

<table ac:local-id="3e2d4499-fabc-3b86-bde2-efa2135515fa" data-layout="default"><tbody><tr ac:local-id="904d5b58-6c7e-3dd1-ba53-3da834a1b694"><th ac:local-id="ef7226a4-2df5-3a48-8f36-07aaa79c2e0b"><p local-id="eabc0e5c-7400-37a8-a889-717ab2d5c1db">What you see</p></th><th ac:local-id="56813740-3aca-3c44-a403-297d8dcadf06"><p local-id="b7a8e0a9-23b4-3817-b850-f1f16b3647e6">What to do</p></th></tr><tr ac:local-id="caa7c861-6fcc-30cb-926f-7156f10e3190"><td ac:local-id="02e33829-c468-35d6-9d99-d4ef42e1ada1"><p local-id="c770fb14-ff84-37df-b2e2-61a2012a2912"><code>pidgin</code>: command not found</p></td><td ac:local-id="813d72c1-55f6-3734-b19a-67132a4c86fe"><p local-id="1f6e492b-f6cb-359f-8d95-68aa4e130a35">Pidgin is not installed on this machine. Submit a ticket to Engineering IT and ask for it to be installed.</p></td></tr><tr ac:local-id="843dee9d-28c4-3a1b-9c74-0f3bdde2b4a3"><td ac:local-id="8fd66f26-3a44-32c2-8ff9-5a3d4d2bed4b"><p local-id="d5c57c12-c31d-3fdc-87c8-c0273cd18caf">The Pidgin window does not open</p></td><td ac:local-id="4648d2ed-542e-38f4-86f4-652530ca5089"><p local-id="d6f344d3-2357-3819-ab31-f3fdf589898b">Pidgin needs a graphical session. Run it from your VDI desktop or a terminal with X11 forwarding enabled.</p></td></tr><tr ac:local-id="c79226ba-fc3d-3b32-882c-bd6ac8e83e6f"><td ac:local-id="e28cbfa1-7c72-3137-9574-346cf7d31912"><p local-id="fb550c0a-ebc7-3acf-8bf4-0ec695c8b3ef">The account stays offline</p></td><td ac:local-id="045b24ad-6ec3-314e-9b10-b2082fd271e4"><p local-id="65f903f3-283b-3c5e-a21b-6502693aa8de">Open <strong>Accounts &gt; Manage Accounts</strong> and check that the account is enabled. Check that the username is your full ADI email address.</p></td></tr><tr ac:local-id="13386369-a2cf-3dc1-b5e6-13b805c26990"><td ac:local-id="3f363144-e158-3472-9ed6-581ab7e38f52"><p local-id="8e0d7975-1545-39d1-be25-6c7689dc3a74">I cannot see other people</p></td><td ac:local-id="11e3da46-0a1b-3880-98eb-9e37ab69573c"><p local-id="4bb7d205-7505-3b95-8c93-5c933eb13330">Bonjour finds only people on your local network who also use Bonjour. Add them from <strong>Buddies &gt; Add Buddy</strong>.</p></td></tr></tbody></table>

## Office Communicator (Older Setup)

Some older Linux desktops use the **Office Communicator** protocol instead of Bonjour. If Office Communicator appears in your Protocol list, use these steps.

1. Run `pidgin`, click **Add**, and set **Protocol** to **Office Communicator**.
2. Enter your ADI email address as the **Username**, `analog\userid` as the **Login**, your ADI network password, and your display name as the **Local alias**.
3. Click **Add**.
4. When asked to verify SSL certificates, click **Accept** for `nwdlyncint.ad.analog.com`, `lyncdiscoverinternal.analog.com` and `nwdlyncpool.ad.analog.com`.

## Support

If you still cannot connect, submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket).

<span id="audience"></span><span id="user"></span>

<table ac:local-id="44f29fa4-6d0c-3058-9a76-3ec3cfe75ab0" data-layout="default"><tbody><tr ac:local-id="88bf608a-364b-3902-a90e-9d934b3ee0c4"><th ac:local-id="d845fee1-8679-3eac-ab59-b317f38c99ae"><p local-id="fe634bc8-20b6-3863-a7f7-02a380ad7c1b"><strong>Audience</strong></p></th><td ac:local-id="24b3f451-c6d3-3da6-b0bc-c91750b464ff"><p local-id="2e1b118e-4af8-32ec-a53a-c9c58fa7cc71">User</p></td></tr><tr ac:local-id="49b507c0-a53f-3773-a36e-5d2628090019"><th ac:local-id="99e7a39c-31e6-3103-9e15-137caec80b64"><p local-id="1c77f515-6c00-341f-9da0-e934f8cbf113"><strong>Document Type</strong></p></th><td ac:local-id="9114cfba-8e49-3130-8fd0-df7343ae263d"><p local-id="689261cb-a07e-392c-b96a-9affd6ddc8ea">How-to article</p></td></tr><tr ac:local-id="82cc7c6d-2af7-3908-8dc1-e0cf2dd85a35"><th ac:local-id="eecb3e04-894e-3587-b217-e8e9ebc33f50"><p local-id="88e53ac9-0886-3009-9f54-fb252728164a"><strong>Related tool or process</strong></p></th><td ac:local-id="c769a4f2-ef2b-37df-aa14-4f070abc3899"><p local-id="7643dc8a-6d9f-341b-8fc8-7b5e5ccd8949">Pidgin, Linux, RHEL 8</p></td></tr><tr ac:local-id="d379ab47-8096-3779-88c8-6b66d88b96cd"><th ac:local-id="bc5d8605-0f4e-34da-ad58-5636d0b7f7fa"><p local-id="c0356481-2bf6-3d38-824b-caccbaae096e"><strong>Author</strong></p></th><td ac:local-id="4a1b084b-32cd-3b10-9404-24aa7e514ba6"><p local-id="98efa710-7ed7-37de-9a8e-6dfc09c97cf8">Praveen Futado</p></td></tr><tr ac:local-id="cdcfd711-3159-35a1-8133-c7b67addccc9"><th ac:local-id="de3e25ca-07a3-3f11-bde0-f2966599789f"><p local-id="9e189403-0e6d-3cd8-9ebb-b3259c478505"><strong>Owner</strong></p></th><td ac:local-id="5d3648f5-70b7-3b5f-93d5-01f0afacce09"><p local-id="9d55bbe6-3c5b-33cb-91d8-97562c0b4660">Praveen Futado</p></td></tr></tbody></table>

**On this page**

- [Overview](#overview)
- [What You Need](#what-you-need)
- [Set Up Pidgin](#set-up-pidgin)
- [Use Pidgin](#use-pidgin)
- [Change or Remove an Account](#change-or-remove-an-account)
- [Troubleshooting](#troubleshooting)
- [Office Communicator (Older Setup)](#office-communicator-older-setup)
- [Support](#support)
