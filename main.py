import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def think(user_input):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are OMNI, a personal AI assistant."
            },
            {
                "role": "user",
                "content": user_input
            }
        ]
    )

    return response.choices[0].message.content

print("OMNI is online.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("OMNI: Goodbye!")
        break

    answer = think(user_input)

    print("OMNI:", answer)
