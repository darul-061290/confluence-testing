# SCCS

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109847602/SCCS</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109847602</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-05-08T12:25:22.372Z</td></tr><tr><th>Created by</th><td>Poornauday Gurijala</td></tr><tr><th>Last updated</th><td>2026-05-30T13:10:26.839Z</td></tr><tr><th>Last updated by</th><td>Nivaldo Junior</td></tr><tr><th>Version</th><td>4</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, informational-article, infrastructure, engineering-infrastructure, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Introduction

SCCS is a UNIX utility which allows you to control source code files, for complete information on SCCS see the UNIX man page or a good UNIX book. This FAQ contains a few of the basic commands that you will need to use SCCS. At the end of the FAQ are some extra hints to make using SCCS easier.   
**WARNING**: SCCS uses a system of check-ins and check-outs to control who can edit a file, along with the normal UNIX permissions system. This is important to remember. You can always circumvent SCCS by manually changing permissions of files, RESIST THE TEMPTATION.   
**TUTORIAL**: The following sections describe the basic commands you will need to use SCCS and can be used as a tutorial. Go through the sections in order.   
So, to start, create your tutorial directory:   
$> cd /tmp   
$> mkdir sccs\_tut   
$> cd sccs\_tut   
$> echo This is test file1 > file1 (Give the file read/write/execute permission for owner and group)   
$> chmod 770 file1

# "create" To put a file under SCCS control

$> ls -l   
-rwxrwx--- 1 anorkett cadsupp 30 Apr 11 13:11 file1\*

$> sccs create file1   
file1:   
No id keywords (cm7)   
1.1   
1   
No id keywords (cm7)   
$> ls -l   
-rwxrwx--- 1 anorkett cadsupp 30 Apr 11 13:11 ,file1\*   
drwxr-x--- 2 anorkett cadsupp 512 Apr 11 13:13 SCCS/   
-r--r----- 1 anorkett cadsupp 30 Apr 11 13:13 file1   
\* file1 is now under SCCS control.   
\* file1 has been made read only. This indicates that it is not checked out from SCCS and should not be edited yet.   
\* The create command makes a backup of your file in case anything goes wrong. The file will be called, filename. I have never needed to revert to this file, I usually delete it as soon as create has finished.   
\* If an SCCS directory does not already exist, then the create command will make one for you.

# "edit" To Check out a file so that you can edit it

$> sccs edit file1

1.1   
new delta 1.2   
1

$> ls -l   
-rwxrwx--- 1 anorkett cadsupp 30 Apr 11 13:11 ,file1\*   
drwxr-x--- 2 anorkett cadsupp 512 Apr 11 13:13 SCCS/   
-rw-r----- 1 anorkett cadsupp 30 Apr 11 13:13 file1

\* The permissions of file1 have changed so that the owner now has write permission. This is because the file was checked out for edit, however this is not a safe way to see whether a file is checked out or not, instead you should use the info command.

\* You can now edit the file.

$> echo This is a line I have changed since I checked the file out >> file1

# "info" To see which files are checked out

$> sccs info   
file1: being edited: 1.1 1.2 anorkett 98/04/11 11:33:45

\* The info command gives you a list of all the files that are checked out at the current time.

# "delget" To check a file in

$> sccs delget file1

comments? This was the first change I made to file1 under SCCScontrol   
No id keywords (cm7)   
2 inserted   
0 deleted   
1 unchanged   
1.2   
3   
No id keywords (cm7)

\* The delget command does two things: it puts the file into the SCCS directory, then it gets a readable copy of the file and puts it in the working directory.

\* There are two sccs commands called "delta" and "get" which check in a file and then get a readable copy respectively. The delget command is the same as doing a "delta" followed by a "get"

$> sccs info   
Nothing being edited

$> ls -l   
-rwxrwx--- 1 anorkett cadsupp 30 Apr 11 13:11 ,file1   
\*drwxr-x--- 2 anorkett cadsupp 512 Apr 11 13:15 SCCS/   
-r--r----- 1 anorkett cadsupp 90 Apr 11 13:15 file1

Try to edit the file:

$> echo bad >> file1   
file1: Permission denied

\* The file is read only, it is not checked out and should not be edited, it is important to note that it is NOT SCCS that is preventing you from editing the file, it is the UNIX permissions, this is why you shouldn't mess with the write permission on a file once it is under SCCS.

