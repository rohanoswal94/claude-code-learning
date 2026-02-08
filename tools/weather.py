"""Weather tool for location-based weather lookups (mock data)"""

import json
from typing import Dict, Any, List
import random


def get_weather_tools() -> List[Dict[str, Any]]:
    """
    Get weather tool definitions for Claude.

    Returns:
        List of tool schemas in Anthropic format
    """
    return [
        {
            "name": "get_weather",
            "description": "Get current weather information for a specific location. Returns temperature, conditions, and forecast.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "City name or location (e.g., 'San Francisco', 'New York', 'London')"
                    },
                    "unit": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "Temperature unit",
                        "default": "fahrenheit"
                    }
                },
                "required": ["location"]
            }
        }
    ]


def execute_weather(tool_input: Dict[str, Any]) -> str:
    """
    Execute a weather lookup (returns mock data).

    Args:
        tool_input: Dictionary with 'location' and optional 'unit' keys

    Returns:
        JSON string with weather information
    """
    location = tool_input["location"]
    unit = tool_input.get("unit", "fahrenheit")

    # Mock weather data
    conditions = ["sunny", "partly cloudy", "cloudy", "rainy", "foggy"]
    condition = random.choice(conditions)

    # Generate mock temperature
    if unit == "celsius":
        temp = random.randint(10, 30)
        unit_symbol = "°C"
    else:
        temp = random.randint(50, 86)
        unit_symbol = "°F"

    weather_data = {
        "location": location,
        "temperature": temp,
        "unit": unit_symbol,
        "condition": condition,
        "humidity": random.randint(30, 80),
        "wind_speed": random.randint(5, 25),
        "forecast": f"Similar conditions expected for the next 24 hours in {location}."
    }

    return json.dumps(weather_data)
