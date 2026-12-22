# [svn] Global - Advanced Design System (ADS 2016)

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010150>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0010150 |
| Sys ID | 284bd0f10f34c758bc24bcc300d1b22c |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Service | Engineering Infrastructure |
| Service offering | Engineering Applications |
| Workflow state | Published |
| Published | 2026-05-12T00:00:00 |
| Valid to | 2027-05-12T00:00:00 |
| Author | Rhys OMadigan |
| Views / uses | 4.0 / 102.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Engineering Infrastructure, Engineering Applications, Published |

*This page is a read-only copy. Edits belong on the original.*

**Advanced Design System (ADS 2016)**

<span id="escalation"></span><span id="categorization"></span>

|  |  |  |  |
| --- | --- | --- | --- |
| **Escalation** | | **Categorization** | |
| **L1** | **IT Service Desk** | **Service** | **Engineering Development Environment** |
| **L2** | **If the User needs further assistance with the Application, transfer the ticket to EEhelp [Engineering Enablement Help Center](https://jira.analog.com/servicedesk/customer/portal/15/)** | **Service Offering** | **Engineering Applications** |

## Table of Contents

- [Purpose:](#purpose)
- [Process:](#process)
- [Related KBs](#related-kbs)
- [Version History](#version-history)

# **Purpose:**

Advanced Design System (ADS)  Installation and License Server Setup

This should only be installed for users at Chelmsford 2 Elizabeth Drive or 20 Alpha Road locations. All other locations must request this software via GetIT and install it via SCCM. 

**What is Agilent ADS?**

Advanced Design System (ADS) from Agilent Technologies is a design environment for RF system, microwave and RF IC design and applications.  

ADS is used by RF system design groups in Wilmington, Kent and Greensboro. The system design teams use Agilent supplied design libraries for EDGE, WCDMA, GSM etc. for system design and specifications. They also make use of Agilent's Ptolemy simulator to deal with the signal processing components in the communication system design.  

Also, the Power Amplifier (PA) group in Wilmington uses ADS as it has rich user-interface and templates geared for PA design, apart from the harmonic balance simulation engine that deals with two tone intermodulation simulations more effectively than a time domain simulator. The PA group is currently using foundry supplied Process Design Kits (PDK) from external foundries.  

# **Process:**

1. Navigate to: \\chlm2efs01\Public\_Share\IT Software\ADS 

2. Right Click on ![244b14f1-image1.png](../../../../assets/337281157/244b14f1-image1.png)

3. Select “Run as Administrator”. 

4. Click “Run”. 

5. Do you want to allow AP to make changes to your device - select YES

6. Click Next

7. Accept the terms of the License Agreement and click Next. 

8. Keep “Complete” selected as default and click Next. 

9. Click Next. 

10. Click Next. 

11. Click Next. 

12. Click Install. 

![e84b14f1-image2.png](../../../../assets/337281157/e84b14f1-image2.png)

14. Click Allow Access 

15. When installation completes, click “Done”. 

![204b14f1-image3.png](../../../../assets/337281157/204b14f1-image3.png)

17. Select “I want to specify a network license server” and click “Next”. 

![2c4b54f1-image4.png](../../../../assets/337281157/2c4b54f1-image4.png)

19. Enter [1716@adslicsrv.adsdesign.analog.com](mailto:1716@adslicsrv.adsdesign.analog.com) and click “Next”. 

20. ![604b54f1-image5.png](../../../../assets/337281157/604b54f1-image5.png)

21. Uncheck “Run Advanced Design System 2016.01” and click “Finish”. 

Guide - https://analog.atlassian.net/wiki/pages/releaseview.action?pageId=138579524

<span id="related-kbs"></span><span id="version-history"></span>

|  |  |
| --- | --- |
| **Related KBs** | **Version History** |
| **N/A** | - *BM 1/8/24 - Republished and updated KBA Format* - *JLA - 1/21/2025 - Updated KB format.* - *MRE - 5/8/2026 - The reference confluence still up and the process still the same, no changes made aside for enhancing Meta keywords.* |
