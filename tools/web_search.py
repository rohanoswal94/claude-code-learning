"""Web search tool for information retrieval (mock data)"""

import json
from typing import Dict, Any, List


def get_search_tools() -> List[Dict[str, Any]]:
    """
    Get search tool definitions for Claude.

    Returns:
        List of tool schemas in Anthropic format
    """
    return [
        {
            "name": "web_search",
            "description": "Search the web for information on a given query. Returns relevant search results with titles and snippets.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query"
                    },
                    "num_results": {
                        "type": "integer",
                        "description": "Number of results to return (1-10)",
                        "minimum": 1,
                        "maximum": 10,
                        "default": 5
                    }
                },
                "required": ["query"]
            }
        }
    ]


def execute_search(tool_input: Dict[str, Any]) -> str:
    """
    Execute a web search (returns mock data).

    Args:
        tool_input: Dictionary with 'query' and optional 'num_results' keys

    Returns:
        JSON string with search results
    """
    query = tool_input["query"]
    num_results = tool_input.get("num_results", 5)

    # Mock search results
    mock_results = []
    for i in range(min(num_results, 3)):  # Return up to 3 mock results
        mock_results.append({
            "title": f"Result {i+1} for '{query}'",
            "snippet": f"This is a mock search result about {query}. "
                      f"It contains relevant information and details that would "
                      f"typically be found in a real search result.",
            "url": f"https://example.com/result-{i+1}"
        })

    return json.dumps({
        "query": query,
        "num_results": len(mock_results),
        "results": mock_results
    })
