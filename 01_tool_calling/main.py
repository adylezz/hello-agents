
from tools import (
    calculate_average,
    calculate_percentage_change,
    calculate_total
)


TOOLS = {
    "calculate_average": calculate_average,
    "calculate_percentage_change": calculate_percentage_change,
    "calculate_total": calculate_total
}


def execute_tool(tool_name: str, arguments: dict):

    if tool_name not in TOOLS:
        raise ValueError(f"Unknown tool: {tool_name}")

    function = TOOLS[tool_name]

    return function(**arguments)


if __name__ == "__main__":

    tool_call = {
        "name": "send_money",
        "arguments": {
        "amount": 100,
        "currency": "USD"
            }
        }

    result = execute_tool(
        tool_call["name"],
        tool_call["arguments"]
    )

    print("Tool:", tool_call["name"])
    print("Arguments:", tool_call["arguments"])
    print("Result:", result)
