"""Free local text summarizer for TXON AI Engineer Internship Task 01."""

import re
from pathlib import Path

from transformers import pipeline


MODEL_ID = "sshleifer/distilbart-cnn-12-6"
MAX_INPUT_CHARACTERS = 12_000


def read_text_file(file_path: str) -> str:
    """Read article text from a UTF-8 .txt file."""
    path = Path(file_path.strip())
    if not str(path):
        raise ValueError("Please provide a file path.")
    if path.suffix.lower() != ".txt":
        raise ValueError("Please choose a .txt file.")
    try:
        article = path.read_text(encoding="utf-8").strip()
    except FileNotFoundError as error:
        raise ValueError(f"File not found: {path}") from error
    except OSError as error:
        raise ValueError(f"Could not read the file: {error}") from error
    return validate_article(article)


def validate_article(article: str) -> str:
    """Make sure the submitted article contains enough text to summarize."""
    clean_article = article.strip()
    if len(clean_article) < 40:
        raise ValueError("Please provide at least 40 characters of article text.")
    if len(clean_article) > MAX_INPUT_CHARACTERS:
        raise ValueError(
            f"Please provide at most {MAX_INPUT_CHARACTERS:,} characters at one time."
        )
    return clean_article


def get_article_text() -> str:
    """Ask the user to type text or provide a local .txt file."""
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


def load_summarizer():
    """Load the free Hugging Face model onto this Mac."""
    print("Loading the local Hugging Face model. This can take a moment...")
    return pipeline("summarization", model=MODEL_ID)


def summarize_text(article: str) -> str:
    """Generate a concise local summary using a pretrained Hugging Face model."""
    summarizer = load_summarizer()
    result = summarizer(
        article,
        max_length=120,
        min_length=30,
        do_sample=False,
        truncation=True,
    )
    return result[0]["summary_text"].strip()


def create_takeaways(summary: str, article: str) -> list[str]:
    """Create three readable takeaways from the summary and source text."""
    candidates = re.split(r"(?<=[.!?])\s+", f"{summary} {article}")
    takeaways: list[str] = []
    seen: set[str] = set()
    for sentence in candidates:
        clean_sentence = sentence.strip()
        key = clean_sentence.casefold()
        if len(clean_sentence) >= 20 and key not in seen:
            takeaways.append(clean_sentence)
            seen.add(key)
        if len(takeaways) == 3:
            break
    while len(takeaways) < 3:
        takeaways.append("Review the article for more detail.")
    return takeaways


def format_result(summary: str, takeaways: list[str]) -> str:
    """Present the result in the required summary-and-three-bullets format."""
    bullets = "\n".join(f"- {item}" for item in takeaways)
    return f"SUMMARY\n{summary}\n\nKEY TAKEAWAYS\n{bullets}"


def main() -> None:
    """Get article text, generate its summary, and print the result."""
    try:
        article = get_article_text()
        print("\nGenerating local summary. Please wait...\n")
        summary = summarize_text(article)
        print(format_result(summary, create_takeaways(summary, article)))
    except (OSError, RuntimeError, ValueError) as error:
        print(f"Error: {error}")
    except Exception as error:
        print("The local Hugging Face model could not be loaded or run.")
        print(f"Details: {error}")


if __name__ == "__main__":
    main()
