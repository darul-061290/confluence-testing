# CSSP 2.0 - User Documentation

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="cssp-2-0-user-docu.md">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152105/CSSP+2.0+-+User+Documentation</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1583842297</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2025-11-05T06:33:19.263-05:00</td></tr><tr><th>Created by</th><td>Balasubramanyam Lakshman</td></tr><tr><th>Last updated</th><td>2026-07-30T03:30:31.034-04:00</td></tr><tr><th>Last updated by</th><td>Balasubramanyam Lakshman</td></tr><tr><th>Version</th><td>7</td></tr><tr><th>Placed under</th><td>Cloud</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

Web URl  : <https://cssp.web.analog.com/>

- Login using SSO

![image-2025-7-15_22-16-19-1.png](../../../assets/163152105/image-2025-7-15_22-16-19-1.png)

- The Landing page had the VDI Dashboard,

![image-2026-7-30_12-46-59.png](../../../assets/163152105/image-2026-7-30_12-46-59.png)

- Click on "New Request" and you will be "Request" under "Compute"

 

![image-2026-7-30_12-49-19.png](../../../assets/163152105/image-2026-7-30_12-49-19.png)

- You will get a POP-UP window to customize the request, Select **Virtual Machine Type**to Continue

![image-2025-8-5_10-34-9.png](../../../assets/163152105/image-2025-8-5_10-34-9.png)

- Select "Engineering SDC VDI" and then select "Platform"

![image-2026-7-30_12-51-3.png](../../../assets/163152105/image-2026-7-30_12-51-3.png)

- Select OS/Project/VM Config/Region

![image-2026-7-30_12-52-50.png](../../../assets/163152105/image-2026-7-30_12-52-50.png)

- Once selected, click on **Submit**to get a VDI

![image-2026-7-30_12-53-49.png](../../../assets/163152105/image-2026-7-30_12-53-49.png)

- - ***Note: The Instance takes around 15 min to be available for login post submit of request***
    - EtX session – Click on the 3 dots on the VDI dashboard to be able to open a menu and then click on Connect

**ETX session**

- click on 3 dots and select **connect**

![image-2026-4-20_21-40-11.png](../../../assets/163152105/image-2026-4-20_21-40-11.png)

- A new window opens, and you will have to login to the ETX to create session and connect to those sessions.

![image-2025-7-17_10-48-24.png](../../../assets/163152105/image-2025-7-17_10-48-24.png)

RAB Request

- Request RAB:

![image-2025-11-5_17-51-1.png](../../../assets/163152105/image-2025-11-5_17-51-1.png)

- - Fill in all the details and provide Justification for RAB and select Project Admin who can approve the request.
  - Note: The request will go over the approval workflow. Approval workflow is handled using Service Now, and the project admins can approve on e-mail

**VDI/RAB Lifecycle**

- Lifecycle – Click on the 3 dots and open up the submenu, you will see a **reboot/Shutdown** option. By clicking on this the instance will be rebooted/Shutdown. Based on the action, Instance state will change in 3 min to Running / Stopped
  - - ***Note: Make sure you have saved all your data before Rebooting.***

- Start the instance - Clicking on 3 dots, you will see the start Option. By clicking on **Start**, the instance will be in running state in about 60 Sec.

![image-2026-4-20_21-42-40.png](../../../assets/163152105/image-2026-4-20_21-42-40.png)

- Update a VDI -  
  - Clicking on 3 dots, you will see the "Reconfigure"

![image-2026-4-20_21-43-31.png](../../../assets/163152105/image-2026-4-20_21-43-31.png)

- - A Popup come up where you should be able to select the required VM config to upgrade/downgrade too

![image-2025-11-5_17-47-58.png](../../../assets/163152105/image-2025-11-5_17-47-58.png)

- - Takes around 120 sec
- **Note**: The VM needs to be in shutdown state before you can update VM config

**VDI/RAB Termination**

- Terminate – By clicking the 3 dots and opening the sub menu you will see **Terminate**. By clicking on terminate you will be prompted to confirm if you want to continue with the action. Click on **Terminate**
  - ***Note: Make sure you have save all your data and moved to shared space before terminating any instance***
- ***RAB's can only be Terminated by Project Admins for the respective Project tagged against the RAB***

![image-2026-4-20_21-48-43.png](../../../assets/163152105/image-2026-4-20_21-48-43.png)

![image-2026-4-20_21-49-21.png](../../../assets/163152105/image-2026-4-20_21-49-21.png)

***Support***

[CSSP.Support@analog.com](mailto:CSSP.Support@analog.com)

***FAQ***

1. What should i do in case the Instance state has not been updated even after waiting for the prescribed amount of time

         After 15 min, you will be presented "Report a Issues" tab on the VDI Dashboard
