# Batch job queuing system

<details class="confluence-expand"><summary>Source metadata</summary><p local-id="2a7ad7f28372"><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109846043/Batch+job+queuing+system</a></p><span id="source-system"></span><span id="confluence"></span><table ac:local-id="ec0eb3774ce3" data-layout="align-start"><tbody><tr ac:local-id="8bceaa0dc98d"><th ac:local-id="31c6755ce7ed"><p local-id="7a20f108b6a7"><strong>Source system</strong></p></th><td ac:local-id="196cf7db67db"><p local-id="70198d77e4d0">Confluence</p></td></tr><tr ac:local-id="24fe8b1b4372"><th ac:local-id="850b31ebe70f"><p local-id="ad2fb3d3642d"><strong>Source page ID</strong></p></th><td ac:local-id="bb0ac185ffa0"><p local-id="5a02f4acf184">109846043</p></td></tr><tr ac:local-id="52f139cb0add"><th ac:local-id="184feff6a939"><p local-id="f8e712468366"><strong>Space</strong></p></th><td ac:local-id="69acf33a52db"><p local-id="a78120a9c2ce">EEKMS</p></td></tr><tr ac:local-id="02e26596a006"><th ac:local-id="fd80f52e2bae"><p local-id="90804bc28577"><strong>Created</strong></p></th><td ac:local-id="99e6a927e7a5"><p local-id="a8e3deb7a145">2024-05-08T12:25:11.768Z</p></td></tr><tr ac:local-id="23ab77b2d7c6"><th ac:local-id="88955a64fecb"><p local-id="20f413535776"><strong>Created by</strong></p></th><td ac:local-id="bdad623fed17"><p local-id="8a0f86444b37">Poornauday Gurijala</p></td></tr><tr ac:local-id="f75efb8fe1b4"><th ac:local-id="39d5d78d80f6"><p local-id="919837fa45ef"><strong>Last updated</strong></p></th><td ac:local-id="28a5f871c9eb"><p local-id="95553b9935d5">2026-05-30T13:08:11.384Z</p></td></tr><tr ac:local-id="16c18c828616"><th ac:local-id="995e0ef2aa57"><p local-id="38d844525b26"><strong>Last updated by</strong></p></th><td ac:local-id="d915f5e71e84"><p local-id="ba773726368d">Nivaldo Junior</p></td></tr><tr ac:local-id="e651585b058f"><th ac:local-id="fb8bef5e59f2"><p local-id="09e592998e2d"><strong>Version</strong></p></th><td ac:local-id="619d933857e9"><p local-id="58c49a951c3e">5</p></td></tr><tr ac:local-id="8315c4d53bea"><th ac:local-id="f325cc1c7f09"><p local-id="097332a207cf"><strong>Placed under</strong></p></th><td ac:local-id="efca0f75bd56"><p local-id="cc5788f82c3e">Engineering</p></td></tr><tr ac:local-id="6c0426709bbc"><th ac:local-id="de5b02c8394d"><p local-id="65c0912f800d"><strong>Copied at</strong></p></th><td ac:local-id="43fd130f06ca"><p local-id="a925972af33e">2026-10-07T11:43:02</p></td></tr><tr ac:local-id="528c145d3699"><th ac:local-id="067cf10b7e10"><p local-id="9856905d23a1"><strong>Labels</strong></p></th><td ac:local-id="91541fd8a431"><p local-id="aaaf7e872f99">user, faq-article, none, eekms-kb-article</p></td></tr></tbody></table><p local-id="7e0f1abe5018"><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Purpose:** Explain how to submit batch jobs, select compute-farm resources, and use configured CAD queues in RS.

**Prerequisite:** Access to an ADI Linux/Unix environment with RS commands available.

# Where can I find RS documentation?

Open a terminal and run:

```
man rs_intro
```

![image-20261223-065129.png](../../../assets/337281338/image-20261223-065129.png)

This displays the RS introductory manual if it is installed.

If the manual is unavailable, contact your CAD support team for the current documentation.

# How do I submit a job to the Compute Farm?

The original KB documents the following command:

```
bsub -m 'cf*' <batch_command>
```

Replace `<batch_command>` with the command or script you want to execute.

**Note:** Confirm that `cf*` remains a valid host-selection pattern in the current RS environment before using this example.

# What happens when many jobs are queued?

RS manages submitted jobs according to its configured scheduling policies.

Jobs may not execute strictly in submission order.

The original KB describes a fairness mechanism intended to prevent users submitting large numbers of jobs from monopolizing resources.

Actual scheduling behavior depends on the current RS configuration.

# How do I make my batch job OS-aware?

If your application requires a specific operating system, check the operating system using:

```
uname -s
```

![image-20261223-065148.png](../../../assets/337281338/image-20261223-065148.png)

For CAD applications configured through Environment Modules, load the required module before submitting the job.

Example from the original KB:

```
#!/bin/csh
module load hercules/new
hercules runset.ev
```

**Note:** The module name and application command must be validated against the current CAD environment.

The original KB states that RS can propagate loaded modules to execution hosts. This behavior also requires verification.

