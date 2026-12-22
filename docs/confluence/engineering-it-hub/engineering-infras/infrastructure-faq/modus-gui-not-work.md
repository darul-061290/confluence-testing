# Modus GUI not working on CentOS machine

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="86685b092783"><strong>Original:</strong> <a href="modus-gui-not-work.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840469/Modus+GUI+not+working+on+CentOS+machine</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="a808cadb4843" data-layout="align-start"><tbody><tr ac:local-id="43f4a24cddd4"><th ac:local-id="84bb4c5a687c"><p local-id="b18342658367"><strong>Source system</strong></p></th><td ac:local-id="cd36a5e02479"><p local-id="6979b540c24e">Confluence</p></td></tr><tr ac:local-id="32fcb26f0c36"><th ac:local-id="05ab22477ccd"><p local-id="1f2a2c96fe75"><strong>Source page ID</strong></p></th><td ac:local-id="6d60cff2f5ac"><p local-id="8ce614f5ac5f">109840469</p></td></tr><tr ac:local-id="4500e2277a81"><th ac:local-id="963825e2c7bc"><p local-id="42ec906c3bc8"><strong>Space</strong></p></th><td ac:local-id="cad607a1894b"><p local-id="d1a37bf1971f">EEKMS</p></td></tr><tr ac:local-id="ae34ffe0dbb7"><th ac:local-id="372446af0186"><p local-id="ea7c969f5104"><strong>Created</strong></p></th><td ac:local-id="0bc97cc155c2"><p local-id="bd5899e6037c">2020-07-02T13:27:33.704Z</p></td></tr><tr ac:local-id="bb109285f215"><th ac:local-id="44feee837349"><p local-id="7d20bb53cf45"><strong>Created by</strong></p></th><td ac:local-id="f813cc331990"><p local-id="bf9f40fc8aec">Former user (Deleted)</p></td></tr><tr ac:local-id="893aea97a27d"><th ac:local-id="34be29745d86"><p local-id="ef5e8c10ce81"><strong>Last updated</strong></p></th><td ac:local-id="b0191b0c607b"><p local-id="77382156c949">2026-06-05T10:22:23.663Z</p></td></tr><tr ac:local-id="478fa14dd878"><th ac:local-id="2965b08bdb4d"><p local-id="edc0d97487d0"><strong>Last updated by</strong></p></th><td ac:local-id="a016030f9014"><p local-id="b61e2bbad1c1">Akhil Saju</p></td></tr><tr ac:local-id="cfc27e590e13"><th ac:local-id="d4d39d72aec5"><p local-id="aa3abdaa2cf0"><strong>Version</strong></p></th><td ac:local-id="747b3809c6b7"><p local-id="d5f646c87dfe">11</p></td></tr><tr ac:local-id="dda73aae3346"><th ac:local-id="164dec177c97"><p local-id="fca7fcb65963"><strong>Placed under</strong></p></th><td ac:local-id="1a88174989d5"><p local-id="bdfbeb8e2bd2">Engineering</p></td></tr><tr ac:local-id="20e279784239"><th ac:local-id="fdee384f607e"><p local-id="7441837926e0"><strong>Copied at</strong></p></th><td ac:local-id="cde6202d0a41"><p local-id="21b3ade6d153">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="755d4899e698"><th ac:local-id="1746af82aadb"><p local-id="a55deda53c24"><strong>Labels</strong></p></th><td ac:local-id="a5ae32116cb3"><p local-id="07afc64f8ece">user, infrastructure, troubleshooting-article, engineering-infrastructure, eekms-kb-article</p></td></tr></tbody></table><p local-id="04e19beaf4a4"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

When opening MODUS GUI on a CentOS machine through ETX, the application displays a blank window without text.

![image-20261210-061456.png](../../../assets/337281072/image-20261210-061456.png)

# Possible Cause

!!! info
    The issue may occur when the ETX desktop environment is configured to use GNOME.

# Resolution

### Step 1: Open a terminal

Open a terminal in your ETX session.

### Step 2: Configure KDE

Enter the following command:

```
echo KDE > ~/.etxdesktop
```

!!! info
    Press **Enter**.

    This configures KDE as the desktop environment for your next ETX session.

### Step 3: Start a new ETX session

!!! info
    1. Save your work.
    2. Close your current ETX session.
    3. Start a new ETX session.

### Step 4: Verify MODUS GUI

!!! info
    Launch MODUS GUI again.

    **Expected result:** MODUS GUI opens normally and displays its text and interface.

    If the problem continues, contact Engineering IT.

!!! note
    **Important Note:** Modus 18.\* and lower are not supported in CentOS 7. It is suggested that you move to Modus 19.10 or a higher version.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1046982"></span>

<table ac:local-id="b3437fe19782" data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 108.0px;"/><col style="width: 297.0px;"/></colgroup><tbody><tr ac:local-id="84ce5c60c4cc"><th ac:local-id="8139c3e91b15"><p local-id="0902e98aa097"><strong>Audience</strong></p></th><td ac:local-id="dbdce293951b"><p local-id="eaabc386aeb4"><ac:placeholder ac:local-id="3f39dcef3eb7">Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p local-id="7a52b924bdb4"></p></td></tr><tr ac:local-id="55d69353e5a3"><th ac:local-id="b36cd0047e5c"><p local-id="ae4cd150acdb"><strong>Document Type</strong></p></th><td ac:local-id="e652298f48b0"><p local-id="a78709dd0007"><ac:placeholder ac:local-id="bb78be910369">What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p local-id="51e90b72cf2c"></p></td></tr><tr ac:local-id="1db1ac9f56ae"><th ac:local-id="340b3b229867"><p local-id="25f90b1cfe05"><strong>Related tool or process</strong></p></th><td ac:local-id="6a57a106ee69"><p local-id="66ebfb690794"><ac:placeholder ac:local-id="8064c85d13f0">Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p local-id="d88be69d4362"></p></td></tr><tr ac:local-id="3d3d1a3f32b0"><th ac:local-id="5c0160d8f8ff"><p local-id="201dc95944a2"><strong>UDE Function</strong></p></th><td ac:local-id="d84e33de0501"><p local-id="55d97b4ebfa9"><ac:placeholder ac:local-id="c596ffb96a7b">Which UDE Functional area does this relate to? </ac:placeholder></p><p local-id="e1588bdb3024"></p></td></tr><tr ac:local-id="4beeb317660d"><th ac:local-id="8e3d937c802a"><p local-id="255a7289abdd"><strong>Author</strong></p></th><td ac:local-id="42ef50f2afc0"><p local-id="1814e040488a"></p></td></tr><tr ac:local-id="d1a1e73a7659"><th ac:local-id="b3b234186ec1"><p local-id="75acda6a2b4e"><strong>Contributors</strong></p></th><td ac:local-id="29c502946dc9"><p local-id="8d78038640eb"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p></td></tr><tr ac:local-id="6eab4f65aa21"><th ac:local-id="ae5fcca3e873"><p local-id="9f25d9b8262f"><strong>Date updated</strong></p></th><td ac:local-id="170a86b45ff2"><p local-id="1c62986cf17f"></p><p local-id="72b37dfc8712"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="ec5aebf79d65"></p></td></tr></tbody></table>
