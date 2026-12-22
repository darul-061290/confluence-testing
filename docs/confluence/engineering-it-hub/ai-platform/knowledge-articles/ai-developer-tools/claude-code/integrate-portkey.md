# Integrate Portkey with Claude Code using settings.json file method in VS Code.

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="integrate-portkey.md">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152275/Integrate+Portkey+with+Claude+Code+using+settings.json+file+method+in+VS+Code.</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1571481598</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2025-10-31T06:30:08.303-04:00</td></tr><tr><th>Created by</th><td>Unknown User (dsingh7)</td></tr><tr><th>Last updated</th><td>2025-11-17T09:46:55.173-05:00</td></tr><tr><th>Last updated by</th><td>Unknown User (dsingh7)</td></tr><tr><th>Version</th><td>12</td></tr><tr><th>Placed under</th><td>AI</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

Claude Code can be configured using a settings.json file instead of environment variables.

Before you begin, ensure you have:

-  Node.js 18.0 or newer installed

-  Claude Code CLI installed: `npm install -g anthropic-ai/claude-code`

-  VS Code installed

There are two configuration options:

Global settings (~/.claude/settings.json) - applies to all Claude Code sessions

Project settings (.claude/settings.json in your project folder) - applies only to that project.

## Step-by-Step Integration Process:

### Step 1: Get Your Portkey API Key:

Please [request an API key for Portkey](https://hub.analog.com/@/tools/portkey/getting-started/) and save it for future reference.

### Step 2: Identify Your Provider Slug:

The provider slug is extracted from your model string.

Example:

Suppose your Model string is   bedrock-global/us.anthropic.claude-sonnet-4-20250514-v1:0

Provider slug for above model is : @bedrock-global

### Step 3: Create/Edit the Settings File:

Choose either Global or Project-specific configuration:

Note: Open a new terminal or VS Code integrated Terminal before proceeding.

##### **Option A: Global Configuration (Recommended)**

This applies to all your Claude Code usage across all projects.

##### **For Mac/Linux(Bash):**

# 1. Create the .claude directory if it doesn't exist

mkdir -p ~/.claude

# 2. Create/edit the settings.json file

nano ~/.claude/settings.json

##### **For Windows(PowerShell):**

# 1. Create the .claude directory if it doesn't exist

New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.claude"

# 2. Create/edit the settings.json file

notepad "$env:USERPROFILE\.claude\settings.json"

##### **Option B: Project-Specific Configuration**

This applies only to a specific project.

# Navigate to your project directory

cd /path/to/your/project

# Create .claude directory

mkdir .claude

# Create/edit settings.json

nano .claude/settings.json  **# Mac/Linux**

# or

notepad .claude\settings.json  **# Windows**

### Step 4: Add the Configuration:

Paste this JSON configuration into your settings.json file:

{

  "env": {

    "ANTHROPIC\_BASE\_URL": "<https://api.portkey.ai>",

    "ANTHROPIC\_AUTH\_TOKEN": "portkey",

    "ANTHROPIC\_CUSTOM\_HEADERS": "x-portkey-api-key: YOUR\_PORTKEY\_API\_KEY\nx-portkey-provider: bedrock-global",

    "ANTHROPIC\_MODEL": "@bedrock-global/us.anthropic.claude-sonnet-4-20250514-v1:0",

    "ANTHROPIC\_DEFAULT\_HAIKU\_MODEL": "@bedrock-global/us.anthropic.claude-haiku-4-5-20251001-v1:0",  
    "ANTHROPIC\_DEFAULT\_SONNET\_MODEL": "@bedrock-global/us.anthropic.claude-sonnet-4-5-20250929-v1:0"

  }

}

Replace YOUR\_PORTKEY\_API\_KEY with your actual Portkey API key from Step 1.

Replace @bedrock-global with your Provider Slug from Step 2.

Replace @bedrock-global/us.anthropic.claude-sonnet-4-20250514-v1:0 with your Model String.

ANTHROPIC\_CUSTOM\_HEADERS uses \n to separate multiple headers.

### Step 5: Save the File:

In nano: Press Ctrl+O, then Enter to save, then Ctrl+X to exit

In notepad: Click File → Save

### Step 6: Remove Old Environment Variables (If Applicable):

**⚠️ Important: If you previously set environment variables, remove them to avoid conflicts.**

**For Mac/Linux:**

# Edit your shell profile

nano ~/.zshrc  # or ~/.bashrc for bash users

# Remove or comment out these lines:

# export ANTHROPIC\_BASE\_URL="<https://api.portkey.ai>"

# export ANTHROPIC\_AUTH\_TOKEN="portkey"

# export ANTHROPIC\_CUSTOM\_HEADERS="..."

# export ANTHROPIC\_MODEL="..."

# Save and reload

source ~/.zshrc

**For Windows:**

# Edit your PowerShell profile

notepad $PROFILE

# Remove the environment variable lines, then reload

. $PROFILE

### Step 7: Test the Configuration:

Open a new terminal (or restart VS Code) and test:

claude

You should see Claude Code start without any errors. Try a simple query:

<span id="hello-can-you-confirm-youre-working-through-portkey"></span>

<table class="wrapped"><colgroup><col/></colgroup><tbody><tr><th scope="col"><p>&gt; Hello, can you confirm you're working through Portkey?</p></th></tr></tbody></table>

### Step 8: Configure VS Code to Use Claude Code:

Now that your settings.json is configured, Claude Code will work automatically in VS Code's integrated terminal.
