# EvidenceMD API examples

Working examples for the **[EvidenceMD API](https://evidencemd.ai/developers)**, an OpenAI-compatible **clinical reasoning API** for healthcare developers. Each request retrieves peer-reviewed evidence and clinical guidelines, reasons through the question step by step, and returns an answer with inline citations.

Because the API is OpenAI-compatible, the official OpenAI SDKs work by changing the base URL. Every example in this repository runs as-is once you set an API key.

```
Base URL   https://evidencemd.ai/api/v1
Endpoints  POST /chat/completions    GET /models
Auth       x-api-key: <key>   or   Authorization: Bearer <key>
```

## Quickstart

1. Create a developer account at **[evidencemd.ai/developers/sign-up](https://evidencemd.ai/developers/sign-up)**. Starter credits are added when you verify your email.
2. Set your key:
   ```bash
   export EVIDENCEMD_API_KEY="your-key"
   ```
3. Run an example:
   ```bash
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

client = OpenAI(api_key=os.environ["EVIDENCEMD_API_KEY"], base_url="https://evidencemd.ai/api/v1")

response = client.chat.completions.create(
    model="evidencemd-pro",
    messages=[{"role": "user", "content": "First-line treatment for stage 1 hypertension in a 52-year-old with type 2 diabetes?"}],
    stream=False,
)
print(response.choices[0].message.content)
```

## Examples

| Example | Python | JavaScript | curl |
|---|---|---|---|
| Single answer | [quickstart.py](python/quickstart.py) | [quickstart.mjs](javascript/quickstart.mjs) | [chat.sh](curl/chat.sh) |
| Streaming | [streaming.py](python/streaming.py) | [streaming.mjs](javascript/streaming.mjs) | [stream.sh](curl/stream.sh) |
| Visible clinical reasoning (`include_thinking`) | [reasoning.py](python/reasoning.py) | [reasoning.mjs](javascript/reasoning.mjs) | |
| Extracting citations | [citations.py](python/citations.py) | | |
| Specialty and response language | [specialty_language.py](python/specialty_language.py) | | |
| Multi-turn conversation | [conversation.py](python/conversation.py) | | |
| List models | | | [models.sh](curl/models.sh) |

## Models

| Model | Best for | Price per request |
|---|---|---|
| `evidencemd-fast` | Quick clinical questions with citations | 4 credits ($0.20) |
| `evidencemd-pro` | Complex questions with deeper evidence search | 4 credits ($0.20) |
| `evidencemd-deep` | Multi-step clinical reasoning on complex cases | 5 credits ($0.25) |

Pricing is a flat amount per request rather than per token, with evidence retrieval and citations included. See [evidencemd.ai/developers](https://evidencemd.ai/developers) for current pricing.

## Request parameters

Standard OpenAI chat parameters (`model`, `messages`, `stream`, `temperature`, `max_tokens`, `stream_options`, `response_format`) work as usual. EvidenceMD adds three optional fields; with the OpenAI SDKs, pass them in `extra_body` (Python) or directly in the request object (JavaScript):

| Field | Type | What it does |
|---|---|---|
| `specialty` | string | Specialty or role context, such as `"Cardiology"`, `"Pediatrics"` or `"Biomedical Research"`. |
| `language` | string | Response language, such as `"Spanish"`, `"French"`, `"German"` or `"Portuguese"`. The API answers in 30 languages; the default is English. |
| `include_thinking` | boolean | Streams the model's clinical reasoning inside `<thinking>…</thinking>` before the answer. English only. |

Set `stream` explicitly to `true` or `false` in every request.

## Reading the response

**Citations are inline.** Each citation is a numbered markdown link inside the answer text, such as `[1](https://pubmed.ncbi.nlm.nih.gov/…)`. Extract them with:

```regex
\[(\d+)\]\((https?://[^)]+)\)
```

An answer with no inline links is one for which no supporting evidence was retrieved; treat it as not evidence-backed. See [citations.py](python/citations.py).

**Reasoning comes first.** With `include_thinking: true`, the stream begins with `<thinking>` … `</thinking>`, followed by the answer. Route the first part to a reasoning panel and the rest to the answer. See [reasoning.py](python/reasoning.py).

**Allow time for deep reasoning.** Complex requests on `evidencemd-deep` can take well over a minute. The examples set a 180-second client timeout.

## Errors

| Status | Meaning |
|---|---|
| `400` | Invalid request, unsupported model, missing messages or invalid parameters |
| `401` | Missing or invalid API key |
| `402` | Insufficient credits |
| `429` | Rate limit exceeded; retry with backoff |

## Patient data

Do not send protected health information unless a business associate agreement (BAA) covers your use. EvidenceMD signs a BAA at onboarding, before any patient data flows; contact EvidenceMD through [evidencemd.ai/developers](https://evidencemd.ai/developers). Until then, use de-identified or synthetic cases, like the examples here.

## Use in Claude, Cursor and other AI tools

EvidenceMD is also available as a remote MCP server for Claude, Claude Code, Cursor and Codex: see **[EvidenceMD-INC/evidencemd-mcp](https://github.com/EvidenceMD-INC/evidencemd-mcp)**.

## Links

- API overview and keys: https://evidencemd.ai/developers
- OpenAPI specification: https://evidencemd.ai/openapi.json
- EvidenceMD: https://evidencemd.ai

EvidenceMD is clinical decision support for healthcare professionals. It supports, and does not replace, the judgment of a licensed clinician.

## License

The example code in this repository is released under the [MIT License](LICENSE).
