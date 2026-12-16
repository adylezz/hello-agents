import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai import errors

from main import TOOLS, execute_tool

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("GEMINI_MODEL")

MAX_ITERATIONS = 5

config = types.GenerateContentConfig(
    tools=list(TOOLS.values()),
    automatic_function_calling=(
        types.AutomaticFunctionCallingConfig(
            disable=True
        )
    )
)

user_request = input("You: ")

# Initialize conversation history
contents = [
    types.Content(
        role="user",
        parts=[
            types.Part.from_text(text=user_request)
        ]
    )
]

# Agentic loop
for iteration in range(MAX_ITERATIONS):

    print(f"\n--- Iteration {iteration + 1} ---")

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=contents,
            config=config
        )

    except errors.APIError as error:

        if error.code == 429:
            print("\nAPI quota exceeded.")
            print("Check your rate limits or try another model.")

        elif error.code == 503:
            print("\nThe model is temporarily unavailable.")

        else:
            print(f"\nAPI error: {error}")

        break

    # If no tools are requested, finish
    if not response.function_calls:
        print("\nGemini:", response.text)
        break

    # Preserve the model's response
    contents.append(
        response.candidates[0].content
    )

    tool_responses = []

    for call in response.function_calls:

        print("Tool selected:", call.name)
        print("Arguments:", call.args)

        try:
            result = execute_tool(
                call.name,
                dict(call.args or {})
            )

            observation = {"result": result}

        except (ValueError, TypeError) as error:
            observation = {"error": str(error)}

        print("Observation:", observation)

        tool_responses.append(
            types.Part.from_function_response(
                name=call.name,
                response=observation
            )
        )

    # Return observations to the model
    contents.append(
        types.Content(
            role="user",
            parts=tool_responses
        )
    )

else:
    print("\nMaximum iterations reached.")