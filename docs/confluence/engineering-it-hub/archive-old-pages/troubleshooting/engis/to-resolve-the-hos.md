# To resolve the host_key issue while ssh into the machine and the Display issue.

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="to-resolve-the-hos.md">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337020483/To+resolve+the+host_key+issue+while+ssh+into+the+machine+and+the+Display+issue.</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1316432416</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2025-01-27T11:57:27.228-05:00</td></tr><tr><th>Created by</th><td>Nandha Kannan</td></tr><tr><th>Last updated</th><td>2025-07-14T09:04:07.551-04:00</td></tr><tr><th>Last updated by</th><td>Nandha Kannan</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

Hello Everyone,  
  
Recently we are facing an issue with Host Key verification because of our upgrade from Centos7 to RHEL8.  
To resolve this issue we have created a certain steps:  
  
 

![Screenshot 2025-01-27 114555.png](https://analog.atlassian.net/wiki/download/attachments/337020483/Screenshot%202025-01-27%20114555.png)

  
  
  
  
Step 1 :  
  
 1. Run this command "ssh-keyscan <hostname(FQDN)>"  
(This will scan the ssh-rsa key from the target machine)  
2. Copy the ssh-rsa key line fully.   
  

![Screenshot 2025-01-27 114711.png](https://analog.atlassian.net/wiki/download/attachments/337020483/Screenshot%202025-01-27%20114711.png)

  
  
  
Step 2 :  
  

1.please run the "nslookup <machine name >" to get the IP address.

2.Please copy the host key and put it like the below image that I have given with the "echo "FDQN,IP,etc"" command.   
3. give enter "it will update your "$USER/.ssh/known\_hosts" file. it will authenticate your machine to connect to the target machine.  
4. once done please run this command to check if its update in the "$USER/.ssh/known\_hosts"  
  
Command : cat $USER/.ssh/known\_hosts |grep <FQDN(hostname of the target machine)>

![image-2025-7-14_18-31-1.png](https://analog.atlassian.net/wiki/download/attachments/337020483/image-2025-7-14_18-31-1.png)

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
