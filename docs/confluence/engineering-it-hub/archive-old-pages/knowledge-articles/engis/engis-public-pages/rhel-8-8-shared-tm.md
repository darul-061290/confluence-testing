# RHEL 8.8 Shared TMUX Systems User Guide

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="rhel-8-8-shared-tm.md">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337019082/RHEL+8.8+Shared+TMUX+Systems+User+Guide</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1893109921</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2026-07-21T16:54:21.493-04:00</td></tr><tr><th>Created by</th><td>Dionis Espaillat</td></tr><tr><th>Last updated</th><td>2026-07-21T17:06:20.181-04:00</td></tr><tr><th>Last updated by</th><td>Dionis Espaillat</td></tr><tr><th>Version</th><td>1</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

ashrh8tmux1 and wilmrh8tmux1

# RHEL 8.8 Shared TMUX Systems User Guide

## ashrh8tmux1 and wilmrh8tmux1

---

# Purpose

The RHEL 8.8 shared systems **ashrh8tmux1** and **wilmrh8tmux1** provide a persistent Linux environment for engineering workflows such as:

- ChipAgents
- Interactive development
- Long-running builds
- Log monitoring
- Debugging
- Automation
- Data analysis

Unlike a normal SSH session, work performed inside a TMUX session continues to run even if:

- Your VPN disconnects
- Your laptop sleeps
- WiFi drops
- Your SSH session terminates
- You accidentally close your terminal

---

# Recommended Workflow

1. SSH into the host from your PC, Mac, Linux workstation, or another Unix system.
2. Immediately start a TMUX session.
3. Do all work inside the TMUX session, including ChipAgents, builds, debugging, monitoring, and long-running commands.
4. Detach from TMUX when finished.
5. Reconnect to TMUX later and continue exactly where you left off.

---

# Connecting

## Linux / macOS

ssh username@ashrh8tmux1

or

ssh username@wilmrh8tmux1

## Windows

Use your preferred SSH client:

- Windows Terminal
- PuTTY
- KiTTY
- VSCode Remote SSH
- XShell

---

# Rule #1: Always Use TMUX

Immediately after login:

tmux new -s mysession

Examples:

tmux new -s chipagents  
tmux new -s debug  
tmux new -s builds  
tmux new -s projectx

Session names should describe the task being performed.

---

# Why TMUX?

TMUX provides:

- Persistent terminal sessions
- Multiple tabs/windows
- Multiple panes
- Recovery from network interruptions
- Long-running process management
- Collaborative troubleshooting

Anything running inside TMUX continues running after disconnect.

Examples:

- ChipAgents
- Compilers
- Simulations
- Python jobs
- Vim sessions
- Long log captures

---

# ChipAgents Example Workflow

## Create a Dedicated Session

tmux new -s chipagents

## Launch ChipAgents

Example commands:

chipagents

chipagents chat

chipagents run

chipagents shell

Use whichever mode is appropriate for your workflow.

---

# Recommended TMUX Layout for ChipAgents

## Window 0 – ChipAgents

chipagents

## Window 1 – Logs

tail -f agent.log

## Window 2– Documentation

