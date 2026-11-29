"""Starter setup check for the TXON_01 text summarizer."""

import os

from huggingface_hub import InferenceClient
from dotenv import load_dotenv


MODEL_ID = "deepseek-ai/DeepSeek-V4.1-Flash"
SYSTEM_PROMPT = """You are a precise text summarizer.
Summarize the user's article in clear, simple language.
Return exactly this format:
Summary: <two concise sentences>
Takeaways:
- <first takeaway>
- <second takeaway>
- <third takeaway>
Do not add headings or extra bullets beyond this format."""


def get_huggingface_token() -> str:
    """Load and validate the Hugging Face token from the local .env file."""
    load_dotenv()
    token = os.getenv("HF_TOKEN")

    if not token or token == "hf_replace_this_with_your_private_token":
        raise ValueError(
            "HF_TOKEN was not found. Add your Hugging Face token to the .env file."
        )

    if not token.startswith("hf_"):
        raise ValueError("HF_TOKEN must start with 'hf_'. Check your .env file.")

    return token


def summarize_text(article: str, token: str) -> str:
    """Ask a Hugging Face hosted model for a summary and three takeaways."""
    client = InferenceClient(model=MODEL_ID, api_key=token, timeout=60)
    response = client.chat_completion(
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Summarize this article:\n\n{article}",
            },
        ],
        max_tokens=220,
        temperature=0.2,
    )

    summary = response.choices[0].message.content
    if not summary:
        raise RuntimeError("The AI model returned an empty response.")

    return summary.strip()


def read_text_file(file_path: str) -> str:
    """Read article text from a UTF-8 .txt file."""
    path = file_path.strip()
    if not path:
        raise ValueError("Please provide a file path.")
    if not path.lower().endswith(".txt"):
        raise ValueError("Please choose a .txt file.")

    try:
        with open(path, "r", encoding="utf-8") as file:
            article = file.read().strip()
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
        file_path = input("Enter the .txt file path: ")
        return read_text_file(file_path)

    raise ValueError("Choose 1 for typed text or 2 for a .txt file.")


def main() -> None:
    """Get article text, generate its summary, and print the result."""
    try:
        token = get_huggingface_token()
        article = get_article_text()
        print("\nGenerating summary. Please wait...\n")
        result = summarize_text(article, token)
        print(result)
    except (ValueError, RuntimeError) as error:
        print(f"Error: {error}")
    except Exception as error:
        print("The Hugging Face request could not be completed.")
        print(f"Details: {error}")


if __name__ == "__main__":
    main()
