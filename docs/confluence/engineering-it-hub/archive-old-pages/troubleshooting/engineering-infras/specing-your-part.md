# Specing your part beyond process temperature range

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109840496/Specing+your+part+beyond+process+temperature+range](specing-your-part.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109840496 |
| Space | EEKMS |
| Created | 2019-08-15T08:04:11.300Z |
| Created by | Colm Odoherty |
| Last updated | 2025-02-18T10:59:24.992Z |
| Last updated by | Former user (Deleted) |
| Version | 10 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, infrastructure, troubleshooting-article, engineering-infrastructure, spyglass, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

We often get requests for assistance to support design corners outside of a process range. Lets look at the example of a marketing desire for a low (-55C) temperature corner on part being developed on TSMC 180nm ULL process.

# Solution

To resolve this issue, do the following:

1. Identify the device model spec and the temperature range.  
   For example, [CDC4714A](http://www.tipd.analog.com/cgi-bin/ADLIB/display.x?adlib&CDC4714) shows a range of -40 to 125.
2. Extending the temp range of process device models will require significant work, there are 2 options for this (from Carolyn Yao in characterisation team):
   1. The faster and lower dollar cost way is to convince TSMC to re-characterize relevant devices at -55C. Faster because TSMC already has “golden” testchip wafers. TSMC are unlikely to agree to do the work though as it would require significant engineering effort on a process that is very old. Discuss this request with external foundry team (e.g. Shay Whiston). As a starting point, TSMC would most definitely ask you to provide a list of specific devices used.
   2. The second option is for ADI to do the device model validation at -55C. The characterisation team (e.g. Carolyn Yao) would be the one doing the work. The first thing they would need to see is also a list of devices used on the product. Then they can provide an estimate of testchip layout time and resources (they would need a layout engineer to help with layout), cost of running testchip (your P/L would need to pay for it), and characterization time (it would vary significantly depending on your device list). You would be looking at one to two years of engineering time.
   3. Once the device models have been provided, then you would need to get characterisation of all IP (e.g. standard cells, memories, NVM, etc.). Engineering Enablement Cell library team can help with standard cell characterisations but we currently dont have ability to characterise memories. Very often our memory vendors on older processes (e.g. ARM) are not interested in providing additional corners or any enhancements to their IPs.
3. An alternative method to extending the process to the new temperature range is to do a product specific qualification at the extended range. This allows you to design at the current process temperature range (so no device model extension and no IP characterisation) but incurs some risk that the part may not meet the desired specs at the extended temperature. There is a spec describing this here: <http://www.tipd.analog.com/cgi-bin/ADLIB/display.x?adlib&ADI1004>. These are classified as enhanced products and usually target Mil/Aero industries. There are restrictions on fabrication in China, packing, assembly/fabrication sites, etc.
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1398778"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
