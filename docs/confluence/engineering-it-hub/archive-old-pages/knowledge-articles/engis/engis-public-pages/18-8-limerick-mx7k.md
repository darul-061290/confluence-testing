# 18/8 Limerick Mx7k VDI downtime plan

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337021080/18+8+Limerick+Mx7k+VDI+downtime+plan](18-8-limerick-mx7k.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1908178941 |
| Space | ENGIS |
| Created | 2026-08-07T05:19:35.441-04:00 |
| Created by | Kevin Shyne |
| Last updated | 2026-08-10T09:44:30.667-04:00 |
| Last updated by | Venkat Avvari |
| Version | 7 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

Limerick M7K 1 & 2 Chassis MX9116n Fabric Engine Firmware Upgrade

[limkmx7k01-fe1](https://10.132.40.75/core/console/console.html#/core/device/device/device_portal?id=14121) 10.132.40.65 3M5PWM3 limkmx7k01

1. Build new CFL’s and add to RS
2. Need to close effected servers in RS.
3. Inform RAB users about maintenance.
4. After closing servers can do bonding.
5. Recheck ESXI hosts network connection pointed to NIC 2.
6. Remove network cables and reset switch.
7. After switch comes up upgrade firmware.
8. Connect network cables and test the NIC 1 port in cfl’s and ESXI’s.

Note: Upgrade Switch 1 activity has been completed but both switches not communications due to firmware mismatch. So, need to do for switch 2 also.

[limkmx7k02-fe1](https://10.132.40.75/core/console/console.html#/core/device/device/device_portal?id=12479) 10.132.40.66 2M5PWM3 limkmx7k02

After Switch one stable need to do for switch two also

1. Change ESXI hosts network connection to NIC 1.
2. Remove network cables and reset switch.
3. After switch comes up upgrade firmware.
4. Connect network cables and test the NIC 2 port in cfls and ESXI’s.

**Planned Downtime Tuesday August 18th**, and communication emails will be sent to users from next Tuesday.

In Vcenter DRS need to set to manual to finalize the effected VDI's

- Collected the List on 10/08/2026

Need to decide a site wide communication or targeted communication. Preferred targeted users' communication.

- Targeted user's communication – Preparing Draft

Change ESXI hosts network connection to NIC 1.

Reset the switch and upgrade firmware.
