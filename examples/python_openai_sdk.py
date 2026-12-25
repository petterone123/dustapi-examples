#!/usr/bin/env python3
"""Dust API with the official OpenAI Python SDK.

pip install openai
DUST_API_KEY=sk-... python examples/python_openai_sdk.py
"""

import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DUST_API_KEY"],
    base_url=os.environ.get("DUST_BASE_URL", "https://dustapi.com/v1"),
)

response = client.chat.completions.create(
    model=os.environ.get("DUST_MODEL", "gpt-6.1-sol"),
    messages=[{"role": "user", "content": "Say hi in 5 words."}],
)
print(response.choices[0].message.content)
