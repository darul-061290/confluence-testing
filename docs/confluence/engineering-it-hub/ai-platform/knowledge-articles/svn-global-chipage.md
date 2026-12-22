# [svn] Global - ChipAgents Overview and Usage

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0013535">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0013535</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0013535</td></tr><tr><th>Sys ID</th><td>92a52a6b0f38c798f6e733d300d1b248</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>AI/ML Platforms</td></tr><tr><th>Service</th><td>AI/ML Platforms</td></tr><tr><th>Service offering</th><td>Chipagents</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2026-08-26T00:00:00</td></tr><tr><th>Valid to</th><td>2027-05-18T00:00:00</td></tr><tr><th>Author</th><td>Mark Eusebio</td></tr><tr><th>Views / uses</th><td>110.0 / 30.0</td></tr><tr><th>Placed under</th><td>AI</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, AI/ML Platforms, AI/ML Platforms, Chipagents, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

**Global - ChipAgents Overview and Usage**

<span id="escalation"></span><span id="categorization"></span>

<table border="1" cellpadding="0" cellspacing="0" class="MsoNormalTable" style="width: 100.0%;border-collapse: collapse;height: 97.2px;"><thead><tr style="height: 28.8px;"><td colspan="2" style="width: 29.96%;padding: 6.0pt;height: 28.8px;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;color: rgb(0,0,0);font-size: 14.0pt;">Escalation</span></p>
</td><td colspan="2" style="width: 39.96%;padding: 6.0pt;height: 28.8px;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;color: rgb(0,0,0);font-size: 14.0pt;">Categorization</span></p>
</td></tr></thead><tbody><tr style="height: 22.8px;"><td style="width: 5.0%;padding: 6.0pt;height: 22.8px;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;"><strong><span style="font-size: 14.0pt;">L1</span></strong></span></p>
</td><td style="width: 24.96%;padding: 6.0pt;height: 22.8px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">IT Service Desk</span></p>
</td><td style="width: 15.0%;padding: 6.0pt;height: 22.8px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;"><strong><span style="font-size: 14.0pt;">Service</span></strong></span></p>
</td><td style="width: 24.96%;padding: 6.0pt;height: 22.8px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">AI/ML Platforms</span></p>
</td></tr><tr style="height: 45.6px;"><td style="width: 5.0%;padding: 6.0pt;height: 45.6px;">
<p style="margin: 0.0in;text-align: center;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;"><strong><span style="font-size: 14.0pt;">L2</span></strong></span></p>
</td><td style="width: 24.96%;padding: 6.0pt;height: 45.6px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;"><span style="font-size: 14.0pt;font-family: verdana , geneva;color: rgb(0,0,0);">Contact thru Slack support channel: #help-chipagents</span></span></p>
</td><td style="width: 15.0%;padding: 6.0pt;height: 45.6px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-family: verdana , geneva;"><strong><span style="font-size: 14.0pt;">Service Offering</span></strong></span></p>
</td><td style="width: 24.96%;padding: 6.0pt;height: 45.6px;">
<p style="margin: 0.0in;line-height: normal;font-size: 11.0pt;font-family: Calibri , sans-serif;"><span style="font-size: 14.0pt;font-family: verdana , geneva;">Chipagents</span></p>
</td></tr></tbody></table>

## Table of Contents

