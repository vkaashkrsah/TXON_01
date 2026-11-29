"""Starter setup check for the TXON_01 text summarizer."""

import os

from dotenv import load_dotenv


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


def main() -> None:
    """Check that the private Hugging Face token can be loaded."""
    try:
        get_huggingface_token()
        print("Setup complete: Hugging Face token loaded securely.")
    except ValueError as error:
        print(f"Setup error: {error}")


if __name__ == "__main__":
    main()
