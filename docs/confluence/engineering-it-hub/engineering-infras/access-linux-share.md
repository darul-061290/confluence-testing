# Access Linux Shares via CIFS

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

<table ac:local-id="7b01f8da4966" data-layout="default" data-table-width="4000"><colgroup><col style="width: 130.0px;"/><col style="width: 730.0px;"/></colgroup><tbody><tr ac:local-id="0c855fc2ac07"><th ac:local-id="d7e2cb82e235"><p local-id="c71dee1fb69c">Platform</p></th><th ac:local-id="4ea86a1144d6"><p local-id="35501de44d02">Procedure</p></th></tr><tr ac:local-id="a416406f5353"><td ac:local-id="49d9c8d4513a"><p local-id="5e066b978cc2"><strong>Windows</strong></p></td><td ac:local-id="3e45c2e6b1e2"><ol local-id="33600e1e5d0d" start="1"><li local-id="893c02e48a39"><p local-id="0773168d0b3b">In File Explorer, press <code>Ctrl+L</code> to focus the address bar.<br/></p><img alt="win-step1-ctrl-l.png" src="../../../assets/404560729/win-step1-ctrl-l.png" width="560"/></li><li local-id="a73749a713c2"><p local-id="c7f62b21b493">Enter the CIFS hostname, for example <code>\\cifs.engus1.analog.com</code> (Ashburn).<br/></p><img alt="win-step2-hostname.png" src="../../../assets/404560729/win-step2-hostname.png" width="560"/></li><li local-id="1916bd4b054b"><p local-id="4bef56f7240c"><em>Optional:</em> from <strong>This PC</strong>, select <strong>Map network drive</strong> so the share appears as a drive in the sidebar.<br/></p><img alt="win-step3-map-drive.png" src="../../../assets/404560729/win-step3-map-drive.png" width="560"/></li></ol></td></tr><tr ac:local-id="195b2c10673c"><td ac:local-id="e7fc188648be"><p local-id="0c5d834e7566"><strong>macOS</strong></p></td><td ac:local-id="b29e0108f317"><ol local-id="7108bc5d7cd4" start="1"><li local-id="cff19d1fd224"><p local-id="4fd59514aa02">In Finder, press <code>⌘K</code> or choose <strong>Go → Connect to Server…</strong></p></li><li local-id="3ca3bb79045e"><p local-id="2409ce5bfa5f">Convert the Windows-style address: replace the leading <code>\\</code> with <code>smb://</code> and each <code>\</code> with <code>/</code>.</p></li><li local-id="664219a24c54"><p local-id="d438e4671b72">Example: <code>\\cifs.engus1.analog.com</code> becomes <code>smb://cifs.engus1.analog.com</code>.</p></li></ol><img alt="macos-connect-to-server.png" src="../../../assets/404560729/macos-connect-to-server.png" width="420"/></td></tr></tbody></table>

## 3. CIFS Servers by Site

CIFS servers available at SDC Engineering sites:

<span id="site"></span><span id="cifs-hostname"></span>

<table ac:local-id="8d5f41623391" data-layout="default" data-table-width="4000"><colgroup><col style="width: 160.0px;"/><col style="width: 700.0px;"/></colgroup><tbody><tr ac:local-id="e4cbf2521bf4"><th ac:local-id="4efbeb0e759b"><p local-id="4afbd235d14d">Site</p></th><th ac:local-id="a8cda1bde6ac"><p local-id="5f6ba1086450">CIFS Hostname</p></th></tr><tr ac:local-id="fba1809aaff7"><td ac:local-id="5a86d1991f4b"><p local-id="4df02c8d1ae9"><strong>AWS Hyderabad</strong></p></td><td ac:local-id="9dc717ae7b0d"><p local-id="6f57a5d02cf1"><code>\\cifs.engawsap1.analog.com</code></p></td></tr><tr ac:local-id="96c6edbedbf3"><td ac:local-id="cf639f84959c"><p local-id="c254934b96e7"><strong>AWS Virginia</strong></p></td><td ac:local-id="2d0bf1f6f333"><p local-id="29f1117de766"><code>\\cifs.engawsus1.analog.com</code></p></td></tr><tr ac:local-id="31876b65b098"><td ac:local-id="73406f48a0fc"><p local-id="358eceb9fa85"><strong>AWS Spain</strong></p></td><td ac:local-id="e88cc3e53ae0"><p local-id="8e0166c16dfd"><code>\\cifs.engawseu1.analog.com</code></p></td></tr><tr ac:local-id="486c98fa8c47"><td ac:local-id="251178680c6c"><p local-id="b13cdf697649"><strong>Ashburn</strong></p></td><td ac:local-id="6f40bfcb9c8c"><p local-id="f57448d19225"><code>\\cifs.engus1.analog.com</code></p></td></tr><tr ac:local-id="6c7faf4072c7"><td ac:local-id="dffbc33cf070"><p local-id="3ce2be803a43"><strong>Bangalore</strong></p></td><td ac:local-id="76a1c41f0c00"><p local-id="8cf044cb4c81"><code>\\cifs.adbldesign.analog.com</code></p></td></tr><tr ac:local-id="7b6168763d9c"><td ac:local-id="62dd91043e05"><p local-id="c38baf79e298"><strong>Beijing</strong></p></td><td ac:local-id="2a1f35b33efa"><p local-id="b1b4cbd8b4c3"><code>\\cifs.bdcdesign.analog.com</code></p></td></tr><tr ac:local-id="260a3f9aff3a"><td ac:local-id="50a8651be14a"><p local-id="37a10961816c"><strong>Cavite</strong></p></td><td ac:local-id="55ab25334ba9"><p local-id="fbda510a920d"><code>\\cifs.adgtdesign.analog.com</code></p></td></tr><tr ac:local-id="e8cf6f8dbc62"><td ac:local-id="3f1256b0fd75"><p local-id="4dc2bf82a826"><strong>Limerick</strong></p></td><td ac:local-id="5d6cbd1e29f6"><p local-id="b08398fb859c"><code>\\cifs.adbvdesign.analog.com</code></p></td></tr><tr ac:local-id="0a0ee43ec35b"><td ac:local-id="5d096d3da0ee"><p local-id="85f745be21ad"><strong>Santa Clara</strong></p></td><td ac:local-id="26b13ab31a26"><p local-id="c12fefe83fcf"><code>\\cifs.adsiv.analog.com</code></p></td></tr><tr ac:local-id="f04dcd23352c"><td ac:local-id="f3b1adbb3a98"><p local-id="e7881bf90f5e"><strong>Wilmington</strong></p></td><td ac:local-id="04a5d6e0ea4e"><p local-id="3992f2af838d"><code>\\cifs.adsdesign.analog.com</code></p></td></tr></tbody></table>

## 4. Available Shares

The standard shares at every site are `home`, `nobackup`, `proj` and `adi_pcb`. Customized shares are located in the `share local` folder for each site.
