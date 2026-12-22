# CentOS7 Testing Information

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="centos7-testing-in.md">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337019502/CentOS7+Testing+Information</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>121173212</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2020-01-14T13:14:34.036-05:00</td></tr><tr><th>Created by</th><td>Unknown User (jdunn)</td></tr><tr><th>Last updated</th><td>2020-02-05T15:50:02.456-05:00</td></tr><tr><th>Last updated by</th><td>Naveen Lokam</td></tr><tr><th>Version</th><td>8</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

*(See also main**[CentOS7 Workstation Upgrade](index.md) page)*

## Testing Resources

Anyone in EE wanting to test CentOS7 should log into [https://etxqa.adsdesign.analog.com/et](https://etxqa.adsdesign.analog.com/etx/)x and choose the appropriate profile for their site.  The appropriate profiles would be:

- CentOS7 Wilmington Guests
- CentOS7 Greensboro Guests
- CentOS7 Colorado Springs Guests
- CentOS7 Santa Clara Guests
- CentOS7 Beijing Guests
- CentOS7 Cavite Guests
- CentOS7 Bangalore Guests
- CentOS7 Limerick Guests

This will start a session on a CentOS7 guest machine at the designated site.  Please use ETX to access these machines so that we can see if we need more resources and apply them so that it is available to all.

When you are ready to convert your VDI to CentOS7, please speak to a member of the Linux team and they will help you rebuild your machine.  You should do this as soon as you feel enough of your daily tasks can be accomplished on the new OS.  Even if there are things you can't do on CentOS7 yet, there are always RHEL6 machines you can log into in the interim.

Installing/building applications can be done on caddevc7.adsdesign.analog.com, just the same as on caddevrh6.adsdesign.analog.com.

If appropriate, guest CentOS7 workstations may also be logged into with "ssh" or with VNC.  Guest CentOS7 workstations at various may have names following similar patterns to:  wilmc7guest2.adsdesign .

**RHEL7 -**If you think your application is having an issue due to the OS, and would like to try it on a RHEL7 workstation, we have setup RHEL7 workstation accessible through ETX similar to the CentOS7 machines.  Log into [https://etxqa.adsdesign.analog.com/et](https://etxqa.adsdesign.analog.com/etx/)x and look for the following profiles:

***(Please do not start your testing here, only use this to debug applications issues on CentOS7)***

- RHEL7 Wilmington Guests
- RHEL7 Greensboro Guests
- RHEL7 Colorado Springs Guests
- RHEL7 Santa Clara Guests
- RHEL7 Beijing Guests
- RHEL7 Cavite Guests
- RHEL7 Bangalore Guests
- RHEL7 Limerick Guests

**RS Testing with CentOS7**

The following sites have RS queues setup to test submitting jobs to CentOS7 machines:

- Wilmington
  - RS queue = "centos"
  - 2 hosts
- Bangalore
  - RS queue = "centos"
  - 1 host

## Help from EI

If you have issues with applications that need assistance from EI, please create a ticket with the Linux Team here: <https://jira.analog.com/projects/LNX/issues/LNX-15?filter=allopenissues>  This would include libraries that need installed on the systems, or changes to CSCD.

## Individual CoE testing pages

Some CoEs have setup additional CentOS7 testing pages to cover customer-facing and development software testing. Individual CoE CentOS7 software testing pages are accessible as follows:

- TaTRaD
- FTE
- DSE
- ESV CentOS7 Testing Plan *(source page: ESV CentOS7 Testing Plan)*
- RFA CentOS7 Testing Plan *(source page: RFA CentOS7 Testing Plan)*

## Suggested Application Testing Steps

*(The following is suggested by Jerry Hershkowitz, from an RFA perspective)*

### Vendor Applications

1. Initial launch test and analysis
   1. Launch the application (bypassing the ADI module, if necessary).  Use the default or current or "most used" version.  Observe for errors or popup messages that might indicate some problem.
      1. An important error class to resolve is "missing library".  Many tools use shared libraries that they expect to find in the OS.  If libraries are missing, in many cases, this is just a case of identifying this to the EngIS team, so that they can update our CentOS7 build to include the missing libraries.  Please use the Jira CentOS7/"LNX" project set up for this - see the link in the "Help from EI" section above.
   2. Check with the vendor, to learn of their stance on CentOS7 support.
      1. If they have partial support, find out which versions of their application are supported under CentOS7 (or RHEL7, since it is similar).
      2. If they have partial or tepid support, find out if they have any examples of known problems, so that you can assess those known problems to see how much of a problem they would be to our users, and if those same problems exist with RHEL7.
2. Testing the ADI module for this application
   1. For a vendor version or versions known to launch acceptably from step 1, make sure those versions can be chosen via a "module load <tool>/<version>" command at ADI.  Adjust the modulefile, so that it will work for those versions on CentOS7.
3. More in-depth use testing
   1. Once a version is known to launch, free from shared library issues, perform some more in-depth test usage of the application, to observe for problems that might only show up when certain functions within the tool are exercises.  Try to perform at least one exercise with the tool that might be typical of what a user would do with the tool.
4. Assessing the set of vendor versions we have installed
   1. Now that we hopefully know that one version of the tools generally works with CentOS7 (or you've discovered the minor quirks), work with the multiple different versions of this tool that we have installed and/or have module versions for.  Combine this with the vendor information about CentOS7/RHEL7 support, and determine which of the versions that we have installed actually work with CentOS7 (or determine the versions that we wish to choose to support on CentOS7).  It is reasonable for us to decide not to support all versions of the software on CentOS7, but we should strive to find at least one version that works on both RHEL6 and CentOS7 (to help provide a smoother user transition from RHEL6 to CentOS7).
   2. For versions that we find don't work on CentOS7, or that we decide that we will not support on CentOS7, mark them appropriately in the ADI modulefile, so that on CentOS7, "module avail <tool>" will only list those versions that we want people to have access to on CentOS7.

### ADI-written Applications

How to appropriately test ADI-written applications on a new Operating System probably differs, based upon what type of application it is, and what language it is written in.  Fortunately, if we've written the code, we know what it is supposed to do, and it is probably relatively easy to test it somewhat extensively on the new OS.

- Some ADI-written applications are built within a commercial tool, such as an application written in Cadence Skill, or Matlab M-code.  Such ADI code must be tested within the vendor tool, and thus depends upon the vendor application working in the OS.
- Some ADI-written applications are written as shell scripts.  Shell scripting languages are generally consistent from one OS to another, but we've seen in the past that things may change subtly.  Probably some rather extensive testing would be appropriate.
- Some ADI-written applications have graphical, GUI components, thus relying upon some GUI libraries.  It is not unusual for such a library to need to be explicitly installed on the new OS.  Probably some rather extensive testing would be appropriate.
- Some ADI-written applications are written in compiled languages, such as C/C++.  These quite likely depend upon shared libraries being installed on OS.  Probably some rather extensive testing would be appropriate.

### Making Modules OS version aware

The variable that modules sets is OSREV.  You should use a block of code like this to detect various versions of RHEL/Centos.

```
if [ "$MTYPE" = "linux" ]; then    case "${OSREV}" in        5)            CURRENT="current-rhel5"        ;;        6)            CURRENT="current-rhel6"        ;;        7)            CURRENT="current-rhel7"        ;;    esacfi
```

NOTE: Additional variables available in module are documented under - **man modulescripts**

**Excerpt -**

```bash
ADI module variables
       There are many provided variables to module writers so that they have information that is garnered once, and will be available to all module scripts.  Do  not  use
       equivalent unix commands becuase it will prevent some functionality between platforms from working.

       $1, MODULE_VERSION
              Every script is handed the version number as the $1 argument.  So at the
              top of a module script, there would be something like:
                   <MODULE_NAME>_VERSION=$1

              Alternatively  the generic MODULE_VERSION variable can be used.  This version number can be used to change paths to find things, or can be used for whatever
              else it might be needed for.

       HOSTTYPE
              The specific type of hardware the script is being run on.
                   value               definition
                   =====               ==========
                   iX86linux      Intel architecture
                   ia64linux      Intel architecture 64 bit linux
                   x86_64linux    AMD 64 bit linux with 32 bit compatibility
                   sun4           SunOS 4.1.[34]
                   aushp          Auspex version of the Solaris operating system
                   sun4os5        Solaris 5.[6,7,8,9,10]
                   i86os5         Solaris Intel version of 5.[8,10]
                   unknown        as yet undefined HOSTTYPE

       MTYPE  The general OS type that the script is being run on.
                   value               definition
                   =====               ==========
                   linux          any linux platform
                   sun4os4        SunOS pre-Solaris (4.1.3, 4.1.4, etc)
                   sun4sol        Any Solaris
                   i86sol2        Any iX86 version of Solaris
                   unknown        as yet undefined MTYPE

       OSREV  The specific version of the OS that the script is being run on.
                   value               definition
                   =====               ==========
                   4.1.4          SunOS 4.1.4
                   5.8            Solaris 5.8
                   5.10           Solaris 5.10
                   3              Redhat Enterprise 3
                   4              Redhat Enterprise 4
                   FC3            Fedora Core 3
                   FC4            Fedora Core 4

       UNAME_M
              The machine hardware name as returned by the uname -m command.
                   value               definition
                   =====               ==========
                   sun4u          Current Solaris hardware platforms
                   i686           Intel 32 bit architecture
                   x86_64         AMD 64 bit architecture

       KERNEL_BITS
                   value               definition
                   =====               ==========
                   32             A 32 bit addressed system
                   64             A 64 bit addressed system
```
