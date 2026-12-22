# Claude Code Environment Variables

**Original:** [https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152650/Claude+Code+Environment+Variables](claude-code-enviro.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1618137045 |
| Space | CLOUDINFRA |
| Created | 2025-12-10T06:23:18.322-05:00 |
| Created by | Kieran Horan |
| Last updated | 2025-12-16T12:42:53.205-05:00 |
| Last updated by | Kieran Horan |
| Version | 5 |
| Placed under | AI |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

<span id="machine-type"></span><span id="users"></span>

| Machine Type | Users |
| --- | --- |
| Windows: Windows 11- version: 23H2  Windows: Windows 11 version 10.0.22631 | Sunil, Janani <Janani.Sunil@[analog.com](http://analog.com)>  Murdeshwar, Apekshamanoj <[Apekshamanoj.Murdeshwar@analog.com](mailto:Apekshamanoj.Murdeshwar@analog.com)>  Menon, Amrutha <[Amrutha.Menon@analog.com](mailto:Amrutha.Menon@analog.com)>  Rao, Shreyas <Shreyas.Rao@[analog.com](http://analog.com)> |
| Windows 10 Enterprise. | Anand, Aparna <[Aparna.Anand@analog.com](mailto:Aparna.Anand@analog.com)> |
| WSL Version: 2.6.1.0  WSL2 on ADI image 11.23H2 | Sunil, Janani <Janani.Sunil@[analog.com](http://analog.com)>  Santos, Jonathan <Jonathan.Santos@[analog.com](http://analog.com)>  Miclaus, Antoniu <[Antoniu.Miclaus@analog.com](mailto:Antoniu.Miclaus@analog.com)> |
| MacBook M1 Pro 16 GB RAM/1TB HDD running macOS Sequoia (15.7.2). | NG, Karthick <Karthick.NG@[analog.com](http://analog.com)>  Tiwari, Satya <Satya.Tiwari@[analog.com](http://analog.com)>  [gauri.shanker@analog.com](mailto:gauri.shanker@analog.com)  [jackson.saia@analog.com](mailto:jackson.saia@analog.com)  [onaje.baxley@analog.com](mailto:onaje.baxley@analog.com)  [paul.sori@analog.com](mailto:paul.sori@analog.com)  [avishek.choudhury@analog.com](mailto:avishek.choudhury@analog.com) |
| Linux, Ubuntu 24.04.2 LTS and is a self managed image | Sabau, Radu bogdan <Radu.Sabau@[analog.com](http://analog.com)> |
| Linux Debian 13 (current stable version – codename Trixie). Should be similar to Ubuntu 24.04 LTS. | Schmitt, Marcelo <Marcelo.Schmitt@[analog.com](http://analog.com)> |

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
