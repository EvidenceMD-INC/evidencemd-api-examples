"""Stream the model's clinical reasoning separately from its answer.

With include_thinking, the stream begins with <thinking>...</thinking>
(English only), followed by the answer. This example routes each part to
its own channel, which is how you would build a "show reasoning" panel.
"""

from client import get_client

OPEN, CLOSE = "<thinking>", "</thinking>"

client = get_client()

stream = client.chat.completions.create(
    model="evidencemd-deep",
    messages=[
        {
            "role": "user",
            "content": (
                "A 68-year-old with atrial fibrillation, eGFR 22 mL/min/1.73m2 and a prior GI bleed. "
                "How should anticoagulation be approached?"
            ),
        }
    ],
    stream=True,
    extra_body={"include_thinking": True, "specialty": "Cardiology"},
)

buffer, in_thinking, printed_header = "", False, False
for chunk in stream:
    if not (chunk.choices and chunk.choices[0].delta.content):
        continue
    buffer += chunk.choices[0].delta.content

    while buffer:
        if not in_thinking and OPEN in buffer:
            before, buffer = buffer.split(OPEN, 1)
            print(before, end="")
            print("\n--- reasoning ---")
            in_thinking = True
        elif in_thinking and CLOSE in buffer:
            thought, buffer = buffer.split(CLOSE, 1)
            print(thought, end="")
            print("\n--- answer ---")
            in_thinking = False
        else:
            # Keep a short tail in case a tag is split across chunks.
            keep = len(CLOSE) if in_thinking else len(OPEN)
            emit, buffer = buffer[:-keep], buffer[-keep:]
            print(emit, end="", flush=True)
            break

print(buffer)
