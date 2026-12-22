# [svn] Global - Get CAD Portal

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012665>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0012665 |
| Sys ID | 4b9b04752fef3e100b23017e8ea4e3a6 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Service | Engineering and User Services |
| Service offering | Get CAD Portal |
| Workflow state | Published |
| Published | 2026-03-26T00:00:00 |
| Valid to | 2027-03-11T00:00:00 |
| Author | Jonathan Angeles |
| Views / uses | 18.0 / 82.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Engineering and User Services, Get CAD Portal, Published |

*This page is a read-only copy. Edits belong on the original.*

**Global - Get CAD Portal**

<span id="escalation"></span><span id="categorization"></span>

|  |  |  |  |
| --- | --- | --- | --- |
| **Escalation** | | **Categorization** | |
| **L1** | IT Service Desk | **Service** | Engineering and User Services |
| **L2** | submit a EEhelp ticket [here](https://jira.analog.com/servicedesk/customer/portal/15/create/108 "https://jira.analog.com/servicedesk/customer/portal/15/create/108"). | **Service Offering** | Get CAD Portal |

## Table of Contents

- [Purpose:](#purpose)
  - [QuotaManager](#quotamanager)
  - [How it works](#how-it-works)
    - [Don't yet have a /nobackup area at a site?](#dont-yet-have-a-nobackup-area-at-a-site)
    - [What happens if my Quota expires before I'm done with it?](#what-happens-if-my-quota-expires-before-im-done-with-it)
    - [Need an extension longer than the site allows?](#need-an-extension-longer-than-the-site-allows)
  - [AutoVM](#autovm)
  - [Frequently Asked Questions](#frequently-asked-questions)
    - [What does VDI stand for?](#what-does-vdi-stand-for)
    - [What are the benefits of moving to VDI?](#what-are-the-benefits-of-moving-to-vdi)
    - [What is the maximum amount of resources I can configure my VDI for? How much does it cost?](#what-is-the-maximum-amount-of-resources-i-can-configure-my-vdi-for-how-much-does-it-cost)
    - [Can I get more than 64GB of RAM?](#can-i-get-more-than-64gb-of-ram)
    - [How do I see what to connect to with VNC?](#how-do-i-see-what-to-connect-to-with-vnc)
- [Helpful Guideline](#mcetoc_1ia4ncrto8)
- [Related KBs](#mcetoc_1i9ti827bq)
- [Version History](#mcetoc_1i9ti827br)

# **Purpose:**

Get CAD Portal is a self-service portal for the engineering community. ([https://getcad.eng.analog.com/index)](https://getcad.eng.analog.com/index%29)  
  
![](/sys_attachment.do?sys_id=f421d8a88371525402cb9ff16daad38b)

## **QuotaManager**

## **How it works**

1. 1. Log in using your Linux credentials.
   2. Add space to your quota using the + and - buttons.
   3. Hit the submit button to adjust your quota. (You will then receive a confirmation email.)  
      To adjust your quota at another site, select a site from the dropdown menu in the home page.
   4. To extend the time you have on a special quota you adjusted, you use the extensions button for two extensions of two weeks.
   5. You'll receive an email when you only have 7 days left on your quota to remind you to wrap things up or request an extension.
   6. After your quota expires, your allotted space automatically adjusts back to the default for that site. If you still have more data than the default allows, no data will be removed, but you will not be able to write to the directory, until you've cleaned up.

### **Don't yet have a /nobackup area at a site?**

Submit a [cadbug](http://cadbug.adsdesign.analog.com/ "CADBUG") to that site's Sysadmin queue asking for one to be set up.

### **What happens if my Quota expires before I'm done with it?**

If you've used more space than your default quota, which is generally 250GB, and your special quota runs out and is adjusted back to that, you will no longer be able to write to that directory till you clean up. Your data over the default quota will not be deleted. You can request an extension via CADBUG.

### **Need an extension longer than the site allows?**

Submit a [cadbug](http://cadbug.adsdesign.analog.com/ "CADBUG") to that site's Sysadmin queue asking for an extension, include the following information:

- - Which site you need to extension for
  - That you have exhausted what QM will let you do for now
  - Why you need the extension past what is allowed
  - How long you need the extension

## **AutoVM**

AutoVM is the web tool you use to create a Virtual Desktop Interface, check its status, reboot your system, and make configuration changes. This can be done with no sysadmin intervention.

Once your VDI is ready to use, you will receive a notification email. You'll then be able to see if it's up, troubleshoot basic VNC woes, add more cores/memory, reboot/hard reset if necessary, and access a web shell from the site.

The link to the AutoVM page is [http://autovm.eng.analog.com](http://autovm.eng.analog.com/).

Currently, AutoVM is only supported at Wilmington division sites. 

## **Frequently Asked Questions**

### **What does VDI stand for?**

Virtual desktop interface. It's basically a virtual machine that's a workstation. Other virtual machines we have in the CAD IS ecosystem already are servers.

### **What are the benefits of moving to VDI?**

1. 1. Instead of your workstation being plugged into the wall in your cube, your VDI is hosted on hardware that we've put in the server room. This means that your VDI will no longer have one point of failure in the way the physical workstations do, like accidentally being unplugged or having the network cable not
   2. You can access your VDI from anywhere.
   3. In the event where your system crashes or gets stuck on bootup/shutdown, you would have the ability to reboot your VDI remotely from the webapp w/o having to get us to manually press the power button since that's all virtual, and (3) you can tweak your core/RAM needs on your VDI on the fly from the webapp and have them pretty much immediately come into effect (w/ the cores you would need to execute reboot from the site but you get what I mean).

### **What is the maximum amount of resources I can configure my VDI for? How much does it cost?**

<span id="default-recommended"></span><span id="minimum"></span><span id="maximum"></span><span id="cost-per-additional-year"></span>

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
|  | Default/Recommended | Minimum | Maximum | Cost per additional/year |
| Cores | 6 | 2 | 8 | 2 cores for $200 |
| RAM | 16GB | 6GB | 64GB | 2 GB for $50 |
| Total cost | $800/year | $0 | $2,200 |  |

### **Can I get more than 64GB of RAM?**

[Submit a CADBUG](http://cadbug.adsdesign.analog.com/ "CADBUG") to your local CAD IS support with the amount of RAM you want, and if approved, we can configure that for you.

### **How do I see what to connect to with VNC?**

On [https://autovm.eng.analog.com](https://autovm.eng.analog.com/) , after your machine is built, there will be a button you can click to check that. Here's what it looks like:

![](https://cad.analog.com/sites/default/files/resize/screen_shot_2016-03-15_at_9.31.22_am-800x325.png)

Here it is in action (Just plug the value returned into VNC viewer like shown):

**Issue: A user is trying to log into AutoVM using their Linux login info. ([https://getcad.eng.analog.com/index)](https://getcad.eng.analog.com/index%29)**

**Resolution:**

1. If the user can't access AutoVM, their account might be locked or they may be using the wrong password. Make sure they are entering their Linux password.

2. To change the Linux password, go to the Linux Self Service password reset page.

3. If the user can log in to AutoVM, go to the Health Check Tab and run a system check.

4. If there are problems indicated in the results, the user could be trying to connect to the wrong port.

5. Suggest the user can use PuTTY to access their system without needing a desktop emulator like VNC or ETX. They can check their session processes by running the command: ps -ef | grep VNC.

6. Rebooting the system is always an option.

7. If the health check shows issues, advise the user to reboot their VDI.

8. If rebooting doesn’t work, ask them to submit a EEhelp ticket here: <https://jira.analog.com/servicedesk/customer/portal/15/create/108>.

<span id="related-kbs"></span><span id="version-history"></span>

<span id="mcetoc_1ia4ncrto8"></span>

<span id="mcetoc_1i9ti827bq"></span>

<span id="mcetoc_1i9ti827br"></span>

|  |  |
| --- | --- |
| **Related KBs** | **Version History** |
| **N/A** | - JLA - Created KBA - 10/14/2024 - JLA - Updated KBA - 11/7/2024 |