# "prs" To look at the history of the file

$> sccs prs file1

SCCS/s.file1:   
D 1.2 98/04/11 12:00:25 anorkett 2 1 00000/00000/00001   
MRs:   
**Comments**: This was the first change I made to file1 under SCCScontrol  
D 1.1 98/04/11 11:30:23 anorkett 1 0 00001/00000/00000   
MRs:   
**Comments**: Date and time created 98/04/11 11:30:23 by anorkett

\* This shows that version 1.1 of file1 was the initial file that I put under SCCScontrol. Version 1.2 is the version of the file that I edited and then checked back in to SCCS.

# "unedit" To discard the last changes and cancel a checkout

$> sccs edit file1

1.2   
new delta 1.3   
2

$> echo This data will be cancelled >> file1

$> cat file1   
This is test file1   
This is a line I have changed since I checked the file out   
This data will be cancelled

$> sccs unedit file1   
file1: removed   
1.2   
3   
No id keywords (cm7)

$> cat file1   
This is test file1   
This is a line I have changed since I checked the file out

\* file1 will be thrown away and replaced with the last file1 checked into SCCS, it will no longer be checked out for edit.

# "diffs" To see what has changed since the last checkin

$> sccs edit file1   
1.2   
new delta 1.3   
2

$> echo Changed since checkout >> file1

$> sccs diffs file1   
------- file1 -------   
2a3   
> Changed since checkout

\* This shows the differences between the last checked in version of the file and the version that you currently have checked out for edit.

# Tips for making SCCS easier to use

**Tip**: You can see the history/comments of a single version:

$> sccs prs -r1.2 file1

TIP: Make some aliases using the alias command, put them in your ~/.cshrc file

alias Create "sccs create"   
You can now put a file under SCCS control with the command:   
$> touch file2   
$> Create file2

alias Edit "sccs edit"   
You can now check a file out of SCCS with the command:   
$> Edit file2

alias Info "sccs info | grep \!\*"   
You can now check an individual file with:   
$> Info file1   
Or all files with:   
$> Info

alias Prs "sccs prs"   
You can now see the entire history for a file with:   
$> Prs file1   
Or for a version of a file with:   
$> Prs -r1.2 file1

alias Unedit "sccs unedit"   
You can now cancel a check-out with the command:   
$> Unedit file2

alias Delget "sccs delget"   
You can now check in a file with the command:   
$> Delget file2

# SCCS Keywords

When you check your file in to SCCS it scans the contents of your file for keywords. When it finds a keyword, sccs replaces it with information about the file. See the man page for sccs-get for a complete listing of keywords:   
$> man sccs-get

**Example**:

$> echo /\* %Z%%Y% %M% %R%.%L% %E% %U% TIPD \*/ >> file1

$> cat file1   
This is test file1   
This is a line I have changed since I checked the file out   
Changed since checkout   
/\* %Z%%Y% %M% %R%.%L% %E% %U% TIPD \*/

$> sccs delget file1   
comments? Added keywords   
1 inserted   
0 deleted   
2 unchanged   
1.3   
3

$> cat file1   
This is test file1   
This is a line I have changed since I checked the file out   
Changed since checkout   
/\* @(#) file1 1.3 98/04/11 15:08:28 TIPD \*/

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1178881"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3><ul><li><a href="#introduction">Introduction</a></li><li><a href="#create-to-put-a-file-under-sccs-control">"create" To put a file under SCCS control</a></li><li><a href="#edit-to-check-out-a-file-so-that-you-can-edit-it">"edit" To Check out a file so that you can edit it</a></li><li><a href="#info-to-see-which-files-are-checked-out">"info" To see which files are checked out</a></li><li><a href="#delget-to-check-a-file-in">"delget" To check a file in</a></li><li><a href="#prs-to-look-at-the-history-of-the-file">"prs" To look at the history of the file</a></li><li><a href="#unedit-to-discard-the-last-changes-and-cancel-a-checkout">"unedit" To discard the last changes and cancel a checkout</a></li><li><a href="#diffs-to-see-what-has-changed-since-the-last-checkin">"diffs" To see what has changed since the last checkin</a></li><li><a href="#tips-for-making-sccs-easier-to-use">Tips for making SCCS easier to use</a></li><li><a href="#sccs-keywords">SCCS Keywords</a></li></ul></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
