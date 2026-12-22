# Guardrails in Portkey

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="index.md">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152995/Guardrails+in+Portkey</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1540214030</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2025-09-25T07:22:29.028-04:00</td></tr><tr><th>Created by</th><td>Denis Looby</td></tr><tr><th>Last updated</th><td>2025-09-25T09:33:07.677-04:00</td></tr><tr><th>Last updated by</th><td>Denis Looby</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>AI</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

## **What Are Guardrails?**

Guardrails in Portkey are a mechanism to enforce safety, compliance, and quality checks on AI interactions. They act as a control layer that can run **before a request is sent to a model** or **after a response is received**.

Guardrails can do something as simple as logging a request, redacting sensitive info or blocking it entirely.

They can also take advanced actions like retrying the request, falling back to a different model, although this isn't done by the guardrail itself but by using it as part of a config.

---

## **How They Work**

When a request comes in, Portkey can apply **input guardrails** to validate or sanitize the prompt before it reaches the model. On the output side, **output guardrails** can inspect the model’s response for harmful or sensitive content before returning it to the user.

Guardrails have access to the **full request and associated metadata**. They can run **synchronously**, meaning they block the request until a verdict is reached, or **asynchronously**, where they run in parallel and only log after the request or response has been completed.

But a synchronous guardrail will add it's runtime to the latency of every request. Asynchonous guardrails add no overhead but they can't block anything only log.

---

## **Where Guardrails Run**

Guardrails can run on either the **request (input)** or the **response (output)**. This is not configured inside the guardrail itself but when you attach the guardrail:

- **At the organization level**: When assigning guardrails, you choose whether they apply to Input orOutput.
- **At the API key level**: You create a configuration that can be associated with the API key:
  - `input_guardrails` → Runs before the model call.
  - `output_guardrails` → Runs after the model returns a response and before it goes to the client.

This allows the same guardrail to be reused in different places.

---

## **What Can They Do?**

Portkey provides a set of **built-in guardrail checks** and supports **partner integrations** for advanced use cases.

A guardrail can be made up of several checks

### **Built-in Guardrail Checks**

Most built-in guardrails are basic checks using regex or word lists etc, with a few advanced options available as Pro guardrails:

- **Regex Match** – Validate text against regex patterns.
- **Sentence Count** – Enforce minimum or maximum sentence limits.
- **Word Count** – Enforce minimum or maximum word limits.
- **Character Count** – Enforce minimum or maximum character limits.
- **JSON Schema** – Validate response JSON against a schema (output only).
- **JSON Keys** – Check for presence or absence of specific keys in the response json (output only).
- **Contains** – Detect specific words or phrases.
- **Valid URLs** – Validate URLs in content.
- **Contains Code** – Detect code snippets (SQL, Python, etc.).
- **Uppercase Detection** – Check if text is all uppercase.
- **Ends With** – Check if the content ends with a specific string.
- **Webhook** – Call an external service for custom validation.
- **JWT Token Validator** – Validate JWT tokens in the header.
- **Model Whitelist** – Restrict allowed models.
- **Required Metadata Keys –** Checks if the metadata contains required keys
- **Model Rules –** Allow requests based on metadata rules mapping to allowed models
- **Moderate Content** *(Pro)* – Apply content moderation categories (input only).
- **Check Language** *(Pro)* – Check the response is in a certain language.
- **Detect PII** *(Pro)* – Identify Personally Identifiable Information.
- **Detect Gibberish** *(Pro)* – Detect nonsensical text.

---

### **Partner Guardrails**

Portkey also integrates with third-party services:

- **Azure –** Azure AI Content Safety and PII Detection plugins for content moderation
- **Bedrock –** AWS Bedrock Content Moderation classifier leverages AWS guardrails for effective guardrails and introduces a pragmatic approach to LLM safety by addressing model-generated harms such as unqualified advice and PII
- **Acuvity –** Acuvity is model agnostic GenAI security solution. It is built to secure existing and future GenAI models, apps, services, tools, plugins and more.
- **Aporia –** Aporia Guardrails ensures the security and accuracy of AI systems by mitigating hallucinations, detecting off-topic content, preventing profanity, protecting data, and enforcing SQL security.
- **Prompt Security –** Prompt Security AI allows you to protect LLM interaction by scanning user prompts and LLM responses.
- **Mistral –** Mistral moderation service enables our users to detect harmful text content along several policy dimensions.
- **Pangea –** Pangea Text Guard for scanning LLM inputs and outputs
- **Patronus –** Patronus AI is the leading LLM automated testing and evaluation platform.
- **Lasso –** Lasso protects your GenAI apps from data leaks, prompt injections, and other potential risks, keeping your systems safe and secure.
- **Pillar –** Pillar helps you protect your applications with model-agnostic security guardrails, preventing attacks and maintaining data integrity.
- **Palo Alto Networks Prisma Airs –** Palo Alto Networks Prisma AI Runtime Security is a content moderation service that helps you detect harmful content in text.
- **Exa –** Exa provider business-grade search and crawling for any web data.

Note that for these separate subscriptions are required and the partners will be receiving the full request content.

Some of the partners provide a choice of different guardrails checks.

For bedrock and Azure you hook it to your subscription so they could probably be used by ADI but there may be data retention and legal issues.

## **How Actions Work**

When a guardrail evaluates a request or response, it returns a result and executes actions based on whether the check **passes (On Success)** or **fails (On Failure)**.

![image-2025-9-25_14-29-29.png](https://analog.atlassian.net/wiki/download/attachments/163152995/image-2025-9-25_14-29-29.png)

### **On Success / On Failure Options**

- **Add a Feedback Score**
  - **Value (-10 to 10)**: Positive values reward the model for good behavior; negative values penalize bad behavior.
  - **Weight (0 to 1)**: Determines how much this score influences aggregated feedback.
  - **Feedback Metadata**: Optional key-value pairs for context (e.g., `{ "reason": "regex violation" }`).

These options are useful for reinforcement learning loops or analytics dashboards where you track model performance over time.

---

### **Settings**

- **Run this guardrail asynchronously**
  - If enabled, the guardrail runs in parallel and cannot block the request.
- **Deny the request if guardrail fails**
  - If enabled, the request is blocked immediately when the check fails this is what is required to block content (only works if synchronous).

These are the general option including the important deny option to block things.

---

# Specific Guardrail Checks

Most of the checks are very basic just taking a regex or wordlist or nothing at all in few cases.

But one or two have more detailed options which will be listed here.

## Moderate Content

![image-2025-9-25_14-26-41.png](https://analog.atlassian.net/wiki/download/attachments/163152995/image-2025-9-25_14-26-41.png)

This one has a selection of which type of content to block.

## No PII

![image-2025-9-25_14-27-28.png](https://analog.atlassian.net/wiki/download/attachments/163152995/image-2025-9-25_14-27-28.png)

This one allows the selection of the types of PII to be filtered

## Check Language

![image-2025-9-25_14-28-33.png](https://analog.atlassian.net/wiki/download/attachments/163152995/image-2025-9-25_14-28-33.png)

This one has an extensive list of languages much more than in the screen shot.

## Basic Checks

![image-2025-9-25_14-30-46.png](https://analog.atlassian.net/wiki/download/attachments/163152995/image-2025-9-25_14-30-46.png)

This is a selection of some of the basic checks
