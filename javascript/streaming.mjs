// Stream an answer token by token as it is generated.
import { client } from "./client.mjs";

const stream = await client.chat.completions.create({
  model: "evidencemd-fast",
  messages: [{ role: "user", content: "When should a patient with community-acquired pneumonia be admitted?" }],
  stream: true,
});

for await (const chunk of stream) {
  const text = chunk.choices?.[0]?.delta?.content;
  if (text) process.stdout.write(text);
}
process.stdout.write("\n");
