# How can I improve VNC performance with Cadence tools over a cable modem or DSL?

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/109849909/How+can+I+improve+VNC+performance+with+Cadence+tools+over+a+cable+modem+or+DSL](how-can-i-improve.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109849909 |
| Space | EEKMS |
| Created | 2024-11-15T18:26:33.305Z |
| Created by | Sidhartha Mohanty |
| Last updated | 2024-11-15T18:29:39.547Z |
| Last updated by | Sidhartha Mohanty |
| Version | 1 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, faq-article, vpn, engineering-infrastructure, vnc-vpn, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

Yes, below is a list of suggestions that have come for a wide group of Cadence users that show ways to improve the performance of Cadence tools over a cable modem or DSL.

- Use the -noblink option (xcds50 -noblink). This speeds up VNC display tremendously. Otherwise, the blinking causes a very slow display, and a color map update approximately every second. Turning it off stops layer blinking but speeds up display quite a bit.
- For twm, turn on the Icon Manager. It nicely organizes iconified icons in a list, making them easier to locate. See the example .twmrc below:  

  ```
  +++++ ~/.twmrc +++++## $XConsortium: system.twmrc,v 1.8 91/04/23 21:10:58 gildea Exp $## Default twm configuration file; needs to be kept small to conserve string# space in systems whose compilers don't handle medium-sized strings.## Sites should tailor this file, providing any extra title buttons, menus, etc.# that may be appropriate for their environment. For example, if most of the# users were accustomed to uwm, the defaults could be set up not to decorate# any windows and to use meta-keys.#NoGrabServerRestartPreviousStateDecorateTransientsTitleFont -adobe-helvetica-bold-r-normal--*-120-*-*-*-*-*-*ResizeFont -adobe-helvetica-bold-r-normal--*-120-*-*-*-*-*-*MenuFont -adobe-helvetica-bold-r-normal--*-120-*-*-*-*-*-*IconFont -adobe-helvetica-bold-r-normal--*-100-*-*-*-*-*-*IconManagerFont -adobe-helvetica-bold-r-normal--*-100-*-*-*BorderWidth 4RandomPlacementShowIconManagerColor{ BorderColor slategrey DefaultBackground maroon DefaultForeground gray85 TitleBackground maroon TitleForeground gray85 MenuBackground maroon MenuForeground gray85 MenuTitleBackground gray70 MenuTitleForeground maroon IconBackground maroon IconForeground gray85 IconBorderColor gray85 IconManagerBackground maroon IconManagerForeground gray85}Cursors{Titlehand2 Frame fleur Icon top_left_arrow IconMgr top_left_arrow Move fleur Resize fleur Menu sb_left_arrow Button hand2 Wait watch Select dot Destroy pirate}## Define some useful functions for motion-based actions.#MoveDelta 3Function move-or-lower { f.move f.deltastop f.lower }Function move-or-raise { f.move f.deltastop f.raise }Function move-or-iconify { f.move f.deltastop f.iconify }## Set some useful bindings. Sort of uwm-ish, sort of simple-button-ish#Button1 = : root : f.menu defopsButton1 = : frame : f.resizeButton3 = : root : f.menu RootMenuButton1 = m : window|icon : f.function move-or-lowerButton2 = m : window|icon : f.iconifyButton3 = m : window|icon : f.function move-or-raiseButton1 = : title : f.function move-or-raiseButton2 = : title|frame : f.raiselowerButton3 = : title|frame : f.menu WindowMenuButton1 = : icon : f.function move-or-iconifyButton2 = : icon : f.iconifyButton1 = : iconmgr : f.iconifyButton2 = : iconmgr : f.iconify## And a menus with the usual things#menu defops{Twmf.titleIconifyf.iconifyResizef.resizeMovef.moveRaisef.raiseLowerf.lower"f.nopFocusf.focusUnfocusf.unfocusShow Iconmgrf.showiconmgrHide Iconmgrf.hideiconmgr"f.nopKillf.destroyDeletef.delete"f.nopRestartf.restartExitf.quit}menu accMenu{ Accessoriesf.title Calculatorf.exec xcalc -geometry 184x216-90-220 -stip & Calc Toolf.exec calctool & Calendar Mgr f.exec cm -Wp 464 200 -Ws 593 461 -WP 1085 3 +Wi & Clipboardf.exec xclipboard -geometry 572x200-10+10 Clock f.exec xclock -geometry 115x100-10-10 -update 1 & Filemanagerf.exec filemgr Loadf.exec $OPENWINHOME/bin/xview/perfmeter -geometry 120x100-5-140 & Scrap f.exec xedit -n Scrap -geometry 700x300-30-150 ~/.scrap & Xmagf.exec xmag & Xmanf.exec xman & Spider f.exec spider & Xminesweep f.exec xminesweep &}menu gameMenu{ Games f.title X Minesweep f.exec xminesweep Kitten f.exec kitten Spider f.exec spider Tetris f.exec tetris}menu rloginMenu{ Remote Loginf.title Cadence f.exec xrlogin cadence Cds10421 f.exec xrlogin cds10421 }menu netMenu{ Network Utilsf.title Netscape f.exec netscape &}# Root Menu DescriptionMenu RootMenu{ Root Menuf.title Lock Screenf.exec xlock -mode random New Windowf.exec xterm -geometry 80x25-10-10 -font fixed -sl 2000 -rw -name `hostname` -sb -cc 33:48,45-47:48,36:48,126:48 & Local Windowf.exec xterm -geometry 80x30-5 -rw -sl 2000 -T local -n local -bw 2 & Wide Windowf.exec xterm -geometry 140x25-100-10 -sl 2000 -rw -name `hostname` -sb & Pine, Mailf.exec xterm -geometry 80x40+5+10 -T Pine -rw -bw 2 -cc 33:48,45-47:48,36:48,58:48,126:48 -e pine -f aaa & X-Emacs f.exec xemacs & Big Windowf.exec xterm -geometry 108x45 -sl 2000 -sb -rw & Print Screenf.exec xcam -ps -arot -scale 7 8 -delay 2 -stdout | lpr & Accessoriesf.menu accMenu Games f.menu gameMenu Remote loginf.menu rloginMenu Network Utilsf.menu netMenu Refreshf.refresh Restart...f.restart}menu WindowMenu{Iconify f.iconifyTop f.raiseLower f.lowerMove f.moveClose f.deleteKill f.destroy}+++++++++++++++++++++++++++++++++++++++++++++++++++++++
  ```
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1352544"></span>

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* On this pageRelated articles OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter > Label to add additional labels.    *[contentbylabel macro removed in this copy — resolves against the new space]* |
