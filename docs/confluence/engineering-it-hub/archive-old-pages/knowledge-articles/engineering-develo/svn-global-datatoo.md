# [svn] Global DataTool Software Support Guide

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010278>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0010278 |
| Sys ID | e41835ef83a2be1002cb9ff16daad3dd |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Workflow state | Published |
| Published | 2026-01-30T00:00:00 |
| Valid to | 2027-01-26T00:00:00 |
| Author | Rainier Dumalag |
| Views / uses | 13.0 / 705.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Published |

*This page is a read-only copy. Edits belong on the original.*

**Global - DataTool Software Support Guide**

## Table of Contents

- [Windows Installation](#mcetoc_1gs1p1g78de)
- [Troubleshooting Common Issues:](#mcetoc_1gs1p1g78df)
  - [A. Installation Problems:](#mcetoc_1gs1p1g78dg)
  - [B. DataTool Not able to Launch with error: "Dt2-win-20080819 Error":](#mcetoc_1gs1p1g78dh)
- [Datatool reference sites:](#mcetoc_1gs1p1g78di)
  - [Datatool Home Page (analog.com)](#mcetoc_1gs1p3u3ldo)
  - [Datatool | TE Portal (analog.com)](#mcetoc_1gs1p3u3ldp)
  - [Datatool for Windows Key Request (analog.com)](#mcetoc_1gs1p3u3ldq)
- [Categorization](#mcetoc_1gs1p1g78dj)
- [Escalation Support](#mcetoc_1gs1p1g78dk)

<span id="mcetoc_1gs1p1g78dj"></span>

<span id="mcetoc_1gs1p1g78dk"></span>

|  |  |  |  |
| --- | --- | --- | --- |
| **Escalation** | | **Categorization** | |
| **L1** | IT Service Desk | **Service** | Manufacturing Infrastructure |
| **L2** | For questions about installation of the Windows port of Datatool, open a Jira Service Desk Ticket [Simulation, Modeling, Layout Extraction - Engineering Enablement Support Hub - Service project (analog.com)](https://jira.analog.com/servicedesk/customer/portal/15/create/117?q=datatool&q_time=1679389762616) OR contact [adice@analog.com](mailto:adice@analog.com) via email  For other questions about Datatool, contact [paul.wilkins@analog.com](mailto:paul.wilkins@analog.com) via email. | **Service Offering** | Datatool Extraction |

- Analysis and plotting tool for test data in STDF files.
- Menu driven file load of STDF V3 and V4 files, including compressed files.
- Push-button statistical analysis for instant results.
- Easy to use plot tool which can plot multiple files and/or tests on the same plot.
- Limit editor to easily modify and save limits.
- Extensive filtering capability to isolate desired data.

<span id="mcetoc_1gs1p1g78de"></span>

## **Windows Installation**

Datatool can be installed on Windows and Unix (as requested from admin) systems. Normally, Linux systems should already have Datatool installed. 

The installation instructions and installer can be downloaded from: <http://www.adsdesign.analog.com/~adice/datatool_for_windows/index.shtml>

1. Unzip the Datatool zip archive into **c:\cadtools\adi\_cad\datatool**

2. Edit the datatool.bat script and set up your printer. Change the PRINTER variable to point to your printer. 

3. Run the datatool.bat script.  It will display a window that shows the ADI CAD host id.  Use it to get a key here: [Datatool for Windows Key Request](http://www.adsdesign.analog.com/~adice/auto_key/index.html) 

4. Put the key (file name keys.3) into the folder **c:\cadtools\adi\_cad**. **Datatool key is valid only for 3 years**

***NOTE:** This software is Analog Devices Proprietary and Confidential. Using, copying, or disclosing this software outside of Analog Devices requires a license agreement from Analog Devices, and is subject to the terms of such agreement.  Datatool is accessed on an ADI-owned computer for ADI business. Copying the software outside of ADI requires special permission.*

<span id="mcetoc_1gs1p1g78df"></span>

## **Troubleshooting Common Issues:**

<span id="mcetoc_1gs1p1g78dg"></span>

### **A. Installation Problems:**

```
1) Make sure the key file name and folder are named exactly as shown, without any upper-case letters: c:\cadtools\adi_cad\keys.3

2) Make sure the user has read access to this key file.

3) Make sure the location of the installation matches the directory added to the path in the datatool.bat file.

4) The lpr command that is used for printing is not available by default on Windows 7 and Windows 10.  To enable it:
      Control Panel->Programs and Features->Turn Windows features on and off.
      In the Print and Document Service section turn on the LPD Print 
      Service and the LPR Port Monitor.  Then add the following to the datatool.bat file right after the line that sets the path: set PATH=%WINDIR%\sysnative;%PATH%

5) To use Follow_Me printing within Datatool, set the printer name to FollowYou.

      At the time of this writing the FollowYou printers in the US are:

      Norwood:    \\nwd2print2.ad.analog.com\FollowYou
      Wilmington: \\wilmprint3.ad.analog.com\FollowYou
      Chelmsford: \\chlmprint1.ad.analog.com\FollowYou
      Greensboro: \\gboutil01.ad.analog.com\FollowYou
      San Jose:   \\sjutil01.ad.analog.com\FollowYou
```

<span id="mcetoc_1gs1p1g78dh"></span>

### **B. DataTool Not able to Launch with error: "Dt2-win-20080819 Error":**

![e81875ef-Pasted-image.png](../../../../assets/337281126/e81875ef-Pasted-image.png)

From the error message, the user's Static Key has expired. The license is valid for 3 years, refer to the screenshot above. 

1. Download and install the latest version of DataTool from the site: <http://www.adsdesign.analog.com/~adice/datatool_for_windows/index.shtml>  
2. Have user request for license from the DataTool page as seen below:

![e81835ef-Pasted-image.png](../../../../assets/337281126/e81835ef-Pasted-image.png)

![a01875ef-Pasted-image.png](../../../../assets/337281126/a01875ef-Pasted-image.png)

3. Once the license keys have been provided by the software admin.

4. Import the keys during software installation by overwriting the license key to this folder: **c:\cadtools\adi\_cad\keys.3**

5. Have the user relaunch the software.

<span id="mcetoc_1gs1p1g78di"></span>

## **Datatool reference sites:**

<span id="mcetoc_1gs1p3u3ldo"></span>

### [Datatool Home Page (analog.com)](http://www.adsdesign.analog.com/documents/datatool/)

<span id="mcetoc_1gs1p3u3ldp"></span>

### [Datatool | TE Portal (analog.com)](https://teportal.web.analog.com/datatool)

<span id="mcetoc_1gs1p3u3ldq"></span>

### [Datatool for Windows Key Request (analog.com)](http://www.wilmeng.analog.com/adice/auto_key/index.html)

|  |  |
| --- | --- |
| **Related KBs** | **Version History** |
| - N/A | - *MRE - 2024/03/21 - Updated document with the new KBA template* |
