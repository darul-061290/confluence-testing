# Claude Code Troubleshooting Guide

**Source:** [ADI Hub troubleshooting page](../../archive-old-pages/troubleshooting/index.md), extracted . The page contains no images.

!!! info
    Most fixes require a terminal restart. After making changes: close all terminal windows, open a fresh terminal, then run `claude`.

<span id="what-you-see"></span><span id="go-to"></span>

| What you see | Go to |
| --- | --- |
| Login prompt, selected wrong option | Wrong login method |
| Browser keeps redirecting back to SSO prompt | SSO login loop |
| No “Welcome to the ADI Main organization” message | Login does not complete |
| Requests route through Portkey after Enterprise login | Still using Portkey |
| Server settings, model restrictions, or policies not showing up | Remote settings not applied |
| `claude` returns “command not found” | Claude not found on PATH |

### **User Common Issue**

**What you see:** Claude connects to an Anthropic Console or third-party account. The welcome message does not mention “the ADI Main organization,” or you see a personal username. Prompts may also fail or return errors.

**Symptom:** You selected the wrong option at the `/login` prompt, or you selected Continue with email instead of Continue with SSO. Logging in with an email address and password can create a personal organization rather than connecting you to an ADI organization.

**Fix:**

1. Run `/logout`.
2. Restart your terminal.
3. Run `claude`, then `/login`.
4. Select Option 1, “Claude account with subscription (Pro, Max, Team, or Enterprise).”
5. Type your full analog.com email address, then select Continue with SSO. Don’t select Continue with email.
6. Complete SSO authentication with your ADI credentials.
7. Select ADI Main when prompted to choose an organization, unless you received instructions naming a different one.

**Verify:**

1. Close your terminal, open a new one, and run `claude`.
2. Confirm it shows “Welcome to the ADI Main organization.”
3. Send a test prompt and confirm you get a valid response.

**What you see:** The browser opens the ADI SSO page, you authenticate, but it repeatedly redirects to the login prompt. The terminal never receives an authorization token.

**Symptom:** Browser authentication keeps redirecting without completing login. This issue is commonly encountered in Linux VDI environments, where the SSO authentication process may not complete successfully within the VDI browser.

**Fix:**

1. Run `/logout`.
2. Close all terminal windows.
3. Open a fresh terminal and run `claude`.
4. Run `/login` and authenticate using your ADI SSO credentials.

If the SSO login loop persists, particularly on Linux VDI:

![Screenshot 2026-11-26 081456.png](../../../assets/392267139/Screenshot%202026-11-26%20081456.png)

1. Run `/login` in your terminal.
2. Press `c` to copy the authentication URL displayed in the terminal.
3. Open a browser outside your Linux VDI environment.
4. Paste the copied URL into the browser and complete ADI SSO authentication.
5. Select Copy code in your browser to copy the authorization code.
6. Return to your VDI terminal and paste the authorization code when prompted.

!!! note
    **Important:** Always copy the authentication URL directly from the terminal, not the browser's address bar. Browser URLs containing localhost will not work when opened outside the VDI environment.

If the browser does not open automatically:

1. Press `c` to copy the authentication URL displayed in the terminal.
2. Paste the URL into your browser manually.
3. Complete authentication.
4. Select Copy code to copy the authorization code.
5. Paste the code back into the terminal when prompted.

**Verify:**

1. Close your terminal, open a new one, and run `claude`.
2. Confirm it displays “Welcome to the ADI Main organization.”
3. Send a test prompt and confirm you receive a valid response.

**What you see:** The browser completes SSO, but the terminal hangs or shows no welcome message. You may see a timeout or a generic error.

**Symptom:** The terminal does not confirm a successful login after you authenticate in the browser.

**Fix:**

1. Check for leftover Portkey configuration that may override the connection. See Still using Portkey. Remove if found.
2. Run `/logout`.
3. Restart your terminal.
4. Run `claude`, then `/login`.
5. Select Option 1, “Claude account with subscription (Pro, Max, Team, or Enterprise).”
6. Complete SSO authentication with your ADI credentials.

**Verify:**

1. Close your terminal, open a new one, and run `claude`.
2. Confirm it shows “Welcome to the ADI Main organization.”
3. Send a test prompt and confirm you get a valid response.

**What you see:** Errors mentioning `api.portkey.ai`, unexpected model responses, or logs showing requests going to Portkey instead of the Enterprise endpoint. You may also see authentication failures if your Portkey API key expired.

**Symptom:** Requests still route through the Portkey gateway after you complete Enterprise login.

**Fix:** A leftover `ANTHROPIC_BASE_URL` or `ANTHROPIC_AUTH_TOKEN` in your configuration overrides the Enterprise connection. Remove all Portkey references from these locations:

**Fix:** A leftover `ANTHROPIC_BASE_URL` or `ANTHROPIC_AUTH_TOKEN` in your configuration overrides the Enterprise connection. Remove all Portkey references from these locations:

**1. Run the removal script, recommended:** Follow the removal script instructions on the Migrate from Portkey page.

**If removal or restoration fails:** Verify that no Claude Code sessions are still open in any terminal or IDE, including VS Code or JetBrains, then run the script again. Open sessions can hold locks on configuration files, which stops the script from removing or restoring them.

**2. Or remove manually:** Remove these values wherever they appear:

```
"ANTHROPIC_AUTH_TOKEN": "portkey",
"ANTHROPIC_BASE_URL": "https://api.portkey.ai",
"ANTHROPIC_CUSTOM_HEADERS": "x-portkey-api-key: YOUR_API_KEY\nx-portkey-provider: @bedrock-global"
```

