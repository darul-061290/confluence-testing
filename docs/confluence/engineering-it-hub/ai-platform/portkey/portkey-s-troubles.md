# Portkey's Troubleshooting – Common Errors, Meanings, and Resolutions:

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="portkey-s-troubles.md">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163153295/Portkey+s+Troubleshooting+%E2%80%93+Common+Errors+Meanings+and+Resolutions</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1550980985</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2025-10-06T14:48:03.818-04:00</td></tr><tr><th>Created by</th><td>Unknown User (dsingh7)</td></tr><tr><th>Last updated</th><td>2025-10-30T12:56:40.848-04:00</td></tr><tr><th>Last updated by</th><td>Unknown User (dsingh7)</td></tr><tr><th>Version</th><td>5</td></tr><tr><th>Placed under</th><td>AI</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**404 | requested entity was not found**:

- What it means:

The target model/resource/path does not exist in the region or the resource name is wrong.

- Typical causes:
  - Wrong model name or inference profile ID.
  - Wrong region/endpoint.
  - Incorrect endpoint method (e.g., using rawPredict when the API expects countTokens).
- Ownership: our
- How to fix (Vertex AI example):
  - Use the correct endpoint pattern for counting tokens:
    - projects/{project}/locations/{location}/publishers/{provider}/models/{model}:countTokens
    - Example (Anthropic via Vertex): .../locations/us-central1/publishers/anthropic/models/claude-3-5-sonnet-20241022:countTokens
  - Ensure region matches the model availability (e.g., us-central1 for Vertex models, “global” is not a valid data plane for some routes).
  - Verify the model resource exists

**Not authorized to perform: bedrock:counttokens**:

- What it means:
  - The assumed IAM role lacks Bedrock runtime permissions (CountTokens and/or Invoke).
- Ownership: our
- How to fix:
  - Add Bedrock runtime permissions to the role Portkey assumes (or your app role).
  - If using inference profiles, you can scope Resource to specific ARNs once tested.

**The request signature we calculated does not match the signature you provided (SigV4):**

- What it means:
  - AWS SigV4 canonical request mismatch (headers, path encoding, region/service name, body hash).
