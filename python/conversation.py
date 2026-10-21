"""A multi-turn conversation in the terminal. Type 'exit' to quit."""

from client import get_client

client = get_client()
conversation = []

while True:
    question = input("\nYou: ").strip()
    if question.lower() in {"exit", "quit"}:
        break
    conversation.append({"role": "user", "content": question})

    stream = client.chat.completions.create(model="evidencemd-pro", messages=conversation, stream=True)

    print("\nEvidenceMD: ", end="")
    answer = ""
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            answer += chunk.choices[0].delta.content
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()
    conversation.append({"role": "assistant", "content": answer})
