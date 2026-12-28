import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Conversation history
messages = [
    {
        "role": "system",
        "content": "You are OMNI, a personal AI assistant."
    }
]


def think(user_input):

    # Store user message
    messages.append({
        "role": "user",
        "content": user_input
    })

    # Send conversation history
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )

    # Extract AI response
    answer = response.choices[0].message.content

    # Store AI response
    messages.append({
        "role": "assistant",
        "content": answer
    })

    return answer


print("OMNI is online.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("OMNI: Goodbye!")
        break

    answer = think(user_input)

    print("OMNI:", answer)
