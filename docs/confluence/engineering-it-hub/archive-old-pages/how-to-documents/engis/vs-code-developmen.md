# VS Code Development Environment Setup Guide

**Original:** <https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337019340/VS+Code+Development+Environment+Setup+Guide>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1878122909 |
| Space | ENGIS |
| Created | 2026-07-13T17:07:01.262-04:00 |
| Created by | Jared Rathbun |
| Last updated | 2026-07-21T11:46:40.921-04:00 |
| Last updated by | Jared Rathbun |
| Version | 4 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | unrestored-unknown-attachment |

*This page is a read-only copy. Edits belong on the original.*

|  |  |
| --- | --- |
| **Objective** | Guide you through installing and setting up VS Code on a Windows PC and Mac. |
| **Document Owner** | Jared Rathbun |
| **Prerequisites** | - Administrator permissions on your machine - General understanding of SSH - An ADI GitHub Account   - If you do not have one, request one [here](https://jira.analog.com/servicedesk/customer/portal/15/create/1143). - Access to ADI GitHub Copilot   - If you don't have access, request it [here](https://jira.analog.com/servicedesk/customer/portal/15/create/1317). |

# What is Visual Studio Code?

Visual Studio Code (VS Code) is a free, lightweight, cross-platform code editor from Microsoft that runs on Windows, macOS, and Linux. Despite the similar name, it is not the same product as the full Visual Studio IDE — VS Code is a much smaller, faster editor that you extend with only the features you need.

Out of the box, VS Code includes:

- **Syntax highlighting and IntelliSense** — smart code completion for most common languages
- **Integrated terminal** — run shell commands without leaving the editor
- **Built-in Git support** — stage, commit, diff, and manage branches from the UI
- **Debugging** — set breakpoints and step through scripts and applications
- **Remote development** — open a full editing session on a remote machine over SSH or inside a Docker container
- **Extension marketplace** — thousands of extensions for languages, themes, and AI tools such as GitHub Copilot and Claude Code

At ADI, VS Code with its Remote Tunnels/SSH support makes it well suited for developing on lab machines and servers directly from your laptop (for example, VDIs).

# Install Visual Studio (VS) Code

You can install VS Code either by downloading the official installer or from the command line. Both produce the same application. Expand the section below that matches your operating system.

### MacOS/Linux

**Option 1 — Official download:**

1. Go to <https://code.visualstudio.com/download> and download the Mac Universal build.
2. Open the downloaded `.zip` and drag **Visual Studio Code.app** into your **Applications** folder.
3. Launch VS Code from Applications or Spotlight (`CMD + SPACE`, type "code").

**Option 2 — Homebrew:**

```bash
brew install --cask visual-studio-code
```

**Add the `code` command to your PATH:** open the Command Palette (`CMD + SHIFT + P`) and run **Shell Command: Install 'code' command in PATH**.

Download and install the latest `.deb` in one line:

```bash
curl -L "https://update.code.visualstudio.com/latest/linux-deb-x64/stable" -o /tmp/code.deb && sudo apt install -y /tmp/code.deb
```

This also registers Microsoft's apt repository, so future updates arrive through `sudo apt upgrade`.

**Option 1 — One-liner (installs the latest `.rpm` directly):**

```bash
curl -L "https://update.code.visualstudio.com/latest/linux-rpm-x64/stable" -o /tmp/code.rpm && sudo dnf install -y /tmp/code.rpm
```

**Option 2 — Microsoft yum repository (recommended, enables automatic updates via `dnf`):**

```bash
sudo rpm --import https://packages.microsoft.com/keys/microsoft.asc
echo -e "[code]\nname=Visual Studio Code\nbaseurl=https://packages.microsoft.com/yumrepos/vscode\nenabled=1\ngpgcheck=1\ngpgkey=https://packages.microsoft.com/keys/microsoft.asc" | sudo tee /etc/yum.repos.d/vscode.repo > /dev/null
sudo dnf check-update
sudo dnf install -y code
```

On older RHEL 7 systems, replace `dnf` with `yum`.

```bash
sudo snap install code --classic
```

### Windows

**Option 1 — Official download:**

1. Go to <https://code.visualstudio.com/download> and download the **User Installer** (x64). The User Installer does not require administrator rights.
2. Run the installer and accept the defaults.
3. On the **Select Additional Tasks** screen, make sure **Add to PATH** is checked. Optionally check the "Open with Code" context-menu options.
4. Finish the installer and launch VS Code.

**Option 2 — winget (Windows Package Manager):**

```powershell
winget install Microsoft.VisualStudioCode
```

**Option 3 — PowerShell one-liner (silent install):**

```powershell
Invoke-WebRequest -Uri "https://update.code.visualstudio.com/latest/win32-x64-user/stable" -OutFile "$env:TEMP\VSCodeSetup.exe"; Start-Process "$env:TEMP\VSCodeSetup.exe" -ArgumentList "/VERYSILENT /MERGETASKS=!runcode,addtopath" -Wait
```

**Verify the installation** (all platforms) — open a new terminal and run:

```bash
code --version
```

If a version number prints, VS Code is installed and on your PATH.

# UI Breakdown

*[attachment not copied: VS Code UI Breakdown.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/VS%20Code%20UI%20Breakdown.png)

| UI Element | Use Case |
| --- | --- |
| **Admin/Setting Panel** | The panel that holds settings - color themes, user settings, account management, etc. |
| **Activity Bar** | The panel you select components in. Here is a breakdown of common components. More on this below. |
| **Primary Side Bar** | The contents for the component that was selected in the Activity Bar. |
| **Editor Region** | The main window you work in - this holds the contents of the files you open in the Primary Side Bar. |
| **Panel** | A general purpose resizable panel at the bottom of the window. Usually hosts one or more terminal sessions. |

### Activity Bar Components

The below grid of components are the components which you will frequently interact. It is good to understand what each is for.

|  |  |  |  |
| --- | --- | --- | --- |
| **Explorer**    *[attachment not copied: image-2026-7-9\_17-3-34.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-9_17-3-34.png)    File browser that lists files in a tree structure | **Search**    *[attachment not copied: image-2026-7-9\_17-4-39.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-9_17-4-39.png)    Searches any file's content that is visible in the explorer. Allows for find/replace functions | **Source Control**    *[attachment not copied: image-2026-7-9\_17-5-41.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-9_17-5-41.png)    UI Utility for working with Git in favor of the command line | **Debugger**    *[attachment not copied: image-2026-7-9\_17-6-45.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-9_17-6-45.png)    Debugger assistive tool that can debug scripts/applications |
| **Extensions**    *[attachment not copied: image-2026-7-9\_17-7-30.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-9_17-7-30.png)    The marketplace for installing extensions (syntax formatting/highlighting, AI tools, etc.) | **Remote Explorer**    *[attachment not copied: image-2026-7-9\_17-8-36.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-9_17-8-36.png)    Supports opening VS Code sessions in SSH Tunnels, inside of Docker containers, etc.  Dropdown for selecting SSH vs. Docker is highlighted in Red | **Copilot Chat/Claude Code**    *[attachment not copied: image-2026-7-9\_17-10-34.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-9_17-10-34.png)    Two extensions installed in the **extensions** component. Allows for AI prompting, agent orchestration, and live code suggestions  **Claude Code -** Requires enterprise ADI account or Portkey configurations  **Copilot Chat -**  Requires login to GitHub Copilot | **Extensions**    *[attachment not copied: image-2026-7-9\_17-13-8.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-9_17-13-8.png)    Any extensions installed by the user via the Extension marketplace will show a logo below the default components. Can be shown/hidden by right clicking on the Activity Bar's background |

# Common VS Code Operations

- Many extensions/settings/operations can be performed by using the command palette. To open it, type `CTRL + SHIFT + P` . A window like this will appear in the middle of the screen:

*[attachment not copied: image-2026-7-9\_17-35-17.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-9_17-35-17.png)

You can now type for the setting you are looking for. Claude Code: Logout for example.

- VS Code manages it's settings using a settings.json file. To edit the settings, you can search `settings` in the command palette. This will display 4 options, 2 that open a JSON file, and two that open a searchable UI. You can use either.

*[attachment not copied: image-2026-7-9\_17-37-36.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-9_17-37-36.png)

- In some cases, you may find that VS Code "froze" or that it takes a while to load. If this happens, reload the window using `CTRL + SHIFT + P` for the Command Palette. Type `reload` .This will open a window like the following:

*[attachment not copied: image-2026-7-9\_17-31-21.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-9_17-31-21.png)

You will see "Developer: Reload Window" appear. Click that.

- You may want to change your color theme. You can install different themes in the Extensions marketplace. To change to a specific theme, search for `theme` in the Command Palette. You will see the following:

*[attachment not copied: image-2026-7-9\_17-40-15.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-9_17-40-15.png)

Click this and you will be able to select between your installed themes.

- In some scenarios, you may have a terminal open in a directory that you wish to open in VS Code. This could be Windows Terminal, Mac Terminal, iTerm, or WSL. To open VS Code in that current directory, simple issue the `code .` command.
  - NOTE: You can specify the absolute path to another directory.
    - `code /tmp` for example
  - NOTE: This does not work if you are SSH'd to a machine. You cannot open Code from a VDI. See the <span id="Using Remote Tunnels (SSH in VS Code)"></span> section.

# Configuring VS Code and GitHub Copilot Chat

### Configuring GitHub Copilot Chat

**NOTE: This step requires you satisfy the prerequisites at the top of this page.**

To log into GitHub Copilot Chat that uses ADI approved AI models, perform the following:

1. 1. Go to the download page and select your platform.

      *[attachment not copied: VS Code admin.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/VS%20Code%20admin.png)
   2. VS Code will automatically sync your personalization settings to your ADI GitHub account, making migrating to new machines/reinstalls easier. A window will appear in the middle of the screen allowing you to select the items to sync. You can keep all of them toggled. Then, click the "Sign In" button.

      *[attachment not copied: image-2026-7-10\_11-40-56.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_11-40-56.png)
   3. Select "Sign in with GitHub".

      *[attachment not copied: image-2026-7-10\_11-42-28.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_11-42-28.png)
   4. A browser will open with a callback URL to GitHub. Log in with your ADI GitHub account - not a personal account if you have one.

      *[attachment not copied: image-2026-7-10\_11-43-4.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_11-43-4.png)
   5. Authorize access to the adi-innersource GitHub organization. Click "Authorize" - not "Continue".

      *[attachment not copied: image-2026-7-10\_11-45-3.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_11-45-3.png)
   6. Back in VS Code, you will see a prompt for allowing Copilot to sign in using the GitHub account you just configured. Allow this.

      *[attachment not copied: image-2026-7-10\_11-45-44.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_11-45-44.png)
   7. Navigate back to the Admin/Settings Panel. You should see your ADI GitHub username listed

      *[attachment not copied: copilot-logged-in.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/copilot-logged-in.png)
   8. Now, in the Activity Bar, click on the Chat component. You will see a window open in the Primary Side Bar. This is the prompting window. Test out a prompt but saying "Hello" to Copilot.   

      *[attachment not copied: image-2026-7-10\_11-55-14.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_11-55-14.png)

### Understanding how to use GitHub Copilot Chat

The main components you interact with in the Chat window are the prompting window, the model selection, and the agent selection.

*[attachment not copied: Copilot Chat Fixed.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/Copilot%20Chat%20Fixed.png)

- - **Prompt Window**
    - This is where your prompt is entered
  - **File Context**
    - The file that is in Copilot's current context - the file opened in the Editor pane
  - **Model Selection**
    - The model the prompt uses
    - NOTE: If using Claude models, you should use Opus for planning and architecture and Sonnet for writing code. Haiku is useful for quick code edits.
  - **Agent Selection**
    - There are 3 types of Agents
      - Agent
        - Edits the files in your workspace
      - Ask
        - Answer questions without making changes
      - Plan
        - Researches and outlines multi-step plans

# Configuring VS Code with Claude Code

### Install Claude Code CLI

In order to integrate Claude Code into VS Code, you should first install the CLI. To do this, follow [these](https://hub.analog.com/@/tools/claude-code/getting-started/#step-1-install-claude-code) instructions.

### Install the Claude Code Extension

1. 1. Navigate to the Extensions component of the Activity Bar. Search for "Claude Code" and install "Claude Code for VS Code". **IMPORTANT: Make sure you install the Anthropic-provided extension.**
      1. *[attachment not copied: image-2026-7-10\_13-16-58.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_13-16-58.png)
   2. Once installed, you should see a new icon for Claude Code. It is a star-shaped icon. Click on this. You will be prompted to log in on your first time opening the extension. View the configuration instructions below for your relative account access.
      1. *[attachment not copied: image-2026-7-10\_13-21-13.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_13-21-13.png)

### Using Portkey

If you do not have a Claude Code Enterprise account, you must use Portkey to supply Claude Code with the correct models to work with. To do this, follow the [installation guide](https://hub.analog.com/@/tools/claude-code/getting-started/) on ADI Hub. Once you have configured Claude with Portkey, you should be able to use the Claude Code extension in VS Code.

**NOTE:** Upon copying and pasting the contents of the settings.json into your environment, you may see some errors regarding an API error to Portkey. This is likely an issue with using an older model. To patch your configuration with a newer model, visit the [ADI Hub](https://hub.analog.com/@/tools/portkey/) to view the list of supported models. To patch the settings.json file, do the following:

1. 1. In an editor of your choice (use the CLI shortcut - `code ~/.claude/settings.json` ), replace the slugs for the respective Claude model (Opus, Sonnet, Haiku, or Fable).
      1. The keys you are looking to replace are:
         1. ```shell
            "ANTHROPIC_DEFAULT_OPUS_MODEL": "<OPUS_SLUG>",
            "ANTHROPIC_DEFAULT_SONNET_MODEL": "<SONNET_SLUG>",
            "ANTHROPIC_DEFAULT_HAIKU_MODEL": "<HAIKU_SLUG>"
            ```
      2. For example, if you were to use Anthropic Haiku 4.5, you would change the "ANTHROPIC\_DEFAULT\_HAIKU\_MODEL" line to the following:
         1. ```shell
            "ANTHROPIC_DEFAULT_HAIKU_MODEL": "@bedrock-global/us.anthropic.claude-haiku-4-5-20251001-v1:0"
            ```
      3. This process should be followed for the Opus and Sonnet configurations as well.

### Using Claude Code Enterprise

ADI is in the process of rolling out Claude Code enterprise company-wide. This means that configurations, settings, and options which users previously had to configure are now managed for them. To use Claude Code enterprise, you must log into your ADI Enterprise account. Upon installing the Claude Code extension you will see a log in prompt:

*[attachment not copied: image-2026-7-13\_16-47-36.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-13_16-47-36.png)

You should click the "Claude.ai Subscription" button. A web browser will open to log you in.

# Utilizing VS Code's Integrated Terminal

VS Code offers the ability to open multiple terminals inside of the application while editing files at the same time. This is useful in situations where you need to edit files on a remote server and debug/view logs at the same time. This is located in the "Panel" section.

*[attachment not copied: image-2026-7-10\_13-25-2.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_13-25-2.png)

To navigate to the terminal, click on the "Terminal" button at the top of the panel **(red box).** By default, one shell is opened. To open more than one shell at a time, click on the "+" button on the right hand panel **(green box)**. This will reveal a dropdown to select the shell.

*[attachment not copied: image-2026-7-10\_13-27-8.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_13-27-8.png)

If 2 or more terminals are opened, a sub-panel appears on the right hand side of the Panel.

*[attachment not copied: image-2026-7-10\_13-28-25.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_13-28-25.png)

From this panel, you can drag multiple shells out of side panel and split them. For example, here are 3 terminals split:

*[attachment not copied: image-2026-7-10\_13-29-44.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_13-29-44.png)

# Using Remote Tunnels (SSH in VS Code)

### Install Remote Tunnels Extension

In order to SSH to other machines from VS Code, an additional extension is required. This is the "Remote - SSH" extension. To install it, navigate to the extension marketplace and search for "Remote". You will see the extension. Install it.

*[attachment not copied: image-2026-7-10\_13-32-10.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_13-32-10.png)

Then, navigate to the **Remote Explorer** component in the Activity Bar. This is how you will interact with the machines you are SSH'ing to.

*[attachment not copied: image-2026-7-10\_13-33-19.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_13-33-19.png)

### Connecting to Systems

There are multiple ways to interact with the servers you would like to SSH to. If you are only connecting to a system once, manually entering the host information is useful. If you are repeatedly connecting to a system (for example you -lx01 VDI), using the SSH config is convenient. This guide will show both, assuming you are connecting to the same VDI.

#### Manually Connection Method

- - In situations where you are connecting to a host once, it is usually easiest to enter the host's information inside of VS Code. To do this, do the following:

1. 1. Hover over the "SSH" dropdown. You will see a "+" sign on the right hand side. Click the "+" sign.

      *[attachment not copied: image-2026-7-10\_13-40-31.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_13-40-31.png)
   2. Enter the host's information. For example, **jrathbun@jrathbun-lx01.engus1.analog.com**.  

      *[attachment not copied: image-2026-7-10\_13-41-21.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_13-41-21.png)
   3. Select the SSH config file to update. This is typically the first entry.

      *[attachment not copied: image-2026-7-10\_13-42-39.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_13-42-39.png)
   4. You should now see the host in the Remote Explorer. Click the arrow to connect in the current window. To open a new VS Code session in this host, click the box with a plus.

      *[attachment not copied: image-2026-7-10\_13-43-35.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_13-43-35.png)
   5. The window will update. You will be prompted for your password (unless you have a pre-configured SSH key).
   6. You will then be prompted for a 2FA authentication code. This can either be a Yubikey entry, or a Duo TOTP digit.
   7. You will now be connected to the host (it may take a second or two to load)

#### SSH Config File Method

- - In situations where you frequently connect to a host, for example your VDI, it is easier to add an SSH key configuration to your SSH config file (located at ~/.ssh/config). Once you add hosts here, you will be presented with a list of the entries in the config file.  

    *[attachment not copied: image-2026-7-10\_13-48-21.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/image-2026-7-10_13-48-21.png)
  - You can now hover over each host and connect using either the arrow or box with a plus sign, similar to the manual connection method.

# Configuration and Use Walkthrough Recording

*[attachment not copied: VS Code Install Doc Test-20260710\_150530-Meeting Recording.mp4]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/VS%20Code%20Install%20Doc%20Test-20260710_150530-Meeting%20Recording.mp4)

is a walkthrough of Jared Rathbun walking Dionis Espaillat through configuring and using VS Code. It may be helpful to others to follow as you set up your environment. The recording features the following:

1. VS Code Interface and Core Features Overview
2. Configuring and Using GitHub Copilot Chat and Claude Code
3. Remote Development and SSH Integration
4. Productivity Enhancements (Extensions, Themes, Customizations)
5. AI Usage
   1. AI Model context, token usage and cost management (not necessarily related to this guide)

*[attachment not copied: VS Code UI Breakdown.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019340/VS%20Code%20UI%20Breakdown.png)

# Extensions Library

This list is a list of known extensions which team members are using and find useful. This list is intended to help a new user get quickly setup with a highly-productive environment.

To add a new item, please make sure to add the Extension's name, a short description, a link to the [extension marketplace](https://marketplace.visualstudio.com/vscode), the type of extension, and who added it.

| Extension Name | Description | Marketplace Link | Extension Type (themes, language support, formatters, etc.) | Added By |
| --- | --- | --- | --- | --- |
| Gitlens | Shows visual Git branch and commit information | <https://marketplace.visualstudio.com/items?itemName=eamodio.gitlens> | Language Support | Jared Rathbun |
| Rainbow CSV | Color codes CSV files by column | <https://marketplace.visualstudio.com/items?itemName=mechatroner.rainbow-csv> | Formatters | Jared Rathbun |
| GitHub Theme | GitHub Color Theme | <https://marketplace.visualstudio.com/items?itemName=GitHub.github-vscode-theme> | Theme | Jared Rathbun |
| VS Code Icons | Adds icons to the explorer window on a per-language level. For example, a Python (.py) script has a small Python logo next to it | <https://marketplace.visualstudio.com/items?itemName=vscode-icons-team.vscode-icons> | Language Support | Jared Rathbun |
