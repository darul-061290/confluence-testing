# [svn] xtensa tools

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011361">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011361</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011361</td></tr><tr><th>Sys ID</th><td>bfec18cb93719e14f669377efaba1049</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>ENG IS End User Self-Help</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-11-25T00:00:00</td></tr><tr><th>Valid to</th><td>2025-11-15T00:00:00</td></tr><tr><th>Author</th><td>Pragul Rajendran</td></tr><tr><th>Views / uses</th><td>0.0 / 5.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, ENG IS End User Self-Help, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

xtensa tools

From Jason:

For the Linux VMs everything is preinstalled (though the core configuration will need to be updated to the most recent version). For Windows you just need to run the Tensilica Tools installer and then add the core configuration. I can walk you through that. There is some brief documentation for the 1472, but the full hardware user guide still needs to be done. Merlin will be similar, but with a newer version of the tools, and the Merlin core instead of Minnowmatic. I can provide the installer and core config, let me get them set up in a share someplace.

License server for Tensilica Tools: [5151@adslicsrv2.adsdesign.analog.com](mailto:5151@adslicsrv2.adsdesign.analog.com)

Questions on licensing:  [BADHRI.UPPILIAPPAN@ANALOG.COM](mailto:BADHRI.UPPILIAPPAN@ANALOG.COM)

SW\_SHARE holds the installer and Merlin Noties

- \\[nsx-nas.spd.analog.com](http://nsx-nas.spd.analog.com/)
- Xtensa-8.0.11 is the version to install  
  - NOTE: The .exe for Xtensa is over 1GB and appears to have trouble installing from the network.  
    - **Work Around: Copy the .exe file to your machine and then install.**
  - merlinE\_notie\_win32.tgz

Xtensa Small Icons on High DPI Screens Fix:

- Open properties by right-clicking on .EXE for *RUN Xplorer X.X.X.X*
- Select “Change high DPI settings”
- On next dialog screen select “Override high DPI scaling behavior” for “System"

To install a new configuration

- File
- New
- Xtensa Config
- "Install a New Build" from a downloaded build
- Finish
More details: https://analog.atlassian.net/wiki/display/CSE/xtensa+tools
