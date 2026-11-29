# TXON_01 — Text Summarizer

A beginner-friendly Python project for **TXON AI Engineer Internship, Level 01, Week 01, Task 01**.

The finished program will accept text typed in the terminal or read from a local `.txt` file. It will use a Hugging Face Inference API model to create a concise summary and exactly three takeaway bullets, then display or save the result.

## Project status

We are building this project one part at a time. The first commit contains the project setup only; the Python summarizer and API connection will be added in later steps.

## Current step: secure token check

`summarizer.py` currently loads `HF_TOKEN` from the local `.env` file and checks
that it looks like a Hugging Face token. It never prints the token. Run this
setup check with:

```bash
python summarizer.py
```

Expected result:

```text
Setup complete: Hugging Face token loaded securely.
```

## Prompt design

The program uses two messages when it calls the model:

- **System prompt:** permanent instructions that define the AI's role and force
  the result into one short summary plus exactly three takeaways.
- **User prompt:** the article supplied by the user, introduced with the clear
  request to summarize it.

The model is called through the Hugging Face `InferenceClient`. Free Hugging
Face accounts receive limited monthly inference credits; requests may stop
working when those credits are used. Check the Hugging Face account billing
page if that happens.

## Use the program

Run the script from the project folder:

```bash
python summarizer.py
```

Then choose one input method:

1. Type or paste an article into the terminal. Press Enter on an empty line to
   tell the program that the article is complete.
2. Enter the path to a local `.txt` file. For the included example, use:

   ```text
   input/sample_article.txt
   ```

The program prints the generated summary and three takeaways in the terminal.

## Planned project files

```text
TXON_01/
├── input/              # Example text files to summarize
├── output/             # Saved summaries (created when the program runs)
├── .env.example        # Safe example of the API-key setting
├── .gitignore          # Prevents secrets and generated files from being uploaded
├── README.md           # Setup and usage guide
└── requirements.txt    # Python packages used by the project
```

## What you will learn

- How a Python script reads text from the terminal or a file
- How system and user prompts guide an AI model
- How to call a Hugging Face Inference API from Python
- How to keep an API token private with an environment variable
- How to save a result in a text file

## Requirements

- Python 3.10 or newer
- A Hugging Face account and an API token with permission to call inference providers
- Visual Studio Code (recommended)
- Internet access when generating a summary

The API token is private. It must be stored in a local `.env` file, which is excluded from Git. Never paste the real token into Python code, README files, screenshots, or a public GitHub repository.

## Setup and run

These commands will become usable after the Python script is added in a later part.

1. Open this folder in Visual Studio Code.
2. Create and activate a virtual environment.
3. Install the packages listed in `requirements.txt`.
4. Copy `.env.example` to `.env` and add your Hugging Face token there.
5. Run the program and choose whether to enter text or use a `.txt` file.

Detailed, beginner-friendly instructions will be added as each part is completed.

## GitHub submission

The repository folder follows the requested naming convention: **`TXON_01`**. When you are ready, create a GitHub repository named `TXON_01`, then connect this local Git repository to it from VS Code. Do not upload your `.env` file or reveal your token in a LinkedIn demonstration.

## Internship showcase checklist

After the program works, record a short walkthrough showing the input, prompt idea, code flow, and generated summary. Tag TXON in your LinkedIn post, as requested by the internship guide.