vim [notes.md](http://notes.md)

## Window 3– Git

git status

This creates a complete persistent workspace.

---

# Essential TMUX Commands

## Create Session

tmux new -s NAME

Example:

tmux new -s chipagents

---

## List Sessions

tmux ls

Example:

chipagents: 4 windows  
debug: 2 windows

---

## Attach to Existing Session

tmux attach -t chipagents

Short form:

tmux a -t chipagents

---

## Detach From Session

Inside TMUX:

Ctrl-b d

This disconnects your terminal while keeping everything running.

---

## Kill Session

tmux kill-session -t chipagents

---

## Kill All Sessions

tmux kill-server

Use carefully.

---

# Understanding TMUX Key Bindings

TMUX uses a prefix key before commands.

Default prefix:

Ctrl-b

Example:

Ctrl-b d

means:

1. Hold Ctrl and press b
2. Release both keys
3. Press d

---

# Working with Windows (Tabs)

## Create Window

Ctrl-b c

---

## Next Window

Ctrl-b n

---

## Previous Window

Ctrl-b p

---

## List Windows

Ctrl-b w

---

## Rename Window

Ctrl-b ,

---

## Jump to Window

Ctrl-b 0  
Ctrl-b 1  
Ctrl-b 2  
Ctrl-b 3

---

# Working with Panes

## Split Left / Right

Ctrl-b %

---

## Split Top / Bottom

Ctrl-b "

---

## Move Between Panes

Ctrl-b ←  
Ctrl-b →  
Ctrl-b ↑  
Ctrl-b ↓

---

## Close Pane

exit

or

Ctrl-d

---

# Copy and Scroll Mode

TMUX provides built-in scrolling.

Enter Copy Mode:

Ctrl-b [

Navigation:

Up Arrow  
Down Arrow  
PageUp  
PageDown

Exit:

q

---

# Restoring a TMUX Session

Most users never lose a session—they simply need to reattach.

## Reconnect After Disconnect

SSH back into the server:

ssh username@ashrh8tmux1

List available sessions:

tmux ls

Example:

chipagents: 5 windows  
builds: 2 windows

Attach:

tmux a -t chipagents

Everything should appear exactly as you left it.

---

# If You Forgot the Session Name

List sessions:

tmux ls

Attach to the desired session:

tmux a -t SESSIONNAME

---

# If the Session Is Already Attached Elsewhere

Force reattach:

tmux attach -d -t chipagents

The old terminal is detached and your current terminal gains control.

---

# TMUX Customization

TMUX settings are stored in:

~/.tmux.conf

After editing:

tmux source-file ~/.tmux.conf

or start a new session.

---

# Popular Customizations

## Change Prefix Key to Ctrl-a

Many users coming from GNU Screen prefer Ctrl-a.

Add to:

~/.tmux.conf

unbind C-b  
set-option -g prefix C-a  
bind C-a send-prefix

Reload:

tmux source-file ~/.tmux.conf

---

## Enable Mouse Support

set -g mouse on

Allows:

- Pane selection
- Window selection
- Scrolling

---

## Easier Pane Splits

Instead of:

Ctrl-b %

and

Ctrl-b "

Add:

bind | split-window -h  
bind - split-window -v

Now:

Ctrl-b |

creates a vertical split.

Ctrl-b -

creates a horizontal split.

---

## Reload Configuration Quickly

Add:

bind r source-file ~/.tmux.conf ; display-message "Config Reloaded"

Reload with:

Ctrl-b r

---

## Start Numbering Windows at 1

set -g base-index 1  
setw -g pane-base-index 1

Windows become:

1  
2  
3  
4

instead of:

0  
1  
2  
3

---

# Common TMUX Troubleshooting

## Problem: "No Sessions"

tmux ls

returns:

no server running

Solution:

tmux new -s chipagents

---

## Problem: Forgot to Start TMUX

You logged in and started working.

Unfortunately, existing shells cannot be moved into TMUX.

Create a session:

tmux new -s rescue

and restart your work inside TMUX.

---

## Problem: Stuck in Copy Mode

Symptoms:

- Arrow keys act strangely
- Typing does not work

Exit:

q

or

Esc

---

## Problem: Mouse Scroll Doesn't Work

Enter copy mode:

Ctrl-b [

Navigate using:

PageUp  
PageDown  
Arrow Keys

Exit:

q

---

## Problem: Accidentally Detached

You pressed:

Ctrl-b d

Simply reconnect:

tmux a -t SESSIONNAME

---

## Problem: Multiple Sessions Exist

List sessions:

tmux ls

Example:

chipagents: 4 windows  
builds: 1 windows  
projectx: 3 windows

Attach to the desired session:

tmux a -t projectx

---

## Problem: Which Session Am I In?

Check:

echo $TMUX

If output is displayed, you are inside TMUX.

Display session information:

tmux display-message

---

## Problem: Nested TMUX Sessions

This happens if you SSH from one TMUX host into another host and start TMUX again.

You may see:

sessions should be nested with care

Option 1:

Detach from the first session:

Ctrl-b d

Then SSH to the second host.

Option 2:

unset TMUX  
tmux new -s remote

---

## Problem: Terminal Window Closed

This is usually harmless.

Reconnect:

ssh username@ashrh8tmux1

Reattach:

tmux a -t chipagents

Your session should still be present.

---

# Recommended Daily Workflow

Morning:

ssh username@ashrh8tmux1  
tmux new -s chipagents

Run your ChipAgents work.

Create windows as needed:

Ctrl-b c

End of day:

Ctrl-b d

Next day:

ssh username@ashrh8tmux1  
tmux a -t chipagents

Resume exactly where you left off.

---

# TMUX Quick Reference

<span id="task"></span><span id="command"></span>

<table><thead><tr><th>Task</th><th>Command</th></tr></thead><tbody><tr><td>New Session</td><td><code>tmux new -s NAME</code></td></tr><tr><td>List Sessions</td><td><code>tmux ls</code></td></tr><tr><td>Attach Session</td><td><code>tmux a -t NAME</code></td></tr><tr><td>Detach Session</td><td><code>Ctrl-b d</code></td></tr><tr><td>New Window</td><td><code>Ctrl-b c</code></td></tr><tr><td>Next Window</td><td><code>Ctrl-b n</code></td></tr><tr><td>Previous Window</td><td><code>Ctrl-b p</code></td></tr><tr><td>Window List</td><td><code>Ctrl-b w</code></td></tr><tr><td>Vertical Split</td><td><code>Ctrl-b %</code></td></tr><tr><td>Horizontal Split</td><td><code>Ctrl-b "</code></td></tr><tr><td>Move Between Panes</td><td><code>Ctrl-b</code> + Arrow</td></tr><tr><td>Copy Mode</td><td><code>Ctrl-b [</code></td></tr><tr><td>Reload Config</td><td><code>tmux source-file ~/.tmux.conf</code></td></tr><tr><td>Kill Session</td><td><code>tmux kill-session -t NAME</code></td></tr><tr><td>Show Sessions</td><td><code>tmux ls</code></td></tr></tbody></table>

---

# 30-Second Summary

ssh username@ashrh8tmux1

tmux new -s chipagents

Do all work inside TMUX.

Detach:

Ctrl-b d

Tomorrow:

ssh username@ashrh8tmux1  
tmux a -t chipagents

Your ChipAgents sessions, windows, panes, shells, logs, editors, and long-running jobs will still be there.
