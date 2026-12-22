# Claude Code Metrics Environment Settings

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="claude-code-metric.md">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152928/Claude+Code+Metrics+Environment+Settings</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1582100809</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2025-11-12T09:16:39.748-05:00</td></tr><tr><th>Created by</th><td>Denis Looby</td></tr><tr><th>Last updated</th><td>2025-11-12T09:56:39.435-05:00</td></tr><tr><th>Last updated by</th><td>Denis Looby</td></tr><tr><th>Version</th><td>1</td></tr><tr><th>Placed under</th><td>AI</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Enabling Metrics Collection

A number of env variables need to be set to enable the sending of metrics from claude.

To enable wide collection of metrics the best way to do this is probably using the managed-settings.json option.

As documented [settings-precedence](https://code.claude.com/docs/en/settings#settings-precedence) the managed-settings takes precedence over any other settings.

It would be a good place to put common settings users won't want to change.

Here is an example managed-settings.json

```js
{
  "env": {
    "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
    "OTEL_METRICS_EXPORTER": "otlp",
    "OTEL_EXPORTER_OTLP_ENDPOINT": "https://otel-collector-http-claude-telemetry.apps.openshift-dev.engsvc.analog.com",
    "OTEL_EXPORTER_OTLP_PROTOCOL": "http/protobuf",
    "ANTHROPIC_AUTH_TOKEN": "portkey",
    "ANTHROPIC_BASE_URL":"https://api.portkey.ai",
    "ANTHROPIC_API_KEY": "dummy-key-for-metrics"
  }
}
```

In testing the ANTHROPIC\_API\_KEY was required to be set or the metrics would not be sent, it appears to check for this value being set even if it isn't used.

To get more useful metrics setting OTEL\_RESOURCE\_ATTRIBUTES allows extra attributes to be attached to metrics.

As these are probably more user specific these would go in the users settings.json in their home directory.

Here is an example settings.json

```js
{
  "env": {
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "@bedrock-global/us.anthropic.claude-opus-4-1-20250805-v1:0",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "@bedrock-global/us.anthropic.claude-sonnet-4-5-20250929-v1:0",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "@bedrock-global/us.anthropic.claude-haiku-4-5-20251001-v1:0",
    "ANTHROPIC_CUSTOM_HEADERS":"x-portkey-api-key:API_KEY_VALUE",
    "OTEL_RESOURCE_ATTRIBUTES": "user.email=user.email@analog.com"
  }
}
```

In testing on MacOS these settings in /Library/Application Support/ClaudeCode/managed-settings.json and ~/.claude/settings.json combined to enable claude with metrics and the correct model and resource attributes.
