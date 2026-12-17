"""Turn EvidenceMD's inline citations into footnotes, a reference list and JSON.

EvidenceMD writes each citation as a numbered markdown link right after the
claim it supports, for example "... coexist [1](https://...)". This script
shows three common ways to present them.

    python format_citations.py --demo      # offline, uses a sample answer
    python format_citations.py "question"  # live, needs EVIDENCEMD_API_KEY
"""

import json
import re
import sys

CITATION = re.compile(r"\s?\[(\d+)\]\((https?://(?:[^\s()]|\([^\s()]*\))+)\)")

# Illustrative sample in EvidenceMD's citation format. Not a real API response.
DEMO_ANSWER = (
    "ACE inhibitors or ARBs are preferred first-line agents when diabetes and albuminuria coexist "
    "[1](https://example.org/source-1). Target blood pressure below 130/80 mmHg is recommended for "
    "most adults with diabetes [2](https://example.org/source-2)."
)


def format_citations(answer: str) -> dict:
    """Return the answer with footnote markers, plus the ordered citation list."""
    citations: dict[int, str] = {}

    def to_footnote(match: re.Match) -> str:
        number, url = int(match.group(1)), match.group(2)
        citations.setdefault(number, url)
        return f"[{number}]"

    text = CITATION.sub(to_footnote, answer)
    return {
        "answer": text,
        "citations": [{"n": n, "url": citations[n]} for n in sorted(citations)],
        "evidence_backed": bool(citations),
    }


def fetch_answer(question: str) -> str:
    from client import get_client

    response = get_client().chat.completions.create(
        model="evidencemd-fast",
        messages=[{"role": "user", "content": question}],
        stream=False,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "--demo":
        answer = fetch_answer(" ".join(sys.argv[1:]))
    else:
        answer = DEMO_ANSWER

    result = format_citations(answer)

    print("Answer")
    for sentence in re.split(r"(?<=[.!?\]])\s+(?=[A-Z])", result["answer"]):
        print(f"  {sentence}")
    print("\nReferences")
    if not result["evidence_backed"]:
        print("  none: treat this answer as not evidence-backed")
    for item in result["citations"]:
        print(f"  [{item['n']}] {item['url']}")
    print("\nJSON")
    print("  " + json.dumps(result))
