# Cline configuration

1. Open **Cline → Settings → API Configuration**.
2. **API Provider**: `OpenAI Compatible`
3. **Base URL**: `https://dustapi.com/v1` (do not append another `/v1`)
4. **API Key**: your Dust API key (Console → API Keys)
5. **Model ID**: e.g. `gpt-6.1-sol` or `gpt-5.6-sol`

Pricing per model: https://dustapi.com/compare/

If you see `401`, check the key. If you see `429`, check your balance or
concurrency; the cheapest groups are shared pools while Pro / Official Key
groups are more stable.
