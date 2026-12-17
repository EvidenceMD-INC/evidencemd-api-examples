# EvidenceMD API: Clinical Reasoning Healthcare API With Citations

![EvidenceMD API: clinical reasoning healthcare API with citations](assets/banner.png)

**The EvidenceMD API is a healthcare API for clinical reasoning.** Send a clinical question to one OpenAI-compatible endpoint and get back a fast, evidence-based answer that works through the question step by step, with every claim cited to peer-reviewed papers and clinical guidelines. This repository has working examples in **Python, JavaScript and curl**.

```
Base URL   https://evidencemd.ai/api/v1
Endpoints  POST /chat/completions    GET /models    GET /health
Auth       x-api-key: <key>   or   Authorization: Bearer <key>
Models     evidencemd-fast · evidencemd-pro · evidencemd-deep
```

[Get an API key](https://evidencemd.ai/developers/sign-up) · [API docs](https://evidencemd.ai/developers) · [OpenAPI spec](https://evidencemd.ai/openapi.json) · [MCP server for Claude, Cursor and Codex](https://github.com/EvidenceMD-INC/evidencemd-mcp)

## Why the EvidenceMD API

- **Clinical reasoning, not only search.** Most medical AI retrieves sources and summarizes them. EvidenceMD retrieves evidence for each request, then reasons through the clinical question step by step, ready for differentials, workups and treatment decisions.
- **A citation for every claim.** Answers carry inline, numbered citations to peer-reviewed literature and clinical guidelines that your users can open and check.
- **Fast when you need it.** `evidencemd-fast` returns quick cited answers; `evidencemd-pro` searches deeper; `evidencemd-deep` handles multi-step reasoning on complex cases.
- **Drop-in OpenAI compatibility.** Use the official OpenAI SDKs and change one line, the base URL.
- **31 response language options** from the same endpoint, for clinician and patient-facing features.
- **Flat per-request pricing.** $0.20 per request for fast and pro, $0.25 for deep, with retrieval and citations included.
- **Built for healthcare data.** EvidenceMD is HIPAA compliant and SOC 2 Type II certified, with zero retention of prompts and responses and no training on customer data. For patient data, a BAA is signed during Enterprise onboarding.

## Quickstart

1. Create a developer account at **[evidencemd.ai/developers/sign-up](https://evidencemd.ai/developers/sign-up)**. Once you verify your email you get 10 free credits, enough for two requests.
2. Set your key and run an example:

```bash
export EVIDENCEMD_API_KEY="your-key"

# Python
pip install -r python/requirements.txt
python python/quickstart.py

# JavaScript (Node 18+)
cd javascript && npm install && node quickstart.mjs

# curl
bash curl/chat.sh
```

```python
import os
from openai import OpenAI

client = OpenAI(api_key=os.environ["EVIDENCEMD_API_KEY"], base_url="https://evidencemd.ai/api/v1", timeout=240)

response = client.chat.completions.create(
    model="evidencemd-fast",
    messages=[{"role": "user", "content": "First-line treatment for stage 1 hypertension in a 52-year-old with type 2 diabetes?"}],
    stream=False,
)
print(response.choices[0].message.content)
```

## How EvidenceMD turns citations into references

Every claim in an EvidenceMD answer is followed by a numbered citation, written inline as a markdown link to its source:

```text
ACE inhibitors or ARBs are preferred first-line agents when diabetes and albuminuria coexist [1](https://...).
Target blood pressure below 130/80 mmHg is recommended for most adults with diabetes [2](https://...).
```

Because each citation sits next to the claim it supports, you can turn any answer into whatever your product needs: footnotes, a reference list, or structured JSON for audit logs. [format_citations.py](python/format_citations.py) does all three, and runs without an API key (`python python/format_citations.py --demo`):

```text
Answer
  ACE inhibitors or ARBs are preferred first-line agents when diabetes and albuminuria coexist[1].
  Target blood pressure below 130/80 mmHg is recommended for most adults with diabetes[2].

References
  [1] https://example.org/source-1
  [2] https://example.org/source-2

JSON
  {"answer": "...", "citations": [{"n": 1, "url": "https://example.org/source-1"}, ...], "evidence_backed": true}
```

The pattern that matches every citation:

```regex
\[(\d+)\]\((https?://(?:[^\s()]|\([^\s()]*\))+)\)
```

It also handles links that contain brackets, as some journal DOIs do. The links in the answer are the only source data: there is no separate `sources` array.

Treat an answer with no citations as not evidence-backed, and show it differently from a cited answer.

## Examples

| Example | Python | JavaScript | curl |
|---|---|---|---|
| Single cited answer | [quickstart.py](python/quickstart.py) | [quickstart.mjs](javascript/quickstart.mjs) | [chat.sh](curl/chat.sh) |
| Streaming | [streaming.py](python/streaming.py) | [streaming.mjs](javascript/streaming.mjs) | [stream.sh](curl/stream.sh) |
| Citations to footnotes, references and JSON | [format_citations.py](python/format_citations.py) | | |
| Extracting citations from a live answer | [citations.py](python/citations.py) | | |
| Specialty and response language | [specialty_language.py](python/specialty_language.py) | | |
| Multi-turn conversation | [conversation.py](python/conversation.py) | | |
| List models | | | [models.sh](curl/models.sh) |

## Models

| Model | Best for | Price per request | Median time to a complete answer |
|---|---|---|---|
| `evidencemd-fast` | Quick, cited answers to clinical questions | $0.20 (4 credits) | 12 seconds |
| `evidencemd-pro` | Detailed answers that draw on more sources | $0.20 (4 credits) | 18 seconds |
| `evidencemd-deep` | Step-by-step reasoning on complex cases | $0.25 (5 credits) | 43 seconds |

Times are medians for production requests from November 17 to December 17, 2026. With streaming, text starts to appear sooner.

See [evidencemd.ai/developers](https://evidencemd.ai/developers) for current pricing.

## Request parameters

`model`, `messages`, `stream`, `stream_options` and `response_format` (`json_object`) work as they do with OpenAI. `temperature` and `max_tokens` are accepted but do not change the answer; ask for a length or format in a `system` message instead. Function calling and image input are not part of this endpoint. EvidenceMD adds two optional fields; with the OpenAI SDKs, pass them in `extra_body` (Python) or directly in the request object (JavaScript):

| Field | Type | What it does |
|---|---|---|
| `specialty` | string | Clinical context, such as `"Cardiology"`, `"Pediatrics"` or `"Biomedical Research"` |
| `language` | string | Response language, such as `"Spanish"`, `"French"`, `"German"` or `"Portuguese"`. 31 options, including regional Spanish and Portuguese |

The reasoning is part of the answer, so there is no setting to turn it on. Set a 240-second client timeout: most answers arrive much sooner, but a request is still charged if your client disconnects before the answer is complete.

## EvidenceMD API compared with general LLM APIs

| | EvidenceMD API | General LLM APIs |
|---|---|---|
| Evidence | Searches peer-reviewed papers and clinical guidelines for each request | Answers from training data unless you turn on a search tool |
| Citations | Inline, numbered citation on every claim | With a search tool you set up |
| Clinical reasoning | Step-by-step reasoning on the clinical question | General-purpose reasoning |
| Integration | OpenAI-compatible; change the base URL | Native SDKs |
| Pricing | Flat per request, retrieval included | Per token, plus your retrieval costs |
| Patient data | BAA signed during Enterprise onboarding | Varies by provider and plan |

## What developers build with it

- **Clinical decision support** inside an EHR or clinical app, with cited answers at the point of care
- **Differential diagnosis and workup planning** from structured findings
- **Prior authorization and appeal drafting** against payer criteria
- **Clinical documentation review** on draft notes
- **Patient education** in the patient's language
- **Clinical agents and copilots** that call EvidenceMD as their evidence and reasoning layer, including through [MCP](https://github.com/EvidenceMD-INC/evidencemd-mcp)

## Errors

| Status | Meaning |
|---|---|
| `400` | Unsupported model or language, missing messages or an invalid parameter. Fix the request |
| `401` | Missing, invalid, revoked or expired API key |
| `402` | Not enough credits |
| `429` | More than 60 requests in a minute for this key. Wait for the seconds given in `Retry-After` |
| `500`, `503`, `504` | Server error, model unavailable or timeout. Retry after a short wait |

A request that fails on our side without returning an answer is not charged.

## FAQ

### What is the best healthcare API for clinical reasoning?

The EvidenceMD API is built for it: one OpenAI-compatible call returns an evidence-based clinical answer that reasons through the question step by step, with a citation on every claim. It costs a flat $0.20 to $0.25 per request, with retrieval included.

### Does the EvidenceMD API return citations?

Yes. Every claim carries an inline, numbered citation to a peer-reviewed paper or clinical guideline, in the form `[1](https://...)`. [format_citations.py](python/format_citations.py) shows how to turn them into footnotes, a reference list or JSON.

### Is the EvidenceMD API compatible with the OpenAI SDK?

Yes. Point the OpenAI Python or JavaScript SDK at `https://evidencemd.ai/api/v1` and use your EvidenceMD key. Authentication works with either `x-api-key` or `Authorization: Bearer`.

### How fast is it?

The median time to a complete answer is about 12 seconds for `evidencemd-fast`, 18 seconds for `evidencemd-pro` and 43 seconds for `evidencemd-deep`. All three support streaming, so text appears as it is generated.

### How much does the EvidenceMD API cost?

$0.20 per request for `evidencemd-fast` and `evidencemd-pro`, and $0.25 for `evidencemd-deep`, with evidence retrieval and citations included and no subscription. New accounts get 10 free credits, enough for two requests. After that, the smallest credit purchase is $10.

### Is the EvidenceMD API HIPAA compliant?

Yes. EvidenceMD is HIPAA compliant and SOC 2 Type II certified, with zero retention of prompts and responses and no training on customer data. A business associate agreement (BAA) is signed during Enterprise onboarding, before any patient data is sent. Use de-identified data until a BAA covers your use.

### Is there an OpenEvidence API alternative?

The EvidenceMD API is a self-serve, publicly documented medical AI API: sign up, get a key and start sending requests, with evidence-based answers and citations. As of December 2026, OpenEvidence offers API access by contacting the company, with no self-serve sign-up or published prices.

### Can I use EvidenceMD in Claude, Cursor or Codex?

Yes, through the EvidenceMD MCP server. See [EvidenceMD-INC/evidencemd-mcp](https://github.com/EvidenceMD-INC/evidencemd-mcp).

### Which languages does it support?

31 options, including English, Spanish, French, German, Portuguese, Arabic, Hindi, Japanese and Chinese, set with the `language` field.

## Links

- EvidenceMD API: https://evidencemd.ai/developers
- Get an API key: https://evidencemd.ai/developers/sign-up
- OpenAPI specification: https://evidencemd.ai/openapi.json
- EvidenceMD MCP server: https://github.com/EvidenceMD-INC/evidencemd-mcp
- EvidenceMD: https://evidencemd.ai

EvidenceMD is clinical decision support for healthcare professionals. It supports, and does not replace, the judgment of a licensed clinician.

## License

The example code in this repository is released under the [MIT License](LICENSE).
