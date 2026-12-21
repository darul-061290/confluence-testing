# Guest Access Information

**Original:** <https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847766/Guest+Access+Information>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109847766 |
| Space | EEKMS |
| Created | 2024-05-03T07:00:51.495Z |
| Created by | Poornauday Gurijala |
| Last updated | 2026-05-30T13:10:46.033Z |
| Last updated by | Nivaldo Junior |
| Version | 12 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | engis, user, informational-article, engineering-infrastructure, linux, ude-get-started, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Guest logins and guest machine naming

An existing active Global LDAP UNIX/Linux Account is required in order to log into guest machines.  Engineering R&D supported sites provide ADI Users with the ability to log into  guest  machines where they do not already have a local UNIX/Linux login set up thus allowing for quick and easy access for engineers and designers to collaborate with peers and colleagues at other sites. When logging into these machines (listed below) a local login will be set up automatically with minimal space and pathing in accordance with the local environment setups and support group policies.

Guest machines are shared resources Please be mindful of other users using these machines.  Running unnecessary processes can have a large impact on other users using these machines.  The guest machines listed in the table below should be used for SSH access only.  Additionally, please write output from regressions/simulations to a location on the Local Area Network such as a project area that is local to the site you are logging into, not across the WAN.

Graphical sessions should be run via ETX If you need a full graphical session to a guest machine, we have made profiles available on all ETX servers to allow you to do so on RHEL6 and CentOS7 systems.  Please do not use VNC to connect to the guest machines listed below. ETX information can be found  [here](https://analog-ee.atlassian.net/wiki/pages/viewpage.action?pageId=109849119&moved=true).

RHEL6 access for legacy applications is available at each site by logging into machines using the hostname guestrh6.<DOMAIN>.  If you use the table below and identify the guest machine for the site you want to access, simply change the hostname from guest to guestrh6.

RHEL5 access for Cadence 5.1 is available at each site by accessing the hostname guestrh5.<your domain>.[analog.com](http://analog.com) in the same way you would access the guest machines.  At larger sites, this may be a collection of machines of which you will be automatically put on one when connecting to the guestrh5 hostname. If this hostname doesn't work for you, contact your local SYSadmin for the correct name, as some sites don't have their own domain to differentiate the hostnames.  Once you connect, pay attention to the actual hostname that you are logged into, so you can connect directly to it if you lose connection and need to reconnect.

For more information on Account types and contact information for the various R&D site please have a look at the  [Account Types](https://analog-ee.atlassian.net/wiki/display/EEKMS/Account+Types)  webpage. Note that Export Restricted Users and Contractors  *will not*  be able to log into guest machine and will need to request an account via the local support group.

To Login, if you do not have a Virtual Desktop in the Engineering R&D Environment, you can utilize a Linux Guest machine via a  [remote shell tool such as PuTTY](https://analog-ee.atlassian.net/wiki/pages/viewpage.action?pageId=109857162&moved=true). A basic example of how to log in is as follows: `ssh -X guest.adsdesign.analog.com`

You will be prompted to verify you want to connect and then asked for your LINUX password.

The current list of guest machines available at ADI sites can be found in [Guest Machine Site Matrix](https://analog-ee.atlassian.net/wiki/display/EEUDE/Guest+Machine+Access).

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
