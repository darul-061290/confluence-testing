# [svn] Global - SIMetrix-SIMPLIS Installation

**Original:** <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0010486>

|  |  |
| --- | --- |
| Source system | ServiceNow |
| KB number | KB0010486 |
| Sys ID | 1f28ce718339969402cb9ff16daad310 |
| Knowledge base | Analog IT Knowledge |
| ServiceNow category | Engineering Development Environment |
| Service | Device Apps Store |
| Service offering | Other-Device Apps Store |
| Workflow state | Published |
| Published | 2024-11-25T00:00:00 |
| Valid to | 2025-11-11T00:00:00 |
| Author | Rhys OMadigan |
| Views / uses | 0.0 / 90.0 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | Analog IT Knowledge, Engineering Development Environment, Device Apps Store, Other-Device Apps Store, Published |

*This page is a read-only copy. Edits belong on the original.*

**Global - SIMetrix-SIMPLIS Installation**

| **Escalation** | | **Categorization** | |
| --- | --- | --- | --- |
| **L1** | IT Service Desk | **Service** | Device Apps Store |
| **L2** | Regional Endpoint Productivity Devices Support  - for windows installation | **Service Offering** | Other - Device Apps Store |
| **L2** | EEHelp  - for application related |  |  |

## Table of Contents

- [For In-house license:](#mcetoc_1hlh40l7q4o)
- [A. Windows Installation](#mcetoc_1hlh4bvso54)
- [B. Initial Startup of SIMPLIS](#mcetoc_1hlh40l7q4s)
- [Reference:](#mcetoc_1hlh40l7q4t)
- [Relevant KBs](#mcetoc_1hlh40l7q4u)
- [Version History](#mcetoc_1hlh40l7q4v)

**ADIsimPE, which is powered by SIMetrix/SIMPLIS**, is a circuit simulation suite optimized for the design and development of analog and mixed signal circuits. These instructions guide you in installing SIMPLIS for employees.

[LTspice](https://www.analog.com/en/design-center/design-tools-and-calculators/ltspice-simulator.html) is the preferred SPICE simulator of Analog Devices. **We have sunsetted ADIsimPE, effective September 26, 2019**. Unlike ADIsimPE, LTspice does not support SIMPLIS models. **If you need SIMPLIS simulation capability, we recommend purchasing SIMetrix/SIMPLIS from [www.simplis.com](http://www.simplis.com/).** There may be full Simetrix and/or Simplis licenses available in-house, but users are likely to need to acquire your own license. Start [here](http://www.simetrix.co.uk/site/simetrix-simplis.html) to find information on the full versions of the tools. 

<span id="mcetoc_1hlh40l7q4o"></span>

# **For In-house license:**

**Employee must be added to the AD group: Simplis\_users.   A ticket needs to be entered and assigned to Identity Access Management Support.**

<span id="mcetoc_1hlh4bvso54"></span>

# **A. Windows Installation**

1) If you already have an older version of SIMPLIS installed to your PC then you will need to remove that before using the following procedure.  You can do this by using the Windows Control Panel / Programs and Features menu to uninstall the older version.

2) In Internet Explorer enter the address below where the SIMPLIS installation files are located;

               \\sjfile01\SJ\_QuickShare\Simplis\Documentation

From this page, select the version of SIMPLIS that corresponds to the operating system on your PC.

Version 8.1 (latest version)

sx81-x64.exe

3) A message will pop up asking if you want to proceed with the setup.  Click on the Next button.

![1b28ce71-image1.png](../../../../assets/337281172/1b28ce71-image1.png)

4) You should then see the following screen on your PC;

![9728ce71-image2.png](../../../../assets/337281172/9728ce71-image2.png)

5) Read the license agreement and then select the ‘I accept the terms...” option.  Then click the Next button.

6) The following screen will then appear.  Accept the default folder for the app’s files by clicking on the Next button.

![5728ce71-image3.png](../../../../assets/337281172/5728ce71-image3.png)

7) The following confirmation screen should then appear.  Click on the Install button to proceed.

![1728ce71-image4.png](../../../../assets/337281172/1728ce71-image4.png)

8) Once the files have been installed to your PC you will see the following confirmation screen.  Select the Finish button.  
  
![d328ce71-image5.png](../../../../assets/337281172/d328ce71-image5.png)

<span id="mcetoc_1hlh40l7q4s"></span>

# **B. Initial Startup of SIMPLIS**

1) From the Windows Start / All Programs menu you will now see SIMPLIS listed. Double click on it to start the program.  
The example below is for version 8.0

![9328ce71-image6.png](../../../../assets/337281172/9328ce71-image6.png)

2) On the first run of the program you will need to set a few options.  Select the Network option and then click the OK button when you see the prompt below on your PC.

![5328ce71-image7.png](../../../../assets/337281172/5328ce71-image7.png)

3) Enter the name of the license server provided to you in the box in the screen below.  Then click the OK button. Note: **users need to be connected to VPN in order to see the servers**

**Only for users in San Jose Campus:**  
**[5658@adslicsrv2.adsdesign.analog.com](mailto:5658@adslicsrv2.adsdesign.analog.com)**

**For all Users :**

**[5656@sjlicsrv.adsiv.analog.com](mailto:5656@sjlicsrv.adsiv.analog.com)**

![1328ce71-image8.png](../../../../assets/337281172/1328ce71-image8.png)

4) Click the OK button in the screen below.

![ef28ce71-image9.png](../../../../assets/337281172/ef28ce71-image9.png)

You should then see the SIMPLIS program running on your PC

               (Version 8.0 is shown below)

![1b28ce71-image10.png](../../../../assets/337281172/1b28ce71-image10.png)

<span id="mcetoc_1hlh40l7q4t"></span>

# **Reference:**

[Spice Simulators: Cadence AMS - Simetrix ADIsimPE - NI MultiSim | TE Portal (analog.com)](https://teportal.adbvdesign.analog.com/op-amps/spice-simulators)

<span id="mcetoc_1hlh40l7q4u"></span>

<span id="mcetoc_1hlh40l7q4v"></span>

|  |  |
| --- | --- |
| **Relevant KBs** | **Version History** |
| - N/AN/A | - *NEA 2/1/24 -* *Updated KB, standardized format* |
