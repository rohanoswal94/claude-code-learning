"""
Vision and image analysis examples demonstrating Claude's visual capabilities.

Shows three types of vision tasks:
1. Describe: Basic image description
2. Compare: Comparing two images
3. Extract text: OCR and data extraction
"""

import base64
import os
from pathlib import Path
from anthropic import Anthropic
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown


def load_image_as_base64(image_path: str) -> tuple[str, str]:
    """
    Load an image file and convert it to base64.

    Args:
        image_path: Path to the image file

    Returns:
        Tuple of (base64_data, media_type)

    Raises:
        FileNotFoundError: If image doesn't exist
    """
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    # Determine media type from extension
    ext = Path(image_path).suffix.lower()
    media_types = {
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".gif": "image/gif",
        ".webp": "image/webp"
    }
    media_type = media_types.get(ext, "image/jpeg")

    # Read and encode image
    with open(image_path, "rb") as f:
        image_data = base64.standard_b64encode(f.read()).decode("utf-8")

    return image_data, media_type


def demo_describe(client: Anthropic, console: Console, image_path: str):
    """
    Demonstrate basic image description.

    Shows how to send an image to Claude and get a detailed description.
    """
    console.print("\n[bold magenta]═══ Image Description Demo ═══[/bold magenta]\n")

    try:
        # Load image
        image_data, media_type = load_image_as_base64(image_path)
        console.print(f"[green]✓[/green] Loaded image: {image_path}")
        console.print(f"[dim]Media type: {media_type}[/dim]\n")

        # Create message with image
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image",
                            "source": {
                                "type": "base64",
                                "media_type": media_type,
                                "data": image_data,
                            },
                        },
                        {
                            "type": "text",
                            "text": "Please provide a detailed description of this image. What do you see?"
                        }
                    ],
                }
            ],
        )

        # Display response
        response_text = message.content[0].text
        console.print(Panel(
            Markdown(response_text),
            title="[bold green]Claude's Description[/bold green]",
            border_style="green"
        ))

    except FileNotFoundError as e:
        console.print(f"[red]Error:[/red] {e}")
        console.print("[yellow]Tip:[/yellow] Make sure to run this from the project root directory")
        console.print("[yellow]     or provide an absolute path to the image.[/yellow]")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")


def demo_compare(client: Anthropic, console: Console, image1_path: str, image2_path: str):
    """
    Demonstrate comparing two images.

    Shows how to send multiple images and ask Claude to compare them.
    """
    console.print("\n[bold magenta]═══ Image Comparison Demo ═══[/bold magenta]\n")

    try:
        # Load both images
        image1_data, media_type1 = load_image_as_base64(image1_path)
        image2_data, media_type2 = load_image_as_base64(image2_path)

        console.print(f"[green]✓[/green] Loaded image 1: {image1_path}")
        console.print(f"[green]✓[/green] Loaded image 2: {image2_path}\n")

        # Create message with both images
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "I'm going to show you two images. Please compare them and describe:"
                        },
                        {
                            "type": "text",
                            "text": "1. What's similar between them?\n2. What's different?\n3. Any notable observations?"
                        },
                        {
                            "type": "text",
                            "text": "\n**Image 1:**"
                        },
                        {
                            "type": "image",
                            "source": {
                                "type": "base64",
                                "media_type": media_type1,
                                "data": image1_data,
                            },
                        },
                        {
                            "type": "text",
                            "text": "\n**Image 2:**"
                        },
                        {
                            "type": "image",
                            "source": {
                                "type": "base64",
                                "media_type": media_type2,
                                "data": image2_data,
                            },
                        },
                    ],
                }
            ],
        )

        # Display response
        response_text = message.content[0].text
        console.print(Panel(
            Markdown(response_text),
            title="[bold green]Claude's Comparison[/bold green]",
            border_style="green"
        ))

    except FileNotFoundError as e:
        console.print(f"[red]Error:[/red] {e}")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")


def demo_extract_text(client: Anthropic, console: Console, image_path: str):
    """
    Demonstrate text and data extraction from images.

    Shows how to extract text, numbers, or structured data from images (OCR).
    """
    console.print("\n[bold magenta]═══ Text Extraction Demo ═══[/bold magenta]\n")

    try:
        # Load image
        image_data, media_type = load_image_as_base64(image_path)
        console.print(f"[green]✓[/green] Loaded image: {image_path}\n")

        # Create message requesting text extraction
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image",
                            "source": {
                                "type": "base64",
                                "media_type": media_type,
                                "data": image_data,
                            },
                        },
                        {
                            "type": "text",
                            "text": "Please extract all text, numbers, and data from this image. "
                                   "If it's a chart or diagram, extract the data points. "
                                   "If it's a document, extract the text content. "
                                   "Present the extracted information in a clear, structured format."
                        }
                    ],
                }
            ],
        )

        # Display response
        response_text = message.content[0].text
        console.print(Panel(
            Markdown(response_text),
            title="[bold green]Extracted Content[/bold green]",
            border_style="green"
        ))

    except FileNotFoundError as e:
        console.print(f"[red]Error:[/red] {e}")
        console.print("\n[yellow]Tip:[/yellow] Try creating a sample image with text:")
        console.print("  - Take a screenshot of some text")
        console.print("  - Create a simple chart or diagram")
        console.print("  - Use any image with visible text")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
