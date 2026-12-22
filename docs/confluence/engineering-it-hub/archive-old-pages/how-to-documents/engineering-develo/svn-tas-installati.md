# [svn] TAS Installation

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010298>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0010298 |
| Sys ID | 7b190d6d872f09106cae8b9acebb358a |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Workflow state | Published |
| Published | 2022-09-08T00:00:00 |
| Valid to | 2023-05-18T00:00:00 |
| Author | Rainier Dumalag |
| Views / uses | 0.0 / 4.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Published |

*This page is a read-only copy. Edits belong on the original.*

# TAS Installation

 

**TAS Installation and License Server Setup**

This should only be installed for users at Chelmsford 2 Elizabeth Drive or 20 Alpha Road locations. All other locations must request this software via GetIT and install it via SCCM. 

# 

1. Navigate to \\chlm2efs01\Public\_Share\ENG\_Software\TAS\11.0.0 

2. Right click ![4c290d6d-image1.png](../../../../assets/337281426/4c290d6d-image1.png)and select Run as Administrator. 

3. Do you want to allow AP to make changes to your device - select YES 

4. Click Next 

5. Select I Agree and click Next. 

6. Click Next. 

7. Click Install. 

8. Leave “Run Licensing Setup” selected and click Next. 

9. Is this a license server machine? Click No. 

10. Do you want to continue with setup to configure this system to be a client system? Click Yes. 

11. Leave default port at “1055” and click Next. 

12. Click Next.   
  
![44290d6d-image2.png](../../../../assets/337281426/44290d6d-image2.png)

13. Type “adslicsrv.ads.analog.com” as Hostname and click Next. 

14. Uncheck “Take the Ansys Survey” and click Finish. 

15. Click Finish. 

16. Restart computer before attempting to open software 

# **Support Escalation:**

L1: IT Service Desk

L2: Regional Endpoint Productivity Devices Support
