# Xauthority Issue Resolution – GUI Application Access (X11 / Allegro)

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="580f4113-4e9b-3c07-95c6-b525819b4538"><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109860022/Xauthority+Issue+Resolution+GUI+Application+Access+X11+Allegro</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="54c5cfd2-27c8-37f5-a1d0-efa4f0043841" data-layout="default"><tbody><tr ac:local-id="7fe943db-56d5-3769-9437-b2026b051561"><th ac:local-id="702f2315-b94f-3c9c-b7b3-37b3c13f8543"><p local-id="6496ffee-736d-3a3d-b3da-e31041fecf19">Source system</p></th><td ac:local-id="234f39ed-2386-32f8-b63f-40b2b5e73c32"><p local-id="2e56af0b-b49f-32a8-b8f8-e4a88d301892">Confluence</p></td></tr><tr ac:local-id="024e3b0a-b81d-34dc-9818-f835383eb97e"><th ac:local-id="e073c3da-1fce-3b74-98ce-9494ea8e12d0"><p local-id="e49af2c5-05e4-3d4f-b81a-e0d54ed75ac7">Source page ID</p></th><td ac:local-id="e5dbcac0-5729-3e68-9a8f-ea06848c5825"><p local-id="f8fc989f-b568-3617-a709-28422f8074da">109860022</p></td></tr><tr ac:local-id="172e7840-4151-3929-a962-fd2e11dd49f4"><th ac:local-id="2200ea65-6547-3331-882e-99b7049e4fef"><p local-id="4e164e64-347d-3f4e-b9bf-661fc60cbeb7">Space</p></th><td ac:local-id="81c7a3f9-a0fd-39a2-b2ca-88b5c01aca1d"><p local-id="e8cf63e5-8be0-3a51-a48e-2bb97e33d95e">EEKMS</p></td></tr><tr ac:local-id="61102e0d-bec9-3da3-af93-c5804c9aa57e"><th ac:local-id="e050ff56-4c14-3fc7-9d78-2252298e12e3"><p local-id="6eb815ee-3a61-335d-910f-dba24b2b16ff">Created</p></th><td ac:local-id="749dcaaf-97a2-3a6f-a01c-a3dac7f036e1"><p local-id="438dd463-7eb2-39bc-9530-25e0c09039c8">2026-04-12T18:57:12.258Z</p></td></tr><tr ac:local-id="c3768721-601e-382f-988d-27365b20915c"><th ac:local-id="bb9ed6d6-8956-30f7-8795-10b2830e7517"><p local-id="f5f7fbea-c559-396b-8a64-4d1302c36f9b">Created by</p></th><td ac:local-id="8590bcbb-9a78-39b4-b443-3d3e0216db05"><p local-id="a20a69b1-6f50-35e5-a892-eb47a8bb3068">Nandha Kannan</p></td></tr><tr ac:local-id="5204a7c7-fd44-3031-81e5-5c73c91951e0"><th ac:local-id="87be7dfe-ed19-370c-9721-7a9f390a398c"><p local-id="81e932a3-be67-37df-8296-406124455e0c">Last updated</p></th><td ac:local-id="1a6ef517-3a13-3b2e-91fc-293d5ef4ab09"><p local-id="6fa0a640-e867-38a4-8d63-4b8017c8c431">2026-08-27T16:42:54.118Z</p></td></tr><tr ac:local-id="f6ae0002-064f-376f-9081-6f39ffc90066"><th ac:local-id="cfd0fc11-4b50-3bf4-8b76-dd02c1b0db74"><p local-id="7b95fb14-07b5-3a89-b1a3-83382f18b1f6">Last updated by</p></th><td ac:local-id="457d4ea0-59a9-3d19-a3e4-bed5c1b40f4c"><p local-id="f268408d-ec4e-3a17-a6d3-a8b34ed9836a">Nandha Kannan</p></td></tr><tr ac:local-id="e7942bbd-8e8e-3fa5-9324-312263da715e"><th ac:local-id="cd6bcf98-4c6f-3590-8807-196acdf7c967"><p local-id="a074b9fd-650e-3878-90d1-35bd7992d3db">Version</p></th><td ac:local-id="8a23b10f-e284-39b2-a487-fed546ad59a5"><p local-id="abd4b764-de9c-3746-9084-f79b502bc9a2">16</p></td></tr><tr ac:local-id="8f18dc0f-e63b-3875-b1bd-585be7c3c411"><th ac:local-id="ad98d8b1-7d9e-367b-8c1c-68d49c6c6f9d"><p local-id="98d7870e-f898-3f6c-908e-0a2bf9ce0196">Placed under</p></th><td ac:local-id="a80af366-c85d-37ad-9f0c-497fe9f0fecc"><p local-id="6b37ce86-f4d7-3b99-9069-82eaa043e642">Engineering</p></td></tr><tr ac:local-id="c73f5a5e-5f3c-308c-98ca-17e7682eaeb7"><th ac:local-id="cba1c05f-7746-3ba8-8c18-7153edadc012"><p local-id="db12f2a2-aacf-3f0e-8a8f-95dea94fb3f3">Copied at</p></th><td ac:local-id="0acbdd35-24db-3413-ac07-8fdbc712e899"><p local-id="d3772dc3-612c-3f9c-9ce4-ffe5b4af4345">2026-10-07T11:43:02</p></td></tr></tbody></table><p local-id="ce4b7abb-41d3-350b-8a3a-e41464775b93"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Category:** Linux | GUI | X11 Authentication  
**Severity:** Medium (User Impact – GUI Applications Unavailable)

