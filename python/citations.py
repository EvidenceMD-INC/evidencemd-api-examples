"""Extract the numbered citations from an answer.

EvidenceMD writes each citation as an inline markdown link in the answer
text, for example [1](https://pubmed.ncbi.nlm.nih.gov/...). An answer with
no inline links had no supporting evidence retrieved and should not be
treated as evidence-backed.
"""

import re

from client import get_client

CITATION = re.compile(r"\[(\d+)\]\((https?://[^)]+)\)")

client = get_client()

response = client.chat.completions.create(
    model="evidencemd-pro",
    messages=[{"role": "user", "content": "Does SGLT2 inhibitor therapy reduce heart failure hospitalization in HFpEF?"}],
    stream=False,
)
answer = response.choices[0].message.content
print(answer)

sources = {}
for number, url in CITATION.findall(answer):
    sources.setdefault(int(number), url)

print("\nSources:")
if not sources:
    print("  none: treat this answer as not evidence-backed")
for number in sorted(sources):
    print(f"  [{number}] {sources[number]}")
