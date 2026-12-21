# CSSP 2.0 - User Documentation

**Original:** <https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152105/CSSP+2.0+-+User+Documentation>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1583842297 |
| Space | CLOUDINFRA |
| Created | 2025-11-05T06:33:19.263-05:00 |
| Created by | Balasubramanyam Lakshman |
| Last updated | 2026-07-30T03:30:31.034-04:00 |
| Last updated by | Balasubramanyam Lakshman |
| Version | 7 |
| Placed under | Cloud |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

Web URl  : <https://cssp.web.analog.com/>

- Login using SSO

*[attachment not copied: image-2025-7-15\_22-16-19-1.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2025-7-15_22-16-19-1.png)

- The Landing page had the VDI Dashboard,

*[attachment not copied: image-2026-7-30\_12-46-59.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2026-7-30_12-46-59.png)

- Click on "New Request" and you will be "Request" under "Compute"

 

*[attachment not copied: image-2026-7-30\_12-49-19.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2026-7-30_12-49-19.png)

- You will get a POP-UP window to customize the request, Select **Virtual Machine Type**to Continue

*[attachment not copied: image-2025-8-5\_10-34-9.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2025-8-5_10-34-9.png)

- Select "Engineering SDC VDI" and then select "Platform"

*[attachment not copied: image-2026-7-30\_12-51-3.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2026-7-30_12-51-3.png)

- Select OS/Project/VM Config/Region

*[attachment not copied: image-2026-7-30\_12-52-50.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2026-7-30_12-52-50.png)

- Once selected, click on **Submit**to get a VDI

*[attachment not copied: image-2026-7-30\_12-53-49.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2026-7-30_12-53-49.png)

- - ***Note: The Instance takes around 15 min to be available for login post submit of request***
    - EtX session – Click on the 3 dots on the VDI dashboard to be able to open a menu and then click on Connect

**ETX session**

- click on 3 dots and select **connect**

*[attachment not copied: image-2026-4-20\_21-40-11.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2026-4-20_21-40-11.png)

- A new window opens, and you will have to login to the ETX to create session and connect to those sessions.

*[attachment not copied: image-2025-7-17\_10-48-24.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2025-7-17_10-48-24.png)

RAB Request

- Request RAB:

*[attachment not copied: image-2025-11-5\_17-51-1.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2025-11-5_17-51-1.png)

- - Fill in all the details and provide Justification for RAB and select Project Admin who can approve the request.
  - Note: The request will go over the approval workflow. Approval workflow is handled using Service Now, and the project admins can approve on e-mail

**VDI/RAB Lifecycle**

- Lifecycle – Click on the 3 dots and open up the submenu, you will see a **reboot/Shutdown** option. By clicking on this the instance will be rebooted/Shutdown. Based on the action, Instance state will change in 3 min to Running / Stopped
  - - ***Note: Make sure you have saved all your data before Rebooting.***

- Start the instance - Clicking on 3 dots, you will see the start Option. By clicking on **Start**, the instance will be in running state in about 60 Sec.

*[attachment not copied: image-2026-4-20\_21-42-40.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2026-4-20_21-42-40.png)

- Update a VDI -  
  - Clicking on 3 dots, you will see the "Reconfigure"

*[attachment not copied: image-2026-4-20\_21-43-31.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2026-4-20_21-43-31.png)

- - A Popup come up where you should be able to select the required VM config to upgrade/downgrade too

*[attachment not copied: image-2025-11-5\_17-47-58.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2025-11-5_17-47-58.png)

- - Takes around 120 sec
- **Note**: The VM needs to be in shutdown state before you can update VM config

**VDI/RAB Termination**

- Terminate – By clicking the 3 dots and opening the sub menu you will see **Terminate**. By clicking on terminate you will be prompted to confirm if you want to continue with the action. Click on **Terminate**
  - ***Note: Make sure you have save all your data and moved to shared space before terminating any instance***
- ***RAB's can only be Terminated by Project Admins for the respective Project tagged against the RAB***

*[attachment not copied: image-2026-4-20\_21-48-43.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2026-4-20_21-48-43.png)

*[attachment not copied: image-2026-4-20\_21-49-21.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163152105/image-2026-4-20_21-49-21.png)

***Support***

[CSSP.Support@analog.com](mailto:CSSP.Support@analog.com)

***FAQ***

1. What should i do in case the Instance state has not been updated even after waiting for the prescribed amount of time

         After 15 min, you will be presented "Report a Issues" tab on the VDI Dashboard
