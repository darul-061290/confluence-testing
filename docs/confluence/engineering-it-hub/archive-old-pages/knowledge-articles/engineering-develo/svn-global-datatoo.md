# [svn] Global DataTool Software Support Guide

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010278">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010278</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0010278</td></tr><tr><th>Sys ID</th><td>e41835ef83a2be1002cb9ff16daad3dd</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Engineering Development Environment</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-01-30T00:00:00</td></tr><tr><th>Valid to</th><td>2027-01-26T00:00:00</td></tr><tr><th>Author</th><td>Rainier Dumalag</td></tr><tr><th>Views / uses</th><td>13.0 / 705.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Engineering Development Environment, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Global - DataTool Software Support Guide**

## Table of Contents

- [Windows Installation](#windows-installation)
- [Troubleshooting Common Issues:](#troubleshooting-common-issues)
  - [A. Installation Problems:](#a-installation-problems)
  - [B. DataTool Not able to Launch with error: "Dt2-win-20080819 Error":](#b-datatool-not-able-to-launch-with-error-dt2-win-20080819-error)
- [Datatool reference sites:](#datatool-reference-sites)
  - [Datatool Home Page (analog.com)](#datatool-home-page-analog-com)
  - [Datatool | TE Portal (analog.com)](#datatool-te-portal-analog-com)
  - [Datatool for Windows Key Request (analog.com)](#datatool-for-windows-key-request-analog-com)
- [Categorization](#mcetoc_1gs1p1g78dj)
- [Escalation Support](#mcetoc_1gs1p1g78dk)
<span id="escalation"></span><span id="categorization"></span>

<table border="1" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="border-collapse: collapse;width: 99.2583%;height: 135.297px;border-color: rgb(0,0,0);border-style: none;"><tbody><tr style="height: 39.9219px;"><td colspan="2" style="width: 44.6584%;background: rgb(0,176,240);padding: 0.75pt;height: 39.9219px;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(255,255,255);font-size: 14.0pt;font-family: verdana , geneva;"><strong>Escalation</strong></span></p>
</td><td colspan="2" style="width: 55.2617%;background: rgb(0,176,240);padding: 0.75pt;height: 39.9219px;">
<span id="mcetoc_1gs1p1g78dj"></span>

<span id="mcetoc_1gs1p1g78dk"></span>

<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="color: rgb(255,255,255);font-size: 14.0pt;font-family: verdana , geneva;"><strong>Categorization</strong></span></p>
</td></tr><tr style="height: 45.375px;"><td style="width: 9.85479%;padding: 0.75pt;height: 45.375px;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>L1</strong></span></p>
</td><td style="width: 34.8036%;padding: 0.75pt;height: 45.375px;text-align: center;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">IT Service Desk</span></p>
</td><td style="width: 18.4621%;padding: 0.75pt;height: 45.375px;text-align: center;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Service</strong></span></p>
</td><td style="width: 36.7995%;padding: 0.75pt;height: 45.375px;text-align: center;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;font-size: 14.0pt;">Manufacturing Infrastructure</span></p>
</td></tr><tr style="height: 50.0px;"><td style="width: 9.85479%;padding: 0.75pt;height: 50.0px;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>L2</strong></span></p>
</td><td style="width: 34.8036%;padding: 0.75pt;height: 50.0px;text-align: center;">
<p><span style="font-size: 14.0pt;font-family: verdana , geneva;">For questions about installation of the Windows port of Datatool, open a Jira Service Desk Ticket <a href="https://jira.analog.com/servicedesk/customer/portal/15/create/117?q=datatool&amp;q_time=1679389762616" rel="nofollow">Simulation, Modeling, Layout Extraction - Engineering Enablement Support Hub - Service project (analog.com)</a> OR contact <a href="mailto:adice@analog.com" rel="nofollow">adice@analog.com</a> via email</span></p>
<p><span style="font-size: 14.0pt;font-family: verdana , geneva;">For other questions about Datatool, contact <a href="mailto:paul.wilkins@analog.com" rel="nofollow">paul.wilkins@analog.com</a> via email.</span></p>
</td><td style="width: 18.4621%;padding: 0.75pt;height: 50.0px;text-align: center;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><strong>Service Offering</strong></span></p>
</td><td style="width: 36.7995%;padding: 0.75pt;height: 50.0px;text-align: center;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Datatool Extraction</span></p>
</td></tr></tbody></table>

- Analysis and plotting tool for test data in STDF files.
- Menu driven file load of STDF V3 and V4 files, including compressed files.
- Push-button statistical analysis for instant results.
- Easy to use plot tool which can plot multiple files and/or tests on the same plot.
- Limit editor to easily modify and save limits.
- Extensive filtering capability to isolate desired data.

## **Windows Installation**

Datatool can be installed on Windows and Unix (as requested from admin) systems. Normally, Linux systems should already have Datatool installed. 

The installation instructions and installer can be downloaded from: <http://www.adsdesign.analog.com/~adice/datatool_for_windows/index.shtml>

1. Unzip the Datatool zip archive into **c:\cadtools\adi\_cad\datatool**

2. Edit the datatool.bat script and set up your printer. Change the PRINTER variable to point to your printer. 

3. Run the datatool.bat script.  It will display a window that shows the ADI CAD host id.  Use it to get a key here: [Datatool for Windows Key Request](http://www.adsdesign.analog.com/~adice/auto_key/index.html) 

4. Put the key (file name keys.3) into the folder **c:\cadtools\adi\_cad**. **Datatool key is valid only for 3 years**

***NOTE:** This software is Analog Devices Proprietary and Confidential. Using, copying, or disclosing this software outside of Analog Devices requires a license agreement from Analog Devices, and is subject to the terms of such agreement.  Datatool is accessed on an ADI-owned computer for ADI business. Copying the software outside of ADI requires special permission.*

## **Troubleshooting Common Issues:**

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

## **Datatool reference sites:**

### [Datatool Home Page (analog.com)](http://www.adsdesign.analog.com/documents/datatool/)

### [Datatool | TE Portal (analog.com)](https://teportal.web.analog.com/datatool)

### [Datatool for Windows Key Request (analog.com)](http://www.wilmeng.analog.com/adice/auto_key/index.html)

<span id="related-kbs"></span><span id="version-history"></span>

<table border="1" cellpadding="0" cellspacing="0" class="MsoTableGrid" style="border-collapse: collapse;border: none;height: 192.0px;width: 99.0111%;"><tbody><tr style="height: 77.3594px;"><td style="width: 45.8396%;border: 1.0pt solid windowtext;background: rgb(0,176,240);padding: 0.0in 5.4pt;height: 77.3594px;" valign="top">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;text-align: center;"> </p>
<h1 style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;text-align: center;"><span style="color: rgb(255,255,255);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Related KBs</span></strong></span></h1>
</td><td style="width: 54.1624%;border-top: 1.0pt solid windowtext;border-right: 1.0pt solid windowtext;border-bottom: 1.0pt solid windowtext;border-left: none;background: rgb(0,176,240);padding: 0.0in 5.4pt;height: 77.3594px;" valign="top">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;text-align: center;"> </p>
<h1 style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;text-align: center;"><span style="color: rgb(255,255,255);"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;">Version History</span></strong></span></h1>
<p> </p>
</td></tr><tr style="height: 110.25px;"><td style="width: 45.8396%;border-right: 1.0pt solid windowtext;border-bottom: 1.0pt solid windowtext;border-left: 1.0pt solid windowtext;border-top: none;padding: 0.0in 5.4pt;height: 110.25px;" valign="top">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><strong><span style="font-size: 12.0pt;font-family: Verdana , sans-serif;color: black;"> </span></strong></p>
<ul style="list-style-position: inside;"><li style="font-size: 14.0pt;"><span style="font-size: 14.0pt;">N/A</span></li></ul>
</td><td style="width: 54.1624%;border-top: none;border-left: none;border-bottom: 1.0pt solid windowtext;border-right: 1.0pt solid windowtext;padding: 0.0in 5.4pt;height: 110.25px;" valign="top">
<ul style="list-style-position: inside;"><li style="font-family: verdana , geneva;font-size: 12.0pt;"><em>MRE - 2024/03/21 - Updated document with the new KBA template</em></li></ul>
</td></tr></tbody></table>
