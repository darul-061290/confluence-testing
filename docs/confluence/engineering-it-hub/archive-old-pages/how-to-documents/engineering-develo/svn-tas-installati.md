# [svn] TAS Installation

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010298">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010298</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0010298</td></tr><tr><th>Sys ID</th><td>7b190d6d872f09106cae8b9acebb358a</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Engineering Development Environment</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2022-09-08T00:00:00</td></tr><tr><th>Valid to</th><td>2023-05-18T00:00:00</td></tr><tr><th>Author</th><td>Rainier Dumalag</td></tr><tr><th>Views / uses</th><td>0.0 / 4.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Engineering Development Environment, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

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
