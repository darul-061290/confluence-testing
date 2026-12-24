# Claude Setup and Connection

!!! info
    **Key points**

    <span id="point"></span><span id="details"></span>

    <table ac:local-id="bef23e6e9b40" data-layout="default" data-table-display-mode="default"><colgroup><col style="width: 259.0px;"/><col style="width: 861.0px;"/></colgroup><tbody><tr ac:local-id="e2b9a4d78687"><th ac:local-id="0b1b6aa80b54" valign="top"><p local-id="a1a85b4cbff1">Point</p></th><th ac:local-id="261807a518e0" valign="top"><p local-id="879746ba9dc8">Details</p></th></tr><tr ac:local-id="db1251e40840"><td ac:local-id="c8137ce468aa" valign="top"><p local-id="ea1dfb3d10be">Existing users</p></td><td ac:local-id="c5018587ef4a" valign="top"><p local-id="de964c922d7c">Existing Portkey users are being migrated first; new users are onboarded from early November.</p></td></tr><tr ac:local-id="bcb273ba1420"><td ac:local-id="4747e64dbf17" valign="top"><p local-id="141a2527c500">Support</p></td><td ac:local-id="a1f299acfb2d" valign="top"><p local-id="42cfcbfb56d9">For support, raise an IT support ticket in GetIT and set <strong>“I'm having an issue with”</strong> to <strong>Claude Enterprise</strong>.</p></td></tr><tr ac:local-id="4ebca3c975cb"><td ac:local-id="e442fdbee268" valign="top"><p local-id="e270d2a6a8a9">Data approval</p></td><td ac:local-id="166615bcb155" valign="top"><p local-id="35d2dff41a8a">ADI approves Claude Code Enterprise for use up to and including <strong>Confidential</strong> data.</p></td></tr></tbody></table>

Use this page to set up Claude Enterprise with Claude Code in the terminal, VS Code, Claude Desktop, or Claude on the web.

# :warning: Before you start

<span id="step"></span><span id="action"></span>

<table ac:local-id="a7f75230cfcf" data-layout="align-start" data-table-display-mode="default" data-table-width="550"><colgroup><col style="width: 80.0px;"/><col style="width: 469.0px;"/></colgroup><tbody><tr ac:local-id="b369f70d33a2"><th ac:local-id="f54cbb53316f" valign="top"><p local-id="a7491dd6d9b8">Step</p></th><th ac:local-id="97fb3aa99dab" valign="top"><p local-id="5aa74cdc0f0a">Action</p></th></tr><tr ac:local-id="c825307861f5"><td ac:local-id="b7e2a21c4c15" valign="top"><p local-id="72a4670507b2">1</p></td><td ac:local-id="872e0dcfe88f" valign="top"><p local-id="fc015fd5e7ea">Confirm your account is ready by going to <a href="https://claude.ai">claude.ai</a>.</p></td></tr><tr ac:local-id="c8a107016400"><td ac:local-id="6cf6907a8bd7" valign="top"><p local-id="bf2c057da456">2</p></td><td ac:local-id="f95de4eb9445" valign="top"><p local-id="b17e57a73164">Enter your full <strong>analog.com</strong> email address and select <strong>Continue with SSO</strong>.</p></td></tr></tbody></table>

![adi_claude_1.png](../../../assets/390342719/adi_claude_1.png){ width="521" }

1. Do **not** select **Continue with email**.

   Using email sign-in can create a personal account that may conflict with SSO later.
2. After sign-in, verify that **ADI Main** appears next to your name in the bottom-left corner.

![adi_claude_2.png](../../../assets/390342719/adi_claude_2.png){ width="290" }

1. If you cannot sign in or do not see **ADI Main**, wait for your welcome email.
2. If you previously used Portkey with Claude Code, remove it first and then return to this guide.

   - If you requested a Portkey API key but never configured Claude Code with it, there is nothing to remove.

# 🧭 Choose how to use Claude

<span id="option"></span><span id="use-this-when"></span><span id="what-to-do"></span><span id="typical-time"></span>

