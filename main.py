import os
import json
from groq import Groq
from dotenv import load_dotenv
from tools import get_current_time, open_app

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-120b"
MAX_ITERATIONS = 10

messages = [
    {
        "role": "system",
        "content": (
            "You are OMNI, a personal AI assistant. "
            "Use available tools when needed. "
            "Launch applications only when requested by the user. "
            "Observe tool results before deciding your next action. "
            "Do not repeat completed actions unnecessarily. "
            "Never claim an action succeeded without "
            "a successful tool result."
        )
    }
]

# Tool definitions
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
    },
    {
        "type": "function",
        "function": {
            "name": "open_app",
            "description": "Launches an application on the user's computer.",
            "parameters": {
                "type": "object",
                "properties": {
                    "app_name": {
                        "type": "string",
                        "enum": ["calculator", "notepad"],
                        "description": "Application to open."
                    }
                },
                "required": ["app_name"]
            }
        }
    }
]

# Function registry
available_functions = {
    "get_current_time": get_current_time,
    "open_app": open_app
}


def execute_tool(tool_call):

    function_name = tool_call.function.name

    print(f"[Tool requested: {function_name}]")

    try:
        arguments = json.loads(
            tool_call.function.arguments
        )

        if function_name not in available_functions:
            return "Unknown function."

        function = available_functions[function_name]

        result = function(**arguments)

        return str(result)

    except Exception as e:
        return f"Tool execution failed: {e}"


def think(user_input):

    messages.append({
        "role": "user",
        "content": user_input
    })

    # First API call
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message

    # Check for tool requests
    if message.tool_calls:

        messages.append({
            "role": "assistant",
            "content": message.content,
            "tool_calls": [
                call.model_dump()
                for call in message.tool_calls
            ]
        })

        for tool_call in message.tool_calls:

            function_name = tool_call.function.name

            print(f"[Tool requested: {function_name}]")

            try:
                arguments = json.loads(
                    tool_call.function.arguments
                )

                if function_name in available_functions:

                    function = available_functions[function_name]

                    result = function(**arguments)

                else:
                    result = "Unknown function."

            except Exception as e:
                result = f"Tool execution failed: {e}"

            # Send tool result
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })

        # Second API call
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages
        )

        message = response.choices[0].message

    answer = message.content or "No response received."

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