Check all locations for your platform.

### **💻 Windows**

**managed-settings.json:** Navigate to `DRIVE:\Program Files\ClaudeCode`. Copy `managed-settings.json` to a temp location, remove Portkey references, then replace the original. Grant administrator privileges when prompted.

**User settings.json:** Open `%USERPROFILE%\.claude\settings.json` and remove Portkey references from the `env` section.

**Environment variables:** Open System Properties > Environment Variables and remove these from both System and User variables:

```
ANTHROPIC_AUTH_TOKEN=portkey
ANTHROPIC_BASE_URL=https://api.portkey.ai
```

### **🍎 macOS**

**managed-settings.json:** Run with administrator access:

```
sudo /usr/libexec/PlistBuddy \
 -c "Delete :env:ANTHROPIC_AUTH_TOKEN" \
 "/Library/Managed Preferences/com.anthropic.claudecode.plist"

sudo /usr/libexec/PlistBuddy \
 -c "Delete :env:ANTHROPIC_BASE_URL" \
 "/Library/Managed Preferences/com.anthropic.claudecode.plist"

sudo /usr/libexec/PlistBuddy \
 -c "Delete :env:ANTHROPIC_CUSTOM_HEADERS" \
 "/Library/Managed Preferences/com.anthropic.claudecode.plist"
```

**User settings.json:** Open `~/.claude/settings.json` and remove Portkey references from the `env` section.

**Environment variables:** Remove these from your shell startup files, such as `~/.bashrc`, `~/.zshrc`, or `~/.profile`:

```
ANTHROPIC_AUTH_TOKEN=portkey
ANTHROPIC_BASE_URL=https://api.portkey.ai
```

### **🐧 Linux / WSL**

**managed-settings.json:** Run `find / -name "managed-settings.json" 2>/dev/null` to locate the file, then run `sudo nano managed-settings.json` to remove Portkey lines.

**User settings.json:** Open `~/.claude/settings.json` and remove Portkey references from the `env` section.

**Environment variables:** Remove these from your shell startup files, such as `~/.bashrc`, `~/.zshrc`, or `~/.profile`:

```
ANTHROPIC_AUTH_TOKEN=portkey
ANTHROPIC_BASE_URL=https://api.portkey.ai
```

**Verify:**

1. Close your terminal, open a new one, and run `claude`.
2. Confirm it shows “Welcome to the ADI Main organization.” If it does not, run `/login` and authenticate again.
3. Send a test prompt and confirm you get a valid response with no Portkey errors.

**What you see:** Claude does not show “Welcome to the ADI Main organization” on launch. You can select restricted models, or organization settings appear missing from your session.

**Symptom:** Server-pushed configuration does not take effect after a successful Enterprise login.

**Fix:** Claude Code writes `remote-settings.json` only after a successful Enterprise login. If the file does not exist or contains outdated content:

1. Confirm you see “Welcome to the ADI Main organization” when launching `claude`. If not, fix your login first. See the login sections above.
2. Run `/logout`.
3. Restart your terminal.
4. Run `claude` and complete `/login` again. Claude Code downloads fresh server configuration on each new login.

`remote-settings.json` location:

<span id="platform"></span><span id="path"></span>

| Platform | Path |
| --- | --- |
| Windows | `C:\Users\USERNAME\.claude\remote-settings.json` |
| WSL / macOS / Linux | `~/.claude/remote-settings.json` |

**Verify:**

1. Check that `remote-settings.json` exists at the path above with a recent modification timestamp.
2. Open it and confirm it contains your organization’s expected settings.
3. Close your terminal, open a new one, and run `claude`. Confirm it shows “Welcome to the ADI Main organization.”
4. Send a test prompt and confirm the system enforces restricted models or policies.

**What you see:**

<span id="windows-claude-is-not-recognized-as-an-internal-or-external-command-operable-program-or-batch-file-macos-linux-claude-command-not-found"></span>

|  |
| --- |
| - Windows: `'claude' is not recognized as an internal or external command, operable program or batch file.` - macOS/Linux: `claude: command not found` |

**Symptom:** Your system cannot find the `claude` binary after installation.

**Fix:** The installer places the binary in a directory that your system PATH may not include.

### **🪟 Windows**

**Default install location:** `%USERPROFILE%\.claude\bin`

**Add to PATH for current session:**

```
$env:Path += ";$env:USERPROFILE\.claude\bin"
```

**Make permanent:** Add `%USERPROFILE%\.claude\bin` to your User PATH through System Properties > Environment Variables, then restart your terminal.

### **🍎 macOS / Linux**

**Default install location:** `~/.local/bin`

**Add to PATH for current session:**

```bash
export PATH="$HOME/.local/bin:$PATH"
```

**Make permanent:** Add the line above to your shell profile, such as `~/.bashrc`, `~/.zshrc`, or `~/.profile`, then restart your terminal.

**Verify:**

1. Restart your terminal.
2. Run `claude --version`. It prints the installed version number.

When multiple configuration files exist, Claude Code applies them in this order. Highest priority wins.

<span id="file"></span><span id="owner"></span><span id="priority"></span>

| File | Owner | Priority |
| --- | --- | --- |
| `remote-settings.json` | Claude Code Enterprise, server pushes this | Highest |
| `managed-settings.json` | IT administrator | High |
| `settings.json`, user level | Developer | Medium |
| `settings.json`, project level | Developer | Low |
| Environment variables | Developer / IT administrator | Varies |

A higher priority file always overrides a conflicting lower priority file. Use this table to identify why a setting does not take effect.
