# Dust API Examples

Drop-in compatible examples for calling **Dust API** (https://dustapi.com) —
an OpenAI-compatible API gateway with transparent USD, pay-as-you-go pricing.

> Dust API is an OpenAI-compatible API gateway and is not affiliated with OpenAI.

## Quick start

1. Create an account at https://dustapi.com and an API key in **Console → API Keys**.
2. Use base URL `https://dustapi.com/v1`.
3. Pick any model from the table below.

```bash
curl https://dustapi.com/v1/chat/completions \
  -H "Authorization: Bearer $DUST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-6.1-sol",
    "messages": [{"role": "user", "content": "Say hi in 5 words."}]
  }'
```

## Live price table

<!-- PRICES:START -->
| Model | Input / 1M | Output / 1M | Cached input / 1M | Cheapest group | vs list |
|---|---|---|---|---|---|
| `gpt-6.1-terra` | $0.072222 | $0.36111 | $0.003611 | GPT Plus Welfare (Ultra Low) | 92.78% off |
| `gpt-5.6-terra` | $0.144444 | $0.866664 | $0.014444 | GPT Plus Welfare (Ultra Low) | 92.78% off |
| `gpt-6-sol` | $0.144444 | $0.72222 | $0.014444 | GPT Plus Welfare (Ultra Low) | 92.78% off |
| `gpt-5.6-sol` | $0.36111 | $2.1667 | $0.036111 | GPT Plus Welfare (Ultra Low) | 92.78% off |
| `gpt-6.1-sol` | $0.4 | $2 | $0.02 | GPT Plus Value | 80.00% off |
| `gpt-6.2-sol` | $0.4 | $2 | $0.02 | GPT Plus Value | 80.00% off |
| `gpt-6.2-astra` | $0.577776 | $2.8889 | $0.028889 | GPT Plus Welfare (Ultra Low) | 92.78% off |
| `gpt-6.3-astra` | $0.577776 | $2.8889 | $0.028889 | GPT Plus Welfare (Ultra Low) | 92.78% off |
| `gpt-6-astra` | $0.72222 | $3.6111 | $0.072222 | GPT Plus Welfare (Ultra Low) | 92.78% off |

_Generated 2026-12-25 19:48 UTC from `https://dustapi.com/api/pricing` (9 models)._
<!-- PRICES:END -->

Prices are USD per 1M tokens (standard context). "From" is the cheapest group
that offers the model; see https://dustapi.com/compare/ for every group,
cache pricing and long-context tiers.

## Examples

| Path | Tool |
|---|---|
| `examples/curl.sh` | plain curl |
| `examples/python_openai_sdk.py` | official `openai` Python SDK |
| `examples/node_openai_sdk.mjs` | official `openai` Node SDK |
| `examples/cline_config.md` | Cline (VS Code) configuration |
| `examples/cursor_config.md` | Cursor custom model configuration |
| `examples/cherry_studio.md` | Cherry Studio configuration |

## Tools that work

Any tool that supports an OpenAI-compatible base URL and API key:
Cline, Roo Code, Cursor, Continue, Cherry Studio, Chatbox, Open WebUI,
LangChain, LlamaIndex, the official OpenAI SDKs, and most proxies.

## Refresh the price table locally

```bash
python3 scripts/update_prices.py
```

Requires Python 3.8+ and no third-party packages.

## License

MIT
