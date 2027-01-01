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
| `gpt-6.1-terra` | $0.065 | $0.325 | $0.00325 | GPT Plus Welfare (Ultra Low) | 93.50% off |
| `claude-haiku-5-5` | $0.09625 | $0.48125 | $0.009625 | Claude MAX Value | 3.75% off |
| `gpt-6-sol` | $0.13 | $0.65 | $0.013 | GPT Plus Welfare (Ultra Low) | 93.50% off |
| `gpt-6.1-sol` | $0.13 | $0.65 | $0.0065 | GPT Plus Welfare (Ultra Low) | 93.50% off |
| `gpt-6.2-sol` | $0.13 | $0.65 | $0.0065 | GPT Plus Welfare (Ultra Low) | 93.50% off |
| `deepseek-v4.1-flash` | $0.287 | $1.148 | $0.0287 | DeepSeek Welfare | 96.50% off |
| `claude-sonnet-5` | $0.5 | $2.5 | $0.05 | Claude Kiro | 75.00% off |
| `claude-sonnet-5-5` | $0.5 | $2.5 | $0.05 | Claude Kiro | 75.00% off |
| `gpt-6.2-astra` | $0.52 | $2.6 | $0.026 | GPT Plus Welfare (Ultra Low) | 93.50% off |
| `gpt-6.3-astra` | $0.52 | $2.6 | $0.026 | GPT Plus Welfare (Ultra Low) | 93.50% off |
| `gemini-3.8-flash` | $0.5625 | $2.8125 | $0.05625 | Gemini Ultra | 25.00% off |
| `gpt-6-astra` | $0.65 | $3.25 | $0.065 | GPT Plus Welfare (Ultra Low) | 93.50% off |
| `claude-opus-5-5` | $1 | $5 | $0.1 | Claude Kiro | 75.00% off |
| `gemini-4-hydrogen` | $1.125 | $5.625 | $0.1125 | Gemini Ultra | 25.00% off |
| `claude-opus-4-8` | $1.25 | $6.25 | $0.125 | Claude Kiro | 75.00% off |
| `claude-opus-5` | $1.25 | $6.25 | $0.125 | Claude Kiro | 75.00% off |
| `gpt-5.6-terra` | $1.25 | $7.5 | $0.125 | GPT Official Key | 37.50% off |
| `gemini-4-neon` | $2.25 | $11.25 | $0.225 | Gemini Ultra | 25.00% off |
| `claude-fable-5` | $2.5 | $12.5 | $0.25 | Claude Kiro | 75.00% off |
| `claude-fable-5-1` | $2.5 | $12.5 | $0.0625 | Claude Kiro | 75.00% off |
| `gemini-4-carbon` | $3 | $15 | $0.3 | Gemini Ultra | 25.00% off |
| `deepseek-v4.1-flash-1017` | $3.075 | $12.3 | $0.015 | DeepSeek Standard | 62.50% off |
| `deepseek-v4.1-flash-1214` | $3.075 | $12.3 | $0.015 | DeepSeek Standard | 62.50% off |
| `gpt-5.6-sol` | $3.125 | $18.75 | $0.3125 | GPT Official Key | 37.50% off |
| `claude-sonnet-5-6` | $3.75 | $18.75 | $0.1875 | Claude MAX Full | -87.50% off |
| `claude-opus-5-6` | $7.5 | $37.5 | $0.375 | Claude MAX Full | -87.50% off |
| `claude-fable-5-2` | $15 | $75 | $0.375 | Claude MAX Full | -87.50% off |

_Generated 2027-01-01 12:52 UTC from `https://dustapi.com/api/pricing` (27 models)._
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
