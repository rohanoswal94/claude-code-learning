"""
Streaming response examples demonstrating real-time output.

Shows three approaches to streaming:
1. Basic: Simple token-by-token streaming
2. Partial: Processing partial content during streaming
3. Interactive: Multi-turn conversation with streaming
"""

import time
from anthropic import Anthropic
from anthropic.types import MessageParam
from rich.console import Console
from rich.live import Live
from rich.markdown import Markdown
from rich.panel import Panel


def demo_basic(client: Anthropic, console: Console):
    """
    Demonstrate basic streaming with token-by-token output.

    Shows how to stream responses from Claude in real-time.
    """
    console.print("\n[bold magenta]═══ Basic Streaming Demo ═══[/bold magenta]\n")
    console.print("This example shows tokens appearing one by one in real-time.\n")

    user_message = "Write a haiku about artificial intelligence."
    console.print(f"[bold]User:[/bold] {user_message}\n")
    console.print("[bold green]Claude:[/bold green] ", end="")

    # Stream the response
    with client.messages.stream(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[{"role": "user", "content": user_message}]
    ) as stream:
        for text in stream.text_stream:
            console.print(text, end="")
            time.sleep(0.02)  # Slow down to make streaming visible

    console.print("\n")


def demo_partial(client: Anthropic, console: Console):
    """
    Demonstrate processing partial content during streaming.

    Shows how to handle incomplete content blocks, useful for
    displaying partial code or long-form text.
    """
    console.print("\n[bold magenta]═══ Partial Content Processing Demo ═══[/bold magenta]\n")
    console.print("This example processes partial responses as they arrive.\n")

    user_message = "Write a short Python function to calculate fibonacci numbers."
    console.print(f"[bold]User:[/bold] {user_message}\n")

    accumulated_text = ""

    console.print("[bold green]Claude:[/bold green]\n")

    # Use Live display for updating content
    with Live(console=console, refresh_per_second=10) as live:
        with client.messages.stream(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[{"role": "user", "content": user_message}]
        ) as stream:
            for text in stream.text_stream:
                accumulated_text += text
                # Update display with accumulated text
                live.update(Markdown(accumulated_text))

    console.print("\n")


def demo_interactive(client: Anthropic, console: Console):
    """
    Demonstrate multi-turn conversation with streaming.

    Shows how to maintain conversation history while streaming responses.
    """
    console.print("\n[bold magenta]═══ Interactive Streaming Demo ═══[/bold magenta]\n")
    console.print("This example shows a multi-turn conversation with streaming.\n")
    console.print("[dim]Predefined conversation for demonstration[/dim]\n")

    # Predefined conversation for demo
    conversation_turns = [
        "What are the three primary colors?",
        "How do you mix them to make secondary colors?",
        "Give me an example with specific colors."
    ]

    messages: list[MessageParam] = []

    for turn_num, user_input in enumerate(conversation_turns, 1):
        console.print(f"\n[bold cyan]Turn {turn_num}[/bold cyan]")
        console.print(f"[bold]User:[/bold] {user_input}\n")

        # Add user message to history
        messages.append({"role": "user", "content": user_input})

        console.print("[bold green]Claude:[/bold green] ", end="")

        # Stream the response
        accumulated_response = ""
        with client.messages.stream(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=messages
        ) as stream:
            for text in stream.text_stream:
                console.print(text, end="")
                accumulated_response += text
                time.sleep(0.01)

        console.print("\n")

        # Add assistant response to history
        messages.append({"role": "assistant", "content": accumulated_response})

    console.print("\n[dim]Conversation complete. History maintained across all turns.[/dim]")


def demo_with_events(client: Anthropic, console: Console):
    """
    Advanced: Demonstrate handling different stream event types.

    Shows how to process various streaming events for fine-grained control.
    """
    console.print("\n[bold magenta]═══ Stream Events Demo ═══[/bold magenta]\n")
    console.print("This example shows different event types during streaming.\n")

    user_message = "Explain quantum computing in one sentence."
    console.print(f"[bold]User:[/bold] {user_message}\n")

    with client.messages.stream(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[{"role": "user", "content": user_message}]
    ) as stream:
        console.print("[dim]Stream events:[/dim]")

        for event in stream:
            if event.type == "message_start":
                console.print("[dim]  → Message started[/dim]")
            elif event.type == "content_block_start":
                console.print("[dim]  → Content block started[/dim]")
            elif event.type == "content_block_delta":
                if hasattr(event.delta, "text"):
                    console.print(event.delta.text, end="")
            elif event.type == "content_block_stop":
                console.print("\n[dim]  → Content block completed[/dim]")
            elif event.type == "message_stop":
                console.print("[dim]  → Message completed[/dim]")

    console.print()
