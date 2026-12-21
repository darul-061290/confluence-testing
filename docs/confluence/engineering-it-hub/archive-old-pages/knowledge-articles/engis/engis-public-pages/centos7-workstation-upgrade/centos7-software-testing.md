# CentOS7 Software Testing

**Original:** <https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337018917/CentOS7+Software+Testing>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 121173209 |
| Space | ENGIS |
| Created | 2020-01-14T13:13:04.708-05:00 |
| Created by | Unknown User (jdunn) |
| Last updated | 2020-07-23T10:29:13.668-04:00 |
| Last updated by | Wayne Doyle |
| Version | 204 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

*F(See also main**[CentOS7 Workstation Upgrade](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337281225) page)*

## Applications to test

As the owner of each tool please ensure they have all been tested on CentOS7 and ensure that the modules have been updated to work correctly.

If you have multiple versions of a tool that need testing put them in the same box on separate lines.

|  | Tool Name | Vendor | Version | CoE | Owner/Tester | Works | Works | Works | Comments |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | acroread |  |  | EI | Unknown User (jdunn) | - ☐ Yes | - ☑ No | - ☐ NA | Nora Davdai /cad/adi/apps/adobe/acroread/linux/5/9.5.5/Adobe/Reader9/Reader/intellinux/bin/acroread: error while loading shared libraries: [libgdk\_pixbuf\_xlib-2.0.so](http://libgdk_pixbuf_xlib-2.0.so).0: cannot open shared object file: No such file or directory |
| 2 | adauto |  |  | ESV | Thomas Ajamian | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 3 | Adfault | ADI | 4 versions | ESV | Dylan OConnor Desmond | - ☑ Yes | - ☐ No | - ☐ NA | Tested with all versions (1.03, 1.02, 1.01, 1.00). |
| 4 | adflow\_download | ADI | 3 versions | Dig | James Tao | - ☑ Yes | - ☐ No | - ☐ NA | All versions run ok, however adi\_parse\_file.pl from version 17.12 has an issue with Perl 5.22 which results in exit in tasks such as syn, fp, pnr, etc . This issue can be addressed by copying the same script from the latest Adflow. |
| 5 | adi0480 |  |  | SEE | Tony Dunworth | - ☑ Yes | - ☐ No | - ☐ NA | Missing libs were added so this now works |
| 6 | adiadmin |  |  | EI | Unknown User (dmeleedy) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 7 | adiflows |  |  | RFA/FTE | Wayne Doyle | - ☑ Yes | - ☐ No | - ☐ NA | Naveen Lokam  vmgr needs re-compiling - binary missing error for vmgr/hercfile |
| 8 | adisudo |  |  | EI | Alan Refalo | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 9 | adivec | ADI | 4 versions | Dig | James Tao | - ☐ Yes | - ☑ No | - ☐ NA | /cad/adi/apps/adivec/3.4/adivec/vecd2vecc: error while loading shared libraries: libstdc++.so.5: cannot open shared object file: No such file or directory. See LNX-84 |
| 10 | adml |  |  | ESV | Ponnambalam Lakshmanan | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 11 | admonitor |  |  | RFA | Unknown User (pmuralid) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 12 | adpal |  |  | ESV | Ponnambalam Lakshmanan | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 13 | ads | [Keysight](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337021812#CentOS7EDAVendorInformation-Keysight) | 12 versions | RFA | Jerry Hershkowitz | - ☑ Yes | - ☐ No | - ☐ NA | Versions 2012.x, 2013,x and 2014.x, which work on RHEL6, do not launch on CentOS7.  They are old, so no need to try to make them work; .versionchecker has been modified, so they will not show as available for OSREV 7.  In initial tests, for all newer versions, GUI launched with no apparent problems. Probably need [LNX-88](https://jira.analog.com/browse/LNX-88) resolved, though, to avoid certain common filesystem problems. |
| 14 | ads\_eval |  |  | RFA | Jerry Hershkowitz | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 15 | adsim |  |  | ESV | Ameya Mulye | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 16 | advantest |  |  | EI | Unknown User (dmeleedy) | - ☐ Yes | - ☐ No | - ☑ NA | testers don't use RHEL7 at all |
| 17 | afs |  |  | RFA | Unknown User (pmuralid) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 18 | allegro |  | 18 versions | RFA | Sufia Rahman | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 19 | amba |  |  | Dig | Deepak Srivatsav Sridharan | - ☑ Yes | - ☐ No | - ☐ NA | ARM has decided to stop developing AMBA Designer(Perpetual to ADI) GUI opens in CentOS7 /cad/adi/apps/arm/amba/3.9/bin/Linux//release/ambadesigner: error while loading shared libraries: [libSM.so](http://libSM.so).6: cannot open shared object file: No such file or directory(Resolved) |
| 20 | amsv |  |  | RFA | Unknown User (pmuralid) | - ☑ Yes | - ☐ No | - ☐ NA | The amsv 'systest' passed.  Although AMSV couldn't resolve the OS from the list in AMS registry :  In RHEL7:   ``` Checking Operating System dependency, please wait ...AMS runtime environment resolves this platform architecture: RHEL:DfromRHEL7:U6.0:x86_64:64Error: Could not find closest platform in AMS registry ```   In RHEL6:   ``` Checking Operating System dependency, please wait ...AMS runtime environment resolves this platform architecture: RHEL:RHEL:6.8:x86_64:64Same platform architecture found in AMS registry: RHEL:RHEL:6.8:x86_64:64 ```     This did not hinder any of the simulation tests as they eventually passed/matched against RHEL6 lists of tests. |
| 21 | anaconda |  |  | EI | Unknown User (dmeleedy) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 22 | anaconda3 |  |  | EI | Unknown User (dmeleedy) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 23 | ansoft |  |  | RFA | Jerry Hershkowitz | - ☐ Yes | - ☐ No | - ☑ NA | Only available for pre RHEL6 OS anyway |
| 24 | ansys |  | 10 versions | RFA | Unknown User (owambu) | - ☑ Yes | - ☐ No | - ☐ NA | Ansys versions 17.0 and later made available in centOS7 |
| 25 | ansys\_eval |  |  | RFA | Unknown User (owambu) | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 26 | aoi |  |  | EI | Unknown User (jdunn) | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 27 | apacheds |  |  | EI | Richard Adams | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 28 | apc |  |  | EI | Unknown User (mbauldry) | - ☐ Yes | - ☑ No | - ☐ NA | This tool is supported by Jeff Backus, and not by CAD - he is aware of the issue, and looking into it. |
| 29 | arcadia |  |  | RFA |  | - ☐ Yes | - ☐ No | - ☑ NA | Only available for pre RHEL6 OS anyway |
| 30 | arc\_architect |  |  | Dig | Deepak Srivatsav Sridharan | - ☐ Yes | - ☐ No | - ☑ NA | No licenses found |
| 31 | arc\_metaware |  |  | Dig | Deepak Srivatsav Sridharan | - ☑ Yes | - ☐ No | - ☐ NA | GUI not opening up in centOS7/RHEL7 without any information about error. Works in RHEL6 though |
| 32 | arc\_nsim |  |  | Dig | Deepak Srivatsav Sridharan | - ☑ Yes | - ☐ No | - ☐ NA | "Synopsys Official statement for ARC tools - For the latest release 2019.09, It supports RHEL: 6.7, 6.8, 7.1, 7.3 CentOS: 6.6, 6.7, 6.8, 7.1.1503, 7.3.1611" |
| 33 | artiscan |  |  | Dig | Unknown User (hharston) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 34 | assura |  | 4 versions | FTE | Megan Geen | - ☐ Yes | - ☐ No | - ☐ NA | Unknown User (fszorc)615\_04.13.101 (ADI Default) fails to run. 618\_04.16.001 runs ok. |
| 35 | astro | Synopsys |  | Dig | Unknown User (fszorc) | - ☐ Yes | - ☐ No | - ☑ NA | Only version from 2007. Should remove. |
| 36 | atom |  |  | EI | Alan Refalo | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 37 | atpc |  |  | EI | Unknown User (mbauldry) | - ☐ Yes | - ☑ No | - ☐ NA | This tool is supported by Jeff Backus, and not by CAD - he is aware of the issue, and looking into it. |
| 38 | batools | Beyond Semi |  | DIG | Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 39 | beehive |  |  | SEE | Unknown User (cmulhall) | - ☑ Yes | - ☐ No | - ☐ NA | Initially wasn't displaying correctly in CentOS7. Updated the application to use the Metal look and feel and now displays correctly. |
| 40 | bison |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 41 | blender |  |  | EI | Unknown User (jdunn) | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 42 | bluegriffon |  |  | EI | Unknown User (jdunn) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 43 | bondi |  |  | SEE | Unknown User (agorbuno) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 44 | buildic |  |  | EI | Richard Adams | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 45 | cadence |  |  | RFA | Unknown User (pmuralid) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 46 | calfile |  |  | FTE | Naveen Lokam | - ☑ Yes | - ☐ No | - ☐ NA | tested stand-alone + through cadence GUI + calfile -test - need to run through regression scripts across multiple cadlibs |
| 47 | calibre |  |  | FTE | Naveen Lokam | - ☑ Yes | - ☐ No | - ☐ NA | calibredrv works, calibre interactive, RVE working |
| 48 | calwrapper |  |  | FTE | Naveen Lokam | - ☐ Yes | - ☐ No | - ☑ NA | not needed |
| 49 | cct |  |  | RFA |  | - ☐ Yes | - ☐ No | - ☑ NA | Only available for pre RHEL6 OS anyway |
| 50 | cds |  |  | RFA | Unknown User (pmuralid) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 51 | cds\_adsdemolic2 |  |  | RFA | Gang Zhao | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 52 | cds\_ae |  |  | RFA | Jerry Hershkowitz | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 53 | cds\_eval |  |  | RFA | Jerry Hershkowitz | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 54 | cds\_legacy |  |  | RFA | Jerry Hershkowitz | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 55 | cdsvip |  |  | ESV | Ameya Mulye | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 56 | cds\_vpa |  |  | RFA | Nimay Shah | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 57 | certitude | Synopsys |  | ESV | Ameya Mulye | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 58 | cflow | Open Source |  | DIG | Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 59 | chrome |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 60 | cic | [Cadence](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337021812#CentOS7EDAVendorInformation-Cadence) | 20+versions | RFA | Aidan Hennessy | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 61 | cic\_overlay |  |  | RFA | Aidan Hennessy | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 62 | coco |  |  | EI | Unknown User (jdunn) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 63 | codesourcery |  |  | DIG | Deepak Srivatsav Sridharan | - ☐ Yes | - ☐ No | - ☑ NA | Tool no longer needed Codesourcery previously was used to build GCC for ARM and free of cost. I was later acquired by Mentor and it's been charged. ARM now provides pre-compiler GCC releases themselves now. |
| 64 | comsol |  | 11 versions | RFA | Unknown User (owambu) | - ☑ Yes | - ☐ No | - ☐ NA | Supports all versions; however versions 4.4 and 5.1 failed |
| 65 | comsol\_srv |  |  | RFA | Unknown User (owambu) | - ☑ Yes | - ☐ No | - ☐ NA | Supports all versions |
| 66 | concert | Excellicon | 8 versions | Dig | James Tao | - ☑ Yes | - ☐ No | - ☐ NA | Runs ok |
| 67 | conformal | Cadence | 11 versions | Dig | James Tao | - ☑ Yes | - ☐ No | - ☐ NA | Versions 17.x, 18.x, 19.x. run ok, did not test older versions |
| 68 | coreconsultant | Synopsys |  | Dig | Deepak Srivatsav Sridharan | - ☑ Yes | - ☐ No | - ☐ NA | All versions work. GUI opens without errors. |
| 69 | corl8 |  |  | SEE | Tony Dunworth | - ☑ Yes | - ☐ No | - ☐ NA | TBD if necessary |
| 70 | coventor |  |  | RFA | Unknown User (owambu) | - ☑ Yes | - ☐ No | - ☐ NA | Supports CoventorMP releases ( CoventorWare 10.xxx) |
| 71 | coventor\_eval |  |  | RFA | Unknown User (owambu) | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 72 | coverity |  |  | SEE | Joe Cantwell | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 73 | cscope | Synopsys |  | RFA |  | - ☐ Yes | - ☐ No | - ☑ NA | Only available for pre RHEL6 OS anyway |
| 74 | csync2 |  |  | EI | Alan Refalo | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 75 | ctags |  |  | EI | Alan Refalo | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 76 | ctos |  |  | Dig | Colm ODoherty | - ☑ Yes | - ☐ No | - ☐ NA | Not officially supported on RHEL7/CentOS7 but gui opens OK.  Waiting on further testing by experienced user.  error while loading shared libraries: [libz.so](http://libz.so).1 (Resolved)  error while loading shared libraries: [libSM.so](http://libSM.so).6 (Resolved) |
| 77 | cwd |  |  | EI | Unknown User (dmeleedy) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 78 | debussy | Synopsys |  | ESV | David Brownell Alan Whooley | - ☐ Yes | - ☐ No | - ☑ NA | These are old modules and should be archived. debussy can now be run from the verdi module. (Unknown User (fszorc)) |
| 79 | designer |  |  | RFA | Jerry Hershkowitz | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 80 | dotnet |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 81 | dracula | Cadence |  | FTE | Naveen Lokam | - ☑ Yes | - ☐ No | - ☐ NA | Nora Davdai Previous error: dracula/adi/NONE (no version for this architecture: linux x86\_64linux 7)  Updated dracfile, dracula module, gawk scripts to work with Centos 7. Need to update pd script. Tested running dracula through dracfile or Cadence Dracula INterface. |
| 82 | dvretriever |  |  | SEE | Tony Dunworth | - ☐ Yes | - ☐ No | - ☑ NA | This is now obsolete |
| 83 | dvt\_eclipse |  |  | ESV | Ameya Mulye | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 84 | easytrim |  |  | RFA | Aidan Hennessy / Unknown User (mmitche) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 85 | eclipse |  |  | EI | Unknown User (jdunn) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 86 | elmer | open source |  | RFA |  | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 87 | emacs |  |  | EI | Unknown User (dmeleedy) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 88 | empro |  | 5 versions | RFA | Eoin OCallaghan | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 89 | emx |  | 9 versions | RFA | Unknown User (xyu2) Nicholas Swart | - ☑ Yes | - ☐ No | - ☐ NA | simulation runs, but cross-section display doesn't work, Acrobat problem - Sherry |
| 90 | encounter | Cadence |  | Dig | Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA | Runs ok, but do not propagate to Centos 7 due to age and replaced by innovus. |
| 91 | epd |  |  | RFA | Unknown User (owambu) | - ☐ Yes | - ☐ No | - ☑ NA | only available on Solaris m/cs. |
| 92 | epic |  |  | RFA |  | - ☐ Yes | - ☐ No | - ☑ NA | Only available for pre RHEL6 OS anyway |
| 93 | eps | Cadence | 2 versions | Dig | James Tao | - ☐ Yes | - ☐ No | - ☑ NA | No licenses found. Unknown User (fszorc) - This actually looks like an early release of voltus from Cadence. Should probably remove this module as quite old (2012). |
| 94 | espcv | Synopsys | 0 version | DIG | James Tao | - ☐ Yes | - ☐ No | - ☑ NA | Only available for pre RHEL6 OS |
| 95 | et | Cadence | 3 versions | Dig | James Tao | - ☑ Yes | - ☐ No | - ☐ NA | Versions 15.xx run ok |
| 96 | ext | Cadence | 11 versions | RFA/Dig | James Tao | - ☑ Yes | - ☐ No | - ☐ NA | Versions 17.x, 18.x, 19.x. run ok  added 15/16.x versions into centos7 to is\_sw\_available |
| 97 | ext\_overlay |  |  | RFA | Patrick Elebert module av | - ☐ Yes | - ☐ No | - ☑ NA | No longer used, code integrated into cic\_overlay in mid 2019 |
| 98 | fab3000 |  |  | RFA | Unknown User (owambu) | - ☑ Yes | - ☐ No | - ☐ NA | Licensed for one major version at a time; currently v7 |
| 99 | finesim | Synopsys | 2 versions | RFA | Unknown User (ksundara) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 100 | firefox |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 101 | flex |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 102 | formality | Synopsys |  | Dig | Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA | Both versions run ok |
| 103 | frame |  |  | EI | Unknown User (jdunn) | - ☐ Yes | - ☐ No | - ☑ NA | Solaris only |
| 104 | freetds |  |  | EI | Unknown User (rmaracle) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 105 | fsdbreader |  |  | Tatrad | Brian Swahn | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 106 | gcc |  |  | EI | Unknown User (dmeleedy) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 107 | gccarm |  |  | EI | Unknown User (dmeleedy) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 108 | gdb |  |  | EI | Unknown User (dmeleedy) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 109 | gdsutils |  |  | SEE | Unknown User (agorbuno) | - ☐ Yes | - ☐ No | - ☑ NA | No longer standalone module.  Not in use, archive and delete install and module |
| 110 | genus | Cadence | 15 versions | Dig | James Tao | - ☑ Yes | - ☐ No | - ☐ NA | Versions 17.x, 18.x, 19.x. run ok, did not test older versions. Cadence supported platform matrix for RHEL7 starts at version 17.2 |
| 111 | geomview |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 112 | ghostscript |  |  | EI | Unknown User (smagouf) | - ☐ Yes | - ☐ No | - ☐ NA | Included in the centos/redhat, buddle. What it is it to test? |
| 113 | git |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 114 | git\_lfs |  |  | EI | Unknown User (rmaracle) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 115 | gnuplot |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 116 | goldengate |  | 6 versions | RFA |  | - ☐ Yes | - ☐ No | - ☑ NA | Not currently used in ADI.  We've given up our licenses. |
| 117 | groovy |  |  | SEE | Joe Cantwell | - ☑ Yes | - ☐ No | - ☐ NA | works as expected for all versions |
| 118 | heatwave |  |  | RFA | Patrick Elebert | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 119 | heatwave\_overlay |  |  | RFA | Patrick Elebert | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 120 | hercules | [Synopsys](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337021812#CentOS7EDAVendorInformation-Synopsys) | 10 versions | RFA | Wayne Doyle | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 121 | hfss | [Ansys](https://analog.atlassian.net/wiki/pages/viewpage.action?pageId=337021812#CentOS7EDAVendorInformation-Ansys) | 6 versions | RFA | Jerry Hershkowitz | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 122 | hsim | Synopsys |  | RFA |  | - ☑ Yes | - ☐ No | - ☑ NA | Only available for pre RHEL6 OS anyway |
| 123 | hspice | Synopsys | 3 versions | RFA | Unknown User (estamata) | - ☑ Yes | - ☐ No | - ☐ NA | All 3 versions work fine. License variable SNPSLMD\_LICENSE\_FILE is now set correctly. |
| 124 | hyperlynx |  | 3 versions | RFA | Jerry Hershkowitz | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 125 | hyperplot |  |  | EI | Unknown User (sharring) / Unknown User (owambu) | - ☑ Yes | - ☐ No | - ☐ NA | Partially works in 6.1.x; Input Type "Stream Out" works; Input Type "Database" does not.  Current API version 4 is incompatible with current OA version 22.50.092; expects OA version 22.43.029.  Vendor no longer exists; unable to get a software update. Company/Contact no longer accessible. |
| 126 | iar | ADI |  | Dig | Badhri Uppiliappan | - ☐ Yes | - ☐ No | - ☐ NA | Working with Josh Nekl to test it out. Predominantly used in Windows, on low priority. |
| 127 | iarew |  |  | EI | Alison Campbell | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 128 | iccompiler | Synopsys |  | Dig | Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA | All versions (3) run fine |
| 129 | icv | Synopsys |  | Dig | James Tao | - ☐ Yes | - ☐ No | - ☑ NA | Doesn't available on RHEL6, no licenses found |
| 130 | idea |  |  | SEE | Unknown User (agorbuno) | - ☑ Yes | - ☐ No | - ☐ NA | This is IntelliJ |
| 131 | incisive | Cadence |  | ESV | Ameya Mulye | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 132 | innovus | Cadence | 12+ | Dig | Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA | All versions tested ok 17.x, 18.x, 19.x. Did not test older versions |
| 133 | integrator | Synopsys |  | Dig | Unknown User (hharston) | - ☑ Yes | - ☐ No | - ☐ NA | Documented as supported in 2019.06-SP1 |
| 134 | intel |  |  | Tatrad | Brian Swahn | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 135 | intercalcADI |  | 4 versions | RFA | Renee Zhang | - ☑ Yes | - ☐ No | - ☐ NA | The intercalc/adi/65nm\_1.0 does not work. The other three versions work. Please define the default version of Matlab.  [rzhang@wilmc7guest2->~/Desktop]$ module load intercalc/adi/65nm\_1.0  matlab (default version) not available on this machine: linux x86\_64linux 7 |
| 136 | ise | Xilinx | 4 versions | Dig | James Tao | - ☑ Yes | - ☑ No | - ☐ NA | Ise versions 14.x not working on both RHEL 7 and CentOS 7. GUI opens then fading out. got error "Segmentation fault / Core Dump".  It's suggested to use s/w module vivado instead of ise.  Module version 10.1-SP2 has error while loading shared libraries: libgcc\_s.so.1. This issue has been addressed as the version runs ok.  See JIRA tickets LNX-18, LNX-19. |
| 137 | ivy2cat |  |  | SEE | Margaret Naughton | - ☑ Yes | - ☐ No | - ☐ NA | ivy2cat v1.4 checked. Functionality matches RedHat6 current outputs. |
| 138 | ivy2flex |  |  | SEE | Margaret Naughton | - ☑ Yes | - ☐ No | - ☐ NA | ivy2flex v3.2.1 checked. Output for MicroFlex and UltraFlex files matches from RedHat6 to CentOS7. Functionality confirmed. |
| 139 | ivy2uflex |  |  | SEE | Margaret Naughton | - ☑ Yes | - ☐ No | - ☐ NA | ivy2uflex checked. Output files from RedHat6 to CentOS7 match. This modules functionalty is captured in ivy2flex, so this module can be disabled. |
| 140 | jama\_vplanner\_sync |  |  | ESV | Alan Whooley | - ☑ Yes | - ☑ No | - ☐ NA | Version 0.08 and newer |
| 141 | java |  |  | EI | Unknown User (dmeleedy) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 142 | jenkins |  |  | SEE | Joe Cantwell | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 143 | jg |  |  | ESV | Ameya Mulye | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 144 | joules | Cadence | 8 versions | Dig | James Tao | - ☑ Yes | - ☐ No | - ☐ NA | Versions 17.x, 18.x, 19.x. run ok, did not test older versions. Cadence supported platform matrix for RHEL7 starts at version 17.1 |
| 145 | jtv |  | 3 versions | Dig | James Tao | - ☐ Yes | - ☐ No | - ☑ NA | No licenses from siliconaid found |
| 146 | k2 |  | 6 versions | RFA | Unknown User (ephipps) | - ☐ Yes | - ☑ No | - ☐ NA | We have versions 4.42, 4.43, 4.5, 15.14 and 15.21. 4.3 is the default version. There is an error message being reported. It has been submitted to Aaron Parr at cadence via email on January 13th. 2020 He will work with the development team to see if there is an easy fix. He will keep me informed and is aware of our timeframe for deployment.  "On version 4.3 we get an error message suggesting that we use the  --unsupported option but that doesn't help. It appears to work with 4.42 but after that the message I get is that the command lv is “not found”  Note: I tested it out using  ssh -X [wilmc7guest3.adsdesign.analog.com](http://wilmc7guest3.adsdesign.analog.com) not ETX.  Email to Aaron Parr Feb 18th to ask for the timeframe for availability.    Per email from Aaron Parr Feb 25th, Cadence will not be enhancing this software to support any new or additional operating systems including CentOS7. This will need to be conveyed to the MPC group in Wilmington. |
| 147 | keil |  |  | EI | Alison Campbell | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 148 | kitware\_paraview |  |  | RFA | Patrick Elebert | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 149 | labview |  |  | SEE | Margaret Naughton | - ☑ Yes | - ☐ No | - ☐ NA | Labview version that loads is LV7.1, which runs and works as expected. |
| 150 | laker | Synopsys | 2 versions | ESV | Nimay Shah | - ☐ Yes | - ☑ No | - ☐ NA |  |
| 151 | leda | Synopsys |  | Dig | Unknown User (fszorc) | - ☐ Yes | - ☐ No | - ☑ NA | Very old version, no license available. Should probably archive and/or remove. |
| 152 | liberate | Cadence | 8 versions | Dig | Unknown User (aedmond) Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA | Unknown User (fszorc) Tested all versions from 1410 and newer. |
| 153 | libreoffice |  |  | EI | Alan Refalo | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 154 | ltctools |  | ADI EE | Dig | Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA | gdsview required slight X-windows fix. |
| 155 | lumerical |  | 2 versions | RFA | Anartya Mandal | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 156 | magellan | Synopsys |  | ESV |  | - ☐ Yes | - ☐ No | - ☑ NA | Not sure if we need to validate this. |
| 157 | magwel\_overlay |  |  | RFA | Patrick Elebert@Tan Tran | - ☑ Yes | - ☐ No | - ☐ NA | Initial Testing worked on all version of MAGWEL PTMET |
| 158 | mathcad |  |  | EI | Unknown User (owambu) | - ☐ Yes | - ☐ No | - ☑ NA | Windows only |
| 159 | mathematica |  |  | RFA | Unknown User (owambu) | - ☑ Yes | - ☐ No | - ☐ NA | Not done |
| 160 | matlab |  | 4 versions | Dig/ESV | James Tao | - ☑ Yes | - ☐ No | - ☐ NA | Tao Pan : All module versions work on CentOS 7. Sim, plots were generated for test case run\_serdes.m  Nimay Shah : Matlab is GUI mode (matlab -softwareopengl) has tthese messages on startup (RHEL6 has same messages):  Gtk-Message: 09:24:05.627: Failed to load module "canberra-gtk-module" Gtk-Message: 09:24:05.628: Failed to load module "pk-gtk-module" |
| 161 | mdv |  |  | ESV | Alan Whooley | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 162 | mdv\_agile |  |  | ESV | Alan Whooley | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 163 | mdv\_eval\_dont\_use |  |  | ESV | Alan Whooley | - ☐ Yes | - ☐ No | - ☑ NA | Module not meant for production work |
| 164 | mdx |  |  |  | Elizabeth Kiely | - ☑ Yes | - ☐ No | - ☐ NA | The mdx module comprising perforce, p4v, picli, picache and versic appears to be functional. The module loads without warnings/errors, and perforce, p4v, picache tools appear to be functional. VersIC not confirmed as Virtuoso start-up error reported (not related to VersIC) |
| 165 | meld |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 166 | ~~memorybuilder~~ |  |  | ~~Dig~~ |  | - ☐ ~~Yes~~ | - ☐ ~~No~~ | - ☑ ~~NA~~ | Only available for pre RHEL6 OS anyway |
| 167 | memsp |  |  | RFA | Unknown User (owambu) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 168 | mentordft | Mentor | 3 versions | Dig | James Tao | - ☐ Yes | - ☑ No | - ☐ NA | Doesn't work on CentOS7 or RHEL7. Runs on RHEL6. License only available in Wilmington. |
| 169 | mentor\_eval |  |  | FTE |  | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 170 | mentortide |  |  | RFA |  | - ☐ Yes | - ☐ No | - ☑ NA | Only available for pre RHEL6 OS anyway |
| 171 | metitarski |  |  | EI | Unknown User (dmeleedy) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 172 | milkyway | Synopsys |  | Dig | Unknown User (fszorc) | - ☐ Yes | - ☑ No | - ☐ NA | Both versions fail to show text in GUI. GUI comes up, but no text displayed at all. No messages. Runs OK on RHEL7. |
| 173 | mmav |  |  | Dig | Deepak Srivatsav Sridharan | - ☐ Yes | - ☐ No | - ☑ NA | No licenses found |
| 174 | mmpt |  |  | Dig | Deepak Srivatsav Sridharan | - ☐ Yes | - ☑ No | - ☐ NA | Not officially  supported in CentOS7/RHEL7 |
| 175 | mmsim | Cadence | 15+ versions | RFA | Xavier Ronaled | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 176 | modus | Cadence | 8 versions | Dig | James Tao | - ☐ Yes | - ☑ No | - ☐ NA | Cannot mix incompatible Qt library (version 0x40807) with this library (version 0x40805) C5CcrcMain: error while loading shared libraries: libstdc++.so.5: cannot open shared object file: No such file or directory. See LNX-41 & 50  Confirmed by Cadence, CentOS is not supported for Modus 18.x |
| 177 | moldflow |  |  | RFA | Unknown User (owambu) | - ☐ Yes | - ☐ No | - ☑ NA | Windows only |
| 178 | momvir |  | 5 versions | RFA | Eoin OCallaghan | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 179 | mono |  |  | EI | Bob Lansley | - ☑ Yes | - ☐ No | - ☐ NA | Compiled and deployed 6.4.0.198 |
| 180 | mvs |  | 2 versions | RFA | Eduard Raines | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 181 | mvtools | Synopsys | 1 version | Dig/ESV | James Tao | - ☑ Yes | - ☐ No | - ☐ NA | /cad/adi/apps/synopsys/mvtools/2014.03-SP1/linux/bin/mvcmp: error while loading shared libraries: [libncurses.so](http://libncurses.so).5: cannot open shared object file: No such file or directory gmake: \*\*\* [mvclasslib] Error 127 See LNX-64  Update: missing library has been installed. S/w runs. |
| 182 | nanosim | Synopsys |  | RFA |  | - ☐ Yes | - ☐ No | - ☑ NA | Only available for pre RHEL6 OS anyway |
| 183 | nanosim\_xa | Synopsys | 5 versions | RFA | Unknown User (ksundara) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 184 | nanotime | Synopsys |  | RFA |  | - ☐ Yes | - ☐ No | - ☑ NA | Only  available for pre RHEL6 OS anyway |
| 185 | nexs |  |  | RFA | Unknown User (ephipps) | - ☐ Yes | - ☐ No | - ☐ NA | ThermoFischer now own NEXS. They claim it works on CENTOS 7 but currently we only have a RHEL4 version. Joe Race is the contact.  Meeting set up with Joe Race for February 18th at 11am  At meeting found out that there may be more tools associated with FA. Need to contact Tony Tollis/Andy Saxonis to verify. The other tool is Avalon. I've informed Naveen Lokam.  March 4th From Thermofischer:  "I haven't tested legacy NEXS on the newer linux distros, but it should be ok, as long as they install 32-bit compatibility.  That's the big thing about legacy NEXS... it is a 32-bit executable.  Analog IT may have to install other packages on top of that to make it work.  They will just have to try it and see." |
| 186 | nlutils |  |  | ESV | Nimay Shah | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 187 | nodejs |  |  | SEE | Joe Cantwell | - ☑ Yes | - ☐ No | - ☐ NA | works now that the Git for centOS7 has been added |
| 188 | ocsync |  |  | EI | Alan Refalo | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 189 | octave |  |  | EI | Alan Refalo | - ☑ Yes | - ☐ No | - ☐ NA | Built and released version 5.1.0  Required additional qscintilla package |
| 190 | octopus |  |  | SEE | Unknown User (agorbuno) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 191 | openoffice |  |  | EI | Alan Refalo | - ☑ Yes | - ☐ No | - ☐ NA | Installed the newest available version and made it the default for rh7/c7 |
| 192 | openssl |  |  | EI | Unknown User (dmeleedy) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 193 | opticstudio |  |  | RFA | Unknown User (owambu) | - ☐ Yes | - ☐ No | - ☑ NA | Windows only |
| 194 | origami | Menta (not Mentor) |  | RFA | Jerry Hershkowitz | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 195 | ovscan |  |  | RFA | Mohammed Amer | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 196 | p4 & p4v |  |  | EI | Elizabeth Kiely | - ☑ Yes | - ☐ No | - ☐ NA | P4V  Starts up with no error messages, loads workspace correctly in depot and workspace views.  Checkin/out of files, interactively editing files all works    P4  Workspace client is correct, and commands such as edit, submit, revert, opened, other querying commands work |
| 197 | paraview |  |  | RFA | Jeff Venuti | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 198 | pathmill | Synopsys |  | RFA |  | - ☐ Yes | - ☐ No | - ☑ NA | Only available for pre RHEL6 OS anyway |
| 199 | patternconverter |  |  | EI | Unknown User (mbauldry) | - ☐ Yes | - ☑ No | - ☐ NA | This tool is supported by Jeff Backus, and not by CAD - he is aware of the issue, and looking into it. |
| 200 | perforce |  |  | EI | Elizabeth Kiely | - ☑ Yes | - ☐ No | - ☐ NA | Perforce module and operations are working as expected. |
| 201 | perl |  |  | EI | Unknown User (dmeleedy) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 202 | petalinux |  |  | Dig | Deepak Srivatsav Sridharan | - ☐ Yes | - ☐ No | - ☐ NA | LNX-95 issue created. Experienced user is testing it. |
| 203 | php |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 204 | picache |  |  |  | Elizabeth Kiely | - ☑ Yes | - ☐ No | - ☐ NA | The picache appears functional. IP's in local and refer mode appear to be functioning correctly, with update and release commands being functional |
| 205 | picli |  |  |  | Elizabeth Kiely | - ☑ Yes | - ☐ No | - ☐ NA | The picli appears to be functional and does not report errors during operation, e.g. reporting commands, ws status, tree, ip edit, release, update, local, refer mode commands all working. |
| 206 | platform |  |  |  |  |  |  |  |  |
| 207 | plot\_soa | ADI |  | RFA | Thomas Gaiser | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 208 | powerartist | Ansys | 3 versions | Dig | James Tao | - ☐ Yes | - ☐ No | - ☑ NA | No licenses found |
| 209 | primerail | Synopsys |  | Dig | Unknown User (fszorc) | - ☐ Yes | - ☐ No | - ☑ NA | No license, so cannot test. Should potentially keep for legacy reasons. |
| 210 | primetime | Synopsys |  | Dig | Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA | All versions (2) run ok |
| 211 | projectic |  |  |  | Elizabeth Kiely | - ☐ Yes | - ☑ No | - ☑ NA | module load projectic  /usr/cadtools/bin/modules.dir/Parser: line 659: /usr/cadtools/bin/modules.dir/adi/projectic/2.0.2-16.09.29\_15.47: No such file or directory  Syntax error in /usr/cadtools/bin/modules.dir/adi/projectic/2.0.2-16.09.29\_15.47 file.  This should be fixed immediately.  This doesn't work in Redhat either as it's been superceded by buildic. |
| 212 | psd |  |  | RFA |  | - ☐ Yes | - ☐ No | - ☑ NA | Only available for pre RHEL6 OS anyway |
| 213 | ptm |  |  | ESV | David Brownell | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 214 | ptmet |  | 4 versions | RFA | Patrick Elebert | - ☑ Yes | - ☐ No | - ☐ NA | All 4 versions give the following warning, 2017-RC12 throws a segmentation fault and exits, the three newer versions appear to work ok.  `** Note: it seems you are running on the centos-7.6 operating system,` `** which is not necessarily supported.** In case you run into issues, please try running on one of the following:` `** redhat-6.8` `** redhat-6.9` `** centos-6.8` `** centos-6.9` `** Continuing anyway...` `** Note: it seems your system uses a recent fontconfig version 2.13.0` `** that might not be supported. Please switch to a platform` `** with fontconfig 2.8.0 or lower in case you notice any issues.` |
| 215 | ptmtr |  | versions | RFA | Patrick Elebert | - ☑ Yes | - ☐ No | - ☐ NA | Works, but with below warning:  ``` ** Note: it seems you are running on the centos-7.6 operating system,** which is not necessarily supported.** In case you run into issues, please try running on one of the following:** redhat-6.8** redhat-6.9** centos-6.8** centos-6.9** Continuing anyway...** Note: it seems your system uses a recent fontconfig version 2.13.0** that might not be supported. Please switch to a platform** with fontconfig 2.8.0 or lower in case you notice any issues. ``` |
| 216 | puresoft |  |  | EI | Unknown User (jdunn) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 217 | pycharm |  |  | SEE | Joe Cantwell | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 218 | python |  |  | EI | Unknown User (dmeleedy) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 219 | q3d |  |  | RFA | Jerry Hershkowitz | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 220 | qcd |  | 4 versions | RFA | Unknown User (raquino2) | - ☐ Yes | - ☐ No | - ☑ NA | No License available and no longer used at ADI. |
| 221 | qt |  |  | EI | Unknown User (dmeleedy) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 222 | quadralay |  |  | Tatrad | Brian Swahn | - ☐ Yes | - ☐ No | - ☑ NA | Obsolete |
| 223 | quartus | Altera |  | Dig | Deepak Srivatsav Sridharan | - ☑ Yes | - ☐ No | - ☐ NA | All latest version works in centOS7. Version 18.0 - works with warning quartus: /cad/adi/apps/altera/quartus/18.0\_prime\_pro/quartus/linux64/[liblzma.so](http://liblzma.so).5: no version information available (required by /lib64/[libsystemd.so](http://libsystemd.so).0) quartus: /cad/adi/apps/altera/quartus/18.0\_prime\_pro/quartus/linux64/[liblzma.so](http://liblzma.so).5: no version information available (required by /lib64/[libdw.so](http://libdw.so).1) |
| 224 | questa | Mentor |  | ESV | Alan Whooley | - ☑ Yes | - ☐ No | - ☐ NA | Limited to 10.6c and newer. See  LNX-87 *(source page: LNX-87)* if older release truly needed. |
| 225 | r3d |  | 3 versions | RFA | Patrick Elebert | - ☐ Yes | - ☐ No | - ☑ NA | Installed for evaluation only. No licenses currently, and no plans to purchase an |
| 226 | raphael\_nxt |  |  | RFA |  | - ☐ Yes | - ☐ No | - ☑ NA | Only available for pre RHEL6 OS anyway |
| 227 | rbenv |  |  | EI | Unknown User (jdunn) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 228 | rfde |  |  | RFA |  | - ☐ Yes | - ☐ No | - ☑ NA | Only available for pre RHEL6 OS anyway |
| 229 | rfsys |  |  | RFA | Jeff Venuti | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 230 | rs |  |  | Tatrad | Brian Swahn | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 231 | rtlc | Cadence |  | Dig | Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA | 4 versions test ok. HOWEVER, this is obsolete tool and due to Cadence license restrictions, should not be supported on Cent7. |
| 232 | ruby |  |  | EI | Alan Refalo | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 233 | safety\_adice |  |  | Tatrad | Brian Swahn | - ☑ Yes | - ☑ No | - ☐ NA | Some features work, some do not. Need to create a solid version on CentOS7 and encourage FS design teams to upgrade to it when upgrading to CentOS7, otherwise they will have to validate that the old FS version works correctly for their purposes; we cannot guarantee it. |
| 234 | safety\_cic |  | 5 versions | RFA | Aidan Hennessy | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 235 | safety\_designer |  |  | ESV | Alan Whooley | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 236 | safety\_verifier |  |  | ESV | Alan Whooley | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 237 | safety\_yoda |  |  | Tatrad | Brian Swahn | - ☑ Yes | - ☑ No | - ☐ NA | Some features work, some do not. Need to create a solid version on CentOS7 and encourage FS design teams to upgrade to it when upgrading to CentOS7, otherwise they will have to validate that the old FS version works correctly for their purposes; we cannot guarantee it. |
| 238 | salome |  |  | EI | Alan Refalo | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 239 | semulator |  |  | RFA | Unknown User (owambu) | - ☑ Yes | - ☐ No | - ☐ NA | Made major versions 6 and 8 available in CentOS7 |
| 240 | sentaurus |  | 10 versions | RFA | Tan Tran | - ☑ Yes | - ☐ No | - ☐ NA | Synopsys Tcad taurus failed during license check out, it is probably due to setenv SNPSLMD\_LICENSE\_FILE ERROR. The main cause of this is 'domainname' show  'adsiv' in CENTOS7 and it should be  '[adsiv.analog.com](http://adsiv.analog.com)' as in RHEL6.  We should fix this  'domainname' problem in CentOS7 as this will probably affect all other SYNOPSYS tool like Hspice, StarRC, etc. |
| 241 | si9000e |  |  | RFA | Unknown User (owambu) | - ☐ Yes | - ☐ No | - ☑ NA | Windows only |
| 242 | sigrity |  |  | RFA | Unknown User (owambu) | - ☑ Yes | - ☐ No | - ☐ NA | Enabled major versions 2018 and 2019 |
| 243 | simconfig |  |  | RFA | Jeff Venuti | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 244 | simselect |  |  | RFA | Jeff Venuti | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 245 | simsv |  |  | ESV | Ameya Mulye | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 246 | slam |  | 4 versions | RFA | Jerry Hershkowitz | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 247 | smartcvs |  |  | SEE | Joe Cantwell | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 248 | smartsvn |  |  | EI | Alan Refalo / Naveen Lokam | - ☑ Yes | - ☐ No | - ☐ NA | checkout + checkin + update |
| 249 | smartsvnpro |  |  | EI | Alan Refalo / Naveen Lokam | - ☐ Yes | - ☑ No | - ☐ NA | >>module load smartsvnpro nlokam@nlokam-lx01 ~/work/centos >>smartsvn Disabling SSE42Intrinsics to work around bug 6875866. Error loading SmartSVN java.lang.reflect.InvocationTargetException at sun.reflect.NativeMethodAccessorImpl.invoke0(Native Method) at sun.reflect.NativeMethodAccessorImpl.invoke(NativeMethodAccessorImpl.java:57) at sun.reflect.DelegatingMethodAccessorImpl.invoke(DelegatingMethodAccessorImpl.java:43) at java.lang.reflect.Method.invoke(Method.java:606) at SwtBootLoader.main(SwtBootLoader.java:70) Caused by: java.lang.UnsatisfiedLinkError: Could not load SWT library. Reasons:  Can't load library: /home/nlokam/work/centos/?/.smartsvn/7.5/swt.tmp/[libswt-pi-gtk-4305.so](http://libswt-pi-gtk-4305.so) Can't load library: /home/nlokam/work/centos/?/.smartsvn/7.5/swt.tmp/[libswt-pi-gtk.so](http://libswt-pi-gtk.so) no swt-pi-gtk-4305 in java.library.path no swt-pi-gtk in java.library.path /home/nlokam/work/centos/?/.smartsvn/7.5/swt.tmp/[libswt-pi-gtk-4305.so](http://libswt-pi-gtk-4305.so): [libgtk-x11-2.0.so](http://libgtk-x11-2.0.so).0: cannot open shared object file: No such file or directory  at org.eclipse.swt.internal.Library.loadLibrary(Library.java:331) at org.eclipse.swt.internal.Library.loadLibrary(Library.java:240) at org.eclipse.swt.internal.gtk.OS.<clinit>(OS.java:22) at org.eclipse.swt.internal.Converter.wcsToMbcs(Converter.java:63) at org.eclipse.swt.internal.Converter.wcsToMbcs(Converter.java:54) at org.eclipse.swt.widgets.Display.<clinit>(Display.java:133) at [smartsvn.fm](http://smartsvn.fm).a(SourceFile:41) at smartsvn.PW.a(SourceFile:147) at smartsvn.zP.b(SourceFile:61) at SmartSVN.main(SourceFile:11) ... 5 more nlokam@nlokam-lx01 ~/work/centos >> |
| 250 | socrates |  |  | Dig | Deepak Srivatsav Sridharan | - ☑ Yes | - ☐ No | - ☐ NA | Version 1.3.4.3 works in CentOS7.  Version 1.0.0 not working. LNX-107 created.  Not working in centOS7/RHEL7 A fatal error has been detected by the Java Runtime Environment: SIGSEGV (0xb) at pc=0x00007f2bc3be36a0, pid=81379, tid=0x00007f2c31b80700 JRE version: Java(TM) SE Runtime Environment (8.0\_144-b01) (build 1.8.0\_144-b01) Java VM: Java HotSpot(TM) 64-Bit Server VM (25.144-b01 mixed mode linux-amd64 compressed oops) Problematic frame: C [[libpangoft2-1.0.so](http://libpangoft2-1.0.so).0+0xb6a0] ango\_fc\_font\_key\_get\_variations+0x0 |
| 251 | solidworks |  |  | RFA | Unknown User (owambu) | - ☐ Yes | - ☐ No | - ☑ NA | Windows only |
| 252 | sonnet |  |  | RFA | Anartya Mandal | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 253 | sos |  |  | EI | Glenn Templeman | - ☑ Yes | - ☐ No | - ☐ NA | Now working. Required the following packages:  sssd-client                    i686               1.16.2-13.el7               EE\_CentOS\_CentOS\_7\_6\_1810  libsss\_idmap                i686               1.16.2-13.el7               EE\_CentOS\_CentOS\_7\_6\_1810  libsss\_nss\_idmap        i686               1.16.2-13.el7               EE\_CentOS\_CentOS\_7\_6\_1810 |
| 254 | speedxp |  |  | RFA | Unknown User (owambu) | - ☐ Yes | - ☐ No | - ☑ NA | Old Sigrity module - prior to Cadence acquisition |
| 255 | spicevision |  |  | Dig | Unknown User (hharston) | - ☐ Yes | - ☐ No | - ☑ NA | We no longer use this tool |
| 256 | spiral |  |  | RFA | Jerry Hershkowitz | - ☐ Yes | - ☐ No | - ☑ NA | We have no licenses any more, so this tools is not relevant |
| 257 | spx |  | 5 versions | RFA | Tan Tran | - ☑ Yes | - ☐ No | - ☐ NA | Synopsys Tcad taurus failed during license check out, it is probably due to setenv SNPSLMD\_LICENSE\_FILE ERROR. The main cause of this is 'domainname' show  'adsiv' in CENTOS7 and it should be  '[adsiv.analog.com](http://adsiv.analog.com)' as in RHEL6. |
| 258 | spyglass | Synopsys | 9 versions | ESV/Dig | James Tao  Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA | All versions run ok (1/10/20)  James Tao License issue has been resolved on adsiv |
| 259 | starxt | Synopsys | 15 versions | RFA/Dig | James Tao | - ☑ Yes | - ☐ No | - ☐ NA | Versions 15.x, 16.x, 17.x, 18.x 19.x. run ok, did not test older versions. |
| 260 | stdf2csv |  |  | SEE | Tony Dunworth | - ☑ Yes | - ☐ No | - ☐ NA | /cad/adi/bin/stdf2csv works. Bob suggests that /cad/local/bin/stdf2\* are missing and maybe should be removed |
| 261 | stratus | Cadence |  | Dig | Colm ODoherty | - ☑ Yes | - ☐ No | - ☐ NA | Gui opens on CentOS7 but with warnings e.g. WARNING: This script is running on an unsupported platform, WARNING This OS does not appear to be a Cadence supported Linux configuration.  Testing by experienced user (imolina) on real code and works fine. |
| 262 | subversion |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 263 | sudo |  |  | EI | Alan Refalo | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 264 | sw |  |  | EI | Alan Refalo | - ☐ Yes | - ☐ No | - ☑ NA |  |
| 265 | syn | Synopsys |  | Dig | Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA | All versions (3) run ok. |
| 266 | synplicity | Synopsys |  | Dig/ESV | Deepak Srivatsav Sridharan | - ☑ Yes | - ☐ No | - ☐ NA | All latest version works in centOS7. Versions released before 2013 throws error - Error: Could not find /cad/adi/apps/synplicity/2012.03-SP2/fpga\_f201203-SP2/unknown/mbin/synplify |
| 267 | systemc |  |  | ESV | Sri Ranganayakulu | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 268 | tact |  |  | SEE | Unknown User (cmulhall) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 269 | tanner\_ledit |  |  | RFA | Unknown User (owambu) | - ☐ Yes | - ☐ No | - ☑ NA | Only existing module is for RHEL5 |
| 270 | tar |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 271 | target |  |  | SEE | Tony Dunworth | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 272 | taurus | Synopsys | 6 versions | RFA | Tan Tran | - ☑ Yes | - ☐ No | - ☐ NA | Synopsys Tcad taurus failed during license check out, it is probably due to setenv SNPSLMD\_LICENSE\_FILE ERROR. The main cause of this is 'domainname' show  'adsiv' in CENTOS7 and it should be  'adsiv.analog.com' as in RHEL6. |
| 273 | tbg |  |  | ESV | Unknown User (gbhatnag) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 274 | tcl |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 275 | td | Forteds | 3 versions | Dig | James Tao | - ☐ Yes | - ☑ No | - ☐ NA | Licenses available on ads  GUI crashes in CentOS7 & RHEL7 with error loading shared libraries: libgthread-2.0.so.0 libXp.so.6 |
| 276 | tds | TSSI | 9 versions | Dig | James Tao | - ☑ Yes | - ☑ No | - ☐ NA | Versions 2016.x, 2017.x, 2018.x run ok, Versions prior to 2016.x crashes with error loading shared libraries: libXm.so.3 in CentOS7  & RHEL7, Command tds works. Command wavemaker\_mt (GUI) failed.  Update: libXm.so.3 is not available on CentOS7/RHEL7, any version prior to 2016.x needs to be disabled on CentOS7 |
| 277 | tempus | Cadence | 13 versions | Dig | James Tao | - ☑ Yes | - ☐ No | - ☐ NA | Versions 17.x, 18.x, 19.x. run ok, did not test older versions. Cadence supported platform matrix for RHEL7 starts at version 17.1 |
| 278 | tessent\_mbist | Mentor | 5 versions | Dig | James Tao | - ☑ Yes | - ☐ No | - ☐ NA | Versions 17.x, 18.x, 19.x. run ok |
| 279 | tetramax | Synopsys |  | Dig | Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA | Rev 2015.06-SP4 OK, 2013.12-SP3 fails due to missing library. |
| 280 | texlive |  |  | EI | Unknown User (jdunn) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 281 | thunderbird |  |  | EI | Unknown User (dmeleedy) | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 282 | timmy |  |  | Tatrad | Brian Swahn | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 283 | titan |  | 1 version | Dig | James Tao | - ☐ Yes | - ☐ No | - ☑ NA | not in use, archive and delete install and module |
| 284 | training\_mgc |  |  | RFA | Tony Shum | - ☐ Yes | - ☐ No | - ☑ NA | Calibre training module where license points to demo license server. |
| 285 | TrekSoc/Perspec |  |  | ESV | Unknown User (gbhatnag) | - ☑ Yes | - ☐ No | - ☐ NA | TrekSoc is not in use so Cadence Perspec instead |
| 286 | unicom |  |  | EI | Richard Adams | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 287 | uxe |  |  | ESV | Ameya Mulye | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 288 | vcs | Synopsys |  | ESV | Ameya Mulye | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 289 | vc\_static |  |  | ESV | Nimay Shah | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 290 | vectorport |  |  | Dig | Unknown User (fszorc) | - ☐ Yes | - ☐ No | - ☑ NA | Linux version not needed. Test engineers only use Windows version. |
| 291 | vera | Synopsys |  | ESV | Ameya Mulye | - ☐ Yes | - ☐ No | - ☐ NA |  |
| 292 | verdi | Synopsys | 9 versions | Dig/ESV | James Tao Alan Whooley  Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA | Several missing libraries, but updates have fixed issues. Get Fontconfig messages on all releases after 2016.06. 2019.06-SP2 release not functional in any OS. |
| 293 | verilator |  |  | ESV | Ameya Mulye | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 294 | versic |  |  |  | Elizabeth Kiely | - ☐ Yes | - ☑ No | - ☐ NA | The VersIC pop-up windows pop into the background rather than the foreground in CentOS, which makes it difficult to use as VersIC makes use of many pop-ups which are being hidden. The hidden pop-ups make it appear as if VersIC is hanging, when it isn't. Once the popups are found VersIC functionality appears okay in CentOS: create/copy/checkin/out/update workarea, etc. |
| 295 | vim |  |  | EI | Unknown User (dmeleedy) | - ☑ Yes | - ☐ No | - ☐ NA | Unknown User (fszorc) Cut/paste, search operations VERY slow using gvim 8.0 using etx window mode; ok in multi-monitor mode |
| 296 | virtuoso | Cadence |  | RFA | Aidan Hennessy | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 297 | vivado | Xilinx |  | Dig/ESV | Deepak Srivatsav Sridharan | - ☑ Yes | - ☐ No | - ☐ NA | All versions work in centOS7. Created example project in 2019.2 2019.1 and 2019.2 works only in RHEL7/centOS7 |
| 298 | vlab |  |  | ESV | Ameya Mulye | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 299 | vmc | Synopsys | 4  versions | Dig | James Tao | - ☐ Yes | - ☑ No | - ☐ NA | Error-[VMCCTE] VMC compile time error The following compile time error is detected in VMC. For amd64 platform, vmc only supports CentOS 6 and 7  Error-[VMCCTE] VMC compile time error The following compile time error is detected in VMC. Attempt to invoke vmc on an unsupported platform. |
| 300 | voltus | Cadence | 13 versions | Dig | Unknown User (fszorc) | - ☑ Yes | - ☐ No | - ☐ NA | Tested all versions 16.x, 17.x, 18.x, 19.x. Did not test earlier versions |
| 301 | vtune |  |  | Tatrad | Brian Swahn | - ☐ Yes | - ☐ No | - ☐ NA | Need dedicated CentOS7 server to test sampling drivers and data collection. Old versions likely won't work, but should have access to newer versions. Given VTune ideally needs a dedicated server, may need to test on RHEL7 instead of CentOS7. |
| 302 | vxe |  |  | ESV | Ameya Mulye | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 303 | waveview | Synopsys | 3 versions | RFA | Unknown User (estamata) | - ☑ Yes | - ☐ No | - ☐ NA | All 3 versions work fine. License variable SNPSLMD\_LICENSE\_FILE is now set correctly. |
| 304 | wavewizard |  | 6 versions | RFA | Unknown User (dmeleedy) | - ☐ Yes | - ☐ No | - ☑ NA | Production doesn't use RHEL7 at all yet |
| 305 | wgl2sim | ADI | 8 versions | SEE/Dig | James Tao | - ☑ Yes | - ☐ No | - ☐ NA | This tool is no longer being supported by SEE but it is still in use. |
| 306 | wine |  |  | EI | Unknown User (jdunn) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 307 | wink |  |  | EI |  | - ☐ Yes | - ☐ No | - ☐ NA | What is this??? - JD |
| 308 | xa | Synopsys |  | ESV | Nimay Shah | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 309 | xbondi |  |  | SEE | Unknown User (agorbuno) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 310 | xemacs |  |  | EI | Unknown User (dmeleedy) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 311 | xlm |  |  | ESV | Ameya Mulye | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 312 | xlm\_agile |  |  | ESV | Ameya Mulye | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 313 | xmodel |  |  | ESV | Nimay Shah | - ☐ Yes | - ☐ No | - ☑ NA | Was installed for eval purposes and never purchased. Will clean up and doesn't need to go to RHEL7 |
| 314 | xoctopus |  |  | SEE | Unknown User (agorbuno) | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 315 | xpedition |  |  | RFA | Tony Shum | - ☐ Yes | - ☐ No | - ☑ NA | Evaluation used only. |
| 316 | xtensa |  |  | Dig | Deepak Srivatsav Sridharan | - ☑ Yes | - ☐ No | - ☐ NA | 8.x.y - GUI opens in centOS7 with a warning : (Xtensa Xplorer:102697): Gtk-WARNING \*\*: 23:54:27.672: Negative content width -5 (allocation 1, extents 3x3) while allocating gadget (node toolbar, owner GtkToolbar). Not able to close normally (Had to force quit)  7.x.y - Doesn't work in centOS7 - [java.io](http://java.io).FileNotFoundException: /home/artifacts.xml (Permission denied) |
| 317 | yoda |  |  | Tatrad | Brian Swahn | - ☑ Yes | - ☐ No | - ☐ NA |  |
| 318 | zoix |  |  | ESV | Alan Whooley | - ☐ Yes | - ☐ No | - ☑ NA | No licenses in ADI |
| 319 | xlm |  |  | ESV | Shawn Zhang | - ☑ Yes | - ☐ No | - ☐ NA | CentOS7 failed to read files in a component under refer mode, ticket [EEHELP-49201](https://jira.analog.com/browse/EEHELP-49201) |
| 320 | Virtuoso |  |  | RFA | Unknown User (gaoyz) (contact Jianwei Jiang ) | - ☑ Yes | - ☐ No | - ☐ NA | CentOS7 extremely slow (could up to 20 minutes) to access files especially Cadence OA database to launch up cds61. [EEHELP-42169](https://jira.analog.com/browse/EEHELP-42169) |