- Typical causes:
  - Signing for the wrong region or service (must sign “bedrock” while calling [bedrock-runtime.us-east-1.amazonaws.com](http://bedrock-runtime.us-east-1.amazonaws.com)).
  - Canonical path encoding mismatch (v1:0 must be encoded as v1%3a0 exactly).
  - Body changed after signing (x-amz-content-sha256 mismatch).
  - Clock skew.
- Ownership: our
- How to fix:
  - Prefer AWS SDK signing (boto3/botocore) instead of custom signing.
  - If manual signing:
    - Service = bedrock, Host = bedrock-runtime.{region}.[amazonaws.com](http://amazonaws.com)
    - Canonical path: encode exactly as sent (e.g., /model/us.anthropic.claude-sonnet-4-{num}-v1%3a0/invoke-with-response-stream)
    - Include host, content-type, x-amz-date, x-amz-security-token (if STS), x-amz-content-sha256
    - Ensure system clock is accurate.

**Anthropic error: the requested model does not serve requests restricted by VPCSC:**

- What it means:
  - The model/profile doesn’t support your environment’s network posture (e.g., GCP VPC Service Controls or equivalent restriction).
- Ownership: provider policy or our environment choice
- How to fix:
  - If using Vertex, either:
    - Use a model version compatible with VPC-SC, or
    - Call without VPC-SC restriction for that model, or
    - Route via a supported inference profile in your region.
  - If calling Anthropic direct, disable the network restriction or select a compatible model/route.

**Invalid response received from Bedrock: “Network connection lost” (500):**

- What it means:
  - Transient upstream/network failure. The payload even returned an “html-message,” which can happen when an edge or proxy returns a non-JSON error page.
- Ownership: provider (transient) — category: provider\_service
- How to fix:
  - Add robust retries with exponential backoff + jitter (e.g., 2, 4, 8, up to 32s).
  - Implement timeouts separately for connect/read and retry on idempotent operations.
  - Capture and log request IDs (x-amzn-requestid) for support when issues persist.
  - Consider a fallback (e.g., switch to non-streaming invoke when streaming fails repeatedly).

**RESOURCE\_EXHAUSTED | 429:**

- What it means:
  - Rate/throughput or quota exceeded for the model/region/project.
- Ownership: our — category: quota\_throttling
- How to fix:
  - Add client-side backoff and retry-on-429 with jitter and a max retries cap.
  - Reduce concurrency or implement a token bucket/queue.
  - Request quota increases.
  - Validate you’re using the right location.

**Anthropic error: undefined:**

- What it means:
  - Upstream returned an opaque error or our parser saw an empty message.
- Ownership: provider or parsing path
- How to fix:
  - Ensure the full raw response is logged.
  - Capture provider request\_id and include it in logs (if not already).
  - If frequent, open a support ticket with the raw response and timestamps.

**Vertex AI: invalid\_request\_error — “max\_tokens: field required”**

- Signature: invalid\_request\_error | vertex-ai error: max\_tokens: field required
- Blame/Category: user | user\_input
- Status: 400
- What it means:
  - The Anthropic-on-Vertex raw/stream request is missing max\_tokens (required).
- Why it happens:
  - Vertex’s “publishers/anthropic” routes accept Anthropic-native payload, which requires max\_tokens.
- How to fix:
  - Include a positive integer max\_tokens in the request body.
  - Example (schema shape simplified):  
    {  
    "anthropic\_version": "vertex-2023-10-16",  
    "messages": [{"role":"user","content":"..."}],  
    "max\_tokens": 1024  
    }

**Bedrock: “The content field in the message object at messages.{n} is empty”**

- Signature: bedrock error: the content field in the message object at messages.{num} is empty
- Blame/Category: user | user\_input
- Status: 400
- What it means:
  - messages[i].content is present but empty.
- How to fix:
  - Provide at least one ContentBlock in each message.
  - Example (Bedrock Converse minimal):  
    {  
    "modelId": "anthropic.claude-sonnet-4-20250514-v1:0",  
    "messages": [  
    { "role": "user", "content": [ { "type": "text", "text": "Your prompt" } ] }  
    ]  
    }

**Bedrock: “The text field in the ContentBlock … is blank”**

- Signature: bedrock error: the text field in the contentblock object … is blank
- Blame/Category: user | user\_input
- Status: 400
- What it means:
  - You sent an empty text field in messages[0].content[0].text.
- How to fix:
  - Ensure every text ContentBlock has non-empty text, or remove empty blocks.

**Bedrock: “toolConfig.tools must have length ≥ 1”**

- Signature: bedrock error: value at 'toolConfig.tools' must have length ≥ 1
- Blame/Category: user | user\_input
- Status: 400
- What it means:
  - toolConfig present but tools array is empty.
- How to fix:
  - Either remove toolConfig entirely, or include at least one tool.
  - Example (shape varies by tool type):  
    "toolConfig": { "tools": [ { "toolSpec": { "name": "my\_tool" } } ] }

**Bedrock: “The security token included in the request is invalid”**

- Signature: bedrock error: the security token included in the request is invalid
- Blame/Category: our | auth\_config
- Status: 403
- What it means:
  - STS session token is missing/expired/invalid or role assumption failed.
- How to fix:
  - Refresh credentials; ensure AWS\_ACCESS\_KEY\_ID, AWS\_SECRET\_ACCESS\_KEY, AWS\_SESSION\_TOKEN are consistent and unexpired.
  - If assuming a role (Portkey-assumerole), validate trust policy and session duration.
  - Ensure the system clock is accurate (SigV4 is time-bound).
  - Quick sanity:
    - aws sts get-caller-identity — should succeed

**Bedrock: “Too many tokens, please wait before trying again” (rate)**

- Signature: bedrock error: too many tokens, please wait before trying again
- Blame/Category: our | quota\_throttling
- Status: 429
- What it means:
  - Account or model token-per-second budget exceeded.
- How to fix:
  - Add exponential backoff with jitter on 429; reduce concurrency.
  - Consider a token budget/queue, or request a quota increase.

**Bedrock: “Model is getting throttled” (capacity)**

- Signature: bedrock error: model is getting throttled. try your request again.
- Blame/Category: provider | provider\_service
- Status: 503
- What it means:
  - Provider-side capacity limits at the model tier.
- How to fix:
  - Retry with backoff and jitter; reduce burst concurrency.
  - If persistent, open a support ticket or switch to an alternative model/profile temporarily.

**Bedrock: “Too many connections, please wait before trying again”**

- Signature: bedrock error: too many connections, please wait before trying again.
- Blame/Category: provider | provider\_service
- Status: 503
- What it means:
  - Server-side connection limit reached (often with streaming).
- How to fix:
  - Throttle concurrent streaming sessions; reuse HTTP connections (keep-alive).
  - Stagger starts; implement client-side connection pooling.

**Anthropic (Vertex): “Prompt is too long”**

- Signature: invalid\_request\_error | anthropic error: prompt is too long
- Blame/Category: user | user\_input
- Status: 413
- What it means:
  - Input exceeds the model’s context window.
- How to fix:
  - Truncate/summarize inputs; reduce system/tool texts; consider a higher-context model if needed.

**Azure OpenAI: "max\_tokens is not supported with this model. Use max\_completion\_tokens instead"**

- Signature: `invalid_request_error | unsupported_parameter | azure-openai error: unsupported parameter: 'max_tokens' is not supported with this model. use 'max_completion_tokens' instead.`
- Blame/Category: user | user\_input  
  Status: 400
- What it means:  
  Newer Azure OpenAI reasoning models (o1, o3, o4, gpt-5 series) require `max_completion_tokens` instead of the legacy `max_tokens` parameter.
- Affected models:  
  o1, o3, o3-mini, o4-mini, gpt-5, gpt-5-mini, gpt-5-nano
- How to fix:

{

  "messages": [*...*],

  "max\_completion\_tokens": 1024  // ← Use this instead of max\_tokens

}

**Azure OpenAI: "temperature does not support {value} with this model. Only the default (1) value is supported"**

- Signature: `invalid_request_error | unsupported_value | azure-openai error: unsupported value: 'temperature' does not support {value} with this model. only the default (1) value is supported.`
- Blame/Category: user | user\_input  
  Status: 400
- What it means:  
  Some reasoning models only accept `temperature: 1` (the default); custom values like `0.1` are rejected.
- Affected models:  
  o3, o4-mini, gpt-5, gpt-5-mini, gpt-5-nano
- How to fix:
  - Remove the `temperature` parameter entirely, or
  - Set `"temperature": 1`

A**zure OpenAI: "temperature is not supported with this model"**

- Signature: `invalid_request_error | unsupported_parameter | azure-openai error: unsupported parameter: 'temperature' is not supported with this model.`
- Blame/Category: user | user\_input  
  Status: 400
- What it means:  
  The model does not accept the `temperature` parameter at all (stricter than the previous error).
- Affected models:  
  o1, o3-mini
- How to fix:  
  Remove `temperature` from your request body entirely.

**Azure OpenAI: "The contents are not filtered" (content\_filter\_error)**

- Signature: `content_filter_error | the contents are not filtered`
- Blame/Category: unknown | unknown  
  Status: 200 ⚠️
- What it means:  
  Azure's content safety filter blocked the request, but the HTTP status is `200` (not an error status). The actual error is in the response body.
- How to fix:
  - Check the response body for `content_filter_result` or similar fields.
  - Adjust your input to comply with Azure's content policy.
  - If legitimate content is blocked, consider requesting an exception or adjusting filter settings in Azure Portal.

**Bedrock: "The system encountered an unexpected error during processing"**

- Signature: `bedrock error: the system encountered an unexpected error during processing. try your request again.`
- Blame/Category: provider | provider\_service  
  Status: 500
- What it means:  
  Generic internal server error from Bedrock.
- How to fix:
  - Retry with exponential backoff and jitter.
  - If persistent, capture `x-amzn-requestid` and open a support ticket.
  - Consider a fallback model/region temporarily.

**Bedrock: "The provided request is not valid"**

- Signature: `bedrock error: the provided request is not valid`
- Blame/Category: user | user\_input  
  Status: 400
- What it means:  
  Generic validation error; the request body or parameters don't meet the API schema.
- Typical causes:
  - Missing required fields (e.g., `messages`, `content`)
  - Invalid data types
  - Malformed tool definitions
  - Empty arrays where items are required
- How to fix:
  - Check the Bedrock Converse API schema for the model.
  - Validate all required fields are present and non-empty.
  - Enable debug logging to see the exact request payload.
  - Common sub-issues already documented: empty `content`, empty `toolConfig.tools`, missing `max_tokens`.

**Bedrock: "Bedrock is unable to process your request"**

- Signature: `bedrock error: bedrock is unable to process your request.`
- Blame/Category: provider | provider\_service  
  Status: 503
- What it means:  
  Generic service unavailability or capacity issue (broader than model-specific throttling).
- How to fix:
  - Retry with exponential backoff and jitter.
  - Reduce burst concurrency.

**Fast decision tree:**

- 401/403 (permission) → auth\_config (our) → Fix IAM keys/roles/scopes.
- 400 (bad input) → user\_input →

  Validate/fix schema, remove unsupported params (e.g., max\_tokens → max\_completion\_tokens for o-series)
- 404 (not found) → auth\_config (our) → Wrong model/profile/path/region.
- 409/422/400 (bad input) → user\_input (user) → Validate/shorten inputs, schema fixes.
- 413(too large) → user\_input → Shorten input.
- 429 (rate limit) → quota\_throttling (our) → Backoff + quota increase.
- 5xx (provider) → provider\_service (provider) → Retry with jitter + capture request ID, escalate if persistent.
- SigV4 mismatch message → auth\_config (our) → Fix signing/region/path encoding.
- Content filter (200) → unknown → Check response body; adjust content.
- Azure "unsupported\_parameter" → user-input → Use model-appropriate params (o-series restrictions)
