# KDE/ETX Display Issues

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="kde-etx-display-is.md">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337019039/KDE+ETX+Display+Issues</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1536566547</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2025-09-23T02:30:56.963-04:00</td></tr><tr><th>Created by</th><td>Sajan Varier</td></tr><tr><th>Last updated</th><td>2025-12-16T08:59:12.098-05:00</td></tr><tr><th>Last updated by</th><td>Sajan Varier</td></tr><tr><th>Version</th><td>18</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

This page is to track various issues reported by different engineers , look for common patterns and explore solutions

Major problem areas based on various issues reported.

<span id="sl"></span><span id="problem-area"></span><span id="typical-issues"></span><span id="fix-work-arounds"></span>

<table class="wrapped relative-table" style="width: 78.4495%;"><colgroup><col style="width: 7.2559%;"/><col style="width: 30.4748%;"/><col style="width: 27.0282%;"/><col style="width: 49.6122%;"/></colgroup><tbody><tr><td>SL</td><td>Problem Area</td><td><p>Typical Issues</p></td><td>Fix / work arounds</td></tr><tr><td><div class="content-wrapper"><p><br/></p></div></td><td>ETX Setting</td><td><ul><li>Display scaling</li><li>Docking/ multi-monitor switching</li></ul></td><td><div class="content-wrapper"><ul><li>Scaling : Check option is set to native</li></ul><p>Advanced ETX Settings → Window Mode → Window options → Default to  Native<br/>This has helped to solve some of issues reported</p><ul><li>Dock/Undock with multi-monitor enabled  : Dock/Undock changes an active windows environment from multi to single monitor , this is a limitation and hence all issues need not get fixed.</li></ul><p><br/></p></div></td></tr><tr><td>2</td><td>KDE Window Manager</td><td><p>various issues related font , taskbar, mouse pointer etc.</p><p>Mostly caused by legacy settings in home dir carried over from C7 </p></td><td><p><u>KDE Clean up</u></p><p>Large  number of issues are caused by various dot files in the home directory from pre-RedHat 8 period and does not work well with new OD &amp; KDE version. Resetting entire setting should address most of the issue.</p><p>To do this, go to  <a href="https://ashavaapi.engsvc.analog.com:5000/">https://ashavaapi.engsvc.analog.com:5000/</a> after terminating all active ETX sessions and click on Fix KDE Grey screen option</p><p><br/><em>Caveat : the KDE settings will default to basic , any customizations done will have to be redone. The dot files are backed up and location will be shown when running the tool in case it need to be reverted</em>.</p><p><em>Virtuoso specific issues will have to be tested after the change , if it has helped</em></p></td></tr><tr><td>3</td><td>Cadence Tool </td><td>Focusing  issues<br/>3,9,14,16</td><td><p>Follow below steps on KDE settings</p><ol><li>settings --&gt; system Setting --&gt; Windows Management --&gt; Focus --&gt; Focus stealing preventions (None)</li><li>settings --&gt; system Setting --&gt; Windows Management --&gt; Window Rules --&gt; Import --&gt; /cad/adi/etc/kde/focus_stealing-disable.kwinrule</li></ol><p>This has to be done by individuals facing the issue.</p></td></tr></tbody></table>

**User Reported issues**  
(From RedHat Windows Manager Issues *(source page: RedHat Windows Manager Issues)* , and other chat/emails)

1. Display Scaling
   - #1, 10 in RedHat Windows Manager Issues *(source page: RedHat Windows Manager Issues)*
2. KDE Windows manager issues potentially caused by old settings
   - #5, 6, 8, 11,
   - menu / taskbar / border missing issues
3. Focusing issues
   - #3,9,14,16 in RedHat Windows Manager Issues *(source page: RedHat Windows Manager Issues)*
4. Others / TBD
   - #13 : may not have a fix, noticed delays proportional to number of workspaces.
   - #14
   - slow response while switching desktops/ graphics response (to be checked with network performance)
