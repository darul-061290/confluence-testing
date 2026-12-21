# CSSP 2.1 - User Documentation

**Original:** <https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163151967/CSSP+2.1+-+User+Documentation>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1714642385 |
| Space | CLOUDINFRA |
| Created | 2026-02-26T02:37:18.063-05:00 |
| Created by | Likhitavinash Venkatesh |
| Last updated | 2026-03-01T10:52:54.151-05:00 |
| Last updated by | Likhitavinash Venkatesh |
| Version | 1 |
| Placed under | Cloud |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

Web URl: <https://cssp.web.analog.com/>

- #### Login using SSO:

*[attachment not copied: image-2026-2-26\_13-8-26.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26.png)

## **1. The landing page will contain the following services:**

*[attachment not copied: image-2026-2-26\_13-8-26-1.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-1.png)

- #### Clicking the Compute image, which redirects them to Services → Compute, where requests for VDI and RAB configurations can be submitted.
- #### You can view the status of requests that you have submitted for approval.
- #### You can also view a consolidated overview of the requests, including the complete approval history, presented in the form of a bar graph.

*[attachment not copied: image-2026-2-26\_13-8-26-2.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-2.png)

- #### The header section of the page includes multiple interactive icons, specifically the **Notification** icon (bell icon) and the **Help/Additional Information** icon (question mark icon).

*[attachment not copied: image-2026-2-26\_13-8-26-3.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-3.png)

##### The Notification icon is used to inform users of any new or pending notifications.

##### The Help/Additional Information icon provides access to supporting resources and redirects users to the Release Notes and User Guide pages.

- #### The release notes for the current release can be found in the sidebar of the same page:

*[attachment not copied: image-2026-2-26\_13-8-26-4.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-4.png)

- #### This release (CSSP 2.1) introduces administrative access for multiple personas, enabling real‑time monitoring and management of user requests. The release also incorporates enhancements and bug fixes carried forward from the previous version.

## **2. Service (Compute) page:**

*[attachment not copied: image-2026-2-26\_13-8-26-5.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-5.png)

- #### Click on “Request a VM”

*[attachment not copied: image-2026-2-26\_13-8-26-6.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-6.png)

- #### A pop-up window will appear, where you can customize the request, Select Virtual Machine Type to continue:

*[attachment not copied: image-2026-2-26\_13-8-26-7.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-7.png)

- #### Configure the Virtual Machine based on the requirements:

*[attachment not copied: image-2026-2-26\_13-8-26-8.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-8.png)

                                                                                                             (it is mandatory to select the project)

- #### Click on submit:

*[attachment not copied: image-2026-2-26\_13-8-26-9.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-9.png)

- #### The dashboard will now be updated with the request (after the wait time):

*[attachment not copied: image-2026-2-26\_13-8-26-10.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-10.png)

##### Please wait patiently for the instance to be created.

                                 

*[attachment not copied: image-2026-2-26\_13-8-26-11.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-11.png)

##### The status would be updated:

                                   

*[attachment not copied: image-2026-2-26\_13-8-26-12.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-12.png)

- #### Click on the three dots under Actions, click on connect:

*[attachment not copied: image-2026-2-26\_13-8-26-13.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-13.png)

- #### ETX Session:

*[attachment not copied: image-2026-2-26\_13-8-26-14.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-14.png)

##### A new window opens to login into ETX to create session and connect to those sessions.

## **3. VDI Lifecycle actions menu:**

- #### You can perform other Lifecycle and terminate options using the more option under actions:

*[attachment not copied: image-2026-2-26\_13-8-26-15.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-15.png)

### RAB request: *[attachment not copied: image-2026-2-26\_13-8-26-16.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-16.png)

- #### The RAB configuration follows the same setup as VDI, with an approval workflow initiated from selected approvers of a project.
- #### The selected approver is granted Project Admin access, which enables them to access and manage the RAB once access has been approved. Project Admin can perform RAB lifecycle management actions, including the Terminate action.
- #### The approval workflow is managed through ServiceNow, and Project Admins can review and approve requests directly via email notifications.

