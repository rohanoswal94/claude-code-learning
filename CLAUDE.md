# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Python CLI learning project demonstrating Claude API capabilities including tool calling, vision, streaming, and prompt engineering. Built with modern Python practices using Typer, Rich, and the Anthropic SDK.

## Project Structure

```
claude-code-learning/
├── cli.py                    # Main CLI entry point with Typer app
├── pyproject.toml            # Project metadata and dependencies
├── examples/                 # Core example modules (tool_calling, streaming, vision, prompts)
├── tools/                    # Tool definitions for function calling demos
└── assets/                   # Sample images for vision examples
```

## Build Commands

```bash
# Install in development mode
pip install -e .

# Install from pyproject.toml
pip install .

# Install with dev dependencies
pip install -e ".[dev]"
```

## Run Commands

### Setup
```bash
# Copy environment template
cp .env.example .env

# Edit .env and add your API key:
# ANTHROPIC_API_KEY=sk-ant-xxxxx
```

### Running Examples
```bash
# Show all available commands
python cli.py --help

# Tool calling examples
python cli.py tools simple
python cli.py tools chain
python cli.py tools agentic

# Streaming examples
python cli.py stream basic
python cli.py stream partial
python cli.py stream interactive

# Vision examples (requires image files)
python cli.py vision describe assets/sample_image.jpg
python cli.py vision compare assets/image1.jpg assets/image2.jpg
python cli.py vision extract-text assets/chart_example.png

# Prompt engineering examples
python cli.py prompts zero-shot
python cli.py prompts few-shot
python cli.py prompts chain-of-thought
python cli.py prompts system-prompt
```

## Architecture

### Key Patterns

1. **CLI Organization**: Typer subcommands group related examples (tools, stream, vision, prompts)
2. **Lazy Imports**: Example modules are imported only when their commands are invoked
3. **Client Injection**: `get_client()` validates API key before any example runs
4. **Rich Output**: All examples use Rich console for formatted, colorful terminal output
5. **Tool Execution**: Tool calling examples demonstrate the agentic loop pattern

### Module Responsibilities

- **cli.py**: Command definitions, API key validation, routing to examples
- **examples/*.py**: Self-contained demonstrations with console output
- **tools/*.py**: Tool schema definitions and mock execution functions

## Development Approach

This is a learning-focused project:
- Each example is self-contained and demonstrates one concept
- Code includes extensive comments explaining Claude API patterns
- Mock tools (weather, search) avoid external dependencies
- Examples progress from simple to complex within each category

## Dependencies

Core dependencies (from pyproject.toml):
- `anthropic>=0.40.0` - Official Claude SDK
- `typer>=0.12.0` - CLI framework
- `python-dotenv>=1.0.0` - Environment variables
- `rich>=13.7.0` - Terminal formatting
- `pillow>=10.0.0` - Image processing
