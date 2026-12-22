# Claude Setup and Connection

!!! info
    **Key points**

    <span id="point"></span><span id="details"></span>

    | Point | Details |
    | --- | --- |
    | Existing users | Existing Portkey users are being migrated first; new users are onboarded from early November. |
    | Support | For support, raise an IT support ticket in GetIT and set **“I'm having an issue with”** to **Claude Enterprise**. |
    | Data approval | ADI approves Claude Code Enterprise for use up to and including **Confidential** data. |

Use this page to set up Claude Enterprise with Claude Code in the terminal, VS Code, Claude Desktop, or Claude on the web.

# Before you start

<span id="step"></span><span id="action"></span>

| Step | Action |
| --- | --- |
| 1 | Confirm your account is ready by going to [claude.ai](https://claude.ai). |
| 2 | Enter your full **analog.com** email address and select **Continue with SSO**. |

![adi_claude_1.png](../../../assets/390342719/adi_claude_1.png)

1. Do **not** select **Continue with email**.

   Using email sign-in can create a personal account that may conflict with SSO later.
2. After sign-in, verify that **ADI Main** appears next to your name in the bottom-left corner.

![adi_claude_2.png](../../../assets/390342719/adi_claude_2.png)

1. If you cannot sign in or do not see **ADI Main**, wait for your welcome email.
2. If you previously used Portkey with Claude Code, remove it first and then return to this guide.

   - If you requested a Portkey API key but never configured Claude Code with it, there is nothing to remove.

# Choose how to use Claude

<span id="option"></span><span id="use-this-when"></span><span id="what-to-do"></span><span id="typical-time"></span>

| Option | Use this when | What to do | Typical time |
| --- | --- | --- | --- |
| Claude Code in terminal | You want command-line access | Install Claude Code, then complete Steps 1–3 below | About 5 minutes |
| Claude Code in VS Code | You want Claude inside your editor | Follow the VS Code section | Few minutes |
| Claude Desktop or web | You want chat and Code tab access without terminal setup | Follow the Desktop / web section | Few minutes |

# Install Claude Code

First, check whether Claude Code is already installed by running `claude --version`. If a version number appears, skip ahead to Step 1.

notecfe3afce5a4cpanel\_c1

**Windows (PowerShell)**

```powershell
irm https://claude.ai/install.ps1 | iex
```

For macOS and Linux / WSL, use the official installation instructions on the Claude install page.

**Windows (PowerShell)**

```
irm https://claude.ai/install.ps1 | iex
```

For macOS and Linux / WSL, use the official installation instructions on the Claude install page.

Verify the installation:

```bash
claude --version
```

# Step 1: Log in with single sign-on (SSO)

!!! info
    If you used Claude Code before, including through Portkey, log out first: run `claude`, then run `/logout`, then close the terminal.

1. Open a terminal and run `claude`.

   - If the login options do not appear automatically, run `/login`.
2. Choose a theme for the app when prompted.
3. Select **Option 1**: *Claude account with subscription (Pro, Max, Team, or Enterprise)*.

   - If your browser does not open, press `c` to copy the link and paste it into your browser.
4. If you are not already signed in to [claude.ai](https://claude.ai), enter your full **analog.com** email address and select **Continue with SSO**.

   - The button appears only after you enter the complete address.
   - Do **not** select **Continue with email**.
5. On the **Authorize your Claude chat account** page, select **Authorize**.

   - If you see *“Your organization has turned off this feature”*, ignore it.
6. If prompted to choose an ADI organization, select the one you want to use.

   - Most users should select **ADI Main**.
7. If the terminal does not receive the authorization automatically, select **Copy code** in your browser and paste it into the terminal.
8. When the terminal displays **Login successful**, press Enter.

# Step 2: Complete the first-run prompts

1. Acknowledge the security notes.
2. Accept the prompts that appear:
3. At **Managed settings require approval**, select **1. Yes, I trust these settings**.

<span id="prompt"></span><span id="recommended-action"></span>

| Prompt | Recommended action |
| --- | --- |
| Use Claude Code's terminal setup? | At **Use Claude Code's terminal setup?**, select **Yes, use recommended settings**. |
| Directory access request | At the directory access request, select **Yes, I trust this folder**. |

!!! info

- Theme selection, security notes, and managed settings approval are one-time prompts.
- Directory access approval appears the first time you launch `claude` in each new directory.

# Step 3: Verify

1. Open a new terminal.
2. Run `claude`. You should see the **Welcome to the ADI Main organization** message at the top.

![adi_claude_4.png](../../../assets/390342719/adi_claude_4.png)

1. Run `/status` and confirm it shows:

   ```text
   Login method: Claude Enterprise account
   Organization: ADI Main
   ```
2. Run `/model` and confirm the list shows standard Anthropic model names such as Sonnet and Fable.

!!! tip
    **Success criteria**

    <span id="criterion"></span><span id="confirmation"></span>

    | Criterion | Confirmation |
    | --- | --- |
    | Launch | You can launch `claude` successfully. |
    | Organization shown | Your account shows **ADI Main**. |
    | Status | `/status` confirms **Claude Enterprise account**. |
    | Models | `/model` shows standard Anthropic model names. |

# Other ways to use Claude

## Claude Code in VS Code

1. Open VS Code.
2. Open Extensions:
3. Search for **Claude Code**.

<span id="platform"></span><span id="shortcut"></span>

| Platform | Shortcut |
| --- | --- |
| Windows / Linux | `Ctrl+Shift+X` |
| macOS | `Cmd+Shift+X` |

![adi_claude_5.png](../../../assets/390342719/adi_claude_5.png)

1. Select **Claude Code for VS Code**.

   - Verify the publisher is **Anthropic**.
   - Select **Install**.
2. Open Claude Code.

note322c4164panel\_c1

1. With a file open, select the Spark icon in the top-right corner of the editor, or select **Claude Code** in the bottom-right corner of the window.
2. If you do not see the Spark icon, restart VS Code or run `Developer: Reload Window` from the Command Palette.
3. At **How do you want to log in?**, select **Claude.ai Subscription**.

note11e95857panel\_c1

1. Do **not** select Anthropic Console, Bedrock, Foundry, or Vertex.

   If this screen does not appear, type `/login` in the chat window.
2. In your browser, enter your full **analog.com** email address and select **Continue with SSO**.
3. Select **Authorize**. If prompted to choose an organization, select **ADI Main**.
4. Return to VS Code and begin using Claude Code.

## Claude Desktop and Claude on the web

Download and install Claude Desktop, or go to [claude.ai](https://claude.ai). Sign in with your full **analog.com** email address using **Continue with SSO**, then verify that **ADI Main** appears next to your name in the bottom-left corner.

To use Claude Code in Claude Desktop, select **Code** next to **Home** at the top left of the window.

![adi_claude_8.png](../../../assets/390342719/adi_claude_8.png)notea159e2fb89e0panel\_c1

You do not need to install Claude Code separately to use the **Code** tab in Claude Desktop. If you also want terminal access, complete the installation steps above.

You do not need to install Claude Code separately to use the **Code** tab in Claude Desktop. If you also want terminal access, complete the installation steps above.

# Next steps

97
26898f961166
incomplete
Read the Best practices guide for model usage and token optimization.

98
87473dae4efc
incomplete
Explore the ADI Global Marketplace to install enterprise plugins and SDLC tools.

99
b795ca586e7c
incomplete
Review your usage at <https://claude.ai/settings/usage>.

100
01b0e06983de
incomplete
Read the FAQ to understand what can be shared with Claude Code Enterprise and which features are not enabled yet.

If something is not working, see the Troubleshooting page on ADI Hub.

!!! note
    **Common cause of setup issues:** choosing **Continue with email** instead of **Continue with SSO**. Always sign in with your full **analog.com** address through SSO.
