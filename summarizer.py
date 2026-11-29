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


def main() -> None:
    """Check that the private Hugging Face token can be loaded."""
    try:
        get_huggingface_token()
        print("Setup complete: Hugging Face token loaded securely.")
    except ValueError as error:
        print(f"Setup error: {error}")


if __name__ == "__main__":
    main()
