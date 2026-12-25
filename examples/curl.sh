#!/usr/bin/env bash
# Minimal curl example for Dust API (OpenAI-compatible).
# Usage: DUST_API_KEY=sk-... ./examples/curl.sh
set -euo pipefail

: "${DUST_API_KEY:?set DUST_API_KEY first}"
BASE_URL="${DUST_BASE_URL:-https://dustapi.com/v1}"
MODEL="${DUST_MODEL:-gpt-6.1-sol}"

curl -sS "${BASE_URL}/chat/completions" \
  -H "Authorization: Bearer ${DUST_API_KEY}" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"${MODEL}\",
    \"messages\": [{\"role\": \"user\", \"content\": \"Say hi in 5 words.\"}]
  }"
echo
