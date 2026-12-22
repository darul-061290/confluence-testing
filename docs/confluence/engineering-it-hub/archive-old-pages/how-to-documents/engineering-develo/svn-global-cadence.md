# [svn] Global - Cadence Allegro Installation Guide

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010259>

<span id="source-system"></span><span id="servicenow"></span>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0010259 |
| Sys ID | 86332a3893ac7690f669377efaba10ad |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Service | Device Apps Store |
| Service offering | Cadence Allegro |
| Workflow state | Published |
| Published | 2025-10-27T00:00:00 |
| Valid to | 2026-10-10T00:00:00 |
| Author | Rainier Dumalag |
| Views / uses | 42.0 / 1778.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Device Apps Store, Cadence Allegro, Published |

*This page is a read-only copy. Edits belong on the original.*

**Global - Cadence Allegro Installation Guide:**

<span id="escalation"></span><span id="categorization"></span>

|  |  |  |  |
| --- | --- | --- | --- |
| **Escalation** | | **Categorization** | |
| **L1** | IT Service Desk | **Service** | Device Apps Store |
| **L2** | Escalate to **PCB-CAD team** for Any Cadence Allegro errors/issue that cannot be resolved by L2. Open a ticket in [Jira Service Desk](https://jira.analog.com/servicedesk/customer/portal/15 "Jira Service Desk")    Regional Computing Devices (if related to software installation) | **Service Offering** | Cadence Allegro |

## Table of Contents

- [Purpose:](#purpose)
  - [L1 Steps:](#l1-steps)
  - [L2 Steps:](#l2-steps)
    - [If Cadence is NOT in Software Center:](#if-cadence-is-not-in-software-center)
    - [If Cadence is in Software Center:](#if-cadence-is-in-software-center)
- [Related KBs](#related-kbs)
- [Version History](#version-history)

# **Purpose:**

A user is requesting access to Cadence Allegro, other names of the software: Allegro or Cadence.

**Support Scope:**

Cadence Allegro is managed by the **PCB-CAD team**but  IT has instructions on how to install the software.

**If user needs to reach out to PCB-CAD, they must visit the following site:**

**[Jira Service Desk](https://jira.analog.com/servicedesk/customer/portal/15 "Jira Service Desk") Or eehelp.web.analog.com** **à** **Chip Package & System** **à** **PCB Tool Issues**

**![5a33ae38-Pasted-image.png](../../../../assets/337281249/5a33ae38-Pasted-image.png)**

User should have a Linux account via the ENG IS Support

**For Cadence Allegro Free Viewer:**

This version is for employees that do not need the full version of Cadence Allegro. Example: May need to view Cadence files, but do not need to modify the files themselves 

- - - **Chelmsford users:  Installation can be found here:  \\chlm2efs01\Public\_Share\ENG\_Software\Allegro\_Viewer**
    - **All other employees can down load the Cadence Allegro Free Viewer directly from Cadence. You will need to create an account: <https://www.cadence.com/en_US/home/tools/pcb-design-and-analysis/allegro-downloads-start.html>**

**Cadence Allegro License can be requested through GetIT:**

**<https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=sw_cadence_allegro>**

**Installation Guide:**

<span id="l1-steps-employees-are-required-to-complete-a-software-request-form-and-the-software-will-be-sent-to-their-software-center-for-installation-click-here-to-request-cadence-allegro-to-be-sent-to-your-machine-via-the-software-center-all-employees-using-allegro-need-a-linux-account-assign-to-l1-5-eng-is-support-group-in-service-now-employees-will-need-to-list-their-windows-nt-id-in-the-description-field-when-requesting-a-linux-account-instructions-you-can-send-the-user-select-your-site-location-select-the-sysadmin-option-linux-engineering-account-fill-out-the-rest-of-the-form-with-your-issue-description-as-i-am-entering-the-request-to-obtain-a-linux-account-for-cadence-allegro-installation-after-requesting-the-software-employees-will-receive-two-separate-installs-pushed-to-their-software-center-cadence-allegro-16-16-6-or-version-17-2-employee-can-choose-either-installation-they-choose-notes-wired-connection-is-the-preferred-method-to-installing-cadence-allegro-cadence-allegro-may-take-as-long-as-1-hour-before-its-completed-please-allow-ample-time-for-the-installation-to-complete-z-drive-needs-to-be-mapped-in-san-jose-cifs-adsiv-analog-com-adi-pcb-hotfix-installer-v17-4-for-both-l-adi-and-l-maxim-cadence-allegro-the-current-hotfix-release-is-s032-this-installer-can-be-run-from-l-adi-and-l-maxim-sites-respectively-cadence-allegro-v17-4-base-hotfix-is-a-complete-allegro-installer-for-l-adi-users-only-cadence-allegro-v17-4-hotfix-is-a-hotfix-installer-only-for-both-l-adi-and-l-maxim-users-hotfix-includes-software-patches-for-bug-fixes-and-tool-updates-to-launch-the-allegro-installer-simply-go-to-start-software-center-applications-select-an-application-to-run-to-those-who-are-already-on-hotfix-s032-no-need-to-re-run-installation-it-is-encourage-to-run-the-install-in-site-than-wfh-if-you-dont-have-cadence-allegro-installer-yet-from-software-center-submit-request-from-getit-should-there-be-any-other-concerns-please-let-us-know-by-submitting-jira-ticket-other-cadence-related-installation-issues-for-more-information-about-cadence-that-the-user-might-encounter-see-this-link-for-the-cadence-faqs-http-ghd-adbvdesign-analog-com-wiki-index-php-faq-config-re-installation-instructions-notes-when-reinstalling-cadence-or-any-allegro-software-do-not-delete-the-whole-c-pcblib-folder-doing-so-will-affect-other-installed-products-like-hlm-and-other-versions-of-allegro-the-correct-folder-to-be-deleted-would-be-c-pcblib-apps-allegro-spb-version-to-be-reinstalled-e-g-c-pcblib-apps-allegro-spb-17-4-to-summarize-here-is-the-troubleshooting-steps-we-are-using-when-it-comes-to-cadence-reinstallation-and-cleanup-1-uninstall-from-panel-2-delete-c-pcblib-apps-allegro-spb-version-to-be-reinstalled-3-restart-pc-4-reinstall-if-the-issue-still-persists-you-could-delete-the-registries-speedxp-suite-on-hkey-local-machine"></span>

|  |
| --- |
| **L1 Steps:**  1. Employees are required to complete a software request form and the software will be sent to their Software Center for installation 2. Click here to request Cadence Allegro to be sent to your machine via the Software Center 3. All employees using Allegro need a Linux account, **assign to L1.5 ENG IS Support group in Service Now**. Employees will need to list their Windows NT ID in the description field when requesting a Linux account 4. Instructions you can send the User: · Select your Site Location · Select the “Sysadmin” option (Linux Engineering Account) · Fill out the rest of the Form, with your Issue Description as: “I am entering the request to obtain a Linux Account for Cadence Allegro Installation.” 5. After requesting the software, employees will receive two separate installs pushed to their Software Center.  · Cadence Allegro 16 16.6 or Version 17.2 (Employee can choose either installation they choose.)  **Notes:** Wired connection is the preferred method to installing Cadence Allegro. Cadence Allegro may take as long as 1 hour before it’s completed.  Please allow ample time for the installation to complete. Z Drive needs to be mapped in San Jose: \\cifs.adsiv.analog.com\adi\_pcb     **Hotfix installer v17.4 for both L-ADI and L-Maxim Cadence Allegro**  The current hotfix release is s032. This installer can be run from L-ADI and L-Maxim sites respectively.  **Cadence Allegro v17.4 Base + Hotfix** – is a complete Allegro installer **for L-ADI users** only  **Cadence Allegro v17.4 Hotfix** – is a hotfix installer only, **for both L-ADI and L-Maxim users**  1e33ae38-Pasted-image.png  Hotfix includes software patches for bug fixes and tool updates.  To launch the Allegro Installer, simply go to START > SOFTWARE CENTER > APPLICATIONS > Select an application to run.  To those who are already on hotfix s032, no need to re-run installation.  It is encourage to run the install in site than WFH.  If you don’t have Cadence Allegro installer yet from Software Center, submit request from [GetIT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=sw_cadence_allegro).  Should there be any other concerns, please let us know by submitting [Jira ticket](https://jira.analog.com/servicedesk/customer/portal/15/group/44?groupId=44).      **Other Cadence Related Installation issues:**  For more information about Cadence that the user might encounter, see this link for the Cadence FAQs:<http://ghd.adbvdesign.analog.com/wiki/index.php/FAQ:Config#Re-Installation_Instructions:>    **Notes:**  When reinstalling Cadence or any Allegro software, **DO NOT DELETE the whole C:\pcblib Folder!** Doing so will affect other installed products like HLM and other versions of Allegro.  The correct folder to be deleted would be **C:\pcblib\apps\allegro\SPB\_<version to be reinstalled>** *(e.g. C:\pcblib\apps\allegro\SPB\_17.4)*  To summarize, here is the troubleshooting steps we are using when it comes to Cadence reinstallation and cleanup: 1. Uninstall from panel 2. Delete C:\pcblib\apps\allegro\SPB\_<version to be reinstalled> 3. Restart PC 4. Reinstall  If the issue still persists, you could delete the registries SpeedXP Suite on HKEY\_LOCAL\_MACHINE:  1a33ae38-Pasted-image.jpg |
| L2 Steps:If Cadence is NOT in Software Center: 1. Confirm Linux account has been created  2. Proceed with normal SCCM install failure procedure  2.1 Delete all instances via WBEMTEST  2.2 Restart SMS Service  2.3 Uninstall/Reinstall CCMSetup.exe (SCCM)  2.4 Run all actions in Configuration Manager  2.5 Perform gpupdate /force  2.6 Wait 15-45 minutes for Software to load in Software Center  3. If Cadence is still not in Software Center have the user submit a ticket with the Engineering Help Desk If Cadence is in Software Center: 1. If install still fails check if Cadence file partially installed in Program Files or Program Files (x86) file path location  1.1 Delete folder if partially installed  1.2 Reboot PC (gpupdate /force if necessary before reboot)  1.3 Retry Software Center reinstall  2. If software still fails after reboot:  2.1 Repeat step 1. (Delete Cadence folder)  2.2 Perform SCCM install failure procedure (Step 2 from above steps)  2.3 Retry update after reboot  3. If install still fails have the user submit a ticket with the Engineering Help Desk |

<span id="related-kbs"></span><span id="version-history"></span>

|  |  |
| --- | --- |
| **Related KBs** | **Version History** |
| **N/A** | - *JA - 5/29/2024 - Updated KB format.* |
