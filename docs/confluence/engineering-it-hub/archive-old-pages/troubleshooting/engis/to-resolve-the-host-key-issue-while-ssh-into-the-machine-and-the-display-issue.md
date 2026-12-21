# To resolve the host_key issue while ssh into the machine and the Display issue.

**Original:** <https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337020483/To+resolve+the+host_key+issue+while+ssh+into+the+machine+and+the+Display+issue.>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1316432416 |
| Space | ENGIS |
| Created | 2025-01-27T11:57:27.228-05:00 |
| Created by | Nandha Kannan |
| Last updated | 2025-07-14T09:04:07.551-04:00 |
| Last updated by | Nandha Kannan |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

Hello Everyone,  
  
Recently we are facing an issue with Host Key verification because of our upgrade from Centos7 to RHEL8.  
To resolve this issue we have created a certain steps:  
  
 

*[attachment not copied: Screenshot 2025-01-27 114555.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337020483/Screenshot%202025-01-27%20114555.png)

  
  
  
  
Step 1 :  
  
 1. Run this command "ssh-keyscan <hostname(FQDN)>"  
(This will scan the ssh-rsa key from the target machine)  
2. Copy the ssh-rsa key line fully.   
  

*[attachment not copied: Screenshot 2025-01-27 114711.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337020483/Screenshot%202025-01-27%20114711.png)

  
  
  
Step 2 :  
  

1.please run the "nslookup <machine name >" to get the IP address.

2.Please copy the host key and put it like the below image that I have given with the "echo "FDQN,IP,etc"" command.   
3. give enter "it will update your "$USER/.ssh/known\_hosts" file. it will authenticate your machine to connect to the target machine.  
4. once done please run this command to check if its update in the "$USER/.ssh/known\_hosts"  
  
Command : cat $USER/.ssh/known\_hosts |grep <FQDN(hostname of the target machine)>

*[attachment not copied: image-2025-7-14\_18-31-1.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337020483/image-2025-7-14_18-31-1.png)

Step 3: if you are able to complete this far.  
  
Please run this command to check if the "$DISPLAY" variable set in the target machine for the GUI access.  
  
Command : ssh -X <target machine name> "env |grep DISPLAY"  
  
1. if you are able to get the output for the "DISPLAY " like this or may be different (DISPLAY=localhost:10.0)  
  
Then take an ssh from this terminal using this Command : "ssh -X <target machine name >"  
  
2. if you are not getting any output for the $DISPLAY.  
Please open a new tab and take an ssh into the target machine using this command.  
Command :"ssh -X <target machine name >"  
  
And check for the environment variable $DISPLAY using the command.  
  
Command "env |grep DISPLAY"  
  
Then its Good to Go .  
  
Thanks,  
Nandha
