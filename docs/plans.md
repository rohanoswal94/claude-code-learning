
# Implementation Plan: Claude API Learning Project

## Context

Building a Python CLI learning project to demonstrate Claude API capabilities through practical, hands-on examples. The user is an intermediate Python developer who wants to learn tool/function calling, vision capabilities, streaming responses, and prompt engineering. They don't have an API key yet and need setup guidance.

This is a new, empty repository - we're starting from scratch to create a well-structured learning resource.

## Project Overview

**Name**: Claude API Learning Examples
**Type**: Python CLI application with demonstration examples
**Target**: Intermediate Python developers learning Claude API

## Architecture

### Project Structure
```
claude-code-learning/
├── pyproject.toml              # Modern Python project configuration
├── README.md                   # Setup guide and learning path
├── .env.example                # API key template
├── .gitignore                  # Protect secrets
├── cli.py                      # Main CLI entry point (Typer)
│
├── examples/                   # Core example modules
│   ├── __init__.py
│   ├── tool_calling.py         # Tool/function calling demos
│   ├── vision.py               # Image analysis demos
│   ├── streaming.py            # Streaming response demos
│   └── prompts.py              # Prompt engineering demos
│
├── tools/                      # Tool definitions for tool_calling
│   ├── __init__.py
│   ├── weather.py              # Mock weather tool
│   ├── calculator.py           # Math operations
│   └── web_search.py           # Mock search tool
│
└── assets/                     # Sample images for vision examples
    ├── sample_image.jpg
    └── chart_example.png
```

### Technology Stack
- **anthropic** (>=0.40.0) - Official Claude SDK
- **typer** (>=0.12.0) - Modern CLI framework with type hints
- **python-dotenv** (>=1.0.0) - Environment variable management
- **rich** (>=13.7.0) - Beautiful terminal output
- **pillow** (>=10.0.0) - Image handling

### Design Principles
1. **One concept per file** - Each example module focuses on a single capability
2. **Progressive complexity** - Examples go from simple to advanced within each category
3. **Self-contained demos** - Each CLI command runs independently
4. **Learning-first** - Clear docstrings, comments, and output messages

## Implementation Plan

### Phase 1: Foundation Setup
**Files to create:**
- `pyproject.toml` - Project metadata and dependencies
- `.env.example` - Template showing `ANTHROPIC_API_KEY=sk-ant-xxxxx`
- `.gitignore` - Protect `.env`, `__pycache__`, `.venv`
- `cli.py` - Basic Typer app skeleton with subcommand groups

**Key decisions:**
- Use pyproject.toml (modern) over setup.py
- Environment-based API key (never hardcode)
- Typer CLI for automatic help generation

### Phase 2: Tool Calling Examples
**Files to create:**
- `tools/calculator.py` - Simple add/multiply/divide functions
- `tools/weather.py` - Mock weather lookup (returns fake data)
- `tools/web_search.py` - Mock search results
- `examples/tool_calling.py` - Three demonstrations:
  - `demo_simple()` - Single tool call
  - `demo_chain()` - Multiple sequential calls
  - `demo_agentic()` - Complex multi-tool orchestration

**CLI commands:**
```bash
python cli.py tools simple
python cli.py tools chain
python cli.py tools agentic
```

**Implementation approach:**
- Define tools using Anthropic's tool schema format
- Show how Claude decides which tool to call
- Display tool calls and results with rich formatting
- Demonstrate conversation flow with tool results

### Phase 3: Streaming Examples
**Files to create:**
- `examples/streaming.py` - Three demonstrations:
  - `demo_basic()` - Simple streaming with token printing
  - `demo_partial()` - Process partial messages (e.g., incomplete code blocks)
  - `demo_interactive()` - Multi-turn conversation with streaming

**CLI commands:**
```bash
python cli.py stream basic
python cli.py stream partial
python cli.py stream interactive
```

**Implementation approach:**
- Use `client.messages.stream()` context manager
- Handle different event types (text, content_block_start, etc.)
- Show rich output with live updating (progress, partial text)
- Demonstrate conversation history management

### Phase 4: Vision Examples
**Files to create:**
- `assets/sample_image.jpg` - General photo for description
- `assets/chart_example.png` - Chart/diagram for data extraction
- `examples/vision.py` - Three demonstrations:
  - `demo_describe(image_path)` - Basic image description
  - `demo_compare(image1, image2)` - Compare two images
  - `demo_extract_text(image_path)` - OCR/data extraction

**CLI commands:**
```bash
python cli.py vision describe assets/sample_image.jpg
python cli.py vision compare assets/image1.jpg assets/image2.jpg
python cli.py vision extract-text assets/chart_example.png
```

