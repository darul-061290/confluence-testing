# [svn] GLOBAL - MATLAB Software Support Process

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010194">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010194</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0010194</td></tr><tr><th>Sys ID</th><td>d03c492f2f54cf5021feb86e8ea4e3a1</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Engineering Development Environment</td></tr><tr><th>Service</th><td>Device Apps Store</td></tr><tr><th>Service offering</th><td>Matlab</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-04-23T00:00:00</td></tr><tr><th>Valid to</th><td>2027-04-23T00:00:00</td></tr><tr><th>Author</th><td>Elsha Papa</td></tr><tr><th>Views / uses</th><td>76.0 / 1124.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Engineering Development Environment, Device Apps Store, Matlab, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**GLOBAL - MATLAB Software Support Process**

<span id="escalation"></span><span id="categorization"></span>

<span id="mcetoc_1gsh36ar04i"></span>

<table border="1" style="height: 106.354px;width: 100.0%;border-collapse: collapse;margin-left: auto;margin-right: auto;"><thead><tr style="text-align: center;height: 26.1285px;"><td colspan="2" style="background-color: rgb(35,111,161);height: 26.1285px;width: 46.6991%;"><span style="font-size: 14.0pt;"><strong>Escalation</strong></span><strong><span style="font-size: 12.0pt;"><br/></span></strong></td><td colspan="2" style="background-color: rgb(35,111,161);height: 26.1285px;width: 53.3231%;"><span style="font-size: 14.0pt;"><strong>Categorization</strong></span><strong><span style="font-size: 12.0pt;"><br/></span></strong></td></tr></thead><tbody><tr style="height: 27.9688px;"><td style="width: 13.3584%;text-align: center;height: 27.9688px;"><span style="font-size: 12.0pt;"><span style="font-size: 14.0pt;"><strong>L1</strong></span><strong><br/></strong></span></td><td style="width: 33.3407%;text-align: center;height: 27.9688px;"><span style="font-size: 12.0pt;"> IT Service Desk </span></td><td style="text-align: center;width: 19.9824%;height: 27.9688px;"><span style="font-size: 12.0pt;"><span style="font-size: 14.0pt;"><strong>Service</strong></span><strong><br/></strong></span></td><td style="width: 33.3407%;text-align: center;height: 27.9688px;"><span style="font-size: 14.0pt;">Device Apps Store <br/></span></td></tr><tr style="height: 52.2569px;text-align: center;"><td style="height: 52.2569px;text-align: center;width: 13.3584%;"><span style="font-size: 12.0pt;"><span style="font-size: 14.0pt;"><strong>L2/L3</strong></span><strong><br/></strong></span></td><td style="width: 33.3407%;height: 52.2569px;">
<p><span style="font-size: 14.0pt;"><a href="#mcetoc_1gsh36ar04h" rel="nofollow">See Here</a> </span></p>
</td><td style="height: 52.2569px;text-align: center;width: 19.9824%;"><span style="font-size: 12.0pt;"><span style="font-size: 14.0pt;"><strong>Service Offering</strong></span><strong><br/></strong></span></td><td style="width: 33.3407%;height: 52.2569px;"><span style="font-size: 18.6667px;">Matlab <br/></span></td></tr></tbody></table>

MATLAB (matrix laboratory) is a multi-paradigm numerical computing environment and fourth-generation programming language. A proprietary programming language developed by MathWorks, MATLAB allows matrix manipulations, plotting of functions and data, implementation of algorithms, creation of user interfaces, and interfacing with programs written in other languages, including C, C++, Java, Fortran and Python. Although MATLAB is intended primarily for numerical computing, an optional toolbox uses the MuPAD symbolic engine, allowing access to symbolic computing abilities. An additional package, Simulink, adds graphical multi-domain simulation and model-based design for dynamic and embedded systems. Since November 2021, ADI has access to MATLAB, Simulink, and the toolboxes you need to complete your work via an Enterprise License.

## Table of Contents

