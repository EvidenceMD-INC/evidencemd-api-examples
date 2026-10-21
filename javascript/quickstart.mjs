// Ask one clinical question and print the cited answer.
import { client } from "./client.mjs";

const response = await client.chat.completions.create({
  model: "evidencemd-pro",
  messages: [
    {
      role: "user",
      content: "First-line treatment for stage 1 hypertension in a 52-year-old with type 2 diabetes?",
    },
  ],
  stream: false,
});

console.log(response.choices[0].message.content);
