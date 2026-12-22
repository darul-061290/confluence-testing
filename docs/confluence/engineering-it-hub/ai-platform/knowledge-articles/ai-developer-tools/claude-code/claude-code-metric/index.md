# Claude Code Metrics

**Original:** [https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152711/Claude+Code+Metrics](index.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1545580248 |
| Space | CLOUDINFRA |
| Created | 2025-10-01T12:46:25.571-04:00 |
| Created by | Denis Looby |
| Last updated | 2025-11-12T09:58:29.395-05:00 |
| Last updated by | Denis Looby |
| Version | 6 |
| Placed under | AI |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

# Metrics overview

Claude code CLI supports exporting metric using the open telemetry standard. These can be send to any OTel collector.

The export can be enabled by the setting of environment variables or through the managed-settings.json.

More details on the environment setting at [Claude Code Metrics Environment Settings](claude-code-metric.md)

Further details on the available metrics can be found at [Monitoring - Claude Docs](https://docs.claude.com/en/docs/claude-code/monitoring-usage#configuration-details)

The main metrics then are

<span id="metric-name"></span><span id="description"></span><span id="unit"></span>

| Metric Name | Description | Unit |
| --- | --- | --- |
| `claude_code.session.count` | Count of CLI sessions started | count |
| `claude_code.lines_of_code.count` | Count of lines of code modified | count |
| `claude_code.pull_request.count` | Number of pull requests created | count |
| `claude_code.commit.count` | Number of git commits created | count |
| `claude_code.cost.usage` | Cost of the Claude Code session | USD |
| `claude_code.token.usage` | Number of tokens used | tokens |
| `claude_code.code_edit_tool.decision` | Count of code editing tool permission decisions | count |
| `claude_code.active_time.total` | Total active time in seconds | s |

Some of these have some extra details, for example the lines\_of\_code.count has a type to show added and removed lines of code.

The metrics in this case refer only to actions performed by Claude directly.

So when it says git commits created this only counts when Claude creates the commit and runs the git commands likewise with the pull requests which requires Claude to be the one to open the pull request.

Likewise lines of code is **only code directly modified by Claude.**

Anything a user does outside of Claude like editing the file themselves or commiting to git themselves will not be counted.

These metrics are very similar to ones that Claude prints at the end of a CLI session.

# Gathering the metrics

There is an metrics exporter option that can be set to prometheus instead of otlp but this creates an endpoint on the localhost that prometheus then needs to scrape which isn't a scalable option.

So an OpenTelemetry collector is required as an endpoint. Versions of prometheus > v3.0.0 support exposing and OTel endpoint. This is disabled by default as it is unsecured.

Another option is run the open telemetery collector and use it's prometheus export which provides a scrape target for prometheus and lets you customise some of the mappings of attributes.

For testing I've used a docker compose stack with OpenTelemetry collector and prometheus.

# Connecting metrics to users

The metrics have a number of attributes associated with them by default.

### Standard Attributes

All metrics and events share these standard attributes:

<span id="attribute"></span><span id="description"></span><span id="controlled-by"></span>

| Attribute | Description | Controlled By |
| --- | --- | --- |
| `session.id` | Unique session identifier | `OTEL_METRICS_INCLUDE_SESSION_ID` (default: true) |
| `app.version` | Current Claude Code version | `OTEL_METRICS_INCLUDE_VERSION` (default: false) |
| `organization.id` | Organization UUID (when authenticated) | Always included when available |
| `user.account_uuid` | Account UUID (when authenticated) | `OTEL_METRICS_INCLUDE_ACCOUNT_UUID` (default: true) |
| `terminal.type` | Terminal type (e.g., `iTerm.app`, `vscode`, `cursor`, `tmux`) | Always included when detected |

And some standard service information

- `service.name`: `claude-code`
- `service.version`: Current Claude Code version
- `os.type`: Operating system type (e.g., `linux`, `darwin`, `windows`)
- `os.version`: Operating system version string
- `host.arch`: Host architecture (e.g., `amd64`, `arm64`)
- `wsl.version`: WSL version number (only present when running on Windows Subsystem for Linux)
- Meter Name: `com.anthropic.claude_code`

The user.id is a hash and it isn't clear how that is generated so it may not be useful.

It is possible to attach additional attributes to each metric using an environment variable OTEL\_RESOURCE\_ATTRIBUTES

Example: export OTEL\_RESOURCE\_ATTRIBUTES="department=engineering,[team.id](http://team.id)=platform,cost\_center=eng-123,user.email=denis.looby@analog.com"

This could be used to filter metrics by user or department. The caveat is that this needs to be set in the environment or in the managed-settings.json in each place claude is used.

# Sample dashboards

*[attachment not copied: image-2025-10-2\_17-46-1.png]* [open the file](../../../../../../assets/163152711/image-2025-10-2_17-46-1.png)

# *[attachment not copied: image-2025-10-2\_18-43-39.png]* [open the file](../../../../../../assets/163152711/image-2025-10-2_18-43-39.png)

# Raw metrics in prometheus format

```
# HELP claude_code_active_time_seconds_total Total active time in seconds
# TYPE claude_code_active_time_seconds_total counter
claude_code_active_time_seconds_total{host_arch="amd64",job="claude/claude-code",os_type="linux",os_version="6.6.87.2-microsoft-standard-WSL2",otel_scope_name="com.anthropic.claude_code",otel_scope_schema_url="",otel_scope_version="2.0.1",service_name="claude-code",service_namespace="claude",service_version="dev",session_id="a40953be-2c6f-41e2-99b8-df8c316055bc",terminal_type="windows-terminal",type="cli",user_email="denis.looby@analog.com",user_id="7285b35e66401c056e9bcb9cca21b18517312340da4a00b628792ae0ae95bc72",wsl_version="2"} 45.301 1759424490764
claude_code_active_time_seconds_total{host_arch="amd64",job="claude/claude-code",os_type="linux",os_version="6.6.87.2-microsoft-standard-WSL2",otel_scope_name="com.anthropic.claude_code",otel_scope_schema_url="",otel_scope_version="2.0.1",service_name="claude-code",service_namespace="claude",service_version="dev",session_id="a40953be-2c6f-41e2-99b8-df8c316055bc",terminal_type="windows-terminal",type="user",user_email="denis.looby@analog.com",user_id="7285b35e66401c056e9bcb9cca21b18517312340da4a00b628792ae0ae95bc72",wsl_version="2"} 42.80200000000001 1759424434342
# HELP claude_code_code_edit_tool_decision_total Count of code editing tool permission decisions (accept/reject) for Edit, Write, and NotebookEdit tools
# TYPE claude_code_code_edit_tool_decision_total counter
claude_code_code_edit_tool_decision_total{decision="accept",host_arch="amd64",job="claude/claude-code",language="JSON",os_type="linux",os_version="6.6.87.2-microsoft-standard-WSL2",otel_scope_name="com.anthropic.claude_code",otel_scope_schema_url="",otel_scope_version="2.0.1",service_name="claude-code",service_namespace="claude",service_version="dev",session_id="a40953be-2c6f-41e2-99b8-df8c316055bc",source="user_temporary",terminal_type="windows-terminal",tool_name="Edit",user_email="denis.looby@analog.com",user_id="7285b35e66401c056e9bcb9cca21b18517312340da4a00b628792ae0ae95bc72",wsl_version="2"} 1 1759423471368
# HELP claude_code_cost_usage_USD_total Cost of the Claude Code session
# TYPE claude_code_cost_usage_USD_total counter
claude_code_cost_usage_USD_total{host_arch="amd64",job="claude/claude-code",model="@vertexai-global/anthropic.claude-sonnet-4@20250514",os_type="linux",os_version="6.6.87.2-microsoft-standard-WSL2",otel_scope_name="com.anthropic.claude_code",otel_scope_schema_url="",otel_scope_version="2.0.1",service_name="claude-code",service_namespace="claude",service_version="dev",session_id="a40953be-2c6f-41e2-99b8-df8c316055bc",terminal_type="windows-terminal",user_email="denis.looby@analog.com",user_id="7285b35e66401c056e9bcb9cca21b18517312340da4a00b628792ae0ae95bc72",wsl_version="2"} 0.28687065 1759424490764
# HELP claude_code_lines_of_code_count_total Count of lines of code modified, with the 'type' attribute indicating whether lines were added or removed
# TYPE claude_code_lines_of_code_count_total counter
claude_code_lines_of_code_count_total{host_arch="amd64",job="claude/claude-code",os_type="linux",os_version="6.6.87.2-microsoft-standard-WSL2",otel_scope_name="com.anthropic.claude_code",otel_scope_schema_url="",otel_scope_version="2.0.1",service_name="claude-code",service_namespace="claude",service_version="dev",session_id="a40953be-2c6f-41e2-99b8-df8c316055bc",terminal_type="windows-terminal",type="added",user_email="denis.looby@analog.com",user_id="7285b35e66401c056e9bcb9cca21b18517312340da4a00b628792ae0ae95bc72",wsl_version="2"} 260 1759423471368
claude_code_lines_of_code_count_total{host_arch="amd64",job="claude/claude-code",os_type="linux",os_version="6.6.87.2-microsoft-standard-WSL2",otel_scope_name="com.anthropic.claude_code",otel_scope_schema_url="",otel_scope_version="2.0.1",service_name="claude-code",service_namespace="claude",service_version="dev",session_id="a40953be-2c6f-41e2-99b8-df8c316055bc",terminal_type="windows-terminal",type="removed",user_email="denis.looby@analog.com",user_id="7285b35e66401c056e9bcb9cca21b18517312340da4a00b628792ae0ae95bc72",wsl_version="2"} 0 1759423471368
# HELP claude_code_token_usage_tokens_total Number of tokens used
# TYPE claude_code_token_usage_tokens_total counter
claude_code_token_usage_tokens_total{host_arch="amd64",job="claude/claude-code",model="@vertexai-global/anthropic.claude-sonnet-4@20250514",os_type="linux",os_version="6.6.87.2-microsoft-standard-WSL2",otel_scope_name="com.anthropic.claude_code",otel_scope_schema_url="",otel_scope_version="2.0.1",service_name="claude-code",service_namespace="claude",service_version="dev",session_id="a40953be-2c6f-41e2-99b8-df8c316055bc",terminal_type="windows-terminal",type="cacheCreation",user_email="denis.looby@analog.com",user_id="7285b35e66401c056e9bcb9cca21b18517312340da4a00b628792ae0ae95bc72",wsl_version="2"} 61325 1759424490764
claude_code_token_usage_tokens_total{host_arch="amd64",job="claude/claude-code",model="@vertexai-global/anthropic.claude-sonnet-4@20250514",os_type="linux",os_version="6.6.87.2-microsoft-standard-WSL2",otel_scope_name="com.anthropic.claude_code",otel_scope_schema_url="",otel_scope_version="2.0.1",service_name="claude-code",service_namespace="claude",service_version="dev",session_id="a40953be-2c6f-41e2-99b8-df8c316055bc",terminal_type="windows-terminal",type="cacheRead",user_email="denis.looby@analog.com",user_id="7285b35e66401c056e9bcb9cca21b18517312340da4a00b628792ae0ae95bc72",wsl_version="2"} 60953 1759424490764
claude_code_token_usage_tokens_total{host_arch="amd64",job="claude/claude-code",model="@vertexai-global/anthropic.claude-sonnet-4@20250514",os_type="linux",os_version="6.6.87.2-microsoft-standard-WSL2",otel_scope_name="com.anthropic.claude_code",otel_scope_schema_url="",otel_scope_version="2.0.1",service_name="claude-code",service_namespace="claude",service_version="dev",session_id="a40953be-2c6f-41e2-99b8-df8c316055bc",terminal_type="windows-terminal",type="input",user_email="denis.looby@analog.com",user_id="7285b35e66401c056e9bcb9cca21b18517312340da4a00b628792ae0ae95bc72",wsl_version="2"} 2 1759424490764
claude_code_token_usage_tokens_total{host_arch="amd64",job="claude/claude-code",model="@vertexai-global/anthropic.claude-sonnet-4@20250514",os_type="linux",os_version="6.6.87.2-microsoft-standard-WSL2",otel_scope_name="com.anthropic.claude_code",otel_scope_schema_url="",otel_scope_version="2.0.1",service_name="claude-code",service_namespace="claude",service_version="dev",session_id="a40953be-2c6f-41e2-99b8-df8c316055bc",terminal_type="windows-terminal",type="output",user_email="denis.looby@analog.com",user_id="7285b35e66401c056e9bcb9cca21b18517312340da4a00b628792ae0ae95bc72",wsl_version="2"} 2574 1759424490764
```
