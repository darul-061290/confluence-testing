# [svn] GLOBAL - MATLAB Software Support Process

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010194>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0010194 |
| Sys ID | d03c492f2f54cf5021feb86e8ea4e3a1 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Service | Device Apps Store |
| Service offering | Matlab |
| Workflow state | Published |
| Published | 2026-04-23T00:00:00 |
| Valid to | 2027-04-23T00:00:00 |
| Author | Elsha Papa |
| Views / uses | 76.0 / 1124.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Device Apps Store, Matlab, Published |

*This page is a read-only copy. Edits belong on the original.*

**GLOBAL - MATLAB Software Support Process**

<span id="mcetoc_1gsh36ar04i"></span>

| **Escalation** | | **Categorization** | |
| --- | --- | --- | --- |
| **L1** | IT Service Desk | **Service** | Device Apps Store |
| **L2/L3** | [See Here](#mcetoc_1gsh36ar04h) | **Service Offering** | Matlab |

MATLAB (matrix laboratory) is a multi-paradigm numerical computing environment and fourth-generation programming language. A proprietary programming language developed by MathWorks, MATLAB allows matrix manipulations, plotting of functions and data, implementation of algorithms, creation of user interfaces, and interfacing with programs written in other languages, including C, C++, Java, Fortran and Python. Although MATLAB is intended primarily for numerical computing, an optional toolbox uses the MuPAD symbolic engine, allowing access to symbolic computing abilities. An additional package, Simulink, adds graphical multi-domain simulation and model-based design for dynamic and embedded systems. Since November 2021, ADI has access to MATLAB, Simulink, and the toolboxes you need to complete your work via an Enterprise License.

## Table of Contents

- [How to install Matlab in Windows Machine?](#mcetoc_1gsh37mbu4k)
- [How to access Matlab in Linux?](#mcetoc_1gsh3cmid55)
- [Matlab Licensing Issues](#mcetoc_1gshiqr121n)
- [Matlab Installation Issues](#mcetoc_1gshd4ehc1)
- [Reference:](#mcetoc_1gsh4ht705b)
  - [MathWorks Enterprise Level Agreement Introduction | ADI CAD Portal (analog.com)](#mcetoc_1gsh4ht705c)
  - [Enterprise Matlab Online Training Suite | ADI CAD Portal (analog.com)](#mcetoc_1gsh4jcqh5f)
- [Categorization](#mcetoc_1gsh36ar04i)
- [Escalation Support](#mcetoc_1gsh36ar04h)

<span id="mcetoc_1gsh36ar04h"></span>

<span id="mcetoc_1gsh37mbu4k"></span>

## **How to install Matlab in Windows Machine?**

**NOTE: The size of the complete MATLAB installation is 35GB+**

1. ITSD to advise the user to request the software via GetIT <https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=sw_matlab>
2. User must have a valid account in MathWorks to associate the account with license number. Follow the instructions from the CAD site [Windows Installation (analog.com)](https://analog.atlassian.net/wiki/display/EEKMS/Installing+MATLAB+on+Linux+and+Microsoft+Windows#InstallingMATLABonLinuxandMicrosoftWindows-InstallingMATLABonWindows)

<span id="mcetoc_1gsh3cmid55"></span>

## **How to access Matlab in Linux?**

1. ITSD must refer the user to the CAD site [Linux (analog.com)](https://analog.atlassian.net/wiki/display/EEKMS/Installing+MATLAB+on+Linux+and+Microsoft+Windows#InstallingMATLABonLinuxandMicrosoftWindows-InstallingMATLABonLinux)

<span id="mcetoc_1gshiqr121n"></span>

## **Matlab Licensing Issues**

1. User need to log their MathWorks Account
   1. If user don't have an account with MathWorks go to [http://www.mathworks.com/(link is external)](http://www.mathworks.com/) to create one. While the installer does offer the option to create an account it will not allow you to associate that account with a license number (next step). This association needs to be done via their online portal and is needed as part of the installation process.
   2. Associate your account with license number 41048628
2. Create a file called "network.lic" in a temporary location (e.g. Documents) and put the following two lines into that file:

   **See updated license server on this EEhelp link: [Windows Installation](https://analog.atlassian.net/wiki/display/EEKMS/Installing+MATLAB+on+Linux+and+Microsoft+Windows#InstallingMATLABonLinuxandMicrosoftWindows-Licenseactivation) on license section:**

   **![503c0d2f-Pasted-image.png](../../../../assets/337281281/503c0d2f-Pasted-image.png)**

**Note: Check the [Windows Installation](https://analog.atlassian.net/wiki/display/EEKMS/Installing+MATLAB+on+Linux+and+Microsoft+Windows#InstallingMATLABonLinuxandMicrosoftWindows-Licenseactivation) time to time to see if the MATLAB licensing server updates.**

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

<span id="mcetoc_1gshd4ehc1"></span>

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

<span id="mcetoc_1gsh4ht705b"></span>

## **Reference:**

<span id="mcetoc_1gsh4ht705c"></span>

### [MathWorks Enterprise Level Agreement Introduction | ADI CAD Portal (analog.com)](https://analog.atlassian.net/wiki/display/EEKMS/MATLAB)

<span id="mcetoc_1gsh4jcqh5f"></span>

### [Enterprise Matlab Online Training Suite | ADI CAD Portal (analog.com)](https://analog.atlassian.net/wiki/display/EEKMS/Training+information+for+MATLAB)

### [MATLAB Installation Reference](https://analog.atlassian.net/wiki/display/EEKMS/Installing+MATLAB+on+Linux+and+Microsoft+Windows#InstallingMATLABonLinuxandMicrosoftWindows-InstallingMATLABonWindows)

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

| **Relevant KBs** | **Version History** |
| --- | --- |
| - [Requesting MatLab Software](https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0012326) | - *KAR - 2024-04-03 updated formatting and meta tags* - *3/27/2023 WL - Revised the KB and separate Matlab and Mathcad* - *JA - 4/8/2025 - Updated CAD links.* |
