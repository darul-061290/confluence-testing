# CICPI/SOS Users

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="cicpi-sos-users.md">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337018903/CICPI+SOS+Users</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1253700527</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2024-11-12T09:59:57.054-05:00</td></tr><tr><th>Created by</th><td>Richard Adams</td></tr><tr><th>Last updated</th><td>2025-03-25T15:31:25.739-04:00</td></tr><tr><th>Last updated by</th><td>Glenn Templeman</td></tr><tr><th>Version</th><td>26</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

!!! warning
    **The CICPI/SOS platform is end of life and has been frozen and off support for over 3 years.  The Cliosoft SOS Client binaries will not run on Redhat Enterprise Linux 8.  If you are still using CICPI/SOS for project work, you will need to take action.**

The three classes of project in SOS

- *iTar*: this data class and project must stay in SOS in FY25
  - This class of project will be moved into an ADFED product dedicated environment. Targeted in mid FY25.
  - *ExpctlUS*SOS projects should be evaluated before being migrated to ADDM/Perforce
- *ADS:* Historically the ADS workflows were not supported in ADDM/Perforce
  - As of CY24 they are supported but not ideal.
  - Migrating these projects to ADDM/Perforce will be a case-by-case EE/IT Engagement
- *Other:*These projects must be migrated to ADDM/Perforce

For information on migrating your project from CICPI/SOS to ADDM/Perforce please reference the Advantage Migration Guide *(source page: ADVantage Migration Guide)*

## CICPI/SOS Unlock Requests

All SOS unlocks will be heavily scrutinized, and only unlocks that are necessary will be approved. Please note, any previous project member can view the *sosadmin* work area for the latest release.

- Unlocks can be done to add members for read-only access
- For any granted projects unlocks, the project will re-locked in 14 days

## Working on CICPI/SOS projects

SOS6 does no support Red Hat Enterprise 8. For those that need to continue to work in SOS projects you will need to use an OS that supports SOS6. Both CentOS7 and RHEL6 support SOS6. IT have created CentOS7 guest machines specifically for SOS usage.

If you encounter the following or similar error, when typing "project -p <project name>" or the "view\_project -active -p <project name>" command , make sure you are logged in to a CentOS7 (or older) guest machine and try again.

$self->{$type} ||= DBI->connect("DBI:mysql:database=$db;host=$host","$user","$pass",\%db\_hash) or return 0;$self->{$type} ||= DBI->connect("DBI:mysql:database=$db;host=$host","$user","$pass",\%db\_hash) or return 0;

The SOS CentOS7 guest machines also have an ETX session profile titled **SOS Guests,** available to SOS users. Example from the Ashburn ETX dashboard:

![engus1_etx2.PNG](https://analog.atlassian.net/wiki/download/attachments/337018903/engus1_etx2.PNG)

If you do not see the ETX SOS guest profile, please submit a [ServiceNow](https://getit.corpnt.analog.com/sc/catalog.product.aspx?product%5Fid=new_service_request) ticket. The existing CentOS7 and RHEL6 guest machines can also be used to run SOS6.

## CentOS 7 SOS Guest Machines

ETX is the preferred method for accessing the SOS Guest machines. You can log in to SOS guest boxes via VNC or SSH (note that ETX is not supported).

For example:

- ssh -X ashsosguest1.engus1.analog.com
- vncviewer ashsosguest1.engus1.analog.com:5999

<span id="site"></span><span id="machine-names"></span><span id="etx-dashboard"></span>

<table class="wrapped"><colgroup><col/><col/><col/></colgroup><tbody><tr><th scope="col">Site</th><th scope="col">Machine Names</th><th scope="col">ETX Dashboard</th></tr><tr><td>Cavite</td><td><span><span class="ui-provider a b c d e f g h i j k l m n o p q r s t u v w x y z ab ac ae af ag ah ai aj ak">adgtsosguest1.adgtdesign.analog.com</span></span></td><td><span><span class="ui-provider a b c d e f g h i j k l m n o p q r s t u v w x y z ab ac ae af ag ah ai aj ak"><a href="https://etx.adgtdesign.analog.com/">https://etx.adgtdesign.analog.com/</a> </span></span></td></tr><tr><td>Beijing</td><td><span><span class="ui-provider a b c d e f g h i j k l m n o p q r s t u v w x y z ab ac ae af ag ah ai aj ak">bdcsosguest1.bdcdesign.analog.com</span></span></td><td><span><span class="ui-provider a b c d e f g h i j k l m n o p q r s t u v w x y z ab ac ae af ag ah ai aj ak"><a href="https://etx.bdcdesign.analog.com/">https://etx.bdcdesign.analog.com/</a></span></span></td></tr><tr><td>Ashburn</td><td>ashsosguest1.engus1.analog.com, ashsosguest2.engus1.analog.com</td><td><a href="https://etx.engus1.analog.com/etx/">https://etx.engus1.analog.com/etx/</a></td></tr><tr><td>San Jose</td><td>svsosguest1.adsiv.analog.com, svsosguest2.adsiv.analog.com</td><td><a href="https://etx.adsiv.analog.com/" style="text-decoration: underline;">https://etx.adsiv.analog.com</a>/</td></tr><tr><td>Bangalore</td><td>adblsosguest1.adbldesign.analog.com, adblsosguest2.adbldesign.analog.com</td><td><a href="https://adbletx.adbldesign.analog.com/">https://adbletx.adbldesign.analog.com/</a></td></tr><tr><td>Milan</td><td>mlnsosguest1.engeu1.analog.com</td><td><a href="https://etx.engeu1.analog.com/">https://etx.engeu1.analog.com/</a></td></tr><tr><td>Limerick</td><td>limksosguest1.adbvdesign.analog.com, <a href="http://limksosguest1.adbvdesign.analog.com">limksosguest2.adbvdesign.analog.com</a></td><td><a href="https://etx.adbvdesign.analog.com/">https://etx.adbvdesign.analog.com/</a></td></tr></tbody></table>

## RS/HS simulation

For iTar projects/users who must remain in SOS a limited amount of CentOS7 compute farm machines will be available until the transition into the iTar Design Center is complete. The compute farm autodetects which OS you are submitting your jobs from. There is no need to modify your bsub command to access the CentOS 7 compute farm.

## CICPI Support

The CICPI webpage/codebase is no longer supported or developed. No new sites will be added to CICPI and there is not bug fixing or enhancements being done to page/code
