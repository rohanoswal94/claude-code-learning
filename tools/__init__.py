"""Tool definitions for Claude function calling examples"""

from .calculator import get_calculator_tools, execute_calculator
from .weather import get_weather_tools, execute_weather
from .web_search import get_search_tools, execute_search

__all__ = [
    "get_calculator_tools",
    "execute_calculator",
    "get_weather_tools",
    "execute_weather",
    "get_search_tools",
    "execute_search",
]
