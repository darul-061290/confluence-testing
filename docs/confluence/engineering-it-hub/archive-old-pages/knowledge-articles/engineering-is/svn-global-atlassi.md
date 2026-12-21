# [svn] Global - Atlassian Tools and DevOps Tools Support

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011580>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0011580 |
| Sys ID | 438d51d293b2f690f669377efaba10af |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering IS |
| Service | DevOps Tools & Platform |
| Service offering | Other - DevOps Tools & Platform |
| Workflow state | Published |
| Published | 2026-02-12T00:00:00 |
| Valid to | 2027-02-03T00:00:00 |
| Author | Rachel Clayton |
| Views / uses | 102.0 / 4435.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering IS, DevOps Tools & Platform, Other - DevOps Tools & Platform, Published |

*This page is a read-only copy. Edits belong on the original.*

**Global - Atlassian Tools and DevOps Tools Support**

| **Escalation** | | **Categorization** | |
| --- | --- | --- | --- |
| **L1** | IT Service Desk | **Service** | DevOps Tools & Platform |
| **L2** | EEhelp - follow instructions below | **Service Offerings** | Artifactory  BitBucket  Confluence  FishEye  Gitlab  Jama  Jenkins  Jira |

## Table of Contents

- [Atlassian Tool (Bitbucket, Jira, Confluence)](#mcetoc_1gbba7ubn2k6)
  - [How to login to any Atlassian Tool (Bitbucket OR Confluence OR Jira)](#mcetoc_1gbba5qlp2jq)
  - [Browser Related Issue troubleshooting:](#mcetoc_1gbba5qlp2jr)
  - [If IoT/Engineering JIRA/Confluence Page is down](#mcetoc_1gbba5qlp2js)
- [Jama and Bitbucket Access Request](#mcetoc_1gbba88m72k8)
  - [IT Service Desk to grant access to Jama and Bitbucket FLR.](#mcetoc_1gbba5qlp2jv)
- [DevOps Tools](#mcetoc_1gbbajtcqb)
- [JIRA Enterprise](#mcetoc_1imhtskl2b)
- [Support Escalation Path:](#mcetoc_1gbba5qlp2k1)
  - [How to fill up the form in Jira Service Desk](#mcetoc_1gbba5qlp2k3)

<span id="mcetoc_1gbba7ubn2k6"></span>

## **Atlassian** **Tool (Bitbucket, Jira, Confluence)**

<span id="mcetoc_1gbba5qlp2jq"></span>

### **How to login to any Atlassian Tool (Bitbucket OR Confluence OR Jira)**

<https://bitbucket.analog.com/repos?visibility=public>

[https://analog.atlassian.net](https://analog.atlassian.net "https://analog.atlassian.net")

[https://jira.analog.com/secure/Dashboard.jspa](https://jira.analog.com/secure/Dashboard.jspa "https://jira.analog.com/secure/Dashboard.jspa")

Users must use their Windows username NTID (example = wwatkins) and password. 

Email address will NOT to login

<span id="mcetoc_1gbba5qlp2jr"></span>

### **Browser Related Issue troubleshooting**:

Sample Error Message: " You can't get there from here."

a. Clear cache and cookies for the browser where the user is opening the page. Follow  instructions from [KB0010891 - How to clear cache in every major internet web browser?](https://analogdevicesprod.service-now.com/nav_to.do?uri=%2Fkb_view.do%3Fsys_kb_id%3D41e68978dbc9e45013465278dc9619ca)

b. If issue persists, have user try another browser, the recommended browser is Google Chrome

c. If issue persists, the issue is not browser related refer the user to the instructions below for Non-Browser Related Issues

 Note: Contractors using non-ADI machine even with VPN cannot access confluence. They have to login to VDI to access confluence

 

<span id="mcetoc_1gbba5qlp2js"></span>

### **If IoT/Engineering JIRA/Confluence Page is down**

a. ITSD must send an email ASAP to: [atlassian-support@adsdesign.analog.com](mailto:atlassian-support@adsdesign.analog.com)

<span id="mcetoc_1gbba88m72k8"></span>

## **Jama and Bitbucket Access Request**

<span id="mcetoc_1gbba5qlp2jv"></span>

### **IT Service Desk to grant access to Jama and Bitbucket FLR.**

1. **For new access requests,** direct the user to the respective Jira forms for self-enrolment  
     
   1. **For Bitbucket (bitbucket.analog.com)**, user must submit the request using the Jira form <https://jira.analog.com/servicedesk/customer/portal/15/create/124>. If the user have no access to the form, ITSD can submit on behalf of the user.  
      1. If a user who had enrolled earlier but not used the tool for long, there is a chance that their license is revoked. They should enroll again.
      2. If user is using Azure VD, the bitbucket portal is not accessible.
   2. **For Jama (Jama.analog.com)**, user must submit the request using the Jira form <https://jira.analog.com/servicedesk/customer/portal/15/create/120>. If the user have no access to the form, ITSD can submit on behalf of the user.  
      1. Category: JAMA & Systems Engineering
      2. Customer Request Type: Add New JAMA User
      3. Please fill out site & region before submitting
2. **If user has application access, Access to project specific data will have to be provided by someone from project team** owning the specific repository – they should contact the project admin for access if they can login to the tool but cannot access the specific repository.

1. **If issue persists after above steps**, update the ticket with error details/ screenshots, and Follow the Support Escalation Path by submitting the issue in Jira Service Desk

<span id="mcetoc_1gbbajtcqb"></span>

## DevOps Tools

Any issue related to DevOPS Tools (**Artifactory, Jenkins, Gitlab, FishEye**), Follow the support Escalation path below.

<span id="mcetoc_1imhtskl2b"></span>

## **JIRA Enterprise**

**[https://jiraent.web.analog.com](https://jiraent.web.analog.com/ "https://jiraent.web.analog.com")**

The system has been discontinued since February 2024. All functionality has been transferred to jira.analog.com. To access it, users simply need to visit [https://jira.analog.com](https://jira.atan.com) and log in.

For any issues, please submit a ticket to the **Engineering Enablement Help Desk**.

<span id="mcetoc_1gbba5qlp2k1"></span>

## **Support Escalation Path:**

For Atlassian & DevOps tool support, please submit a ticket with EE at: eehelp.web.analog.com & enter the tool name in search window.

<span id="mcetoc_1gbba5qlp2k3"></span>

### **How to fill up the form in Jira Service Desk**

- Raise the Request On Behalf of: Set to ServiceNow Caller
- Tick the Check Box "Ticket is being transferred from ServiceNow"  
  - Add ServiceNow Agent name (they will be added as a watcher should there be any questions from JSM agent)
  - Add ServiceNow originating Ticket URL
  - Add Affected user - Set to ServiceNow Caller

![cb8d91d2-Pasted-image.png](../../../../assets/337281100/cb8d91d2-Pasted-image.png)

- Copy Existing ServiceNow ticket description, identify which Atlassian tool issue is with and fill in as much information known as able.

For **Incident** Tickets: There is a new "Transfer to EE help" button in ServiceNow which will help transfer the ServiceNow ticket to Jira Service Desk. This will create a Jira ticket, transfer the history, any attachments, and close the ticket in ServiceNow. Additionally, it will put the Jira ticket link in the close resolution. This should greatly streamline the process and improve efficiency and eliminate manual process.  

![db8d91d2-Pasted-image.png](../../../../assets/337281100/db8d91d2-Pasted-image.png)

At each stage user will get a notification email. Ticket is created, it takes 30 to 60 seconds to transfer the ticket to Jira once you press ”Transfer to EE Help”.  User will get following email

![9f8d91d2-Pasted-image.png](../../../../assets/337281100/9f8d91d2-Pasted-image.png)

Jira will send ticket.

![178d91d2-Pasted-image.png](../../../../assets/337281100/178d91d2-Pasted-image.png)

**Standard version for Outlook emails:**

**When closing the ServiceNow ticket, use the template below:**

*Atlassian and DevOPS tool support is provided by the Engineering Enablement (EE). EE staff use the Jira Service Desk (EEHELP) ticketing system. After troubleshooting was carried out on your reported issue, it transpires that it requires EE SME Support, therefore, we are transferring this ticket from Service Now to the Engineering Enablement ticketing system (EEHELP).  Once this ticket is transferred to the Engineering Enablement Helpdesk (EEHELP), the ServiceNow ticketwill be closed.*

*Please note that, for Atlassian & DevOps tool support, submit a ticket to the [Engineering Enablement Support HUB](https://jira.analog.com/servicedesk/customer/portal/15/group/38) and search for the tool you are seeking support for.*

*Your EEHELP issue reference number is EEHELP-XXX.*

**Reduced version for SNOW ticket (402 characters):**

*Atlassian and DevOps tool support is handled by Engineering Enablement (EE) via the Jira Service Desk (EEHELP). After initial troubleshooting, your issue requires EE SME support. We will transfer this ticket from ServiceNow to EEHELP, after which the ServiceNow ticket will be closed. For future Atlassian/DevOps support, submit requests through the EE Support Hub. Your EEHELP reference is EEHELP‑XXX.*
