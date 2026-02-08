"""
Prompt engineering examples demonstrating different techniques.

Shows four prompting approaches:
1. Zero-shot: Direct instruction without examples
2. Few-shot: Learning from examples
3. Chain-of-thought: Step-by-step reasoning
4. System prompts: Different personas and behaviors
"""

from anthropic import Anthropic
from rich.console import Console
from rich.panel import Panel
from rich.columns import Columns
from rich.markdown import Markdown


def demo_zero_shot(client: Anthropic, console: Console):
    """
    Demonstrate zero-shot prompting.

    Shows direct instruction without providing examples.
    """
    console.print("\n[bold magenta]═══ Zero-Shot Prompting Demo ═══[/bold magenta]\n")
    console.print("Direct instruction without examples.\n")

    task = "Convert this product description into a compelling tweet (max 280 chars):"
    product = """
    Our new wireless headphones feature active noise cancellation,
    40-hour battery life, and premium sound quality. Available in
    three colors: black, white, and blue. Price: $199.
    """

    prompt = f"{task}\n\n{product}"

    console.print("[bold]Prompt:[/bold]")
    console.print(Panel(prompt, border_style="cyan"))

    # Make API call
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )

    response_text = message.content[0].text
    console.print("\n[bold green]Claude's Response:[/bold green]")
    console.print(Panel(response_text, border_style="green"))


def demo_few_shot(client: Anthropic, console: Console):
    """
    Demonstrate few-shot prompting.

    Shows how providing examples helps Claude learn the desired format.
    """
    console.print("\n[bold magenta]═══ Few-Shot Prompting Demo ═══[/bold magenta]\n")
    console.print("Learning from examples to match a specific format.\n")

    prompt = """I need to classify product reviews as positive, negative, or neutral.
Here are some examples:

Review: "This product exceeded my expectations! Best purchase ever."
Classification: POSITIVE

Review: "It's okay, nothing special but does the job."
Classification: NEUTRAL

Review: "Terrible quality. Broke after two days. Don't waste your money."
Classification: NEGATIVE

Now classify this review:
Review: "Good value for money. Some minor issues but overall satisfied."
Classification:"""

    console.print("[bold]Prompt with Examples:[/bold]")
    console.print(Panel(prompt, border_style="cyan"))

    # Make API call
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )

    response_text = message.content[0].text
    console.print("\n[bold green]Claude's Response:[/bold green]")
    console.print(Panel(response_text, border_style="green"))

    console.print("\n[dim]Note: Few-shot examples help Claude understand the exact format and style you want.[/dim]")


def demo_chain_of_thought(client: Anthropic, console: Console):
    """
    Demonstrate chain-of-thought prompting.

    Shows how asking Claude to think step-by-step improves reasoning.
    """
    console.print("\n[bold magenta]═══ Chain-of-Thought Prompting Demo ═══[/bold magenta]\n")
    console.print("Comparing direct answering vs. step-by-step reasoning.\n")

    problem = """A store sells apples for $2 each. If you buy more than 10 apples,
you get a 20% discount on the total. How much would 15 apples cost?"""

    # Direct prompt
    direct_prompt = f"Solve this problem:\n\n{problem}"

    console.print("[bold cyan]Approach 1: Direct[/bold cyan]")
    console.print(Panel(direct_prompt, border_style="cyan"))

    message1 = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=512,
        messages=[{"role": "user", "content": direct_prompt}]
    )

    # Chain-of-thought prompt
    cot_prompt = f"""Solve this problem step by step. Show your reasoning.

{problem}

Let's think through this:"""

    console.print("\n[bold cyan]Approach 2: Chain-of-Thought[/bold cyan]")
    console.print(Panel(cot_prompt, border_style="cyan"))

    message2 = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=512,
        messages=[{"role": "user", "content": cot_prompt}]
    )

    # Display both responses side by side
    console.print("\n[bold]Comparison:[/bold]\n")

    response1 = Panel(
        Markdown(message1.content[0].text),
        title="Direct Response",
        border_style="yellow",
        width=50
    )

    response2 = Panel(
        Markdown(message2.content[0].text),
        title="Chain-of-Thought Response",
        border_style="green",
        width=50
    )

    console.print(Columns([response1, response2]))

    console.print("\n[dim]Note: Chain-of-thought prompting encourages detailed reasoning and often produces more accurate results.[/dim]")


def demo_system_prompts(client: Anthropic, console: Console):
    """
    Demonstrate different system prompts for different behaviors.

    Shows how system prompts can change Claude's persona and response style.
    """
    console.print("\n[bold magenta]═══ System Prompts Demo ═══[/bold magenta]\n")
    console.print("Same question with different system prompts creates different responses.\n")

    user_question = "Explain what an API is."

    system_prompts = {
        "Expert Developer": "You are an experienced software engineer explaining concepts to other developers. Use technical terminology and be precise.",
        "Teacher": "You are a patient teacher explaining concepts to beginners. Use simple language, analogies, and examples.",
        "Poet": "You are a creative poet who explains technical concepts through metaphors and poetic language.",
    }

    for persona, system_prompt in system_prompts.items():
        console.print(f"\n[bold cyan]Persona: {persona}[/bold cyan]")
        console.print(f"[dim]System: {system_prompt}[/dim]\n")

        # Make API call with system prompt
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=512,
            system=system_prompt,
            messages=[{"role": "user", "content": user_question}]
        )

        response_text = message.content[0].text
        console.print(Panel(
            Markdown(response_text),
            title=f"Response as {persona}",
            border_style="green"
        ))

    console.print("\n[dim]Note: System prompts are powerful for defining Claude's role, tone, and expertise level.[/dim]")


def demo_prompt_comparison(client: Anthropic, console: Console):
    """
    Bonus: Compare vague vs. specific prompts.

    Shows the importance of clear, specific instructions.
    """
    console.print("\n[bold magenta]═══ Vague vs. Specific Prompts ═══[/bold magenta]\n")

    # Vague prompt
    vague = "Write about dogs."

    # Specific prompt
    specific = """Write a 3-paragraph article about Golden Retrievers.
Include:
- Their temperament and personality
- Exercise and care requirements
- Why they make good family pets

Target audience: First-time dog owners
Tone: Friendly and informative"""

    console.print("[bold cyan]Vague Prompt:[/bold cyan]")
    console.print(Panel(vague, border_style="yellow"))

    message1 = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=512,
        messages=[{"role": "user", "content": vague}]
    )

    console.print("\n[bold green]Response to Vague Prompt:[/bold green]")
    console.print(Panel(Markdown(message1.content[0].text), border_style="yellow"))

    console.print("\n[bold cyan]Specific Prompt:[/bold cyan]")
    console.print(Panel(specific, border_style="green"))

    message2 = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=512,
        messages=[{"role": "user", "content": specific}]
    )

    console.print("\n[bold green]Response to Specific Prompt:[/bold green]")
    console.print(Panel(Markdown(message2.content[0].text), border_style="green"))

    console.print("\n[dim]Note: Specific prompts with clear requirements produce much better, more targeted results.[/dim]")
