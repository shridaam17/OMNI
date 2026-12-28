import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

messages = [
    {
        "role": "system",
        "content": "You are OMNI, a personal AI assistant."
    }
]

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Returns the current local time.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]


def think(user_input):

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message

    if message.tool_calls:

        for tool_call in message.tool_calls:

            function_name = tool_call.function.name
            arguments = tool_call.function.arguments

            print("Function:", function_name)
            print("Arguments:", arguments)

        # This lesson only inspects tool requests.
        # Remove the unfinished turn from history.
        messages.pop()

        return "Tool call detected."

    answer = message.content

    messages.append({
        "role": "assistant",
        "content": answer
    })

    return answer


print("OMNI is online.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    answer = think(user_input)

    print("OMNI:", answer)