<table ac:local-id="b3304a30e163" data-layout="align-start" data-table-display-mode="default" data-table-width="946"><colgroup><col style="width: 238.0px;"/><col style="width: 247.0px;"/><col style="width: 225.0px;"/><col style="width: 236.0px;"/></colgroup><tbody><tr ac:local-id="260f1875bc24"><th ac:local-id="d899f199790f" valign="top"><p local-id="7c741abdaa68">Option</p></th><th ac:local-id="4ab10484655c" valign="top"><p local-id="438f0d7c3525">Use this when</p></th><th ac:local-id="bf55a230d12a" valign="top"><p local-id="d014b1c9faf6">What to do</p></th><th ac:local-id="b44fd0b1dc2a" valign="top"><p local-id="240a99b6df60">Typical time</p></th></tr><tr ac:local-id="d583ccba259e"><td ac:local-id="518493220350" valign="top"><p local-id="befa3876b733">Claude Code in terminal</p></td><td ac:local-id="88bca75b5877" valign="top"><p local-id="d764ad94734f">You want command-line access</p></td><td ac:local-id="499f77b109fe" valign="top"><p local-id="756551ee3d64">Install Claude Code, then complete Steps 1–3 below</p></td><td ac:local-id="7997cb93a13c" valign="top"><p local-id="38f82455c1a0">About 5 minutes</p></td></tr><tr ac:local-id="98261b48165e"><td ac:local-id="72f3ccfce60c" valign="top"><p local-id="8b45e0f56b2a">Claude Code in VS Code</p></td><td ac:local-id="9d84d791ca87" valign="top"><p local-id="9441a3d614bc">You want Claude inside your editor</p></td><td ac:local-id="20941153544c" valign="top"><p local-id="87d8e1e3bd93">Follow the VS Code section</p></td><td ac:local-id="6e8508eacd52" valign="top"><p local-id="ee2f5aec8fae">Few minutes</p></td></tr><tr ac:local-id="303b01d78fa8"><td ac:local-id="c6a90227cf45" valign="top"><p local-id="dbdf166926b6">Claude Desktop or web</p></td><td ac:local-id="bbac7733b86a" valign="top"><p local-id="181fa3a434e7">You want chat and Code tab access without terminal setup</p></td><td ac:local-id="8c60c353332d" valign="top"><p local-id="fa6bee2b189b">Follow the Desktop / web section</p></td><td ac:local-id="297bcc46059f" valign="top"><p local-id="698c0d8f810a">Few minutes</p></td></tr></tbody></table>

# ⚙️ Install Claude Code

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

# 🔑 Step 1: Log in with single sign-on (SSO)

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

# 🚀 Step 2: Complete the first-run prompts

1. Acknowledge the security notes.
2. Accept the prompts that appear:
3. At **Managed settings require approval**, select **1. Yes, I trust these settings**.

<span id="prompt"></span><span id="recommended-action"></span>

<table ac:local-id="b3dc7d60ce35" data-layout="align-start" data-table-display-mode="default" data-table-width="693"><colgroup><col style="width: 252.0px;"/><col style="width: 440.0px;"/></colgroup><tbody><tr ac:local-id="558a472b26bb"><th ac:local-id="a037d836050a" valign="top"><p local-id="19748c1de4a0">Prompt</p></th><th ac:local-id="b0ce051ae4b3" valign="top"><p local-id="8c51ae9f346c">Recommended action</p></th></tr><tr ac:local-id="0cba11eb4bae"><td ac:local-id="60941ac3760a" valign="top"><p local-id="53e4cb4bc4da">Use Claude Code's terminal setup?</p></td><td ac:local-id="26bd859d45bc" valign="top"><p local-id="9ad60584f817">At <strong>Use Claude Code's terminal setup?</strong>, select <strong>Yes, use recommended settings</strong>.</p></td></tr><tr ac:local-id="2ab7b51bce5e"><td ac:local-id="c70d1fc2afc1" valign="top"><p local-id="a94b21be5833">Directory access request</p></td><td ac:local-id="2d71fcfac7fb" valign="top"><p local-id="6a7478350174">At the directory access request, select <strong>Yes, I trust this folder</strong>.</p></td></tr></tbody></table>

!!! info

<details class="confluence-expand"><summary>Which prompts will appear again?</summary><ul local-id="cd96952171d4"><li local-id="2db581ffa1d7"><p local-id="1e49bc2b4ebd">Theme selection, security notes, and managed settings approval are one-time prompts.</p></li><li local-id="195ca2d61c77"><p local-id="f75ee4b84b70">Directory access approval appears the first time you launch <code>claude</code> in each new directory.</p></li></ul></details>

# ✅ Step 3: Verify

1. Open a new terminal.
2. Run `claude`. You should see the **Welcome to the ADI Main organization** message at the top.

![adi_claude_4.png](../../../assets/390342719/adi_claude_4.png){ width="379" }

1. Run `/status` and confirm it shows:

   ```text
   Login method: Claude Enterprise account
   Organization: ADI Main
   ```
2. Run `/model` and confirm the list shows standard Anthropic model names such as Sonnet and Fable.

