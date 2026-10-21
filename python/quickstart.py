"""Ask one clinical question and print the cited answer."""

from client import get_client

client = get_client()

response = client.chat.completions.create(
    model="evidencemd-pro",
    messages=[
        {
            "role": "user",
            "content": "First-line treatment for stage 1 hypertension in a 52-year-old with type 2 diabetes?",
        }
    ],
    stream=False,
)

print(response.choices[0].message.content)