- [Purpose](#purpose)
- [What Are ChipAgents?](#what-are-chipagents)
- [Related Links:](#related-links)
- [Intended Audience](#intended-audience)
- [How ChipAgents Are Used](#how-chipagents-are-used)
  - [General Usage](#general-usage)
  - [Best Practices](#best-practices)
- [Limitations and Considerations](#limitations-and-considerations)
- [Support and Escalation](#support-and-escalation)
- [FAQ](#faq)

# Purpose

This Knowledge Base Article explains what ChipAgents are, their intended use cases, how users interact with them, and where to get help or request enhancements.

# What Are ChipAgents?

ChipAgents are AI-powered agents designed to assist with semiconductor- and engineering-related workflows. They provide domain-specific assistance such as answering technical questions, assisting with data interpretation, supporting engineering analysis and design decisions, and accelerating workflow automation. ChipAgents leverage curated internal knowledge and approved AI models.

# **Related Links:**

**E-Assist (Engineering Assistant AI): <https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0013142>**

<span id="chipagent-important-bookmarks"></span>

<table border="1" style="border-collapse: collapse;border-color: rgb(0,0,0);border-style: solid;"><colgroup><col/><col/></colgroup><thead><tr><td colspan="2" style="border-color: rgb(0,0,0);text-align: center;background-color: rgb(35,111,161);"><span style="font-size: 14.0pt;color: rgb(255,255,255);"><strong>ChipAgent Important Bookmarks</strong></span></td></tr></thead><tbody><tr><th scope="row" style="border-color: rgb(0,0,0);"><span style="font-size: 14.0pt;"><strong>Description</strong></span></th><td style="border-color: rgb(0,0,0);"><span style="font-size: 14.0pt;"><strong>Links</strong></span></td></tr><tr><th scope="row" style="border-color: rgb(0,0,0);"><span style="font-size: 14.0pt;"><strong>Agents in Action</strong></span></th><td style="border-color: rgb(0,0,0);"><span style="font-size: 14.0pt;"><strong>Agents in Action - ChipAgents Success Stories</strong></span>
<div>
<p><span style="font-size: 14.0pt;"><strong><img alt="logo" src="https://app.golinks.io/d/images/logos/golinks-logo-2025.svg" width="80"/>  go/aia</strong></span></p>
</div>
</td></tr><tr><th scope="row" style="border-color: rgb(0,0,0);"><span style="font-size: 14.0pt;"><strong>ChipAgents Config Repo</strong></span></th><td style="border-color: rgb(0,0,0);">
<div>
<p><span style="font-size: 14.0pt;"><strong><a href="https://github.com/adi-innersource/chipagents-config" rel="nofollow">https://github.com/adi-innersource/chipagents-config</a></strong></span><br/><span style="font-size: 14.0pt;"><strong><img alt="logo" src="https://app.golinks.io/d/images/logos/golinks-logo-2025.svg" width="80"/>  go/chipagents-config</strong></span></p>
</div>
</td></tr><tr><th scope="row" style="border-color: rgb(0,0,0);"><span style="font-size: 14.0pt;"><strong>ChipAgents Confluence</strong></span></th><td style="border-color: rgb(0,0,0);">
<div>
<p><span style="font-size: 14.0pt;"><strong><a href="https://analog.atlassian.net/wiki/x/LQRACw" rel="nofollow">This page</a></strong></span></p>
<p><span style="font-size: 14.0pt;"><strong><img alt="logo" src="https://app.golinks.io/d/images/logos/golinks-logo-2025.svg" width="80"/>  go/chipagents</strong></span></p>
</div>
</td></tr><tr><th style="border-color: rgb(0,0,0);"><span style="font-size: 14.0pt;"><strong>ChipAgents Dashboard</strong></span></th><td style="border-color: rgb(0,0,0);">
<div>
<p><span style="font-size: 14.0pt;"><strong><a href="https://chipagentssrv.engawsus1.analog.com/agent/dashboard/" rel="nofollow">https://chipagentssrv.engawsus1.analog.com/agent/dashboard/</a></strong></span></p>
<p><span style="font-size: 14.0pt;"><strong><img alt="logo" src="https://app.golinks.io/d/images/logos/golinks-logo-2025.svg" width="80"/>  go/chipagents-dashboard</strong></span></p>
</div>
</td></tr><tr><th scope="row" style="border-color: rgb(0,0,0);"><span style="font-size: 14.0pt;"><strong>ChipAgents Docs</strong></span></th><td style="border-color: rgb(0,0,0);">
<div>
<p><span style="font-size: 14.0pt;"><strong><a href="https://chipagentssrv.engawsus1.analog.com/agent/docs" rel="nofollow">https://chipagentssrv.engawsus1.analog.com/agent/docs</a></strong></span></p>
<p><span style="font-size: 14.0pt;"><strong><img alt="logo" src="https://app.golinks.io/d/images/logos/golinks-logo-2025.svg" width="80"/>  go/chipagents-docs</strong></span></p>
</div>
</td></tr><tr><th scope="row" style="border-color: rgb(0,0,0);"><span style="font-size: 14.0pt;"><strong>ChipAgents FAQs</strong></span></th><td style="border-color: rgb(0,0,0);">
<div>
<p><span style="font-size: 14.0pt;"><strong>ChipAgents FAQs</strong></span></p>
<p><span style="font-size: 14.0pt;"><strong><img alt="logo" src="https://app.golinks.io/d/images/logos/golinks-logo-2025.svg" width="80"/>  go/chipagents-faq</strong></span></p>
</div>
</td></tr><tr><th style="border-color: rgb(0,0,0);"><span style="font-size: 14.0pt;"><strong>ChipAgents Help</strong></span></th><td style="border-color: rgb(0,0,0);">
<div>
<p><span style="font-size: 14.0pt;"><strong><a href="https://analog.enterprise.slack.com/archives/C090VVBBAV8" rel="nofollow"><img alt="" src="https://analog.atlassian.net/wiki/download/thumbnails/188744749/image-2025-10-29_7-51-0.png?version=1&amp;modificationDate=1761738660685&amp;api=v2" width="20"/> #help-chipagents</a></strong></span></p>
<p><span style="font-size: 14.0pt;"><strong><img alt="logo" src="https://app.golinks.io/d/images/logos/golinks-logo-2025.svg" width="80"/>  go/chipagents-help</strong></span></p>
</div>
</td></tr><tr><th style="border-color: rgb(0,0,0);"><span style="font-size: 14.0pt;"><strong>ChipAgents Tutorial</strong></span></th><td style="border-color: rgb(0,0,0);">
<div>
<p><span style="font-size: 14.0pt;"><strong><a href="https://analog.atlassian.net/wiki/x/twNACw" rel="nofollow">ChipAgents Tutorial</a></strong></span></p>
<p><span style="font-size: 14.0pt;"><strong><img alt="logo" src="https://app.golinks.io/d/images/logos/golinks-logo-2025.svg" width="80"/>  go/chipagents-tutorial</strong></span></p>
</div>
</td></tr></tbody></table>

# Intended Audience

- Hardware and semiconductor engineers
- EEAI users
- Cross-functional technical teams
- Internal users experimenting with AI-assisted engineering workflows

# 

# How ChipAgents Are Used

## General Usage

- Ask engineering or chip-related questions
- Request explanations of concepts, processes, or data
- Use ChipAgents as a productivity aid during design, debug, or analysis activities

## 

## Best Practices

- Ask clear and specific questions
- Provide relevant context
- Treat responses as guidance, not authoritative design sign-off

# 

# Limitations and Considerations

- May not have access to real-time data
- Responses are generated from approved internal knowledge sources
- Do not input sensitive or restricted data unless explicitly allowed

# 

# Support and Escalation

If you encounter issues such as incorrect responses, access problems, or platform errors:

Document the issue and example prompts

Capture screenshots if applicable

**Contact thru Slack support channel: #help-chipagents**

# FAQ

Q: Are ChipAgents production-authoritative tools?

A: No. ChipAgents are assistive tools and do not replace formal engineering validation or review.

Q: Can I rely on ChipAgents for final design decisions?

A: No. All outputs must be reviewed and validated by qualified engineers.

**More ChipAgent FAQs can be found here ChipAgents FAQs - AI for Engineering - ADI Confluence**
