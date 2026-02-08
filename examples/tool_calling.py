"""
Tool/function calling examples demonstrating Claude's ability to use tools.

Shows three levels of complexity:
1. Simple: Single tool call
2. Chain: Multiple sequential tool calls
3. Agentic: Complex multi-tool orchestration
"""

from typing import List, Dict, Any
from anthropic import Anthropic
from anthropic.types import MessageParam
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
import json

from tools import (
    get_calculator_tools,
    execute_calculator,
    get_weather_tools,
    execute_weather,
    get_search_tools,
    execute_search,
)


def process_tool_call(tool_name: str, tool_input: Dict[str, Any], console: Console) -> str:
    """
    Execute a tool call and return the result.

    Args:
        tool_name: Name of the tool to execute
        tool_input: Input parameters for the tool
        console: Rich console for output

    Returns:
        JSON string with tool execution result
    """
    # Display the tool call
    console.print(f"\n[bold cyan]🔧 Tool Call:[/bold cyan] {tool_name}")
    console.print(Panel(
        Syntax(json.dumps(tool_input, indent=2), "json", theme="monokai"),
        title="Input",
        border_style="cyan"
    ))

    # Execute the appropriate tool
    tool_executors = {
        "calculate": execute_calculator,
        "get_weather": execute_weather,
        "web_search": execute_search,
    }

    if tool_name in tool_executors:
        result = tool_executors[tool_name](tool_input)
    else:
        result = json.dumps({"error": f"Unknown tool: {tool_name}"})

    # Display the result
    console.print(Panel(
        Syntax(result, "json", theme="monokai"),
        title="Result",
        border_style="green"
    ))

    return result


def demo_simple(client: Anthropic, console: Console):
    """
    Demonstrate a simple single tool call.

    Shows Claude calling the weather tool to get weather information.
    """
    console.print("\n[bold magenta]═══ Simple Tool Call Demo ═══[/bold magenta]\n")
    console.print("This example shows Claude making a single tool call to get weather information.\n")

    # Define available tools
    tools = get_weather_tools()

    # User message
    user_message = "What's the weather like in San Francisco?"
    console.print(f"[bold]User:[/bold] {user_message}\n")

    # Initial API call
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        tools=tools,
        messages=[{"role": "user", "content": user_message}]
    )

    # Process tool calls
    if response.stop_reason == "tool_use":
        # Extract tool use block
        tool_use = next(block for block in response.content if block.type == "tool_use")

        # Execute the tool
        tool_result = process_tool_call(tool_use.name, tool_use.input, console)

        # Continue conversation with tool result
        messages: List[MessageParam] = [
            {"role": "user", "content": user_message},
            {"role": "assistant", "content": response.content},
            {
                "role": "user",
                "content": [
                    {
                        "type": "tool_result",
                        "tool_use_id": tool_use.id,
                        "content": tool_result,
                    }
                ],
            },
        ]

        # Get final response
        final_response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            tools=tools,
            messages=messages
        )

        # Display Claude's final answer
        console.print(f"\n[bold green]Claude:[/bold green] {final_response.content[0].text}")
    else:
        console.print(f"\n[bold green]Claude:[/bold green] {response.content[0].text}")


def demo_chain(client: Anthropic, console: Console):
    """
    Demonstrate multiple sequential tool calls.

    Shows Claude making multiple tool calls in a chain to answer a complex question.
    """
    console.print("\n[bold magenta]═══ Chained Tool Calls Demo ═══[/bold magenta]\n")
    console.print("This example shows Claude making multiple tool calls in sequence.\n")

    # Define available tools
    tools = get_weather_tools() + get_calculator_tools()

    # User message
    user_message = "What's the weather in New York and London? Then calculate the average temperature."
    console.print(f"[bold]User:[/bold] {user_message}\n")

    messages: List[MessageParam] = [{"role": "user", "content": user_message}]

    # Agentic loop - continue until Claude stops requesting tools
    max_iterations = 5
    iteration = 0

    while iteration < max_iterations:
        iteration += 1
        console.print(f"\n[dim]--- Iteration {iteration} ---[/dim]")

        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=2048,
            tools=tools,
            messages=messages
        )

        # Add assistant response to messages
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "tool_use":
            # Process all tool calls in this response
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = process_tool_call(block.name, block.input, console)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })

            # Add tool results to messages
            messages.append({"role": "user", "content": tool_results})
        else:
            # No more tool calls, we have the final answer
            for block in response.content:
                if hasattr(block, "text"):
                    console.print(f"\n[bold green]Claude:[/bold green] {block.text}")
            break

    if iteration >= max_iterations:
        console.print("\n[yellow]Warning: Reached maximum iterations[/yellow]")


def demo_agentic(client: Anthropic, console: Console):
    """
    Demonstrate complex agentic behavior with multiple tools.

    Shows Claude autonomously deciding which tools to use and in what order.
    """
    console.print("\n[bold magenta]═══ Agentic Tool Orchestration Demo ═══[/bold magenta]\n")
    console.print("This example shows Claude autonomously orchestrating multiple tools.\n")

    # Define all available tools
    tools = get_weather_tools() + get_calculator_tools() + get_search_tools()

    # Complex user request
    user_message = (
        "I'm planning a trip. Can you search for information about Paris tourism, "
        "get the weather there, and if the temperature is above 60°F, "
        "calculate what that is in Celsius?"
    )
    console.print(f"[bold]User:[/bold] {user_message}\n")

    messages: List[MessageParam] = [{"role": "user", "content": user_message}]

    # Agentic loop
    max_iterations = 10
    iteration = 0

    while iteration < max_iterations:
        iteration += 1
        console.print(f"\n[dim]--- Iteration {iteration} ---[/dim]")

        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=2048,
            tools=tools,
            messages=messages
        )

        # Add assistant response
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "tool_use":
            # Process all tool calls
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = process_tool_call(block.name, block.input, console)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })

            # Add tool results
            messages.append({"role": "user", "content": tool_results})
        else:
            # Final answer
            for block in response.content:
                if hasattr(block, "text"):
                    console.print(f"\n[bold green]Claude:[/bold green] {block.text}")
            break

    if iteration >= max_iterations:
        console.print("\n[yellow]Warning: Reached maximum iterations[/yellow]")

    console.print(f"\n[dim]Total iterations: {iteration}[/dim]")
