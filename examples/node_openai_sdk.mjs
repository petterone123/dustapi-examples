// Dust API with the official OpenAI Node SDK.
// npm install openai
// DUST_API_KEY=sk-... node examples/node_openai_sdk.mjs

import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.DUST_API_KEY,
  baseURL: process.env.DUST_BASE_URL ?? "https://dustapi.com/v1",
});

const response = await client.chat.completions.create({
  model: process.env.DUST_MODEL ?? "gpt-6.1-sol",
  messages: [{ role: "user", content: "Say hi in 5 words." }],
});

console.log(response.choices[0].message.content);
