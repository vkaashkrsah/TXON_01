"""Summarize text with the OpenAI API for TXON Internship Task 01."""

import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


MODEL = "gpt-4.1-mini"
MINIMUM_ARTICLE_CHARACTERS = 40
MAXIMUM_ARTICLE_CHARACTERS = 20_000
OUTPUT_DIRECTORY = Path("output")

SYSTEM_PROMPT = """You are a precise text summarizer for beginner learners.
Read the article supplied by the user and return exactly this plain-text format:

SUMMARY
<one concise paragraph of no more than two sentences>

KEY TAKEAWAYS
- <first clear takeaway>
- <second clear takeaway>
- <third clear takeaway>

Use simple language. Include exactly three bullet points. Do not add any other
headings, notes, introductions, or conclusions."""


def get_openai_client() -> OpenAI:
    """Load the private API key from .env and create an OpenAI client."""
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key or api_key == "sk_replace_this_with_your_private_key":
        raise ValueError(
            "OPENAI_API_KEY is missing. Add your private key to the .env file."
        )
    if not api_key.startswith("sk-"):
        raise ValueError("OPENAI_API_KEY should start with 'sk-'. Check your .env file.")

    return OpenAI(api_key=api_key)


def validate_article(article: str) -> str:
    """Check that the article is suitable for the beginner project."""
    clean_article = article.strip()
    if len(clean_article) < MINIMUM_ARTICLE_CHARACTERS:
        raise ValueError(
            f"Please provide at least {MINIMUM_ARTICLE_CHARACTERS} characters of text."
        )
    if len(clean_article) > MAXIMUM_ARTICLE_CHARACTERS:
        raise ValueError(
            f"Please provide at most {MAXIMUM_ARTICLE_CHARACTERS:,} characters at one time."
        )
    return clean_article


def read_text_file(file_path: str) -> str:
    """Read UTF-8 article text from a local .txt file."""
    path = Path(file_path.strip())
    if path.suffix.lower() != ".txt":
        raise ValueError("Please select a .txt file.")
    try:
        return validate_article(path.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise ValueError(f"File not found: {path}") from error
    except OSError as error:
        raise ValueError(f"Could not read the file: {error}") from error


def get_article_text() -> str:
    """Let the user choose typed text or a .txt file as input."""
    print("\nChoose an input method:")
    print("1. Type or paste article text")
    print("2. Read an article from a .txt file")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        print("Paste or type your article. Press Enter on an empty line when finished.")
        lines: list[str] = []
        while True:
            line = input()
            if not line:
                break
            lines.append(line)
        return validate_article("\n".join(lines))

    if choice == "2":
        return read_text_file(input("Enter the .txt file path: "))

    raise ValueError("Choose 1 for typed text or 2 for a .txt file.")


def summarize_text(client: OpenAI, article: str) -> str:
    """Send the article and the prompt to the OpenAI Responses API."""
    response = client.responses.create(
        model=MODEL,
        instructions=SYSTEM_PROMPT,
        input=f"Summarize this article:\n\n{article}",
        max_output_tokens=260,
    )
    result = response.output_text.strip()
    if not result:
        raise RuntimeError("The AI returned an empty response. Please try again.")
    return result


def save_result(result: str) -> Path:
    """Save the generated summary to a dated text file in output/."""
    OUTPUT_DIRECTORY.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = OUTPUT_DIRECTORY / f"summary_{timestamp}.txt"
    output_path.write_text(result + "\n", encoding="utf-8")
    return output_path


def main() -> None:
    """Run the complete text-summary workflow."""
    try:
        client = get_openai_client()
        article = get_article_text()
        print("\nGenerating summary. Please wait...\n")
        result = summarize_text(client, article)
        saved_file = save_result(result)
        print(result)
        print(f"\nSaved a copy to: {saved_file}")
    except ValueError as error:
        print(f"Input or setup error: {error}")
    except RuntimeError as error:
        print(f"AI response error: {error}")
    except Exception as error:
        print("The OpenAI request could not be completed.")
        print(f"Details: {error}")


if __name__ == "__main__":
    main()
