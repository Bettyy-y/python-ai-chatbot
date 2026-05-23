
from openai import OpenAI

client = OpenAI(
    api_key="sk-proj-xxx"
)

print("AI Chatbot Started")
print("Type 'exit' to stop the chatbot.\n")

while True:

    message = input("You: ")

    if message.lower() == "exit":
        print("Chatbot stopped.")
        break

    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[
            {
                "role": "system",
                "content": "AI assistant."
            },
            {
                "role": "user",
                "content": message
            }
        ]
    )

    ai_reply = response.choices[0].message.content

    print("Bot:", ai_reply)
    print()