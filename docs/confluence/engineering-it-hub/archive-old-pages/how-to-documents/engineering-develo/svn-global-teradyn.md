# [svn] Global - Teradyne IGXL Installation

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010281>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0010281 |
| Sys ID | cc47a6308339e69002cb9ff16daad3fb |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Service | Device Apps Store |
| Service offering | IGXL |
| Workflow state | Published |
| Published | 2025-06-04T00:00:00 |
| Valid to | 2026-05-26T00:00:00 |
| Author | Rainier Dumalag |
| Views / uses | 14.0 / 287.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Device Apps Store, IGXL, Published |

*This page is a read-only copy. Edits belong on the original.*

Global - IGXL Installation

<span id="escalation"></span><span id="categorization"></span>

| **Escalation** | | **Categorization** | |
| --- | --- | --- | --- |
| **L1** | IT Service Desk | **Service** | Device Apps Store |
| **L2** | For help with installation issues, please contact [Donal Whelan](mailto:donal.whelan@analog.com) | **Service Offering** | IGXL |
|  | For IGXL VDI issues, escalate the ticket to Endpoint Productivity Devices Support Ops |  |  |
|  | For ADGT IGXL VDI issues, follow [KB0011333](https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011333) |  |  |

# **Purpose**

This provides instructions how to install Teradyne IGXL Offline Simulator

**Background**

**It is recommended that IG-XL is run on your own Virtual Desktop Infrastructure (VDI).**

Users needs IG-XL5 VDI for MicroFlex or IG-XL8 VDI for UltraFlex

**Teradyne supports the following configurations of Windows OS and Excel for offline development environment:**

![9847e670-Pasted-image.png](../../../../assets/337281213/9847e670-Pasted-image.png)

1. User must have temporary admin rights to install the software.
2. User must have IGXL installer. Ask for the IGXL version they need. **For IGXL 5.10** - Request in GetIT <https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=sw_teradyne_igxl>
3. User must have a VDI depending on the version of IGXL they need.
4. **To Request the IGXL VDI,** assign the ticket to Endpoint Productivity Devices Support Ops or Craig Fisher for all other sites. For ADGT, follow [KB0011333](https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011333 "KB0011333")
5. User must have lower version of Microsoft Excel (2003/2010)
6. Once VDI has been created, user can access IGXL inside the VDI
7. For IGXL Offline Installation refer here [IG-XL Offline Installation | TE Portal (analog.com)](https://teportal.adbvdesign.analog.com/teradyne-flex-ultraflex/ig-xl-offline-installation) If TE Portal site is not accessible, you may also refer to the Secad site [IG-XL Offline Installation | this is an archive, refer to TEPortal for up-to-date Test Engineering information (analog.com)](https://www.secad.analog.com/tek/testers/flex/igxl_installation)

**Reference:** [https://teportal.adbvdesign.analog.com/teradyne-flex-ultraflex/ig-xl-offline-installation](https://teportal.adbvdesign.analog.com/teradyne-flex-ultraflex/ig-xl-offline-installation "https://teportal.adbvdesign.analog.com/teradyne-flex-ultraflex/ig-xl-offline-installation")

<https://www.secad.analog.com/tek/testers/flex/igxl_installation>

<span id="relevant-kbs"></span><span id="version-history"></span>

|  |  |
| --- | --- |
| **Relevant KBs** | **Version History** |
| - [ADGT - IGXL VDI Support Guide](https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011333) | - *MM –10/07/2021 – created KA* - *LB - 1/23/2024 - Updated KB and KBA format* - *KAR 2024-04-22 Fixed font tags* |
