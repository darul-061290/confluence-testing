# [svn] Global - Cadence Allegro Installation Guide

<span id="l1-steps"></span>
<span id="l2-steps"></span>
<span id="if-cadence-is-not-in-software-center"></span>
<span id="if-cadence-is-in-software-center"></span>

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010259">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010259</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0010259</td></tr><tr><th>Sys ID</th><td>86332a3893ac7690f669377efaba10ad</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Engineering Development Environment</td></tr><tr><th>Service</th><td>Device Apps Store</td></tr><tr><th>Service offering</th><td>Cadence Allegro</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2025-10-27T00:00:00</td></tr><tr><th>Valid to</th><td>2026-10-10T00:00:00</td></tr><tr><th>Author</th><td>Rainier Dumalag</td></tr><tr><th>Views / uses</th><td>42.0 / 1778.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Engineering Development Environment, Device Apps Store, Cadence Allegro, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Global - Cadence Allegro Installation Guide:**

<span id="escalation"></span><span id="categorization"></span>

<table border="0" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="width: 99.2419%;border-collapse: collapse;height: 202.361px;"><tbody><tr style="height: 36.8403px;"><td colspan="2" style="width: 44.6201%;border: 1.0pt inset;background: rgb(35,111,161);padding: 0.75pt;height: 36.8403px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: white;">Escalation</span></strong></p>
</td><td colspan="2" style="width: 55.2984%;background: rgb(35,111,161);padding: 0.75pt;height: 36.8403px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: white;">Categorization</span></strong></p>
</td></tr><tr style="height: 42.2917px;"><td style="width: 9.82024%;border-right: 1.0pt inset;border-bottom: 1.0pt inset;border-left: 1.0pt inset;border-top: none;padding: 0.75pt;height: 42.2917px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">L1</span></strong></p>
</td><td style="width: 34.7999%;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt;height: 42.2917px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">IT Service Desk</span></p>
</td><td style="width: 18.4964%;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt;height: 42.2917px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Service</span></strong></p>
</td><td style="width: 36.8021%;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt;height: 42.2917px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Device Apps Store </span></p>
</td></tr><tr style="height: 123.229px;"><td style="width: 9.82024%;border-right: 1.0pt inset;border-bottom: 1.0pt inset;border-left: 1.0pt inset;border-top: none;padding: 0.75pt;height: 123.229px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">L2</span></strong></p>
</td><td style="width: 34.7999%;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt;height: 123.229px;">
<p style="margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;text-align: left;"><span style="font-size: 10.0pt;font-family: verdana , geneva;">Escalate to <strong>PCB-CAD team</strong> for Any Cadence Allegro errors/issue that cannot be resolved by L2. Open a ticket in <a href="https://jira.analog.com/servicedesk/customer/portal/15" title="Jira Service Desk">Jira Service Desk</a></span></p>
<p style="margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;text-align: left;"> </p>
<p style="margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;text-align: left;"><span style="font-size: 10.0pt;font-family: verdana , geneva;"><span style="font-family: verdana , geneva;">Regional Computing Devices (if related to software installation)</span></span></p>
</td><td style="width: 18.4964%;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt;height: 123.229px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Service Offering</span></strong></p>
</td><td style="width: 36.8021%;border-top: none;border-left: none;border-bottom: 1.0pt inset;border-right: 1.0pt inset;padding: 0.75pt;height: 123.229px;">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">Cadence Allegro</span></p>
</td></tr></tbody></table>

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

