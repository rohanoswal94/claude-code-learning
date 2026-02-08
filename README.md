# Claude API Learning Examples

A hands-on Python CLI project for learning Claude API capabilities through practical, interactive examples. Perfect for intermediate Python developers who want to explore tool calling, vision capabilities, streaming responses, and prompt engineering.

## 🌟 Features

This project demonstrates:

- **🔧 Tool/Function Calling** - How Claude can use external tools and APIs
- **👁️ Vision** - Image analysis and multi-modal interactions
- **⚡ Streaming** - Real-time response generation
- **📝 Prompt Engineering** - Techniques for better AI interactions

## 🚀 Quick Start

### 1. Get Your API Key

1. Visit [https://console.anthropic.com/](https://console.anthropic.com/)
2. Create an account or sign in
3. Navigate to **API Keys** section
4. Click **Create Key** and copy your new API key

### 2. Clone and Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd claude-code-learning

# Create virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -e .
```

### 3. Configure API Key

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your API key
# ANTHROPIC_API_KEY=sk-ant-xxxxx
```

### 4. Run Your First Example

```bash
python cli.py tools simple
```

## 📚 Learning Path

### Start Here: Tool Calling

Learn how Claude can use external tools and functions.

```bash
# Simple single tool call
python cli.py tools simple

# Multiple sequential tool calls
python cli.py tools chain

# Complex autonomous orchestration
python cli.py tools agentic
```

**What you'll learn:**
- Defining tool schemas
- How Claude decides which tool to use
- Processing tool results
- Building agentic workflows

### Next: Streaming Responses

See how to handle real-time token generation.

```bash
# Basic streaming output
python cli.py stream basic

# Process partial content
python cli.py stream partial

# Multi-turn conversations
python cli.py stream interactive
```

**What you'll learn:**
- Setting up streaming contexts
- Handling different event types
- Managing conversation history
- Real-time UI updates

### Then: Vision Capabilities

Explore Claude's image understanding abilities.

```bash
# Describe an image
python cli.py vision describe assets/sample_image.jpg

# Compare two images
python cli.py vision compare assets/image1.jpg assets/image2.jpg

# Extract text from images (OCR)
python cli.py vision extract-text assets/chart_example.png
```

**What you'll learn:**
- Encoding images for API calls
- Multi-modal message construction
- Different vision prompting strategies
- Practical OCR and data extraction

**Note:** You'll need to provide your own images or create sample ones. Any JPG/PNG will work!

### Finally: Prompt Engineering

Master the art of effective prompting.

```bash
# Zero-shot prompting
python cli.py prompts zero-shot

# Few-shot learning
python cli.py prompts few-shot

# Chain-of-thought reasoning
python cli.py prompts chain-of-thought

# System prompt variations
python cli.py prompts system-prompt
```

**What you'll learn:**
- When to use different prompting techniques
- How examples improve outputs
- Encouraging step-by-step reasoning
- Using system prompts for behavior control

## 📁 Project Structure

```
claude-code-learning/
├── cli.py                    # Main CLI entry point
├── pyproject.toml            # Project configuration & dependencies
├── .env.example              # API key template
├── .gitignore               # Git ignore rules
│
├── examples/                 # Example demonstrations
│   ├── tool_calling.py      # Tool/function calling examples
│   ├── streaming.py         # Streaming response examples
│   ├── vision.py            # Image analysis examples
│   └── prompts.py           # Prompt engineering examples
│
├── tools/                    # Tool definitions for function calling
│   ├── calculator.py        # Math operations
│   ├── weather.py           # Mock weather API
│   └── web_search.py        # Mock search tool
│
└── assets/                   # Sample images (add your own)
    └── (place your test images here)
```

## 🛠️ Commands Reference

### General

```bash
# Show all available commands
python cli.py --help

# Show subcommand help
python cli.py tools --help
python cli.py stream --help
python cli.py vision --help
python cli.py prompts --help
```

### Tool Calling

```bash
python cli.py tools simple      # Single tool call
python cli.py tools chain       # Sequential tools
python cli.py tools agentic     # Autonomous orchestration
```

### Streaming

```bash
python cli.py stream basic      # Token-by-token output
python cli.py stream partial    # Partial content processing
python cli.py stream interactive # Multi-turn conversation
```

### Vision

```bash
python cli.py vision describe <image_path>
python cli.py vision compare <image1> <image2>
python cli.py vision extract-text <image_path>
```

### Prompt Engineering

```bash
python cli.py prompts zero-shot         # Direct instruction
python cli.py prompts few-shot          # Learning from examples
python cli.py prompts chain-of-thought  # Step-by-step reasoning
python cli.py prompts system-prompt     # Persona variations
```

## 🎓 Key Concepts

### Tool Calling

Claude can use external tools/functions when provided with their schemas. The tool calling examples show:
- **Simple**: One tool, one purpose
- **Chain**: Multiple tools in sequence
- **Agentic**: Claude autonomously decides what tools to use and when

### Streaming

Instead of waiting for the complete response, you can receive tokens as they're generated:
- Better user experience with progressive output
- Ability to process partial responses
- Real-time feedback for long-running operations

### Vision

Claude can analyze images and answer questions about them:
- Supports JPG, PNG, GIF, and WebP formats
- Can handle multiple images in one request
- Useful for OCR, chart analysis, and visual Q&A

### Prompt Engineering

The way you phrase your request dramatically affects the response:
- **Zero-shot**: Direct instruction (good for simple tasks)
- **Few-shot**: Provide examples (helps with format/style)
- **Chain-of-thought**: Ask for reasoning (improves accuracy)
- **System prompts**: Define persona/expertise (controls tone)

## 💡 Experimentation Ideas

Once you understand the basics, try:

1. **Add new tools** - Create a tool for file operations, database queries, or external APIs
2. **Combine capabilities** - Use vision + tool calling (e.g., analyze chart → store data)
3. **Build a chat bot** - Use streaming + history for an interactive experience
4. **Custom prompts** - Experiment with your own prompting strategies
5. **Real integrations** - Replace mock tools with actual API calls

## 📖 Additional Resources

- **Official Docs**: [docs.anthropic.com](https://docs.anthropic.com)
- **API Reference**: [docs.anthropic.com/reference](https://docs.anthropic.com/en/api)
- **Prompt Library**: [docs.anthropic.com/prompt-library](https://docs.anthropic.com/en/prompt-library)
- **Community**: [Anthropic Discord](https://anthropic.com/discord)

## 🐛 Troubleshooting

### "ANTHROPIC_API_KEY not found"

Make sure you:
1. Created a `.env` file (not `.env.example`)
2. Added your actual API key to `.env`
3. Are running commands from the project root directory

### "Image not found"

- Provide absolute paths or run from project root
- Check that the image file exists
- Supported formats: JPG, PNG, GIF, WebP

### Import errors

```bash
# Reinstall dependencies
pip install -e .

# Or install directly
pip install anthropic typer python-dotenv rich pillow
```

## 🤝 Contributing

This is a learning project! Feel free to:
- Add new examples
- Improve existing code
- Fix bugs or typos
- Share your experiments

## 📄 License

This project is for educational purposes. Feel free to use and modify as needed.

## 🎯 Next Steps

1. ✅ Run through all examples in order
2. ✅ Read the code to understand implementation
3. ✅ Modify examples to experiment
4. ✅ Build your own project using these patterns

Happy learning! 🚀
