# Automated VM Deployment at Milan

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337020088/Automated+VM+Deployment+at+Milan](automated-vm-deplo.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1429071625 |
| Space | ENGIS |
| Created | 2025-06-06T03:48:39.996-04:00 |
| Created by | Pragul Rajendran |
| Last updated | 2026-01-16T21:11:05.464-05:00 |
| Last updated by | Pragul Rajendran |
| Version | 10 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | kb-how-to-article |

*This page is a read-only copy. Edits belong on the original.*

The following information outlines the prerequisites and procedure to invoke the bulk deployment script for VDI Deployment at Milan site with minimal user inputs

## **Prerequisites:**

1. The tool assumes that **VDI being installed, already has a DNS entry**. Please engage Pragul, Venkat or Praveen to set up DNS . There is no provision within the script to create/delete DNS entries
2. There should be **~51M free space in the home directory** at Limerick site where you are executing the script to download associated lib files and set up virtual env for python
3. Script file **vm\_install\_mln.py** and associated files are in **/cad/local/admin/bin/vm\_deploy** location hence the script should be executed from a machine which can mount that path
4. **/tmp space on the machine** where you are executing the script should have some space available as it would be used to store ansible logs
5. The vm\_install\_mln.py script should be triggered from a **centos 7****machine at Limerick** location ( eg - [limkc7guest.adbvdesign.analog.com](http://limkc7guest.adbvdesign.analog.com))

## **Steps to execute the Upgrade script**

## **1. Create virtual environment:**

              A virtual environment is used to isolate Python dependencies for a project, ensuring that specific package versions are maintained without affecting the global Python environment    

            **1.1** **Using module command load python 3.9.19 ( python/adi/3.8.18 is also tested to be compatible)**

*> module avail python*

*python/adi/3.12.2 (adi default)*

*python/adi/3.6.2*

*python/adi/3.7.3*

*python/adi/3.9.19*

*> module load python/adi/3.9.7*

*> python -V*

*Python 3.9.7*

           **1.2 Ensure that you're in home directory and execute**

                   > python -m venv vm\_install\_env

           **1.3 Activate virtual environment using source command**

                    >source vm\_install\_env/bin/activate.csh

                    Note- source vm\_install\_env/bin/activate can be executed if you are on a bash shell

                Once the virtual environment is active it will change the prompt as follows

                    (vm\_install\_env) [prajendr@prajendr-lx01]> 

       

## **2. Install dependent libraries**

               >pip install -r /cad/local/admin/bin/vm\_deploy/requirements.txt

              This step download and install following depended libraries 

                        urllib3, six, idna, dnspython, charset-normalizer, certifi, requests, pyvmomi, pymongo, hvac

!!! info
    **Steps** **1.1 ,****1.2 and 2 are one time steps and hence they need not have to be repeated for any subsequent VM builds**

## **3. Command execution:**

             Once libraries are installed, we should be able to execute the vm\_install.py script 

              python3.9 /cad/local/admin/bin/vm\_deploy/vm\_install\_mln.py -f vm\_list.txt  ( where 'vm\_list.txt' is file with list of user-id one per line for VM deployment)

                                                                           or

             python3.9 /cad/local/admin/bin/vm\_deploy/vm\_install\_mln.py -u user1,user2,user3 ( comma separated user-ids )

usage: vm\_install\_mln.py [-h] (-u USERIDS | -f FILE) [-fb]

VM Deployment Script for Milan Site

optional arguments:  
  -h, --help            show this help message and exit  
  -u USERIDS, --userids USERIDS  
                        Comma-separated list of user IDs  
  -f FILE, --file FILE  File containing list of user IDs  
  -fb, --force-build    Force build even if VM exists in database ( To be used when we see this message - [SKIP] VM 'prajendr-lx01' exists in database with action 'retrieve\_instance\_uuid'. Skipping. )
