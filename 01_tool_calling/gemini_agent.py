
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from main import TOOLS, execute_tool

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("GEMINI_MODEL")

user_request = input("You: ")

# Send the request and available tools
response = client.models.generate_content(
    model=MODEL,
    contents=user_request,
    config=types.GenerateContentConfig(
        tools=list(TOOLS.values()),
        automatic_function_calling=(
            types.AutomaticFunctionCallingConfig(
                disable=True
            )
        )
    )
)

# Inspect the model's decision
if response.function_calls:

    for call in response.function_calls:

        print("\nTool selected:", call.name)
        print("Arguments:", call.args)

        result = execute_tool(
            call.name,
            dict(call.args or {})
        )

        print("Result:", result)

else:
    print("\nGemini:", response.text)
