# Approved Models Matrix

**Original:** [https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163151969/Approved+Models+Matrix](approved-models-ma.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1714631531 |
| Space | CLOUDINFRA |
| Created | 2026-02-23T14:54:09.260-05:00 |
| Created by | Kieran Horan |
| Last updated | 2026-06-05T07:19:01.211-04:00 |
| Last updated by | Kieran Horan |
| Version | 12 |
| Placed under | AI |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

# Overview

High Level of the Hosting Platform and the Models relationship

*[attachment not copied: image-2025-10-30\_11-13-55.png]* [open the file](../../../assets/163151969/image-2025-10-30_11-13-55.png)

<span id="hosting-platform"></span><span id="model-provider"></span><span id="model"></span><span id="legal"></span><span id="portkey-global-enabled"></span><span id="ga-preview"></span><span id="public"></span><span id="internal"></span><span id="internal-limited"></span><span id="confidential"></span><span id="secret"></span><span id="terms-of-service"></span><span id="conga-id"></span><span id="legal-review"></span><span id="comment"></span>

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Hosting Platform** | **Model Provider** | **Model** | **Legal** | **Portkey Global Enabled** | **GA /Preview** | **Public** | **Internal** | **Internal Limited** | **Confidential** | **Secret** | **Terms of Service** | **Conga ID** | **Legal Review** | **Comment** |
| **AWS Bedrock** | **Amazon Own Models** | | | | | | | | | | | | | |
| Amazon | Titan Embeddings G1 - Text | Need Conga | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** | TODO: Need to find the AWS Titan terms of Service |  |  |  |
| Amazon | Titan Text Embeddings V2 | Need Conga | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| Amazon | Titan MultiModal Embeddings G1 | Need Conga | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| **Anthropic** | | | | | | | | | | | | | |
| Anthropic | Claude 4 Opus | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** | *[attachment not copied: Serverless Third-Party Models on Amazon Bedrock.pdf]* [open the file](../../../assets/163151969/Serverless%20Third-Party%20Models%20on%20Amazon%20Bedrock.pdf)    [Serverless Third-Party Models on Amazon Bedrock](https://aws.amazon.com/legal/bedrock/third-party-models/)  **Dated & Version: August 18, 2025**   - Since AWS Bedrock is just a pass through, the legal agreement needs to be between ADI and Anthropic - ADI already has a procurement agreement with Anthropic - ANT-MAI-62001, which is in complete state for AWS bedrock but will need to be updated for Vertex AI - For AWS Bedrock, the Terms of Service are attached as a document - Anthropic Serverless Third-party Models on Amazon bedrock.pdf | Anthropic models on AWS and Google, Conga #ANT-MAI-62001 | *[attachment not copied: Anthropic contract review summary 10.23.25.docx]* [open the file](../../../assets/163151969/Anthropic%20contract%20review%20summary%2010.23.25.docx) | the Anthropic serverless model ToS for hosting on Google Vertex.  The ToS are the same as those for hosting Anthropic serverless models on AWS, hence my review is the same, and the remaining open item is for the technical documentation review with the business team as noted below.  Attached is the updated review summary reflecting applicability of review. |
| Anthropic | Claude 4 Sonnet | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| Anthropic | Claude 4.1 Opus | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| Anthropic | Claude 4.5 Opus | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** |  |
| Anthropic | Claude 4.6 Opus | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** |  |
| Anthropic | Claude 4.7 Opus | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** |  |
| Anthropic | Claude 4.8 Opus | Not Approved | No | GA | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** |  |
| Anthropic | Claude x.x Mythos | Not Approved | No | GA | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** |  |
| Anthropic | Claude Sonnet 4.5 | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| Anthropic | Claude Sonnet 4.6 | Not Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** |  |
| Anthropic | Claude Haiku 3.5 | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| Anthropic | Claude Haiku 4.5 | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| **Cohere** | | | | | | | | | | | | | |
| Cohere | Cohere v4 | Approved | No | GA | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** |  | **ToDo** |  |  |  |
| Cohere | Rerank 3.5 | Not Approved | No | GA | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** |  |
| **Alibaba** | | | | | | | | | | | | | |
| Amazon/Alibaba | Qwen3-Coder-480B-A35B-Instruct | Approved | No | GA | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Reviewed yet** | **On Bedrock/AWS**  **AWS - The model versions are - [Qwen - Models in Amazon Bedrock – AWS](https://aws.amazon.com/bedrock/qwen/#:~:text=Qwen3%27s%20advanced%20open%20weight%20foundation%20models%20are%20now,AI%20applications%20with%20agentic%20capabilities%20and%20advanced%20reasoning.)**  [Serverless Third-Party Models on Amazon Bedrock](https://aws.amazon.com/legal/bedrock/third-party-models/)  Dated & Version: August 18, 2025    *[attachment not copied: image-2025-11-18\_16-25-29.png]* [open the file](../../../assets/163151969/image-2025-11-18_16-25-29.png)    [LICENSE · Qwen/Qwen3-Coder-480B-A35B-Instruct at main](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/blob/main/LICENSE) which is an Apache 2.0 license  **Azure**  License  To read more about `Qwen/Qwen-Image` license, please check [their LICENSE on the Hugging Face Hub for details](https://huggingface.co/Qwen/Qwen-Image). [Qwen/Qwen-Image · Hugging Face](https://huggingface.co/Qwen/Qwen-Image) which is an apache 2.0 license |  |  |  |
| Amazon/Alibaba | Qwen3-Coder-30B-A3B-Instruct | Approved | No | GA | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Reviewed yet** |
| Amazon/Alibaba | Qwen3-235B-A22B-Instruct-2507 | Approved | No | GA | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Reviewed yet** |
| Amazon/Alibaba | Qwen3-32B (Dense) | Approved | No | GA | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Reviewed yet** |
| **Meta** | | | | | | | | | | | | | |
| Meta | LLama4 Scout 17B Instruct | Approved | Yes | GA | **Approved** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** | **ToDo** |  |  |  |
| Meta | Llama 4 Maverick | Approved | Yes | GA | **Approved** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** |
| **Google Vertex AI** | **Gemini** | | | | | | | | | | | | | |
| Google Gemini | Gemini 2.5 Flash | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** | For the **Google Vertex AI**, I believe it’s the following links  [Service Specific Terms  |  Google Cloud](https://cloud.google.com/terms/service-terms)  [Google Cloud Marketplace Terms of Service](https://cloud.google.com/terms/marketplace/launcher?hl=en_US&_gl=1*dh4f7v*_ga*MjEzNTgyMzgxOC4xNzM1ODI1Njkx*_ga_WH2QY8WWF5*czE3NjEyMzUwNjYkbzczNiRnMSR0MTc2MTIzNTg5OCRqNTkkbDAkaDA). | Gemini on Google, GOO-ADD-62604 | *[attachment not copied: Gemini Serverless AI Model legal review documentation 11.12.25.docx]* [open the file](../../../assets/163151969/Gemini%20Serverless%20AI%20Model%20legal%20review%20documentation%2011.12.25.docx) |  |
| Google Gemini | Gemini 2.5 Flash - Lite | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| Google Gemini | Gemini Embedding 001 | Approved | Yes, us-east5 only | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| Google Gemini | Gemini 2.5 Pro | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| Google Gemini | Gemini 3.0 Pro | Approved | No | **Preview** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Reviewed yet** |
| Google Gemini | Gemini 3.1 Pro | Not Approved | No | **Preview** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** |  |
| Google Gemini | Gemini 3.0 Flash | Approved | No | **Preview** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Reviewed yet** |
| Google Gemini | Gemini 3.5 Flash | Approved | Yes | **GA** | **Approved** | **Approved** | **Approved** | **Approved** |  |  |  |  |  |
| **Anthropic** | | | | | | | | | | | | | |
| Anthropic | Claude 4 Opus | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** | For the **Google Vertex AI**, I believe it’s the following links  [Service Specific Terms  |  Google Cloud](https://cloud.google.com/terms/service-terms)  [Commercial Terms of Service \ Anthropic](https://www.anthropic.com/legal/commercial-terms)  [Google Cloud Marketplace Terms of Service](https://cloud.google.com/terms/marketplace/launcher?hl=en_US&_gl=1*dh4f7v*_ga*MjEzNTgyMzgxOC4xNzM1ODI1Njkx*_ga_WH2QY8WWF5*czE3NjEyMzUwNjYkbzczNiRnMSR0MTc2MTIzNTg5OCRqNTkkbDAkaDA). | nthropic models on AWS and Google, Conga #ANT-MAI-62001   - Addendum for Opus 4.5 ANT-ADD-63062. Note - Created a new procurement   - Uploaded: Google Specific Terms - [Service Specific Terms  |  Google Cloud](https://cloud.google.com/terms/service-terms)   - Anthropic Commercial Terms of Service - [Commercial Terms of Service \ Anthropic](https://www.anthropic.com/legal/commercial-terms) | *[attachment not copied: Anthropic contract review summary 11.6.25.docx]* [open the file](../../../assets/163151969/Anthropic%20contract%20review%20summary%2011.6.25.docx)      *[attachment not copied: Commercial Terms of Service \_ Anthropic for Opus 4.5 on Google Vertex AI.pdf]* [open the file](../../../assets/163151969/Commercial%20Terms%20of%20Service%20_%20Anthropic%20for%20Opus%204.5%20on%20Google%20Vertex%20AI.pdf)  *[attachment not copied: Service Specific Terms   Google Cloud for Opus 4.5 on Google Vertex AI.pdf]* [open the file](../../../assets/163151969/Service%20Specific%20Terms%20%C2%A0%20Google%20Cloud%20for%20Opus%204.5%20on%20Google%20Vertex%20AI.pdf) | the Anthropic serverless model ToS for hosting on Google Vertex.  The ToS are the same as those for hosting Anthropic serverless models on AWS, hence my review is the same, and the remaining open item is for the technical documentation review with the business team as noted below.  Attached is the updated review summary reflecting applicability of review. |
| Anthropic | Claude 4 Sonnet | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| Anthropic | Claude 4.1 Opus | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| Anthropic | Claude 4.5 Opus | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| Anthropic | Claude 4.6 Opus | Not Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approve** |
| Anthropic | Claude 4.7 Opus | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** |  |
| Anthropic | Claude 4.8 Opus | Approved | Yes | GA | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** |  |
| Anthropic | Claude x.x Mythos | Not Approved | No | GA | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** |  |
| Anthropic | Claude Sonnet 4.5 | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Reviewed yet** |
| Anthropic | Claude Sonnet 4.6 | Not Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** |  |
| Anthropic | Claude Haiku 3.5 | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| Anthropic | Claude Haiku 4.5 | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Reviewed yet** |
| **Azure AI Foundry** | **GPT** | | | | | | | | | | | | | |
| OpenAI | gpt-4.1 | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** | Use of this Azure Direct Model is subject to applicable Microsoft Product Terms <https://www.microsoft.com/licensing/terms/welcome/welcomepage> including the Universal License Terms for Microsoft Generative AI Services and the service-specific terms for Azure AI Foundry Models. If this Azure Direct Model is designated as Preview, its use is also subject to the Supplemental Terms for Azure Previews <https://azure.microsoft.com/en-us/support/legal/preview-supplemental-terms/>.    The main document to monitor is the Azure Code of Conduct [Code of Conduct for Microsoft AI Services | Microsoft Learn](https://learn.microsoft.com/en-us/legal/ai-code-of-conduct) Dated **10/15/2025**  **Note - All direct models have the same terms of service,** | Open AI on Microsoft, Main - MIC-ADD-62612   - gpt 5.1 ( MIC-ADD-63088 ) - gpt 5.2 | *[attachment not copied: Azure Direct Models - Open AI- contract review summary 10.24.25.docx]* [open the file](../../../assets/163151969/Azure%20Direct%20Models%20-%20Open%20AI-%20contract%20review%20summary%2010.24.25.docx) | By default, Microsoft have abuse monitoring turned on, which then persists data. ADI have an agreement with Microsoft to have abuse monitoring and data persistence turned off for the following subscriptions   1. ADI-CORPIT-CAID-NONPRD-SUB - f9c165b5-dd37-4bb9-a977-ed76419a07ee 2. ADI-CORPIT-CAID-PRD-SUB - 33f7c395-b21a-46e6-9aec-60ad274d6f6c   Note: Models which are in preview will have Abuse Monitoring and Data Persistence turned on by default  More details can be found at Azure OpenAI Abuse Monitoring - ADI CCoE - ADI Confluence |
| OpenAI | gpt-4.1-nano | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| OpenAI | gpt-4.1-mini | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| OpenAI | o4-mini | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| OpenAI | o3 | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| OpenAI | o3-pro | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| OpenAI | GPT 4o | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| OpenAI | o4-mini | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| OpenAI | GPT-5 | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Reviewed yet** |
| OpenAI | GPT-5.1 | Approved | yes | GA | **Approved** | **Approved** | **Approved** | **Approved** |  |
| OpenAI | GPT-5.2 | Approved | No | GA | **Approved** | **Approved** | **Approved** | **Approved** |  |
| OpenAI | GPT-5 mini | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Reviewed yet** |
| OpenAI | GPT-5 nano | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Reviewed yet** |
| OpenAI | GPT-5 Codex | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Reviewed yet** |
| OpenAI | GPT-5.4 | Approved | Yes | Ga | **Approved** | **Approved** | **Approved** | **Approved** | **Not Reviewed yet** |  |  |  |
| OpenAI | GPT-5.5 | Approved | Yes | Ga | **Approved** | **Approved** | **Approved** | **Approved** | **Not Reviewed yet** |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Text-Embedding** | | | | | | | | | | | | | |
| OpenAI | text-embedding-3-large | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** | **ToDo** |  |  |  |
| OpenAI | text-embedding-3-small | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| OpenAI | text-embedding-ada-002 | Approved | Yes | GA | **Approved** | **Approved** | **Approved** | **Approved** | **Not Approved** |
| **Openai-Clip** | | | | | | | | | | | | | |
| OpenAI | openai-clip-vit-base-patch32 | Approved | No | GA | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Reviewed yet** | In Azure Open AI Foundry  MIT License  MIT License Copyright © 2023 <copyright holders> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE. |  |  |  |
| OpenAI | OpenAI-CLIP-Image-Text-Embeddings-ViT-Large-Patch14-336 | Not Started | No | GA | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Reviewed yet** |
| OpenAI | OpenAI-CLIP-Image-Text-Embeddings-vit-base-patch32 | Not Started | No | GA | **Not Approved** | **Not Approved** | **Not Approved** | **Not Approved** | **Not Reviewed yet** |