## **Issue Description:**

Users are unable to launch GUI-based applications (such as Allegro) and encounter the following error:

**"BadAccess (attempt to access private resource denied) "**

This prevents access to graphical applications in both local and remote (VDI/X11 forwarding) sessions.

## **Symptoms:**

- GUI applications fail to launch
- X11-related errors displayed
- User is able to log in, but GUI apps do not open
- Issue may occur after system reboot, session disconnect, or permission changes

## **Root Cause:**

The issue occurs when the `.Xauthority` file is missing, corrupted, or has incorrect permissions, or when the XAUTHORITY environment variable is not set correctly.This file is required for X11 authentication and stores the necessary cookies to allow access to the X server.

## **Resolution:**

1. Verify the XAUTHORITY variable:  
   **echo $XAUTHORITY**

   Ensure it points to "/home/<uid>/.Xauthority" :  
   **~/.Xauthority**

   If not set or incorrect, export it:  
   **setenv XAUTHORITY ~/.Xauthority**
2. Create the `.Xauthority` file (if missing) on user home directory:

   **touch ~/.Xauthority**
3. Set correct permissions:

   **chmod 600 ~/.Xauthority**
4. Generate a new authentication cookie:

   **xauth generate $DISPLAY . trusted**
5. Verify the cookie entry:  
   **xauth list**

   Ensure an entry corresponding to the current display (`$DISPLAY`) is present.

## **Validation:**

- Run:

  **echo $XAUTHORITY**

  (Should return ~/.Xauthority)
- Launch a test GUI application (e.g., **xclock or xterm**)
- Verify that the intended application (e.g., Allegro) opens successfully without errors

## **Impact Analysis:**

- Existing GUI applications already running will continue to function normally, as X11 authentication is validated at the time of connection
- Newly launched applications will use the updated authentication cookie
- No interruption to active sessions is expected under normal conditions
- In rare cases, applications that attempt to reconnect to the X server may require re-authentication
- Remote or forwarded X11 sessions may require re-login if cookie inconsistencies occur

## **Outcome:**

- XAUTHORITY variable is correctly set
- A valid `.Xauthority` file is present
- X11 authentication is restored
- GUI applications function as expected

## **Applicability:**

- Linux systems using X11
- tcsh-based environments
- Remote sessions (SSH with X forwarding, VDI)
- GUI-based tools such as Allegro and similar applications

## **Notes:**

- Ensure the `$DISPLAY` variable is correctly set before running the `xauth` command

**Related articles :**  
  
**[Launching a GUI Application fails with X11 connection rejected because of wrong authentication - EE Learning and Support - ADI Confluence](troubleshooting/eng-is-end-user-se/svn-launching-a-gu.md)**  
**X Window Display Initialization failure WARNING DISPLAY "<not defined>" - EE Learning and Support - ADI Confluence** *(source page: X Window Display Initialization failure WARNING DISPLAY &quot;&lt;not defined&gt;&quot;)*  
**Allegro gives "X Error: BadAccess" at startup - EE Learning and Support - EE Documentation** *(source page: Allegro gives &quot;X Error: BadAccess&quot; at startup)*  
  
**Reference Ticket:**  
  
