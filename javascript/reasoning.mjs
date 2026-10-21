// Stream the clinical reasoning separately from the answer. With
// include_thinking, the stream begins with <thinking>...</thinking>
// (English only), followed by the answer.
import { client } from "./client.mjs";

const stream = await client.chat.completions.create({
  model: "evidencemd-deep",
  messages: [
    {
      role: "user",
      content:
        "A 68-year-old with atrial fibrillation, eGFR 22 mL/min/1.73m2 and a prior GI bleed. How should anticoagulation be approached?",
    },
  ],
  stream: true,
  include_thinking: true,
  specialty: "Cardiology",
});

let full = "";
for await (const chunk of stream) {
  const text = chunk.choices?.[0]?.delta?.content;
  if (text) full += text;
}

const match = full.match(/<thinking>([\s\S]*?)<\/thinking>/);
console.log("--- reasoning ---\n" + (match ? match[1].trim() : "(none returned)"));
console.log("\n--- answer ---\n" + full.replace(/<thinking>[\s\S]*?<\/thinking>/, "").trim());
