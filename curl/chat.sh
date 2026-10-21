#!/usr/bin/env bash
# Ask one clinical question and print the JSON response.
set -euo pipefail
: "${EVIDENCEMD_API_KEY:?Set EVIDENCEMD_API_KEY first: https://evidencemd.ai/developers/sign-up}"

curl -sS https://evidencemd.ai/api/v1/chat/completions \
  -H "x-api-key: ${EVIDENCEMD_API_KEY}" \
  -H "Content-Type: application/json" \
  --max-time 180 \
  -d '{
    "model": "evidencemd-pro",
    "stream": false,
    "messages": [
      {"role": "user", "content": "First-line treatment for stage 1 hypertension in a 52-year-old with type 2 diabetes?"}
    ]
  }'
echo