<table border="1" style="border-collapse: collapse;width: 100.0%;"><tbody><tr><td style="width: 100.0%;">
<h2><span style="font-size: 14.0pt;"><strong><span style="font-family: verdana , geneva;"><span style="font-size: 12.0pt;">L1 Steps: </span></span></strong></span><span style="text-decoration: underline;"><span style="font-size: 14.0pt;"><strong><span style="text-decoration: underline;font-size: 14.0pt;"><span style="font-family: verdana , geneva;"><br/></span></span></strong></span></span></h2>
<ol style="list-style-position: inside;"><li style="font-size: 12.0pt;"><span style="font-family: verdana , geneva;">Employees are required to complete a software request form and the software will be sent to their Software Center for installation<br/><br/></span></li><li style="font-size: 12.0pt;"><span style="font-family: verdana , geneva;">Click here to request Cadence Allegro to be sent to your machine via the Software Center<br/><br/></span></li><li style="font-size: 12.0pt;"><span style="font-family: verdana , geneva;">All employees using Allegro need a Linux account, <strong>assign to L1.5 ENG IS Support group in Service Now</strong>. Employees will need to list their Windows NT ID in the description field when requesting a Linux account<br/><br/></span></li><li style="font-size: 12.0pt;"><span style="font-family: verdana , geneva;">Instructions you can send the User:<br/>· Select your Site Location<br/>· Select the “Sysadmin” option (Linux Engineering Account)<br/>· Fill out the rest of the Form, with your Issue Description as: “I am entering the request to obtain a Linux Account for Cadence Allegro Installation.”<br/><br/></span></li><li style="font-size: 12.0pt;"><span style="font-family: verdana , geneva;">After requesting the software, employees will receive two separate installs pushed to their Software Center.<br/><br/></span><span style="font-size: 12.0pt;"><span style="font-family: verdana , geneva;">· Cadence Allegro 16 16.6 or Version 17.2 (Employee can choose either installation they choose.)<br/><br/><strong>Notes: </strong>Wired connection is the preferred method to installing Cadence Allegro. Cadence Allegro may take as long as 1 hour before it’s completed.<br/><br/>Please allow ample time for the installation to complete. Z Drive needs to be mapped in San Jose: \\cifs.adsiv.analog.com\adi_pcb</span></span></li></ol>
<p> </p>
<p><strong><span style="font-size: 12.0pt;font-family: verdana , geneva;">Hotfix installer v17.4 for both L-ADI and L-Maxim Cadence Allegro</span></strong></p>
<p><span style="font-size: 12.0pt;font-family: verdana , geneva;">The current hotfix release is s032. This installer can be run from L-ADI and L-Maxim sites respectively.</span></p>
<p style="margin: 0.0in;text-align: justify;font-size: 9.0pt;font-family: Arial , sans-serif;"><span style="font-size: 12.0pt;font-family: verdana , geneva;"><strong>Cadence Allegro v17.4 Base + Hotfix</strong> – is a complete Allegro installer <strong><u>for L-ADI users</u></strong> only</span></p>
<p style="margin: 0.0in;text-align: justify;font-size: 9.0pt;font-family: Arial , sans-serif;"><span style="font-size: 12.0pt;font-family: verdana , geneva;"><strong>Cadence Allegro v17.4 Hotfix</strong> – is a hotfix installer only, <strong><u>for both L-ADI and L-Maxim users</u> </strong></span></p>
<p><img alt="1e33ae38-Pasted-image.png" src="../../../../assets/337281249/1e33ae38-Pasted-image.png"/></p>
<p><span style="font-family: verdana , geneva;font-size: 12.0pt;">Hotfix includes software patches for bug fixes and tool updates.</span></p>
<p><span style="font-family: verdana , geneva;font-size: 12.0pt;">To launch the Allegro Installer, simply go to START &gt; SOFTWARE CENTER &gt; APPLICATIONS &gt; Select an application to run.</span></p>
<p><span style="font-family: verdana , geneva;font-size: 12.0pt;">To those who are already on hotfix s032, no need to re-run installation.</span></p>
<p><span style="font-family: verdana , geneva;font-size: 12.0pt;">It is encourage to run the install in site than WFH.</span></p>
<p><span style="font-family: verdana , geneva;font-size: 12.0pt;">If you don’t have Cadence Allegro installer yet from Software Center, submit request from <a href="https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=sw_cadence_allegro" rel="nofollow">GetIT</a>.</span></p>
<p><span style="font-family: verdana , geneva;font-size: 12.0pt;">Should there be any other concerns, please let us know by submitting <a href="https://jira.analog.com/servicedesk/customer/portal/15/group/44?groupId=44" rel="nofollow">Jira ticket</a>.</span></p>
<p> </p>
<p> </p>
<p style="margin-top: 5.0pt;margin-bottom: 5.0pt;"><strong><span style="font-size: 12.0pt;font-family: verdana , geneva;">Other Cadence Related Installation issues:</span></strong></p>
<p style="margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">For more information about Cadence that the user might encounter, see this link for the Cadence FAQs:<a href="http://ghd.adbvdesign.analog.com/wiki/index.php/FAQ:Config#Re-Installation_Instructions:" rel="nofollow"> http://ghd.adbvdesign.analog.com/wiki/index.php/FAQ:Config#Re-Installation_Instructions:</a></span></p>
<p style="margin-top: 5.0pt;margin-bottom: 5.0pt;"></p>
<p><span style="font-size: 12.0pt;font-family: verdana , geneva;"><span style="font-size: 12.0pt;"><span style="font-family: verdana , geneva;"><strong>Notes: </strong></span></span> When reinstalling Cadence or any Allegro software, <span style="color: rgb(255,0,0);"><strong><span style="text-decoration: underline;">DO NOT DELETE</span> the whole C:\pcblib Folder!</strong></span> Doing so will affect other installed products like HLM and other versions of Allegro.</span></p>
<p><span style="font-size: 12.0pt;font-family: verdana , geneva;">The correct folder to be deleted would be <strong>C:\pcblib\apps\allegro\SPB_&lt;version to be reinstalled&gt;</strong> <em>(e.g. C:\pcblib\apps\allegro\SPB_17.4)</em></span><br/><br/><br/></p>
<p><span style="font-size: 12.0pt;font-family: verdana , geneva;">To summarize, here is the troubleshooting steps we are using when it comes to Cadence reinstallation and cleanup:</span><br/><span style="font-size: 12.0pt;font-family: verdana , geneva;">1. Uninstall from panel</span><br/><span style="font-size: 12.0pt;font-family: verdana , geneva;">2. Delete C:\pcblib\apps\allegro\SPB_&lt;version to be reinstalled&gt;</span><br/><span style="font-size: 12.0pt;font-family: verdana , geneva;">3. Restart PC</span><br/><span style="font-size: 12.0pt;font-family: verdana , geneva;">4. Reinstall</span></p>
<p><span style="font-size: 12.0pt;font-family: verdana , geneva;">If the issue still persists, you could delete the registries SpeedXP Suite on HKEY_LOCAL_MACHINE:</span></p>
<p><span style="font-size: 12.0pt;font-family: verdana , geneva;"><img alt="1a33ae38-Pasted-image.jpg" src="../../../../assets/337281249/1a33ae38-Pasted-image.jpg"/> </span></p>
<div align="center"> </div>
</td></tr><tr><td style="width: 100.0%;">
<h2 style="margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">L2 Steps:</span></h2>
<h3 style="margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">If Cadence is <u>NOT</u> in Software Center:</span></h3>
<p style="margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">1. Confirm Linux account has been created</span></p>
<p style="margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">2. Proceed with normal SCCM install failure procedure</span></p>
<p style="padding-left: 20.0px;margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">2.1 Delete all instances via WBEMTEST</span></p>
<p style="padding-left: 20.0px;margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">2.2 Restart SMS Service</span></p>
<p style="padding-left: 20.0px;margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">2.3 Uninstall/Reinstall CCMSetup.exe (SCCM)</span></p>
<p style="padding-left: 20.0px;margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">2.4 Run all actions in Configuration Manager</span></p>
<p style="padding-left: 20.0px;margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">2.5 Perform gpupdate /force</span></p>
<p style="padding-left: 20.0px;margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">2.6 Wait 15-45 minutes for Software to load in Software Center</span></p>
<p style="margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">3. If Cadence is still not in Software Center have the user submit a ticket with the Engineering Help Desk<br/><br/></span></p>
<h3 style="margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">If Cadence is in Software Center:</span></h3>
<p style="margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">1. If install still fails check if Cadence file partially installed in Program Files or Program Files (x86) file path location</span></p>
<p style="padding-left: 20.0px;margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">1.1 Delete folder if partially installed</span></p>
<p style="padding-left: 20.0px;margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">1.2 Reboot PC (gpupdate /force if necessary before reboot)</span></p>
<p style="padding-left: 20.0px;margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">1.3 Retry Software Center reinstall</span></p>
<p style="margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">2. If software still fails after reboot:</span></p>
<p style="padding-left: 20.0px;margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">2.1 Repeat step 1. (Delete Cadence folder)</span></p>
<p style="padding-left: 20.0px;margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">2.2 Perform SCCM install failure procedure (Step 2 from above steps)</span></p>
<p style="padding-left: 20.0px;margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">2.3 Retry update after reboot</span></p>
<p style="margin-top: 5.0pt;margin-bottom: 5.0pt;"><span style="font-size: 12.0pt;font-family: verdana , geneva;">3. If install still fails have the user submit a ticket with the Engineering Help Desk</span></p>
</td></tr></tbody></table>

