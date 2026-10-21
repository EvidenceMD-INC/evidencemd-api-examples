#!/usr/bin/env bash
# Stream an answer as Server-Sent Events.
set -euo pipefail
: "${EVIDENCEMD_API_KEY:?Set EVIDENCEMD_API_KEY first: https://evidencemd.ai/developers/sign-up}"

curl -sS -N https://evidencemd.ai/api/v1/chat/completions \
  -H "x-api-key: ${EVIDENCEMD_API_KEY}" \
  -H "Content-Type: application/json" \
  --max-time 180 \
  -d '{
    "model": "evidencemd-fast",
    "stream": true,
    "specialty": "Infectious Disease",
    "messages": [
      {"role": "user", "content": "When should a patient with community-acquired pneumonia be admitted?"}
    ]
  }'
