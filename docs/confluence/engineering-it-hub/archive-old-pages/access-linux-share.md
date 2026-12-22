# Access Linux Shares via CIFS old

**Access Linux Shares via CIFS**

**Purpose:** Describes how to access Linux (UNIX) file shares from Windows and macOS using the CIFS/SMB protocol.

**Audience:** Engineering users  |  **Applies to:** SDC Engineering sites  |  **Category:** How-to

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

| Platform | Procedure |
| --- | --- |
| **Windows** | 1. In File Explorer, press `Ctrl+L` to focus the address bar. win-step1-ctrl-l.png 2. Enter the CIFS hostname, for example `\\cifs.engus1.analog.com` (Ashburn). win-step2-hostname.png 3. *Optional:* from **This PC**, select **Map network drive** so the share appears as a drive in the sidebar. win-step3-map-drive.png |
| **macOS** | 1. In Finder, press `⌘K` or choose **Go → Connect to Server…** 2. Convert the Windows-style address: replace the leading `\\` with `smb://` and each `\` with `/`. 3. Example: `\\cifs.engus1.analog.com` becomes `smb://cifs.engus1.analog.com`.  macos-connect-to-server.png |

## 3. CIFS Servers by Site

CIFS servers available at SDC Engineering sites:

<span id="site"></span><span id="cifs-hostname"></span>

| Site | CIFS Hostname |
| --- | --- |
| **AWS Hyderabad** | `\\cifs.engawsap1.analog.com` |
| **AWS Virginia** | `\\cifs.engawsus1.analog.com` |
| **AWS Spain** | `\\cifs.engawseu1.analog.com` |
| **Ashburn** | `\\cifs.engus1.analog.com` |
| **Bangalore** | `\\cifs.adbldesign.analog.com` |
| **Beijing** | `\\cifs.bdcdesign.analog.com` |
| **Cavite** | `\\cifs.adgtdesign.analog.com` |
| **Limerick** | `\\cifs.adbvdesign.analog.com` |
| **Santa Clara** | `\\cifs.adsiv.analog.com` |
| **Wilmington** | `\\cifs.adsdesign.analog.com` |

## 4. Available Shares

The standard shares at every site are `home`, `nobackup`, `proj` and `adi_pcb`. Customized shares are located in the `share local` folder for each site.
