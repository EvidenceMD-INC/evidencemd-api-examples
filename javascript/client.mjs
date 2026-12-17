// Shared EvidenceMD client for the examples. The API is OpenAI-compatible,
// so the official OpenAI SDK works with a different base URL. Complex
// questions can take over a minute, so the timeout is raised to 240 seconds.
import OpenAI from "openai";

if (!process.env.EVIDENCEMD_API_KEY) {
  console.error("Set EVIDENCEMD_API_KEY first: https://evidencemd.ai/developers/sign-up");
  process.exit(1);
}

export const client = new OpenAI({
  apiKey: process.env.EVIDENCEMD_API_KEY,
  baseURL: "https://evidencemd.ai/api/v1",
  timeout: 240_000,
});
