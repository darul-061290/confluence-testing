# Batch job queuing system

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="batch-job-queuing.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109846043/Batch+job+queuing+system</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109846043</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-05-08T12:25:11.768Z</td></tr><tr><th>Created by</th><td>Poornauday Gurijala</td></tr><tr><th>Last updated</th><td>2026-05-30T13:08:11.384Z</td></tr><tr><th>Last updated by</th><td>Nivaldo Junior</td></tr><tr><th>Version</th><td>5</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, faq-article, none, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Where can I get further information on RS? Online documentation for RS is available in two formats.

Online documentation for RS is available in two formats:

1. In a unix window just type man rs\_intro
2. On the WWW at the following URL [Click Here](http://www.wilmeng.analog.com/adice/rs/docs/rs_intro.html)

You can also view Bill Crocker's RS FAQ [here](http://www.wilmeng.analog.com/adice/rs/docs/rs_faq.html)

# How can I submit jobs to the Compute Farm only?

All compute farm machines are named cfXXX (Where XXX is a number) Submit batch jobs to the compute farm with the following command:

bsub -m cf\* <normal batch script here>

# What happens if many jobs are queued, and I need to get a job processed in RS?

The way RS works is that it is NOT a first come, first serve queuing system. If someone submits a 1000 jobs and has them queued and waiting for an open CPU and you submit a job to RS after them, RS will attempt to process your job in the first open queue, even though the other person with 1000 jobs still has many jobs queued and waiting for an open CPU. The RS queuing system is designed to give everyone an equal opportunity at getting jobs processed even though some might submit many jobs and others only submit one.

# How can I make my RS job OS Aware?

There are a few ways to make your job OS aware. One of them is to enclose your job in a wrapper script, which determines the OS you are on, and then calls the appropriate binary. For example, if you are using csh you could use the command  uname -s to determine the OS you are on and based on that information take appropriate action. In fact, this is essentially what the ADICE load script does. You should do something similar if you are running, for example, complied C code.

If you are running many of the standard CAD tools which are loaded using the module command, there exists a simple mechanism to make your job OS aware. Simply do a module load as you would normally do, and then submit your job.A new feature in RS will automatically check which modules were loaded in the shell you submitted your job from, and will reload those modules on the target machine, and then execute your job. This works because module loads are OS aware, and hence they set your path to the correct binary executable.

Note that you can also include the module load and execution command inside a script and submit the script as your RS job. Very simply, your script might look like this:

#!/bin/csh   
module load hercules/new   
hercules runset.ev

If you have any trouble getting your jobs to work on the combined Solaris/Linuxfarm, please feel free to contact CAD for help.

# How do I get RS to include Linux Machines?

By default, RS excludes Linux machines from its available pool. To tellRS to include Linux machines you must use the -lintel switch. Note that the -lintel switch on its own will result in your job being sent to either Linux or Solaris machine. If this is the mode of operation you want, make sure your job works transparently between the two operating systems. (See next section)

If you want to specifically target the Linux compute farm machines for your job, you need to use the -m switch along with the -lintel switch, i.e.-lintel -m cfl\*.

Be aware that it is possible to give RS illogical instructions. For example, using the -m cfl\* switch without the -lintel switch will cause your job to sit in pending mode indefinitely because RS will not find any Solaris machines amongst the list of machines you have restricted it to.

See the [RS manpages](http://www.wilmeng.analog.com/adice/rs/docs/rs_intro.html) for further information on how to use RS.

# How do I compile Adice behavioral models for both Linux and Solaris and have the RS system pick up the appropriate object file (\*.o file) during Adice simulations?

In your working directory create two subdirectories lintel and sun5.

mkdir lintel   
mkdir sun5

Then compile the behavioral model using xamc, the object file goes directly into the appropriate directory. For example, on a sun machine

xamc myModel.amc

will place the object file into sun5.  The same command run on a linux machine will place the object file into lintel.

If you don't know of any linux machine that you can remote log-in to, to do model compilation, then you can use bsub command to achieve this.

bsub -lintel xamc mymodel.am

When you run the Adice simulation through RS, and if you use -q adice option with bsub command, then Adice will be run on Solaris or Linux machines, whichever is available. Also, Adice will pick up appropriate object file depending on the OS that it is running on.

bsub -q adice xadice5 run.use

# How do I use RS with software that requires a license?

Many CAD groups within ADI, including Wilmington CAD, have set up specific RS queues to use when submitting jobs to RS that use software that requires a license. Use the command queues to see the list of RS queues that your CAD group has configured at your site. Once you figure out which queue you want to use, include the -q <queue\_name> option in the bsub command that you issue to submit your jobs to RS. For example, to run a Synopsys Design Compiler job for which the command line without RS might normally bedc\_shell -f my\_synth.scr, usebqueues to find the queue named design\_compiler, and specifyRS to use that queue for your job:

% bqueues NAME STATUS NICE PRIO CPU SWAP SUB PEND RUN physical\_compiler Active +10 10 - - 286 0 0 design\_compiler Active +10 10 - - 4347 0 0 hercules\_drc Active +10 10 - - 2957 0 0 % bsub -q design\_compiler dc\_shell -f my\_synth.scr

Below is more detailed information on RS queues, if you want the details.

When you are using RS, RS will determine when to start your job, and on what machine. If your job uses commercial software that requires a license, it would be unfortunate if RS were to start your job when no licenses were available. Most commercial software immediately terminates when it tries to start but no licenses are available.

With RS, what you would probably prefer is for your job to remain in the RS system in a pending state, until the necessary license(s) is available, and only then attempt to start your job.

RS does have a capability of running a specified program immediately before starting your job. This is called a pre-exec script. RS also has the capability of having a pre-defined set of rules to use with a job, and to have multiple such pre-defined sets. RS queues are the mechanism to associate the pre-defined rules with your RS job.

Your CAD group has probably created a number of RS queues intended to be used with different software packages. Use the bqueues command to see what RS queues are available at your site. Most of these queues are intended to be used with a particular commercial software tool, which is probably obvious by the name of the queue. Such queues have a pre-exec script associated with them, that will test for the availability of the licenses necessary to run the tool they were designed for. When RS determines that a CPU in the RS clusteris available for running your job, RS will first run the pre-exec script to check that a license is available. If so, it will start your job. If not, your job will remain in the queue, in a pending state, until RS determines that another CPU is free for your job. Once again it will try the pre-exec script; eventually, hopefully, a license will be available, and your job should run.

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1178293"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to?</ac:placeholder></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p><ac:placeholder>OPTIONAL: Use this section to list articles that are related to the current article based on the labels you select. Click on the Content by Label macro below to edit it. Update the Label field by typing in the label of your interest. To refine the search results, select Add a filter &gt; Label to add additional labels.</ac:placeholder></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