- [How to install Matlab in Windows Machine?](#how-to-install-matlab-in-windows-machine)
- [How to access Matlab in Linux?](#how-to-access-matlab-in-linux)
- [Matlab Licensing Issues](#matlab-licensing-issues)
- [Matlab Installation Issues](#matlab-installation-issues)
- [Reference:](#reference)
  - [MathWorks Enterprise Level Agreement Introduction | ADI CAD Portal (analog.com)](#mathworks-enterprise-level-agreement-introduction-adi-cad-portal-analog-com)
  - [Enterprise Matlab Online Training Suite | ADI CAD Portal (analog.com)](#enterprise-matlab-online-training-suite-adi-cad-portal-analog-com)
- [Categorization](#mcetoc_1gsh36ar04i)
- [Escalation Support](#escalation-support)

## **How to install Matlab in Windows Machine?**

**NOTE: The size of the complete MATLAB installation is 35GB+**

1. ITSD to advise the user to request the software via GetIT <https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=sw_matlab>
2. User must have a valid account in MathWorks to associate the account with license number. Follow the instructions from the CAD site Windows Installation (analog.com)

## **How to access Matlab in Linux?**

1. ITSD must refer the user to the CAD site Linux (analog.com)

## **Matlab Licensing Issues**

1. User need to log their MathWorks Account
   1. If user don't have an account with MathWorks go to [http://www.mathworks.com/(link is external)](http://www.mathworks.com/) to create one. While the installer does offer the option to create an account it will not allow you to associate that account with a license number (next step). This association needs to be done via their online portal and is needed as part of the installation process.
   2. Associate your account with license number 41048628
2. Create a file called "network.lic" in a temporary location (e.g. Documents) and put the following two lines into that file:

   **See updated license server on this EEhelp link: Windows Installation on license section:**

   **![503c0d2f-Pasted-image.png](../../../../assets/337281281/503c0d2f-Pasted-image.png)**

**Note: Check the Windows Installation time to time to see if the MATLAB licensing server updates.**

1. Log into your MathWorks account and click on the "Support" link.
2. In the "Downloads" box select "Download Products".
3. You should now see an option to download for Windows.
4. Choose your preferred version, operating system etc. Click continue and a download agent should open.
5. Select the version you wish to download.
6. To limit the size of the download and installation select the products you require during installation. You can always add additional products to an existing installation at a later date if necessary.
7. Once downloaded, run through the install process.  
     
   **Note: As of MATLAB 2020a installation process requires administrator privileges on your PC to run and install. ITSD should be able to install with admin rights.**
8. Note that during installation it will have asked you to point to a license file, in which case you pointed to the license.dat file you created. If you ever need to change the contents of this file after installing the tool you can manually replace the "network.lic" file located in a location along the lines of C://Program Files/MATLAB//licenses. You cannot edit the installed version of this license file directly, but you can delete it and place your own version of this file from step #2 into that location.
9. Once installed, test it. Assuming MATLAB opens, run the 'ver' command to see the installed products, and confirm that you are connected to license number 41048628

## **Matlab Installation Issues**

1. Check the machine free disk space. It should be at least 35GB+
2. Machine must be on the network, preferably WIRED. ITSD must set the expectation that installation will take some time to complete.
3. Run gpupdate /force in a Command Prompt Window. Restart when prompted.
4. Delete Matlab Folder
   1. Go to C:\Program Files\Matlab
   2. Find the folder containing the version they were trying to install and delete it.   
      Be careful to not uninstall other Matlab folders
   3. Check Environment Variables
      1. Control Panel > System > Advanced System Settings > Advanced > Environment Variables > System Variables. If you see a path pointing to Matlab, delete it.
      2. Reboot and start the install again.  Inform the user that the machine must stay on the network or they will need to re-start the process again.

## **Reference:**

### MathWorks Enterprise Level Agreement Introduction | ADI CAD Portal (analog.com)

### Enterprise Matlab Online Training Suite | ADI CAD Portal (analog.com)

### MATLAB Installation Reference

## Escalation Support

- If the MATLAB Installation issue via Software center, escalate the ticket to Regional Endpoint Productivity Devices Support
- Escalate to EEHelp if:

- - If the MATLAB Installer launches but user run into subsequent issues during installation, please open a ticket with EE Help at [Software EE - Externally Sourced Software Engineering Systems Tools - Engineering Enablement Support Hub - Service project (analog.com)](https://jira.analog.com/servicedesk/customer/portal/15/create/172)
  - If the version of MATLAB you require is not available on Software Center/GetIT, please open a ticket with EE Help at [Software EE - Externally Sourced Software Engineering Systems Tools - Engineering Enablement Support Hub - Service project (analog.com)](https://jira.analog.com/servicedesk/customer/portal/15/create/172)
  - Any How To questions, please open a ticket with EE Help at [Software EE - Externally Sourced Software Engineering Systems Tools - Engineering Enablement Support Hub - Service project (analog.com)](https://jira.analog.com/servicedesk/customer/portal/15/create/172)
  - Users may also reach out for support on our Slack [#help-matlab](https://global-adi.slack.com/archives/C02HQR9B2MN) channel.
  - Then ITSD must close the ServiceNow ticket using the template:

    *Software EE tool support is provided by the Engineering Enablement (EE). EE staff use the Jira Service Desk (EEHELP) ticketing system. After troubleshooting was carried out on your reported issue, it transpires that it requires EE SME Support, therefore, we are transferring this ticket from Service Now to the Engineering Enablement ticketing system (EEHELP).  Once this ticket is transferred to the Engineering Enablement Helpdesk (EEHELP), the ServiceNow ticket will be closed.*

    *Please note that for Software EE tool support, submit a ticket to the Engineering Enablement Support HUB and search for the tool you are seeking support for.*

    *Your EEHELP issue reference number is EEHELP-XXXX.*

<span id="relevant-kbs"></span><span id="version-history"></span>

<table border="1" style="height: 51.0px;width: 100.0%;border-collapse: collapse;margin-left: auto;margin-right: auto;"><thead><tr style="text-align: center;"><td scope="rowgroup" style="width: 50.0%;background-color: rgb(35,111,161);height: 25.0px;text-align: center;vertical-align: middle;">
<h1><span style="font-size: 14.0pt;"><strong>Relevant KBs</strong></span></h1>
</td><td scope="rowgroup" style="width: 50.0%;height: 25.0px;background-color: rgb(35,111,161);text-align: center;vertical-align: middle;">
<h1><strong><span style="font-size: 12.0pt;">Version History</span></strong></h1>
</td></tr></thead><tbody><tr style="text-align: left;"><td scope="rowgroup" style="width: 50.0%;text-align: left;vertical-align: top;height: 19.0px;">
<ul style="list-style-position: inside;"><li style="font-size: 14.0pt;"><a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012326"> Requesting MatLab Software</a></li></ul>
</td><td scope="rowgroup" style="width: 50.0%;text-align: left;vertical-align: top;height: 19.0px;">
<ul style="list-style-position: inside;"><li style="font-size: 8.0pt;"><span style="font-size: 8.0pt;"><em>KAR - 2024-04-03 updated formatting and meta tags</em></span></li><li style="font-size: 8.0pt;"><span style="font-size: 8.0pt;"><em>3/27/2023 WL - Revised the KB and separate Matlab and Mathcad</em></span></li><li style="font-size: 8.0pt;"><em>JA - 4/8/2025 - Updated CAD links.</em></li></ul>
</td></tr></tbody></table>