**Implementation approach:**
- Use Pillow to load and encode images as base64
- Construct multi-modal messages with image content
- Show different prompting strategies for vision tasks
- Handle multiple images in single message

### Phase 5: Prompt Engineering Examples
**Files to create:**
- `examples/prompts.py` - Four demonstrations:
  - `demo_zero_shot()` - Direct instruction, no examples
  - `demo_few_shot()` - Learning from 2-3 examples
  - `demo_chain_of_thought()` - Step-by-step reasoning
  - `demo_system_prompts()` - Different personas/behaviors

**CLI commands:**
```bash
python cli.py prompts zero-shot
python cli.py prompts few-shot
python cli.py prompts chain-of-thought
python cli.py prompts system-prompt
```

**Implementation approach:**
- Show same task with different prompting techniques
- Compare outputs side-by-side
- Demonstrate system prompt vs user message
- Include explanations of why each technique works

### Phase 6: Documentation
**Files to create/update:**
- `README.md` - Comprehensive guide with:
  - Quick start (API key setup)
  - Installation instructions
  - Usage examples for each command
  - Project structure explanation
  - Suggested learning path
  - Links to official documentation

**Update:**
- `CLAUDE.md` - Replace placeholder with:
  - Build commands: `pip install -e .`
  - Run commands: `python cli.py [category] [example]`
  - Test commands: `pytest tests/` (if tests added)
  - Project architecture overview
  - Key patterns and conventions

## Critical Files

1. **cli.py** - Main entry point; defines all CLI commands and routes to example functions
2. **examples/tool_calling.py** - Most complex feature; shows Claude's function calling capabilities
3. **examples/streaming.py** - Real-time output handling; requires understanding event processing
4. **pyproject.toml** - Defines all dependencies and project metadata
5. **README.md** - User-facing documentation; critical for first-time setup

## API Key Configuration

**Setup instructions for README:**
```markdown
## Setup

1. **Get API Key**
   - Visit https://console.anthropic.com/
   - Create account or sign in
   - Go to API Keys section
   - Create new key

2. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your key:
   # ANTHROPIC_API_KEY=sk-ant-xxxxx
   ```

3. **Install Dependencies**
   ```bash
   pip install -e .
   # or
   pip install -r requirements.txt
   ```

4. **Run Examples**
   ```bash
   python cli.py --help
   python cli.py tools simple
   ```
```

**Code implementation:**
```python
# cli.py
import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

def get_client():
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        console.print("[red]Error: ANTHROPIC_API_KEY not found[/red]")
        console.print("Please set it in .env file or environment variable")
        raise typer.Exit(1)
    return Anthropic(api_key=api_key)
```

## Verification Steps

After implementation, verify each feature works:

### 1. Tool Calling
```bash
python cli.py tools simple
# Expected: Claude calls weather tool, displays result
# Verify: Tool call appears, result is processed, natural response generated

python cli.py tools chain
# Expected: Multiple tool calls in sequence
# Verify: Each tool call shown, results aggregated

python cli.py tools agentic
# Expected: Complex orchestration (weather + calculator)
# Verify: Claude autonomously decides tool order
```

### 2. Streaming
```bash
python cli.py stream basic
# Expected: Tokens appear one by one in real-time
# Verify: Not all at once, smooth streaming output

python cli.py stream interactive
# Expected: Multi-turn conversation with streaming
# Verify: Can ask follow-up questions, history maintained
```

### 3. Vision
```bash
python cli.py vision describe assets/sample_image.jpg
# Expected: Detailed description of image content
# Verify: Accurate description, understands context

python cli.py vision extract-text assets/chart_example.png
# Expected: Extracted text/data from image
# Verify: OCR works, structured data extracted
```

### 4. Prompt Engineering
```bash
python cli.py prompts zero-shot
python cli.py prompts few-shot
python cli.py prompts chain-of-thought
# Expected: Different outputs for same task with different techniques
# Verify: Output quality improves with better prompting
```

### 5. General
```bash
python cli.py --help
# Expected: Clean help text with all commands listed
# Verify: Subcommands organized, descriptions clear

# Test without API key
mv .env .env.backup
python cli.py tools simple
# Expected: Clear error message about missing API key
# Verify: Helpful error, instructions provided
mv .env.backup .env
```

## Success Criteria

✅ All CLI commands run successfully
✅ Each example demonstrates its concept clearly
✅ Rich output makes examples engaging and readable
✅ README provides complete setup instructions
✅ Code includes helpful comments and docstrings
✅ Project structure is easy to navigate
✅ User can modify examples to experiment
