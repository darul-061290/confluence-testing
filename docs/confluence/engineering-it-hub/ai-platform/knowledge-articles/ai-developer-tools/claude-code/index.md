# Claude Code

**Original:** [https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152331/Claude+Code](index.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1496629360 |
| Space | CLOUDINFRA |
| Created | 2025-08-19T06:25:09.108-04:00 |
| Created by | Conor Hayes |
| Last updated | 2025-10-31T06:30:00.807-04:00 |
| Last updated by | Unknown User (dsingh7) |
| Version | 7 |
| Placed under | AI |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

[Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) is Anthropic’s agentic coding tool that lives in your terminal and helps you turn ideas into code faster than ever before.

### Core Features of Claude Code:

- **Build features from descriptions**: Tell Claude what you want to build in plain English. It will make a plan, write the code, and ensure it works.
- **Debug and fix issues**: Describe a bug or paste an error message. Claude Code will analyze your codebase, identify the problem, and implement a fix.
- **Navigate any codebase**: Ask anything about your team’s codebase, and get a thoughtful answer back. Claude Code maintains awareness of your entire project structure, can find up-to-date information from the web, and with [MCP](https://docs.anthropic.com/en/docs/claude-code/mcp) can pull from external datasources like Google Drive, Figma, and Slack.
- **Automate tedious tasks**: Fix fiddly lint issues, resolve merge conflicts, and write release notes. Do all this in a single command from your developer machines, or automatically in CI.

### Requirements

Before starting to use Claude Code please [request an API key for Portkey](../../../portkey/index.md), our AI gateway tool.

### Installation:

1. [Download and install Node.js 18.0 or newer](https://nodejs.org/en/download/)
2. ```bash
   npm install -g anthropic-ai/claude-code
   ```
3. Set the appropriate environment variables:
   1. For Unix:
      1. ```bash
         export ANTHROPIC_BASE_URL="https://api.portkey.ai"
         export ANTHROPIC_AUTH_TOKEN="portkey"
         export ANTHROPIC_CUSTOM_HEADERS="x-portkey-api-key: <your API key here>"
         export ANTHROPIC_MODEL='@bedrock-global/us.anthropic.claude-sonnet-4-20250514-v1:0'
         ```
   2. For Windows Powershell:
      1. ```bash
         $env:ANTHROPIC_BASE_URL="https://api.portkey.ai"
         $env:ANTHROPIC_AUTH_TOKEN="portkey"
         $env:ANTHROPIC_CUSTOM_HEADERS="x-portkey-api-key:<your API key here>"
         $env:ANTHROPIC_MODEL='@bedrock-global/us.anthropic.claude-sonnet-4-20250514-v1:0'
         ```
4. Run the "claude" command.

Please note you will need to set your environment variables for each terminal or add them to a start-up script for your shell (For Mac/Linux:  `~/.bashrc,`  `~/.zshrc, or` `~/.bash_profile. For Windows: $PROFILE or System's Environment Variables`.)

You can also run Claude Code from VS Code’s integrated terminal by configuring the same environment variables there and running the "claude" command.