# How do I submit jobs to Linux machines?

The original KB documents:

```
bsub -lintel <batch_command>
```

For Linux compute-farm machines:

```
bsub -lintel -m 'cfl*' <batch_command>
```

**Important:** These are legacy RS examples, not confirmed current commands.

The original documentation states that:

- `-lintel` enables Linux host selection.
- `-m 'cfl*'` restricts host selection to Linux compute-farm machines.
- Using `-m 'cfl*'` without `-lintel` can leave a job pending.

These behaviors must be checked with CAD support before publication.

# How do I compile ADICE behavioral models?

The original procedure uses separate directories for Linux and Solaris object files.

Create the directories:

```
mkdir -p lintel sun5
```

Compile the model using the documented ADICE command:

```
xamc myModel.amc
```

The original KB states that the object file is placed in the appropriate OS-specific directory.

It also provides the following Linux batch-submission example:

```
bsub -lintel xamc mymodel.am
```

And this ADICE simulation example:

```
bsub -q adice xadice5 run.use
```

**Validation required:** Confirm the supported operating systems, `xamc` filename extension, `xadice5` availability, and `adice` queue before publishing these instructions.

# How do I use RS with licensed software?

**Step 1. Check available queues.**

Open a terminal and run:

```
bqueues
```

![image-20261223-065206.png](../../../assets/337281338/image-20261223-065206.png)

Review the available queue names.

**Step 2. Select the appropriate queue.**

The original KB uses `design_compiler` as an example.

**Step 3. Submit your job.**

Example:

```
bsub -q design_compiler dc_shell -f my_synth.scr
```

Replace the queue name, application, and script with the appropriate values for your job.

**Expected result:** If the submission is accepted, the scheduler returns a job identifier.

**Step 4. Understand license-related waiting.**

Some CAD queues use license checks before starting jobs.

If the required license is unavailable, the job may remain pending until the scheduler can start it.

Contact CAD support if a job remains pending unexpectedly.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1178293"></span>

<table ac:local-id="7270129842ba" data-layout="align-start" data-table-width="3843.7439999999997"><colgroup><col style="width: 87.0px;"/><col style="width: 242.0px;"/></colgroup><tbody><tr ac:local-id="72ef203101dd"><th ac:local-id="f488ce4a795d"><p local-id="e062f04c0042"><strong>Audience</strong></p></th><td ac:local-id="cdecbbb27701"><p local-id="0daed7899693"><ac:placeholder ac:local-id="49b3b0d59774">Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p local-id="614b150843f9"></p></td></tr><tr ac:local-id="6988022e8822"><th ac:local-id="88d7cd4466d4"><p local-id="43ceb0560957"><strong>Document Type</strong></p></th><td ac:local-id="a532a51e2e40"><p local-id="c21bd3a5c954"><ac:placeholder ac:local-id="4884c13d9d96">What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p local-id="d1ca6ee17f31"></p></td></tr><tr ac:local-id="69eaecaeb9d5"><th ac:local-id="31f77ed46df5"><p local-id="27149527b60d"><strong>Related tool or process</strong></p></th><td ac:local-id="f048c3f6d0b3"><p local-id="c50b7d6151d5"><ac:placeholder ac:local-id="d823b7413378">Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p local-id="5e6f1ef9ff5b"></p></td></tr><tr ac:local-id="0fe4b89d53ee"><th ac:local-id="e7e5b61241a7"><p local-id="035d18658833"><strong>UDE Function</strong></p></th><td ac:local-id="30d981f85809"><p local-id="7c1361bc4624"><ac:placeholder ac:local-id="3ca7c921a74d">Which UDE Functional area does this relate to?</ac:placeholder></p><p local-id="d0af65cee71d"></p></td></tr><tr ac:local-id="2b94bd38449b"><th ac:local-id="703df0efcdbc"><p local-id="da0af00fdd94"><strong>Author</strong></p></th><td ac:local-id="99936045c89e"><p local-id="f27fddae476a"></p></td></tr><tr ac:local-id="a3160dc85967"><th ac:local-id="db4877697100"><p local-id="8269b491b2b6"><strong>Contributors</strong></p></th><td ac:local-id="47c127ed156c"><p local-id="5397f048b581"></p><p local-id="6ada60293f95"><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p local-id="02f2930b4af3"></p></td></tr><tr ac:local-id="dbc9bdcf3bb7"><th ac:local-id="47e64670b8f3"><p local-id="7216915efc79"><strong>Date updated</strong></p></th><td ac:local-id="5b2859d6829b"><p local-id="bb8d01690db0"></p><p local-id="9b932b752dc9"><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><h3 local-id="a0b083357400">On this page</h3><h3 local-id="54ddf9db6134">Related articles</h3><p local-id="a124310bed97"><ac:placeholder ac:local-id="0e3858cb9ee8">OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p local-id="1551587c7d11"></p><p local-id="56c3fbfde1ba"><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p local-id="95b0b99e4284"></p><p local-id="01edd56d0927"></p></td></tr></tbody></table>
