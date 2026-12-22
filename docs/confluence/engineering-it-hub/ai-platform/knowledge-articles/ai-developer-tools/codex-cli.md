# Codex CLI

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="codex-cli.md">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152953/Codex+CLI</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1528370478</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2025-09-15T07:48:01.481-04:00</td></tr><tr><th>Created by</th><td>Conor Hayes</td></tr><tr><th>Last updated</th><td>2025-09-15T08:02:52.160-04:00</td></tr><tr><th>Last updated by</th><td>Conor Hayes</td></tr><tr><th>Version</th><td>1</td></tr><tr><th>Placed under</th><td>AI</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

[Codex CLI](https://github.com/openai/codex) is OpenAI's lightweight command-line interface for interacting with AI models, ideal for developers and analysts to quickly prototype and test prompts.

### Core Features of Codex CLI

- **Rapid prototyping with natural language**: Describe what you want to build in plain English. Codex will generate code snippets, scripts, or functions tailored to your request.
- **Inline debugging and error resolution**: Paste error messages or describe issues, and Codex will help identify the root cause and suggest fixes directly in your terminal.
- **Command-line native workflow**: Use Codex directly from your shell to interact with models, test prompts, and iterate quickly without switching tools or environments.
- **Flexible model access via Portkey**: Seamlessly connect to Anthropic, OpenAI, or Gemini models (as available) using Portkey.

### Requirements

Before starting to use Codex CLI please [request an API key for Portkey](https://hub.analog.com/@/tools/portkey/), our AI gateway tool.

### Installation:

1. Follow the official quick start instructions to install Codex CLI from the [Codex GitHub repository](https://github.com/openai/codex?tab=readme-ov-file#quickstart):

   - **Using npm (recommended):**
     - `npm install -g openai/codex`
   - **Using Homebrew (macOS only):**
     - `brew install codex`
   - Alternatively, download the appropriate binary for your platform from the [GitHub Releases](https://github.com/openai/codex).
2. Create a configuration file:
   - Create a file named `config.toml` in the following location:

     - **Linux/macOS:** `~/.codex/config.toml`
     - **Windows:** `C:\Users\<your-username>\.codex\config.toml`
   - Populate the file with the following configuration, filling in the appropriate model:  

     ```
     model = "@bedrock-global/us.anthropic.claude-sonnet-4-20250514-v1:0"
     model_provider = "portkey"

     [model_providers.portkey]
     name = "portkey"
     base_url = "https://api.portkey.ai/v1"
     env_key = "PORTKEY_API_KEY"
     ```
3. Set the appropriate environment variables:
   1. For Linux/macOS:
      1. ```bash
         export PORTKEY_API_KEY="<your API key here>"
         ```
   2. For Windows Powershell:
      1. ```bash
         $env:PORTKEY_API_KEY="<your API key here>"
         ```
4. Run codex.

Please note you will need to set your environment variables for each terminal or add them to a start-up script for your shell.