<span id="related-kbs"></span><span id="version-history"></span>

<table border="0" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="width: 99.0%;border-collapse: collapse;height: 185.364px;"><tbody><tr style="height: 76.2153px;"><td style="width: 45.82%;border: 1.0pt solid windowtext;background: rgb(35,111,161);padding: 0.0in 5.4pt;height: 76.2153px;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: black;"> </span></p>
<h1 style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: white;">Related KBs</span></strong></h1>
</td><td style="width: 54.16%;border: 1.0px solid windowtext;background: rgb(35,111,161);padding: 0.0in 5.4pt;height: 76.2153px;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: black;"> </span></p>
<h1 style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: white;">Version History</span></strong></h1>
<p style="margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style='font-size: 12.0pt;font-family: "Times New Roman" , serif;color: black;'> </span></p>
</td></tr><tr style="height: 109.149px;"><td style="width: 45.82%;border-right: 1.0pt solid windowtext;border-bottom: 1.0pt solid windowtext;border-left: 1.0pt solid windowtext;border-top: none;padding: 0.0in 5.4pt;height: 109.149px;" valign="top">
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: black;"> </span></strong></p>
<p style="text-align: center;margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: black;">N/A</span></strong></p>
</td><td style="width: 54.16%;border-top: none;border-left: none;border-bottom: 1.0pt solid windowtext;border-right: 1.0pt solid windowtext;padding: 0.0in 5.4pt;height: 109.149px;" valign="top">
<p> </p>
<ul style="margin-bottom: 0.0in;margin-top: 0.0px;list-style-position: inside;"><li style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: black;"><em>JA - 5/29/2024 - Updated KB format.</em></li></ul>
<p style="margin: 0.0in;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style='font-size: 12.0pt;font-family: "Times New Roman" , serif;'> </span></p>
</td></tr></tbody></table>
