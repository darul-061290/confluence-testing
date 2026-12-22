# How can I access ADI from home with my NT ID enabled?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849885/How+can+I+access+ADI+from+home+with+my+NT+ID+enabled](how-can-i-access-a.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849885 |
| Space | EEKMS |
| Created | 2024-11-15T18:11:43.654Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-11-15T18:15:16.699Z |
| Last updated by | Sidhartha Mohanty |
| Version | 1 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, vpn, engineering-infrastructure, vnc-vpn, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

To access ADI from home with my NT ID enabled:

**Note**: [http://workplace.analog.com](http://workplace.analog.com/) only works when you are NOT connected to the ADI network. You cannot see it when logged into the network at any of the ADI sites.

1. Using Netscape or IE or Mozilla go to [http://workplace.analog.com](http://workplace.analog.com/)
2. Select Logon Realm and select Analog Employee
3. Login using your CAD NT ID and password
4. After a few seconds you are connected to ADI network
5. On the right-hand side of the workplace web page there is a link to Install Software If you click this link, it will install the newest version of the Aventail Connect software. Once you've installed Aventail Connect, you can exit your browser. Next time you'll be able to proceed directly to step 6.
6. Now you're ready to run Aventail Connect and enter your NT ID and password and you'll be connected.
7. You can now use VNCViewer or telnet or any other tool to access your machine inside ADI.
8. Note: To use VNCViewer you should have a vncserver running on your machine. To start vncserver just type 'vncserver' at command prompt in your machine. This will give you a session number. If you are doing this from home, telnet into your machine and type vncserver. Then type vncpasswd and hit return. Give any password you want. Now start vncviewer and give your machine IP Address:session number.  
   For example, 10.66.22.66:1. Click OK. Now give the password. That will bring up your SUN/Linux desktop in your PC.
9. To obtain your machine's IP type `` ypcat hosts | grep `hostname` ``

**Note**: Aventail does not support machine name access anymore. You need to know the machine's IP address before you login from home.

**Note**: Aventail does not allow more than 5 vnc sessions to be viewed from home.

  
  
  
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1352512"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this pageRelated articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