## **3.1** **VDI/RAB Lifecycle- Reboot and shutdown:**

*[attachment not copied: image-2026-2-26\_13-8-26-17.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-17.png)

- #### When the Reboot or Shutdown options are selected from the Actions menu, the instance is stopped within approximately three minutes, and the status is updated to **Stopped**.

#### 

**Note: Users must ensure that all data is saved before initiating the reboot operation.**

- #### To resume the instance, once the status is Stopped, the available action options will include **Start**. Upon selecting Start, the instance transitions to the Running state within approximately 60 seconds.

## **3.2 VDI/RAB Lifecycle- Reconfigure:**

*[attachment not copied: image-2026-2-26\_13-8-26-18.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-18.png)

- #### On clicking **Reconfigure** a popup would appear and you can select the required configuration similar to creating a new VM (request a VM):

*[attachment not copied: image-2026-2-26\_13-8-26-19.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-19.png)

                               The process takes around 120 seconds

**Note: The VM needs to be in shutdown state (stopped status) before you can update the VM configuration.**

*[attachment not copied: image-2026-2-26\_13-8-26-20.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-20.png)

## **4. VDI/RAB Termination:**

- #### By clicking on terminate you will be prompted to confirm the termination of the instance.
- #### As this action is irreversible and results in permanent data loss, users are advised to carefully review and confirm before proceeding.

*[attachment not copied: image-2026-2-26\_13-8-26-21.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-21.png)

### **Note:**

- ### **It is critical that the page is not refreshed during the termination process, as doing so may result in system errors or incomplete termination.**
- ### **Ensure that all data has been saved and any required data from the shared space has been moved prior to terminating the instance.**

*[attachment not copied: image-2026-2-26\_13-8-26-22.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-22.png)

- #### Wait for the process to be complete patiently, without performing any operation.
- #### After the Instance is successfully terminated you will notice an empty dashboard:

*[attachment not copied: image-2026-2-26\_13-8-26-23.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-23.png)

## **5. Approvals pages: These pages allow you to track the approval statues:**

## ***[attachment not copied: image-2026-2-26\_13-8-26-24.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-24.png)**

- #### You can view the pending approvals through this page, and apply a filter based on services (compute)

## **5.1 Approval Tracking Management:**

## ***[attachment not copied: image-2026-2-26\_13-8-26-25.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/163151967/image-2026-2-26_13-8-26-25.png)**

- #### This page is used to track the approval status of all the instances requested based on Services (compute), Status and Time Period.

## ***Support***

## [CSSP.Support@analog.com](mailto:CSSP.Support@analog.com)

- ## When contacting the support persona, present the issue in detail with evidence for faster response and resolution, with the necessary details.
- ## The support persona can perform operations on behalf of the users to resolve any errors/ blockages.

## ***FAQ:***

## 1. What should I do in case the Instance state has not been updated even after waiting for the prescribed amount of time

## ANS: After 15 min, you will be presented with the "Report an Issue" tab on the VDI Dashboard

## 2. For RAB/VDI configurations can the project Admin perform Lifecycle (shutdown, reboot, reconfigure) actions?

## ANS: Yes, the project admin can perform lifecycle actions for existing VDI/RAB instances.

## 3. For RAB configurations can the project Admin perform Terminate action?

## ANS: Yes, the project admin can perform the terminate action for the RABs under their projects

## 

## **Note: Terminate by project Admins are not Approval bound and gets terminated as soon as the submit button is clicked.**

## 

## 4. What should I do in case I encounter an error while creating the instance.

## ANS: Retry the creation of the same instance with the same configuration, if it fails again contact the support persona: [Support@analog.com](mailto:CSSP.Support@analog.com)

## 5. What should I do if my department needs to be updated?

## ANS: Contact the support persona: [Support@analog.com](mailto:CSSP.Support@analog.com), the support persona can update the department of any user.
