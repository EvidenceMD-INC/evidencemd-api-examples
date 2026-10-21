"""Stream an answer token by token as it is generated."""

from client import get_client

client = get_client()

stream = client.chat.completions.create(
    model="evidencemd-fast",
    messages=[{"role": "user", "content": "When should a patient with community-acquired pneumonia be admitted?"}],
    stream=True,
)

for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
