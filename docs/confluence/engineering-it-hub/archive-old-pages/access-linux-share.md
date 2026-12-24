# Access Linux Shares via CIFS old

**Access Linux Shares via CIFS**

**Purpose:** Describes how to access Linux (UNIX) file shares from Windows and macOS using the CIFS/SMB protocol.

**Audience:** Engineering users  |  **Applies to:** SDC Engineering sites  |  **Category:** How-to

- [1. Prerequisites](#1-prerequisites)
- [2. Connect to a Share](#2-connect-to-a-share)
- [3. CIFS Servers by Site](#3-cifs-servers-by-site)
- [4. Available Shares](#4-available-shares)

## 1. Prerequisites

- A valid ADI network connection. Netskope is enabled by default on all ADI machines. If you are unable to connect, reboot your laptop or VM and try again.
- Membership in **fewer than 1024** UNIX groups (see the notice below).

!!! warning
    **UNIX group limit**

    Adding CIFS fails with errors if you belong to **1024 or more** UNIX groups. You can reduce your membership yourself:

    1. Open your [ADDM profile](https://addm.web.analog.com/profile).
    2. Select **Profile**, then **Manage User UNIX Groups**.
    3. Select the groups you want to leave.
    4. Select **Apply Group Changes**.
    5. Reload the page and confirm you are below the 1024 limit at the site you are connecting to.

!!! note
    **Access restriction**

    CIFS paths can be accessed **only from ADI-managed laptops and VMs**. They cannot be accessed from non-ADI laptops.

## 2. Connect to a Share

<span id="platform"></span><span id="procedure"></span>

<table ac:local-id="e5b9138248e9" data-layout="default" data-table-width="4000"><colgroup><col style="width: 130.0px;"/><col style="width: 730.0px;"/></colgroup><tbody><tr ac:local-id="ae302912a55e"><th ac:local-id="4597efc9f9c1"><p local-id="b4bae9de8f36">Platform</p></th><th ac:local-id="2ec575ca7f4a"><p local-id="c2bd9374d423">Procedure</p></th></tr><tr ac:local-id="bdefa026b0a2"><td ac:local-id="736190de950f"><p local-id="718175421bee"><strong>Windows</strong></p></td><td ac:local-id="4056ae08fcc6"><ol local-id="a553f819e349" start="1"><li local-id="1ec162b84a8b"><p local-id="2b2d0352a1d2">In File Explorer, press <code>Ctrl+L</code> to focus the address bar.<br/></p><img alt="win-step1-ctrl-l.png" src="../../../assets/337281298/win-step1-ctrl-l.png" width="560"/></li><li local-id="053b6c676aac"><p local-id="be8d2203395d">Enter the CIFS hostname, for example <code>\\cifs.engus1.analog.com</code> (Ashburn).<br/></p><img alt="win-step2-hostname.png" src="../../../assets/337281298/win-step2-hostname.png" width="560"/></li><li local-id="86248194e976"><p local-id="93f0198de38b"><em>Optional:</em> from <strong>This PC</strong>, select <strong>Map network drive</strong> so the share appears as a drive in the sidebar.<br/></p><img alt="win-step3-map-drive.png" src="../../../assets/337281298/win-step3-map-drive.png" width="560"/></li></ol></td></tr><tr ac:local-id="82d989c8e6e5"><td ac:local-id="526c21a833b7"><p local-id="f77ed6c99a36"><strong>macOS</strong></p></td><td ac:local-id="8fe054ce6206"><ol local-id="fbba7cf223dd" start="1"><li local-id="111931fef875"><p local-id="2da7b965a731">In Finder, press <code>⌘K</code> or choose <strong>Go → Connect to Server…</strong></p></li><li local-id="cf41d0131cdc"><p local-id="b1b59c9a8918">Convert the Windows-style address: replace the leading <code>\\</code> with <code>smb://</code> and each <code>\</code> with <code>/</code>.</p></li><li local-id="e0c15e63a12d"><p local-id="793738d6628e">Example: <code>\\cifs.engus1.analog.com</code> becomes <code>smb://cifs.engus1.analog.com</code>.</p></li></ol><img alt="macos-connect-to-server.png" src="../../../assets/337281298/macos-connect-to-server.png" width="420"/></td></tr></tbody></table>

## 3. CIFS Servers by Site

CIFS servers available at SDC Engineering sites:

<span id="site"></span><span id="cifs-hostname"></span>

<table ac:local-id="844f8a113ac0" data-layout="default" data-table-width="4000"><colgroup><col style="width: 160.0px;"/><col style="width: 700.0px;"/></colgroup><tbody><tr ac:local-id="23c53e33d056"><th ac:local-id="e75201e1e5ea"><p local-id="d10b89fd3b07">Site</p></th><th ac:local-id="491620fb42bf"><p local-id="ec9623e58d86">CIFS Hostname</p></th></tr><tr ac:local-id="1b796da0cd46"><td ac:local-id="a2c0e74a61c1"><p local-id="c7af491cd371"><strong>AWS Hyderabad</strong></p></td><td ac:local-id="bccf03b8c199"><p local-id="7b905e5ca52e"><code>\\cifs.engawsap1.analog.com</code></p></td></tr><tr ac:local-id="1d6e87a19c0b"><td ac:local-id="a36fe578e41a"><p local-id="60cb16dcc5ce"><strong>AWS Virginia</strong></p></td><td ac:local-id="5b6c746d8718"><p local-id="6af4b1314ace"><code>\\cifs.engawsus1.analog.com</code></p></td></tr><tr ac:local-id="652d52ba8cb8"><td ac:local-id="273e332cfd9b"><p local-id="0660c59ebd15"><strong>AWS Spain</strong></p></td><td ac:local-id="e01daa933139"><p local-id="6d40975e2b28"><code>\\cifs.engawseu1.analog.com</code></p></td></tr><tr ac:local-id="78aebf9c0818"><td ac:local-id="67abfefaf8e9"><p local-id="3b351b78fe31"><strong>Ashburn</strong></p></td><td ac:local-id="35797b6f2018"><p local-id="941f46920ba2"><code>\\cifs.engus1.analog.com</code></p></td></tr><tr ac:local-id="30b6222a8177"><td ac:local-id="ca45909d9e2a"><p local-id="88cd0b289018"><strong>Bangalore</strong></p></td><td ac:local-id="2e2722d368e5"><p local-id="65a7dfa094c0"><code>\\cifs.adbldesign.analog.com</code></p></td></tr><tr ac:local-id="64270ac1cbad"><td ac:local-id="837a58782cea"><p local-id="f0139d33177c"><strong>Beijing</strong></p></td><td ac:local-id="8b870f7091b2"><p local-id="aebe4086087d"><code>\\cifs.bdcdesign.analog.com</code></p></td></tr><tr ac:local-id="ac78c9951feb"><td ac:local-id="a285083ca0e9"><p local-id="c3b37edb6754"><strong>Cavite</strong></p></td><td ac:local-id="e6864a60895e"><p local-id="238faed7cb87"><code>\\cifs.adgtdesign.analog.com</code></p></td></tr><tr ac:local-id="8edb1b9bf7f7"><td ac:local-id="af8c45930aa7"><p local-id="db720be71253"><strong>Limerick</strong></p></td><td ac:local-id="27fd04205d3d"><p local-id="bd0b1fa54eb8"><code>\\cifs.adbvdesign.analog.com</code></p></td></tr><tr ac:local-id="83a691478904"><td ac:local-id="677864ff32c8"><p local-id="e1f469dd45eb"><strong>Santa Clara</strong></p></td><td ac:local-id="1fa3f92e75d4"><p local-id="43531270f84f"><code>\\cifs.adsiv.analog.com</code></p></td></tr><tr ac:local-id="e5b26ac58920"><td ac:local-id="538bca3345c3"><p local-id="414508451a8f"><strong>Wilmington</strong></p></td><td ac:local-id="b6c3c9293856"><p local-id="4195c7dfc49a"><code>\\cifs.adsdesign.analog.com</code></p></td></tr></tbody></table>

## 4. Available Shares

The standard shares at every site are `home`, `nobackup`, `proj` and `adi_pcb`. Customized shares are located in the `share local` folder for each site.
