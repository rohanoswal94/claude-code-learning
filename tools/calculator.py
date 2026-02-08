"""Calculator tool for mathematical operations"""

import json
from typing import Dict, Any, List


def get_calculator_tools() -> List[Dict[str, Any]]:
    """
    Get calculator tool definitions for Claude.

    Returns:
        List of tool schemas in Anthropic format
    """
    return [
        {
            "name": "calculate",
            "description": "Perform mathematical calculations. Supports addition, subtraction, multiplication, and division.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": ["add", "subtract", "multiply", "divide"],
                        "description": "The mathematical operation to perform"
                    },
                    "a": {
                        "type": "number",
                        "description": "First number"
                    },
                    "b": {
                        "type": "number",
                        "description": "Second number"
                    }
                },
                "required": ["operation", "a", "b"]
            }
        }
    ]


def execute_calculator(tool_input: Dict[str, Any]) -> str:
    """
    Execute a calculator operation.

    Args:
        tool_input: Dictionary with 'operation', 'a', and 'b' keys

    Returns:
        JSON string with the result
    """
    operation = tool_input["operation"]
    a = tool_input["a"]
    b = tool_input["b"]

    operations = {
        "add": lambda x, y: x + y,
        "subtract": lambda x, y: x - y,
        "multiply": lambda x, y: x * y,
        "divide": lambda x, y: x / y if y != 0 else "Error: Division by zero"
    }

    result = operations[operation](a, b)

    return json.dumps({
        "operation": operation,
        "operands": {"a": a, "b": b},
        "result": result
    })