!!! tip
    **Success criteria**

    <span id="criterion"></span><span id="confirmation"></span>

    <table ac:local-id="789e2317e08c" data-layout="default" data-table-display-mode="default"><colgroup><col style="width: 314.0px;"/><col style="width: 445.0px;"/></colgroup><tbody><tr ac:local-id="9d7a932b00f9"><th ac:local-id="3f1f62c301a9" valign="top"><p local-id="c2ace4487f3d">Criterion</p></th><th ac:local-id="a9b4413bd3de" valign="top"><p local-id="fee94801198a">Confirmation</p></th></tr><tr ac:local-id="eda18e928beb"><td ac:local-id="ec00b4f19d37" valign="top"><p local-id="c62eaf49a398">Launch</p></td><td ac:local-id="40314c3c4083" valign="top"><p local-id="41853af4619c">You can launch <code>claude</code> successfully.</p></td></tr><tr ac:local-id="221e88eddb41"><td ac:local-id="5a267e820ea2" valign="top"><p local-id="2cb00c5b403a">Organization shown</p></td><td ac:local-id="92bafbb39f7c" valign="top"><p local-id="af279b3dc6ab">Your account shows <strong>ADI Main</strong>.</p></td></tr><tr ac:local-id="cb35ab01f193"><td ac:local-id="8931b838e1b9" valign="top"><p local-id="14f4676d17ff">Status</p></td><td ac:local-id="c6f4ad9947f0" valign="top"><p local-id="a09f019edb8e"><code>/status</code> confirms <strong>Claude Enterprise account</strong>.</p></td></tr><tr ac:local-id="7b32356fcbc7"><td ac:local-id="47d8f115860f" valign="top"><p local-id="5b9b0a2ba047">Models</p></td><td ac:local-id="fded54f15d70" valign="top"><p local-id="0d790ff4136d"><code>/model</code> shows standard Anthropic model names.</p></td></tr></tbody></table>

# 🖼️ Other ways to use Claude

## 📁 Claude Code in VS Code

1. Open VS Code.
2. Open Extensions:
3. Search for **Claude Code**.

<span id="platform"></span><span id="shortcut"></span>

<table ac:local-id="5dc407186d6d" data-layout="align-start" data-table-display-mode="default" data-table-width="760"><tbody><tr ac:local-id="3278ab9e2278"><th ac:local-id="eda8d77b76bd" valign="top"><p local-id="5b6cc4a75573">Platform</p></th><th ac:local-id="7b1e9f50f52b" valign="top"><p local-id="80b13c5f24b3">Shortcut</p></th></tr><tr ac:local-id="64ed0fb30743"><td ac:local-id="11f894e08a1a" valign="top"><p local-id="c3e787ccbf58">Windows / Linux</p></td><td ac:local-id="b8922c23d276" valign="top"><p local-id="8ded4dd86ee0"><code>Ctrl+Shift+X</code></p></td></tr><tr ac:local-id="320fc2a8af14"><td ac:local-id="10c57a51919c" valign="top"><p local-id="9a0a94ea8f28">macOS</p></td><td ac:local-id="087267955f0d" valign="top"><p local-id="dada5ec7c440"><code>Cmd+Shift+X</code></p></td></tr></tbody></table>

![adi_claude_5.png](../../../assets/390342719/adi_claude_5.png){ width="547" }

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

## 🖥️ Claude Desktop and Claude on the web

Download and install Claude Desktop, or go to [claude.ai](https://claude.ai). Sign in with your full **analog.com** email address using **Continue with SSO**, then verify that **ADI Main** appears next to your name in the bottom-left corner.

To use Claude Code in Claude Desktop, select **Code** next to **Home** at the top left of the window.

![adi_claude_8.png](../../../assets/390342719/adi_claude_8.png){ width="279" }notea159e2fb89e0panel\_c1

You do not need to install Claude Code separately to use the **Code** tab in Claude Desktop. If you also want terminal access, complete the installation steps above.

You do not need to install Claude Code separately to use the **Code** tab in Claude Desktop. If you also want terminal access, complete the installation steps above.

# ▶️ Next steps

- ☐ Read the Best practices guide for model usage and token optimization.
- ☐ Explore the ADI Global Marketplace to install enterprise plugins and SDLC tools.
- ☐ Review your usage at <https://claude.ai/settings/usage>.
- ☐ Read the FAQ to understand what can be shared with Claude Code Enterprise and which features are not enabled yet.

If something is not working, see the Troubleshooting page on ADI Hub.

!!! note
    **Common cause of setup issues:** choosing **Continue with email** instead of **Continue with SSO**. Always sign in with your full **analog.com** address through SSO.
