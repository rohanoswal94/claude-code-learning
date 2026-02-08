#!/usr/bin/env python3
"""
Claude API Learning Examples - Main CLI Entry Point

This CLI provides interactive examples demonstrating Claude API capabilities:
- Tool/function calling
- Vision and image analysis
- Streaming responses
- Prompt engineering techniques
"""

import os
from typing import Optional
import typer
from anthropic import Anthropic
from dotenv import load_dotenv
from rich.console import Console

# Load environment variables from .env file
load_dotenv()

# Initialize CLI app and console
app = typer.Typer(
    name="claude-learn",
    help="Interactive examples for learning Claude API capabilities",
    add_completion=False,
)
console = Console()


def get_client() -> Anthropic:
    """
    Get authenticated Anthropic client.

    Returns:
        Anthropic: Authenticated client instance

    Raises:
        typer.Exit: If API key is not configured
    """
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        console.print("[red]Error: ANTHROPIC_API_KEY not found[/red]")
        console.print("\n[yellow]Setup instructions:[/yellow]")
        console.print("1. Copy .env.example to .env")
        console.print("2. Get your API key from https://console.anthropic.com/")
        console.print("3. Add it to .env: ANTHROPIC_API_KEY=sk-ant-xxxxx")
        raise typer.Exit(1)
    return Anthropic(api_key=api_key)


# Create subcommand groups
tools_app = typer.Typer(help="Tool/function calling examples")
stream_app = typer.Typer(help="Streaming response examples")
vision_app = typer.Typer(help="Vision and image analysis examples")
prompts_app = typer.Typer(help="Prompt engineering examples")

app.add_typer(tools_app, name="tools")
app.add_typer(stream_app, name="stream")
app.add_typer(vision_app, name="vision")
app.add_typer(prompts_app, name="prompts")


# Tool calling commands
@tools_app.command("simple")
def tools_simple():
    """Simple single tool call demonstration"""
    from examples.tool_calling import demo_simple
    client = get_client()
    demo_simple(client, console)


@tools_app.command("chain")
def tools_chain():
    """Multiple sequential tool calls"""
    from examples.tool_calling import demo_chain
    client = get_client()
    demo_chain(client, console)


@tools_app.command("agentic")
def tools_agentic():
    """Complex multi-tool orchestration"""
    from examples.tool_calling import demo_agentic
    client = get_client()
    demo_agentic(client, console)


# Streaming commands
@stream_app.command("basic")
def stream_basic():
    """Basic streaming with token-by-token output"""
    from examples.streaming import demo_basic
    client = get_client()
    demo_basic(client, console)


@stream_app.command("partial")
def stream_partial():
    """Process partial messages during streaming"""
    from examples.streaming import demo_partial
    client = get_client()
    demo_partial(client, console)


@stream_app.command("interactive")
def stream_interactive():
    """Multi-turn conversation with streaming"""
    from examples.streaming import demo_interactive
    client = get_client()
    demo_interactive(client, console)


# Vision commands
@vision_app.command("describe")
def vision_describe(
    image_path: str = typer.Argument(..., help="Path to image file")
):
    """Describe the contents of an image"""
    from examples.vision import demo_describe
    client = get_client()
    demo_describe(client, console, image_path)


@vision_app.command("compare")
def vision_compare(
    image1: str = typer.Argument(..., help="Path to first image"),
    image2: str = typer.Argument(..., help="Path to second image"),
):
    """Compare two images"""
    from examples.vision import demo_compare
    client = get_client()
    demo_compare(client, console, image1, image2)


@vision_app.command("extract-text")
def vision_extract_text(
    image_path: str = typer.Argument(..., help="Path to image with text/data")
):
    """Extract text and data from an image"""
    from examples.vision import demo_extract_text
    client = get_client()
    demo_extract_text(client, console, image_path)


# Prompt engineering commands
@prompts_app.command("zero-shot")
def prompts_zero_shot():
    """Zero-shot learning - direct instruction"""
    from examples.prompts import demo_zero_shot
    client = get_client()
    demo_zero_shot(client, console)


@prompts_app.command("few-shot")
def prompts_few_shot():
    """Few-shot learning - learn from examples"""
    from examples.prompts import demo_few_shot
    client = get_client()
    demo_few_shot(client, console)


@prompts_app.command("chain-of-thought")
def prompts_chain_of_thought():
    """Chain-of-thought reasoning"""
    from examples.prompts import demo_chain_of_thought
    client = get_client()
    demo_chain_of_thought(client, console)


@prompts_app.command("system-prompt")
def prompts_system_prompt():
    """Different system prompts for different behaviors"""
    from examples.prompts import demo_system_prompts
    client = get_client()
    demo_system_prompts(client, console)


if __name__ == "__main__":
    app()
