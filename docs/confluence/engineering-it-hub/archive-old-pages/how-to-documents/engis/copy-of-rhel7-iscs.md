# Copy of RHEL7 iscsi Multipath Setup

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="copy-of-rhel7-iscs.md">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337025664/Copy+of+RHEL7+iscsi+Multipath+Setup</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1714631264</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2026-02-23T11:07:23.536-05:00</td></tr><tr><th>Created by</th><td>Bob Lansley</td></tr><tr><th>Last updated</th><td>2026-02-23T11:07:54.213-05:00</td></tr><tr><th>Last updated by</th><td>Bob Lansley</td></tr><tr><th>Version</th><td>1</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

#### Quick Links

  [![Printer-friendly version](https://cad.analog.com/sites/all/modules/print/icons/print_icon.png "Printer-friendly version") Printer-friendly version](https://cad.analog.com/print/rhel7-iscsi-multipath-setup "Display a printer-friendly version of this page.")     [![Send by email](https://cad.analog.com/sites/all/modules/print/print_mail/icons/mail_icon.png "Send by email") Send by email](https://cad.analog.com/printmail/rhel7-iscsi-multipath-setup "Send this page by email.")     [![PDF version](https://cad.analog.com/sites/all/modules/print/print_pdf/icons/pdf_icon.png "PDF version") PDF version](https://cad.analog.com/printpdf/rhel7-iscsi-multipath-setup "Display a PDF version of this page.")  

About This Page

 **Author:** 

[Robert Maracle](https://confluence.analog.com/users/robert+maracle "View user profile.")

 **Last Updated:** 

23 Jun 2023 - 8:52pm

 **Page editing privileges:** 

N/A

 **Page visibility:** 

Public

 **Reads:** 

1,429

 **Tags:** 

[ADVantage and Perforce](https://confluence.analog.com/tags/user+utilities+and+tools/advantage+and+perforce)  ,  [RHEL 7 Dcoumentation](https://confluence.analog.com/tags/os+support/rhel+7+dcoumentation)

RHEL7 iscsi Multipath Setup

#### *Note: This document does not cover the creation of an iscsi target on a filer.*

For target setup on the filer, please refer to  [Netapp iscsi Setup](https://cad.analog.com/netapp-iscsi-setup "Netapp iscsi Setup")

For RHEL6, please see:  [RHEL6 iscsi and Multipath Setup](https://cad.analog.com/rhel6-iscsi-multipath-setup "RHEL6 iscsi multipath setup")

## Before you begin

**A netapp admin will need to setup the filer for ISCSI. If this is not you, then ask a filer admin to help out (Hint: use the change management Jira page to make a request!). make sure the filer admin provides you the LUN-ID that corresponds to each mount point you've requested. You'll need this info later on in this document**

**If you are a filer admin, then after getting an iscsi target setup using the  [Netapp iscsi Setup](https://cad.analog.com/netapp-iscsi-setup "Netapp iscsi Setup")  document, perform the following to setup iscsi initiator on RHEL7.**

**You WILL need the RHEL7 client's iscsi initiator name to finish off the target setup (add the initiator name to an Initiator Group on the netapp).**

## Setting up iscsi

### make sure iscsi packages are installed:

`yum install iscsi-initiator-utils`

### iscsi Config

##### Install tuning software and apply profile

`rpm -ivh /cad/adi/admin/netapp/iSCSI/netapp_linux_unified_host_utilities-7-1.x86_64.rpm`

`tuned-adm profile virtual-guest`

##### install rescan\_scsi\_bus script

`yum install sg3_utils`

##### Edit /etc/iscsi/initiatorname.iscsi - change the initiator name to include the FQDN instead of the random string

```
InitiatorName=iqn.1994-05.com.redhat:<HOSTNAME>
```

Where hostname is the FQDN of your host

##### Edit /etc/iscsi/iscsid.conf

Uncomment the following lines:

```
node.session.auth.authmethod = CHAP
discovery.sendtargets.auth.authmethod = CHAP
```

Set the auth.usernames and auth.password lines to the inbound username and password on the filer, and the auth.username\_in and auth.password\_in lines to the outbouund username and password on the filer - Refer to the  [Netapp iscsi setup](https://cad.analog.com/netapp-iscsi-setup)  document for instruction. NOTE - the line pairs are mixed

```
node.session.auth.username = <username>
node.session.auth.password = <password>
node.session.auth.username_in = <out username>
node.session.auth.password_in = <out password>

discovery.sendtargets.auth.username = <username>discovery.sendtargets.auth.password = <password>
discovery.sendtargets.auth.username_in = <out username>
discovery.sendtargets.auth.password_in = <out password>
```

Set the timeout value for multipath

```
node.session.timeo.replacement_timeout = 5
```

Restart the iscsi service

`systemctl restart iscsid`

`systemctl restart iscsi`

You'll need to know the IP address of one of the ISCSI LIFs on the filer. This can be done by logging into the local filer, and running the following command:

`network interface show -vserver sjntap-san`

Look for the Logical Interface with a name that fits this pattern: "san-lifxxx-xx". There should be more than one, it doesn't matter which one you use, just pick one.

Here is an example output of running that command:

```

csntapclst::> network interface show -vserver *-san
            Logical    Status     Network            Current       Current Is
Vserver     Interface  Admin/Oper Address/Mask       Node          Port    Home
----------- ---------- ---------- ------------------ ------------- ------- ----
csntap-san
            san-lif65-2a up/up    10.76.65.75/24     csntap2a      a0a-65  true
            san-lif65-2b up/up    10.76.65.76/24     csntap2b      a0a-65  true
2 entries were displayed.
```

At this point, if you already have a session running with issues, logout from iscsiadm to clear the problem

`# iscsiadm -m node -T iqn.1992-08.com.netapp:sjntap-san.adsiv.analog.com --logout`

NOTE: If you have not yet completed the iSCSI setup on the filer, go  [complete](https://cad.analog.com/netapp-iscsi-setup#Define_the_iscsi_initiator_name)  it before continuing.

Query the filer for available disks

`# iscsiadm -m discovery -t sendtargets -p <IP of the san-lif you just retreived from the filer>`

*NOTE: If you have setup 2 or more LIFs on a filer for iscsi redundancy/multipath, you only need to query one IP with the command above. All available targets will be returned*

notate the iqn(s) that returned for example: iqn.1992-08.com.netapp:sjntap-san.adsiv.analog.com   
(more than one result with the same target name indicates multipath availability)

Login to the storage node, using the iqn from the previous step

`# iscsiadm -m node -T iqn.1992-08.com.netapp:sjntap-san.adsiv.analog.com --login`

`/usr/bin/rescan-scsi-bus.sh`

you can see that new scsi devices have been attached by:

`fdisk -l`

`or`

`grep "Attached SCSI" /var/log/messages`

if there is redundant pathing to the same device, it will show up as discrete scsi devices, like /dev/sdb, and /dev/sdc. Do not use these devices. we will setup multipathing to provide a single fault tolerant device instead.

## Setting up Multipath

### make sure device-mapper-multipath package is installed

`yum install device-mapper-multipath`

### Multipath Config

There are three things that need to happen to get multipath working

• the configuration file needs to be created: /etc/multipath.conf   
• the dm\_multipath kernel module needs to be loaded   
• the multipathd service needs to be started

All of these things can be done with a single command:

`mpathconf --enable --with_multipathd y`

option meaning:   
"--enable" enable creates the config file, loads kernel module   
"--with\_multipathd y" starts the multipathd service

*Note: For   **RHEL7**   , "user\_friendly\_names" should not be used for Multipath devices, due to and issue with the device mapper losing track of which friendly name belongs to which device.*

Now reload the multipath service to make use of the new configuration:

`systemctl reload multipathd.service`

to make this persistent across reboots, the multipathd, iscsi, and iscsid services should be chkconfig'd on (RHEL6), or enabled (RHEL7), and you can put a line in /etc/fstab to mount at boot. Make sure to use the '\_netdev' mount option in fstab.

**RHEL7**

`systemctl enable iscsi`

`systemctl enable multipathd`

`systemctl enable remote-fs.target`

### Partition and formatting

*NOTE: only format the devices with a new filesystem if they do not contain any data (which a brand new iscsi disk should not)!*

Now you need to make your new multipath device usable by putting a filesystem on it. We'll use XFS to take advantage of features like the ability to grow the filesystem while online, and other large scale performance benefits.

You should have one or more new mapper devices in `/dev/mapper/` . They'll look like long alpha-numeric strings.

You can format the new disks with a command similar to the one below:

`multipath -ll
  
mkfs.xfs /dev/mapper/<long string from output above>`

The command above will partition, adn format the new device to XFS.

### Mount the storage at boot

Now we need to make some entries to `/etc/fstab` . Before we do that, we should make an attempt to keep all the different layers straight. This way we know that we are mounting each LUN at the correct mount point Here is a brief description of the layers:

1. ISCSI LUN-ID

1. This is a numeric value that was assigned when the ISCSI storage was provisioned on the filer.
2. Example: LUN0, or LUN1
3. referred to as "LUN"

2. Linux device

1. This is the linux device path that corresponds to a block device
2. Example: /dev/sdb, or /dev/sdc
3. Referred to as "device"
4. Depending on how many ISCSI data LIFs are exporting the LUN, you should have at least 2 IP addresses that can be used to access each LUN. These are the redundant "paths" that multipath uses.

1. For each LUN, you will have as many Linux devices as you have paths to that device

3. WWID

1. This is the Wolrd Wide ID of the ISCSI target, which is a long alpha-numeric string
2. Example: 3600a098038304377513f4b6e32797078
3. referred to as "WWID"
4. There will be only 1 WWID for each LUN
5. Each WWID will consist of at least 2 devices

4. Mount point

1. The filsystem mount point
2. Example: /perforce, or /journal
3. referred to as "Mount Point"

Lets figure out which LUN correcponds to which Device, followed by which WWID, and finally assign it to a mount point.

run the command `multipath -ll` to display all the needed information (except for the mount point, because you should already know which LUN corresponds to which mount point)

example output:

```

3600a098038304377513f4b6e32797078 dm-6 NETAPP  ,LUN C-Mode      
size=10G features='4 queue_if_no_path pg_init_retries 50 retain_attached_hw_handle' hwhandler='1 alua' wp=rw
|-+- policy='service-time 0' prio=50 status=active
| `- 5:0:0:1 sdd 8:48 active ready running
`-+- policy='service-time 0' prio=10 status=enabled
  `- 6:0:0:1 sde 8:64 active ready running
3600a098038304377513f4b6e32797077 dm-5 NETAPP  ,LUN C-Mode      
size=200G features='4 queue_if_no_path pg_init_retries 50 retain_attached_hw_handle' hwhandler='1 alua' wp=rw
|-+- policy='service-time 0' prio=50 status=active
| `- 5:0:0:0 sdb 8:16 active ready running
`-+- policy='service-time 0' prio=10 status=enabled
  `- 6:0:0:0 sdc 8:32 active ready running
```

In the example above, we can see two WWIDs, "3600a098038304377513f4b6e32797078", and "3600a098038304377513f4b6e32797077", each having two devices.

The device line also includes the LUN. Lets look at the first device line to decipher it:

```
...
| `- 5:0:0:1 sdd 8:48 active ready running
...
```

In this line, the "1" in "5:0:0:1" is the LUN, and "sdd" is the device, corresponding to "/dev/sdd"

Let's edit /etc/fstab, and add the necessary lines to mount the devices at boot, and some comments to avoid confusion later:

Add the following lines, substituting your own data where appropriate:

```

# Mount Point=/perforce; LUN=0; Devices=/dev/sdb, /dev/sdc; WWID=3600a098038304377513f4b6e32797077
/dev/mapper/3600a098038304377513f4b6e32797077   /perforce           xfs _netdev     0 0 
# Mount Point=/journal; LUN=1; Devices=/dev/sdd, /dev/sde; WWID=3600a098038304377513f4b6e32797078
/dev/mapper/3600a098038304377513f4b6e32797078   /journal            xfs _netdev     0 0
```

At this point you'll need to create the necessary mount points, and set the correct permissions. you can do that with commands like the following:

`mkdir /perforce`

`mkdir /journal`

`chown perforce:perforce /perforce`

`chown perforce:perforce /journal`

Now you should be able to `mount /perforce` and `mount /journal`

Fianlly, you'll need to set permissions. In this perforce example, we'll set ownership to "perforce:perforce"

`chown perforce:perforce /perforce; chown perforce:perforce /journal`

### Growing an existing mount

First, determinte which device needs additional space using "df" and "multipath". Then have the storage team grow the volume and lun as needed. Rescan the iscsi connection to see the new size, and force multipath to acknowledge the new area using the ID from the df. Finally, grow the partition on disk. See example below.

df -h   
multipath -ll   
iscsiadm -m node -R --targetname iqn.1992-08.com.netapp:adblntap-san1.adbldesign.analog.com   
multipathd -d resize map 3600a09803830345333244d6a684f7578    
 xfs\_growfs -d /dev/mapper/3600a09803830345333244d6a684f7578

### Troubleshooting

The following commands are useful when troubleshooting issues related to iscsi storage from the Linux client.

Multipath will show significant problems:

```
# multipath -ll3600a098038303341653f4b7a4a743436 dm-5 NETAPP ,LUN C-Mode size=20G features='4 queue_if_no_path pg_init_retries 50 retain_attached_hw_handle' hwhandler='1 alua' wp=rw|-+- policy='service-time 0' prio=0 status=enabled| `- 3:0:0:0 sdb 8:16 failed faulty running`-+- policy='service-time 0' prio=0 status=enabled `- 4:0:0:0 sdc 8:32 failed faulty running
```

Identify all available iSCSI sessions

```
# iscsiadm -m session -o showtcp: [1] 10.36.57.199:3260,1030 iqn.1992-08.com.netapp:newbntap-san.ace.analog.com (non-flash)tcp: [2] 10.36.57.200:3260,1031 iqn.1992-08.com.netapp:newbntap-san.ace.analog.com (non-flash)
```

The session number (in the square parenthesis) can be used for status checks on a specific session (-r)

In this example the tell tale signs of trouble are  ***iSCSI Connection State***  in the Interface section

```
# iscsiadm -m session -P 3 -r 1iSCSI Transport Class version 2.0-870version 6.2.0.874-2Target: iqn.1992-08.com.netapp:newbntap-san.ace.analog.com (non-flash) Current Portal: 10.36.57.199:3260,1030 Persistent Portal: 10.36.57.199:3260,1030 ********** Interface: ********** Iface Name: default Iface Transport: tcp Iface Initiatorname: iqn.1994-05.com.redhat:newbiscsi.ace.analog.com Iface IPaddress: <empty> Iface HWaddress: <empty> Iface Netdev: <empty> SID: 1 iSCSI Connection State: TRANSPORT WAIT iSCSI Session State: FREE Internal iscsid Session State: REOPENand Attached scsi disk sdX State in the Attached SCSI devices section: ************************ Attached SCSI devices: ************************ Host Number: 3 State: running scsi3 Channel 00 Id 0 Lun: 0 Attached scsi disk sdb State: transport-offline
```

If the client loses the mount points, and cannot see the disks, try the following command on the associated filer.

```
lun show -fields state
```

If the state is anything other than online, a member of the storage team must diagnose the issue, and then run:

```
lun modify -vserver  -path  -state online
```

### Final notes

Puppet may turn off the iscsi service, and will fail system boot if you're mounting the iscsi device via fstab. if this happens, you'll have to drop to a repair shell, remount the root filesystem in readwrite mode (mount -o remount,rw /), and comment out the iscsi mount line in /etc/fstab, then reboot. You can chkconfig iscsi on again, uncomment your fstab mount line, and reboot to get things working again. Although, you probably want to solve the puppet issue first.

Page editing privileges: [CAD - Global](https://cad.analog.com/cad-global) 

### OS Support:

- [RHEL 7 Dcoumentation](https://confluence.analog.com/tags/os+support/rhel+7+dcoumentation)

### User Utilities and Tools:

- [ADVantage and Perforce](https://confluence.analog.com/tags/user+utilities+and+tools/advantage+and+perforce)
