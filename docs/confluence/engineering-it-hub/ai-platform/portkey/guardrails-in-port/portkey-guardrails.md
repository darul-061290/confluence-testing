# Portkey Guardrails: Azure Content Safety + PII vs AWS Bedrock Guardrails

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="portkey-guardrails.md">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163156888/Portkey+Guardrails+Azure+Content+Safety+PII+vs+AWS+Bedrock+Guardrails</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1545593957</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2025-10-03T04:32:41.041-04:00</td></tr><tr><th>Created by</th><td>Unknown User (dsingh7)</td></tr><tr><th>Last updated</th><td>2025-10-03T04:58:41.301-04:00</td></tr><tr><th>Last updated by</th><td>Unknown User (dsingh7)</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>AI</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

A detailed, side-by-side comparison of Azure’s and AWS’s guardrail options in Portkey, how to implement them, how they differ from Azure’s built-ins, and a recommendation for our approved models.

## Context: Our Approved Models

Anthropic on Bedrock and Vertex:

- @bedrock-global/us.anthropic.claude-sonnet-4-20250514-v1:0
- @bedrock-global/us.anthropic.claude-opus-4-20250514-v1:0
- @bedrock-global/us.anthropic.claude-opus-4-1-20250805-v1:0
- @vertexai-global/anthropic.claude-sonnet-4
- @vertexai-global/anthropic.claude-opus-4
- @vertexai-global/anthropic.claude-opus-4-1

Goal: Pick one guardrail setup that works across these routes with minimal friction.

---

## What They Are

### Azure: Azure AI Content Safety + PII Detection (Portkey plugins)

- Content Safety
  - Detects: hate, self-harm, sexual, violence
  - Controls: tunable severity thresholds, optional custom blocklists
  - Applies to: inputs and outputs, across any provider routed via Portkey
- PII Detection
  - Detects: PII + optional PHI mode
  - Actions: detect or auto-redact
  - Applies to: prompts and responses, cross‑provider

### AWS: Bedrock Guardrails + Content Moderation classifier

- Guardrails policy (guardrailId + version)
  - Controls: content filters, denied topics, word filters, sensitive info (PII) controls (mask/block)
  - “Pragmatic safety” use cases: restrict unqualified medical/legal/financial advice via denied topics; customize deny messages/responses
- Best used natively with Bedrock models; can also run as Portkey pre/post checks for non‑Bedrock calls

---

## Detailed Comparison

### 1) Policy model and controls

- Azure
  - Category-based moderation (hate, self-harm, sexual, violence)
  - Custom blocklists supported
  - Separate, dedicated PII/PHI detection service
  - Fine-grained severity thresholds per category
- Bedrock
  - Unified safety policy: content filters + denied topics + word filters + PII behavior
  - Denied topics excel at preventing unqualified advice
  - PII behavior is part of the same policy (mask or block)

Takeaway: Azure separates content categories and PII into two configurable checks; Bedrock centralizes all safety levers into one reusable policy.

### 2) PII handling nuances

- Azure
  - Strong, dedicated PII/PHI detection; optional auto-redaction
  - Works on both inputs and outputs across any provider
- Bedrock
  - PII control integrated into the guardrail
  - Important: to enforce PII on inputs (prompts), configure entity behavior to BLOCK; MASK guarantees output masking only

### 3) Best fit contexts

- Azure
  - Azure stack or multi-cloud where you want standalone PII + content checks usable across providers
  - Need image moderation now or later
- Bedrock
  - AWS/Bedrock stack, or desire for a single centralized safety policy
  - Need topic restrictions (e.g., disallow unqualified advice) alongside PII controls

### 4) Modalities

- Azure Content Safety: text now, also supports image moderation
- Bedrock Guardrails: focused on text; image moderation is separate (e.g., Rekognition)

### 5) Portkey ergonomics

- Azure
  - You’ll typically configure two guardrail checks:
    - Azure Content Safety
    - Azure PII Detection
  - Each has its own parameters (severity, categories, blocklists, redact, etc.)
- Bedrock
  - One reference to your AWS guardrail (guardrailId + guardrailVersion)
  - Optional redact toggle in Portkey; policy itself lives in AWS and is reused across routes

---

## Ease of Implementation

- Azure (easy)
  - Quick integration via API Key/Entra/Managed Identity
  - Add two checks in Portkey with clear parameters
  - Minimal cloud-side prep; great cross‑provider moderation
- Bedrock (easy → medium)
  - Requires creating and managing the guardrail in AWS first (plus IAM)
  - Simple Portkey “Apply bedrock guardrail” once guardrail exists
  - Lowest friction and latency on Bedrock model calls; still applicable to non‑Bedrock via pre/post checks

**How they compare to Azure Content Filtering (enabled by default):**

- Azure Content Filtering (built into Azure OpenAI)
  - Always on by default for Azure OpenAI deployments; provides baseline safety for categories like sexual, violence, hate, self‑harm.
  - Limited configurability compared to Azure Content Safety: you don’t get custom blocklists, nuanced thresholds per category, or standalone PII redaction.
  - Scope-bound: only applies to Azure OpenAI traffic; not a cross‑provider solution via Portkey.
- Why use Azure Content Safety + PII instead
  - More control and visibility: custom blocklists, adjustable severity thresholds, explicit logs/verdicts, clear actions (detect, redact, deny).
  - Cross‑provider: can moderate prompts/responses even when you’re not using Azure OpenAI.
  - Dedicated PII/PHI support with redaction—something the default filter doesn’t provide.
- ### Azure Abuse Monitoring:

  - Platform-level monitoring by Microsoft for misuse of Azure OpenAI.
  - Not an app-level guardrail: no configurable categories, blocklists, or app actions.
  - Not a substitute for in‑app moderation.

  Bottom line: Abuse Monitoring is not an application guardrail. Use Azure Content Safety/PII or Bedrock Guardrails for enforceable, auditable policy checks.
