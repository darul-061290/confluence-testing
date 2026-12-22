# Access to CentOS 7

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337024877/Access+to+CentOS+7](access-to-centos-7.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 998533914 |
| Space | ENGIS |
| Created | 2024-02-22T07:44:59.037-05:00 |
| Created by | James Brady |
| Last updated | 2024-11-26T15:44:13.135-05:00 |
| Last updated by | James Brady |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

CentOS 7 ETX Guest profiles are available at each site. Here is an example from Ashburn:

*[attachment not copied: image-2024-11-26\_20-22-9.png]* [open the file](../../../../../../assets/337024877/image-2024-11-26_20-22-9.png)

You can also ssh to specific CentOS 7 guest machines which are available at each site. Example ssh -X ashc7guest.engus1.analog.com

|  |  |
| --- | --- |
| Cavite | [adgtc7guest.adgtdesign.analog.com](http://adgtc7guest.adgtdesign.analog.com)  [adgtc7guest1.adgtdesign.analog.com](http://adgtc7guest1.adgtdesign.analog.com) |
| Beijing | [bdcc7guest.bdcdesign.analog.com](http://bdcc7guest.bdcdesign.analog.com) |
| Ashburn | [ashc7guest.engus1.analog.com](http://ashc7guest.engus1.analog.com) |
| San Jose | [svc7guest.adsiv.analog.com](http://svc7guest.adsiv.analog.com) [svc7guest1.adsiv.analog.com](http://svc7guest1.adsiv.analog.com) [svc7guest2.adsiv.analog.com](http://svc7guest2.adsiv.analog.com) |
| Bangalore | [adblc7guest1.adbldesign.analog.com](http://adblc7guest1.adbldesign.analog.com)  [adblc7guest2.adbldesign.analog.com](http://adblc7guest2.adbldesign.analog.com) |
| Milan | [mlnc7guest.engeu1.analog.com](http://mlnc7guest.engeu1.analog.com) |
| Limerick | [limkc7guest.adbvdesign.analog.com](http://limkc7guest.adbvdesign.analog.com) |

## RS/HyperScheduler Compute Farm

A limited amount of CentOS7 compute farm machines will be available during the RHEL8 transition period. The compute farm autodetects which OS you are submitting your jobs from. There is no need to modify your bsub command to access the CentOS 7 compute farm.
