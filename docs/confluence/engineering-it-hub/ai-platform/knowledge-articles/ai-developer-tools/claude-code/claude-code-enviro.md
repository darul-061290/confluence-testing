# Claude Code Environment Variables

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="claude-code-enviro.md">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152650/Claude+Code+Environment+Variables</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1618137045</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2025-12-10T06:23:18.322-05:00</td></tr><tr><th>Created by</th><td>Kieran Horan</td></tr><tr><th>Last updated</th><td>2025-12-16T12:42:53.205-05:00</td></tr><tr><th>Last updated by</th><td>Kieran Horan</td></tr><tr><th>Version</th><td>5</td></tr><tr><th>Placed under</th><td>AI</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

<span id="machine-type"></span><span id="users"></span>

<table class="wrapped"><colgroup><col/><col/></colgroup><tbody><tr><th scope="col">Machine Type</th><th scope="col">Users</th></tr><tr><td><p>Windows: Windows 11- version: 23H2</p><p>Windows: Windows 11 version 10.0.22631</p></td><td><p>Sunil, Janani &lt;Janani.Sunil@<a href="http://analog.com">analog.com</a>&gt;</p><p>Murdeshwar, Apekshamanoj &lt;<a href="mailto:Apekshamanoj.Murdeshwar@analog.com">Apekshamanoj.Murdeshwar@analog.com</a>&gt;</p><p>Menon, Amrutha &lt;<a href="mailto:Amrutha.Menon@analog.com">Amrutha.Menon@analog.com</a>&gt;</p><p>Rao, Shreyas &lt;Shreyas.Rao@<a href="http://analog.com">analog.com</a>&gt;</p></td></tr><tr><td><p>Windows 10 Enterprise.</p></td><td><p>Anand, Aparna &lt;<a href="mailto:Aparna.Anand@analog.com">Aparna.Anand@analog.com</a>&gt;</p></td></tr><tr><td><p>WSL Version: 2.6.1.0</p><p>WSL2 on ADI image 11.23H2</p></td><td><p>Sunil, Janani &lt;Janani.Sunil@<a href="http://analog.com">analog.com</a>&gt;</p><p>Santos, Jonathan &lt;Jonathan.Santos@<a href="http://analog.com">analog.com</a>&gt;</p><p>Miclaus, Antoniu &lt;<a href="mailto:Antoniu.Miclaus@analog.com">Antoniu.Miclaus@analog.com</a>&gt;</p></td></tr><tr><td><p>MacBook M1 Pro 16 GB RAM/1TB HDD running macOS Sequoia (15.7.2).</p></td><td><p>NG, Karthick &lt;Karthick.NG@<a href="http://analog.com">analog.com</a>&gt;</p><p>Tiwari, Satya &lt;Satya.Tiwari@<a href="http://analog.com">analog.com</a>&gt;</p><p><a href="mailto:gauri.shanker@analog.com">gauri.shanker@analog.com</a></p><p><a href="mailto:jackson.saia@analog.com">jackson.saia@analog.com</a></p><p><a href="mailto:onaje.baxley@analog.com">onaje.baxley@analog.com</a></p><p><a href="mailto:paul.sori@analog.com">paul.sori@analog.com</a></p><p><a href="mailto:avishek.choudhury@analog.com">avishek.choudhury@analog.com</a></p></td></tr><tr><td>Linux, Ubuntu 24.04.2 LTS and is a self managed image</td><td>Sabau, Radu bogdan &lt;Radu.Sabau@<a href="http://analog.com">analog.com</a>&gt;</td></tr><tr><td>Linux Debian 13 (current stable version – codename Trixie). Should be similar to Ubuntu 24.04 LTS.</td><td>Schmitt, Marcelo &lt;Marcelo.Schmitt@<a href="http://analog.com">analog.com</a>&gt;</td></tr></tbody></table>

Requirements

- Initially 50 users based in Romania but if the POC is successful It will be all developers
- Push this file called **managed-settings.json**

- to /Library/Application Support/ClaudeCode/managed-settings.json on macOS
- C:\ProgramData\ClaudeCode\managed-settings.json on Windows
- /etc/claude-code/managed-settings.jsonon Linux/WSL.
- All of the info is static with the exception of OTEL\_RESOURCE\_ATTRIBUTES which has the users email address. Glen mentioned that in previous projects, IT has a way to customize this file with the email address on a per-user basis. If, for some reason, that's not feasible then we could omit that value and tell users to set it themselves in their ~/.claude/settings.json.
- We also need to figure out how the following will get handled as it will be unique per user

- "ANTHROPIC\_MODEL":"@bedrock-global/us.anthropic.claude-haiku-4-5-20251001-v1:0",
- "ANTHROPIC\_CUSTOM\_HEADERS":"x-portkey-api-key:<<key>>"

managed-settings.json

```powershell
{
  "env": {
    "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
    "OTEL_METRICS_EXPORTER": "otlp",
    "OTEL_EXPORTER_OTLP_ENDPOINT": "http://10.142.250.55:4317",
    "OTEL_EXPORTER_OTLP_PROTOCOL": "grpc",
    "OTEL_LOGS_EXPORTER": "otlp",
    "OTEL_RESOURCE_ATTRIBUTES": "user.email=<<adi email address>>",
    "ANTHROPIC_AUTH_TOKEN": "portkey",
    "ANTHROPIC_BASE_URL":"https://api.portkey.ai"
   }
}
```