**[INC1142657 | Incident | ServiceNow](https://analogdevicesprod.service-now.com/incident.do?sys_id=335ec001cfc40394792eb2e34d851c2b&sysparm_view=&sysparm_record_target=task&sysparm_record_row=1&sysparm_record_list=assigned_toISEMPTY%5Eactive%3Dtrue%5Esys_class_name%21%3Dsc_req_item%5Eassignment_group%3D1b425a811bb8b4108b9bedb8b04bcbb4%5Esys_class_name%21%3Dsc_request%5EORDERBYopened_at&sysparm_record_rows=3)**

<span id="audience"></span><span id="user-1669980"></span>

<table ac:local-id="8ed1e6ce-41a0-3df8-8b6a-4926d94ee88d" data-layout="align-start" data-table-width="4000.0"><colgroup><col style="width: 99.0px;"/><col style="width: 143.0px;"/></colgroup><tbody><tr ac:local-id="54fb3b5a-9d0c-3cc6-85b9-94f785678d9c"><th ac:local-id="bd61d9ee-4b38-3f55-a6dc-7d0382de748e"><p local-id="9103e0a7-a9cc-33d3-83f5-923615e58f8d"><strong>Audience</strong></p></th><td ac:local-id="0592d7f8-b31f-3efd-9d4d-6d1aa83bb898"><p local-id="e768c25d-fbcf-3adb-b53f-6880f604e608"></p></td></tr><tr ac:local-id="d7124c30-812b-3886-ad20-486be920ca46"><th ac:local-id="e68284c8-4fd5-3faf-afd9-0bf2177aa5fd"><p local-id="4a5b195d-f736-3e52-91b3-f071b4a9afb1"><span style="color: rgb(23,43,77);"><strong>Document Type</strong></span></p></th><td ac:local-id="204a3fa5-0e05-3189-8531-9cd9135bacaa"><p local-id="1dfb0d3c-ea7e-394d-9022-266e30aa745c"></p></td></tr><tr ac:local-id="77afaff5-cf6f-371a-914b-be267bfc8327"><th ac:local-id="6590265a-0b79-3234-80d3-c72b79d9250d"><p local-id="26a35c4c-4b5b-3b7f-b6ff-cccc22bfe252"><span style="color: rgb(23,43,77);"><strong>Related tool or process</strong></span></p></th><td ac:local-id="a19177d2-a1ad-3c48-9cc2-69ad9f2b8ab8"><p local-id="ced4ad2a-5670-378e-ba19-d7ee174446fb"></p></td></tr><tr ac:local-id="3bafbf39-22bb-3d23-96f2-4f172cc5abe3"><th ac:local-id="26213071-8f92-31b0-ac81-f178bcf7ce86"><p local-id="ede09201-b66d-39b7-9d2f-5c645f0ae671"><span style="color: rgb(23,43,77);"><strong>UDE Function</strong></span></p></th><td ac:local-id="80ffeceb-bf6f-3448-a76e-e9f9263ffb72"><p local-id="a71283fd-cfc1-3fc9-868e-61b32cd61248"></p></td></tr><tr ac:local-id="d568458a-e2e2-3891-a2b3-28629e66b8d5"><th ac:local-id="44f9f213-0ae6-3913-a789-8636458ce704"><p local-id="941aae50-d5ca-30f8-a5d0-14f4728eb29b"><span style="color: rgb(23,43,77);"><strong>Author</strong></span></p></th><td ac:local-id="d9ddbc0c-f60b-3a17-997d-c2d808c1bb3d"><p local-id="1d6a5b08-e20c-3d9a-9c5e-419d3f9b417b">Nandha Kannan </p></td></tr><tr ac:local-id="3ce4c1c8-6681-3580-8453-4afbedb5b65d"><th ac:local-id="e795f66d-d3f1-365a-9d56-555119471b5b"><p local-id="99af4dfb-100b-300c-9160-5947a905f8b6"><span style="color: rgb(23,43,77);"><strong>Date updated</strong></span></p></th><td ac:local-id="fb8bc96d-1dda-34f9-b8a3-1fb2df270f93"><p local-id="7bc74656-1c05-3283-be73-567d0756b806"></p></td></tr><tr ac:local-id="40e9d656-022c-3d81-aa57-ca3ad0a61af6"><th ac:local-id="642e6972-f3ce-33c7-a3cc-77d755f7d577"><p local-id="6604047b-c6a5-384c-9aba-722a90665fc5"><span style="color: rgb(23,43,77);"><strong>Date published</strong></span></p></th><td ac:local-id="cbc70436-8201-3d2b-90f0-9b41b6cd60d6"><p local-id="20e17cf7-6654-32c8-b98c-e80116d980b5"></p></td></tr></tbody></table>

**On this page**

- [Issue Description:](#issue-description)
- [Symptoms:](#symptoms)
- [Root Cause:](#root-cause)
- [Resolution:](#resolution)
- [Validation:](#validation)
- [Impact Analysis:](#impact-analysis)
- [Outcome:](#outcome)
- [Applicability:](#applicability)
- [Notes:](#notes)
