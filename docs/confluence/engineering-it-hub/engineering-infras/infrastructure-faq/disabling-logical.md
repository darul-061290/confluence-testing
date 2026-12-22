# Disabling Logical process (HT) on DELL and CISCO (UCS) machines

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="disabling-logical.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109842797/Disabling+Logical+process+HT+on+DELL+and+CISCO+UCS+machines</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109842797</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-09-16T08:56:08.194Z</td></tr><tr><th>Created by</th><td>Govardhan Mallangi</td></tr><tr><th>Last updated</th><td>2025-02-27T07:29:44.583Z</td></tr><tr><th>Last updated by</th><td>Former user (Deleted)</td></tr><tr><th>Version</th><td>10</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>how-to-article, infrastructure, engineering-infrastructure, user, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Summary

**Hyper-Threading (HT)** is Intel's proprietary technology that allows a single physical CPU core to act like two logical cores, enabling it to execute two threads simultaneously. This improves parallelization and can boost performance in multithreaded applications.

By disabling HT reduces the number of logical processors, which can lower CPU utilization and prevent overloading.

**Note:** This is a template explains how to disable Logical process on Dell & Cisco machines.

# Prerequisites

1. Make sure that jobs were not running on the CFL machine.

2. check with HT command to identify whether HT was disabled or not. (if output shows the machine, the HT was not disabled).

     #  **bload -R "HT==1" | grep cfl**

**Note:** Even HT is disabled, until next reboot the changes won't reflect on the machine.

# Procedure

Please follow below steps if machine was IDRAC.

1. Launch the **console** of the machine from iDrac page.
2. Reboot the system " **Power Cycle System (Cold boot)** "
3. Press **F2** to enter the system in setup mode.

![image-2024-9-16_16-19-27.png](../../../assets/109842797/image-2024-9-16_16-19-27.png)

        4.  Enter " **System BIOS** " by pressing "Enter"

![image-2024-9-16_16-20-39.png](../../../assets/109842797/image-2024-9-16_16-20-39.png)

      5.   Enter into " **Processor Settings** "

![image-2024-9-16_16-21-48.png](../../../assets/109842797/image-2024-9-16_16-21-48.png)

    6.  Disable the " **Logical Processor** ".

![image-2024-9-16_16-22-32.png](../../../assets/109842797/image-2024-9-16_16-22-32.png)

    7.   Press " **ESC** " to move back and save the changes.  The machine will reboot.

    8.  Once machine was up and running, check with below command to verify **" Siblings & Cpu cores "** were same or not.  If it's same HT was disabled.

           # **grep -i "siblings\|cpu cores\|processor" /proc/cpuinfo**

**OR**

# **bload -R "HT==1" | grep cfl**(If HT was disabled the machine will be shown in the output)

    9. Please check with below commands to know the status "**CPU(s) \ Core(s) per socket \ NUMA**".

           # **lscpu | grep "CPU(s)\|Core(s) per socket\|NUMA"**

     10.  Then only do **xping** and **xpong** on the machine.

         # **badmin xping <machine>**

         # **badmin xpong <machine>**

     **Note: Please do xping & xpong only after verifying HT was disabled or not.**

**Please follow below steps if machine was CISCO (UCS)**

1. Please **restart** the machine from console.
2. Press **F2** to enter **BIOS Setup**, when you see the below image on console.  

   ![image-2024-9-19_17-24-59.png](../../../assets/109842797/image-2024-9-19_17-24-59.png)
3. Enter into "**Advanced** " → " **Socket Configuration** ". Then press **Enter  

   ![image-2024-9-19_17-26-4.png](../../../assets/109842797/image-2024-9-19_17-26-4.png)**
4. **Select " Processor Configuration " .  

   ![image-2024-9-19_17-35-18.png](../../../assets/109842797/image-2024-9-19_17-35-18.png)**
5. **Navigate to "Hyper Threading (ALL) ", change it to "disable"  

   ![image-2024-9-19_17-34-42.png](../../../assets/109842797/image-2024-9-19_17-34-42.png)**
6. Press " **F10** " to " **Save & Reset System** ".
7. Once machine was up and running, check with below command to verify **" Siblings & Cpu cores "** were same or not.  If it's same HT was disabled.  

    # **grep -i "siblings\|cpu cores\|processor" /proc/cpuinfo**

   **OR**

   # **bload -R "HT==1" | grep cfl** (If HT was disabled the machine will be shown in the output)
8. Please check with below commands to know the status "**CPU(s) \ Core(s) per socket \ NUMA**".  
       # **lscpu | grep "CPU(s)\|Core(s) per socket\|NUMA"**
9. Then do **xping** and **xpong** on the machine.

         # **badmin xping <machine>**

         # **badmin xpong <machine>**

**Note: Please do xping & xpong only after verifying HT was disabled or not.**

OPTIONAL: Use this visual panel to communicate important information, tips or information that users must be aware of. 

# Outcome

By disabling HT reduces the number of logical processors, which can lower CPU utilization and prevent overloading and avoid getting machine dashed out.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1326278"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
