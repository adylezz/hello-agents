import asyncio
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("GEMINI_MODEL")
MAX_ITERATIONS = 5

SERVER_PATH = Path(__file__).resolve().parent / "server.py"

server_params = StdioServerParameters(
    command=sys.executable,
    args=[str(SERVER_PATH)]
)


async def main():

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            # 1. Initialize MCP connection
            await session.initialize()

            print("Connected to MCP Server!")

            # 2. Discover MCP tools
            discovered_tools = await session.list_tools()

            function_declarations = []

            for tool in discovered_tools.tools:

                print("Discovered tool:", tool.name)

                function_declarations.append(
                    types.FunctionDeclaration(
                        name=tool.name,
                        description=tool.description,
                        parameters_json_schema=tool.input_schema
                    )
                )

            allowed_tools = {
                tool.name for tool in discovered_tools.tools
            }

            # 3. Configure Gemini
            config = types.GenerateContentConfig(
                tools=[
                    types.Tool(
                        function_declarations=function_declarations
                    )
                ],
                automatic_function_calling=(
                    types.AutomaticFunctionCallingConfig(
                        disable=True
                    )
                )
            )

            # 4. Receive user request
            user_request = input("\nYou: ")

            contents = [
                types.Content(
                    role="user",
                    parts=[
                        types.Part.from_text(
                            text=user_request
                        )
                    ]
                )
            ]

            # 5. Agentic loop
            for iteration in range(MAX_ITERATIONS):

                print(f"\n--- Iteration {iteration + 1} ---")

                try:

                    response = await client.aio.models.generate_content(
                        model=MODEL,
                        contents=contents,
                        config=config
                    )

                except errors.APIError as error:

                    print(f"Gemini API error: {error}")
                    break

                # Final response
                if not response.function_calls:

                    print("\nGemini:", response.text)
                    break

                contents.append(
                    response.candidates[0].content
                )

                tool_responses = []

                # 6. Execute requested MCP tools
                for call in response.function_calls:

                    print("Tool selected:", call.name)
                    print("Arguments:", call.args)

                    try:

                        if call.name not in allowed_tools:
                            raise ValueError("Unknown tool.")

                        result = await session.call_tool(
                            call.name,
                            arguments=dict(call.args or {})
                        )

                        observation = result.model_dump(
                            mode="json",
                            exclude_none=True
                        )

                    except Exception as error:

                        observation = {
                            "error": str(error)
                        }

                    print("Observation:", observation)

                    tool_responses.append(
                        types.Part.from_function_response(
                            name=call.name,
                            response=observation
                        )
                    )

                # 7. Return observations to Gemini
                contents.append(
                    types.Content(
                        role="user",
                        parts=tool_responses
                    )
                )

            else:

                print("\nMaximum iterations reached.")


if __name__ == "__main__":
    asyncio.run(main())