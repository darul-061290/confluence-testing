# 2 Windows Users

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337019088/2+Windows+Users](2-windows-users.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1249559245 |
| Space | ENGIS |
| Created | 2024-11-05T19:02:33.809-05:00 |
| Created by | Jeff Putsch |
| Last updated | 2024-11-19T12:13:27.784-05:00 |
| Last updated by | Jeff Putsch |
| Version | 7 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

!!! note
    This page will be updated if new issues are raised by Windows users.

Windows users should make the following updates to their systems:

## P4PORT environment variable setting

If you have a P4PORT environment variable set in Windows, then please update your P4PORT environment variable setting to reflect the SDC VPN site you normally connect to. Using the following table as a guide.

<span id="sdc-location"></span><span id="previous-setting"></span><span id="new-p4port-setting"></span><span id="region"></span>

| SDC Location | Previous Setting | New P4PORT Setting | Region |
| --- | --- | --- | --- |
| Ashburn | ashp4edge1.engus1:1666 ashp4edge1.engus1.analog.com:1666 | [p4e.engus1.analog.com](http://p4e.engus1.analog.com):1666 | US |
| Wilmington | wilmp4edge1.adsdesign:1666 wilmp4edge1.adsdesign.analog.com:1666 | [p4e.adsdesign.analog.com](http://p4e.adsdesign.analog.com):1666 | US |
| Wilmington | wilmp4srv.adsdesign:1666 wilmp4srv.adsdesign.analog.com:1666 | [p4e.adsdesign.analog.com](http://p4e.adsdesign.analog.com):1666 NOTE: Clients will need to be migrated to the Wilmington edge by EE staff. | US |
| US1 AWS Cloud | us1p4edge1.engawsus1:1666 us1p4edge1.engawsus1.analog.com:1666 | [p4e.egnawsus1.analog.com](http://p4e.egnawsus1.analog.com):1666 | US |
| San Jose | sjp4edge1.adsiv:1666 sjp4edge1.adsiv.analog.com:1666 | [p4e.adsiv.analog.com](http://p4e.adsiv.analog.com):1666 | US |
| Limerick | limkp4edge1.adbvdesign:1666 limkp4edge1.adbvdesign.analog.com:1666 | [p4e.adbvdesign.analog.com](http://p4e.adbvdesign.analog.com):1666 | EMEA |
| Europe (Milan) | mlnp4edge1.engeu1:1666 mlnp4edge1.engeu1.analog.com:1666 | [p4e.engeu1.analog.com](http://p4e.engeu1.analog.com):1666 | EMEA |
| Beijing | bdcp4edge1.bdcdesign:1666 bdcp4edge1.bdcdesign.analog.com:1666 | [p4e.bdcdesign.analog.com](http://p4e.bdcdesign.analog.com):1666 | APAC |
| Philippines | adgtp4edge1.adgtdesign1666 adgtp4edge1.adgtdesign.analog.com:1666 | [p4e.adgtdesign.analog.com](http://p4e.adgtdesign.analog.com):1666 | APAC |
| India | adblp4edge1.adbldesign:1666 adblp4edge1.adbldesign.analog.com:1666 | [p4e.adbldesign.analog.com](http://p4e.adbldesign.analog.com):1666 | APAC |
| AP1 AWS Cloud | ap1p4edge1.engawsap1:1666 ap1p4edge1.engawsap1.analog.com:1666 | [p4e.engawsap1.analog.com](http://p4e.engawsap1.analog.com):1666 | APAC |

## .p4config file contents

If you have any .p4config files on your computer or in your Perforce workspaces, please update them by adjusting the P4PORT= line to use the new setting per the table above.

## P4V connections

Update the hostname and port, as shown in the image below, from the old server to the  corresponding new server in the table above.

*[attachment not copied: image-2023-4-28\_9-23-17.png]* [open the file](../../../../../../../assets/337019088/image-2023-4-28_9-23-17.png)
