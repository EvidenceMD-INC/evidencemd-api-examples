"""Set specialty context and answer in another language."""

from client import get_client

client = get_client()

response = client.chat.completions.create(
    model="evidencemd-pro",
    messages=[{"role": "user", "content": "Management of acute otitis media in a 2-year-old without penicillin allergy?"}],
    stream=False,
    extra_body={"specialty": "Pediatrics", "language": "Spanish"},
)

print(response.choices[0].message.content)
