# Shared Filer standards

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337020443/Shared+Filer+standards](shared-filer-stand.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 834802050 |
| Space | ENGIS |
| Created | 2023-08-08T10:23:47.119-04:00 |
| Created by | Unknown User (mbauldry) |
| Last updated | 2023-08-08T11:53:10.172-04:00 |
| Last updated by | Unknown User (mbauldry) |
| Version | 8 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

Standard conventions for managing NetApp storage

## Naming Standards

<span id="catagory"></span><span id="standard"></span><span id="example"></span>

| Catagory | Standard | example |
| --- | --- | --- |
| Cluster name | <site prefix>ntapclst for primary  <site prefix>buntapclst for backup | csntapclst  ashbuntapclst |
| Node name | <site prefix>ntap<number of ha pair><member of pair> | ashntap1a  ashbuntap2b |
| Service processor | <nodename>-sp | ashntap1a-sp  ashbuntap1a-sp |
| Cluster switch | <site prefix>ntap-sw<number> | ashntap-sw1 |
| Vserver name | <site prefix>ntap-<protocol> | adsntap-nas (adsntap)  ashntap-san |
| lif name | <protocol/role><node identifier>  (nfs DNS entry - <site prefix>ntap) (cifs DNS - cifs)  (san DNS entry - <site prefix>ntap-san) - This is for ISCSI  management - mgmt<node> or cluster\_mgmt | san1a  nfs2b cifs3a  mgmt3b cluster\_mgmt |
| aggregate name | <type of disk><node identifier>-<disk size>  root<node identifier> | sata5b\_4tb\_1  ssd2a-1tb  root1a |
| volume name | <site identifier>\_<purpose>  NOTE: we're not renaming legacy volumes | sv\_adv1  limk\_home |
| destination volume | <same as orig>  if orig doesn't follow the standard - <source site prefix>\_<orig> | sv\_adv1 → sv\_adv1  sean → wilm\_sean |

## Snapshot standards - these are basics, and more can be used

<span id="catagory"></span><span id="snapshots"></span><span id="labels"></span>

| Catagory | snapshots | labels |
| --- | --- | --- |
| default | 14 daily, 24 hourly | daily |
| vm | 7 daily, 8 hourly during the day |  |
| nobackup/scratch | 2 daily |  |
| backup (on backup filers) | 60 daily | daily |

## Configurations

<span id="category"></span><span id="standard"></span>

| Category | Standard |  |
| --- | --- | --- |
| broadcast domain | <subnet>/<subnet mask> | 10.84.160.0/23  10.66.13.0/22 |
| ipspace | leave at default |  |
| port groups | combine minimum 2 x 10gb interfaces into single port group, and use VLAN tagging to separate traffic type. This can be expanded to as many ports as available on a node |  |
| junction path | /<volume name> |  |
| export policy | named for the purpose/security zone, use dns entries for the individual clients - exceptions for clients that might need access while dns is down |  |
| storage efficiency | thin provisioned, deduplicated - ON SSD only compressed and compacted |  |
| snapmirror | use MirrorAndVault for backups, and MirrorLatest for software distribution |  |
| Group expiration | nfs modify -vserver ashbuntap-nas -access true -cached-cred-positive-ttl 60000 -cached-cred-negative-ttl 60000  vserver services name-service cache group-membership settings  modify -vserver ashbuntap-nas  -grplist-ttl 2m |  |
| OS Standard | Keep your filer patched quarterly to the latest under the minor version. |  |
