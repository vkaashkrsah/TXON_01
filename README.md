# TXON_01 — Basic Prompting and Text Summarizer API

A professional beginner-friendly Python project for **TXON AI Engineer Internship, Level 01, Week 01, Task 01**.

The program accepts short articles typed in the terminal or read from a local `.txt` file. It sends the text to the OpenAI API, prints a concise summary with exactly three takeaway bullets, and saves a copy in the `output/` folder.

## Features

- Supports pasted text and `.txt` file input
- Uses a system prompt and a user prompt
- Generates one concise summary and exactly three bullet points
- Saves every generated result as a timestamped text file
- Keeps the API key private in `.env`, outside GitHub
- Shows clear errors for missing keys, invalid files, and API problems

## Project structure

```text
TXON_01/
├── input/
│   └── sample_article.txt    # Example article to summarize
├── output/                   # Saved summaries; excluded from Git
├── .env.example              # Safe API-key template
├── .gitignore                # Prevents secrets and generated files from being uploaded
├── README.md                 # Setup and usage instructions
├── requirements.txt          # Python packages
└── summarizer.py             # Main Python program
```

## Requirements

- Python 3.10 or newer
- An OpenAI Platform account with API credits
- An OpenAI API key
- Internet access

> A ChatGPT plan and OpenAI API credits are billed separately.

## Installation

Open a terminal in the project folder and run:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Add your API key

1. Copy the example file:

   ```bash
   cp .env.example .env
   ```

2. Open `.env` in VS Code.
3. Replace the placeholder with your private key:

   ```text
   OPENAI_API_KEY=sk_your_real_private_key
   ```

4. Save the file.

Never upload `.env`, paste the key into source code, or show it in your LinkedIn video. `.gitignore` prevents it from being added to Git.

## Run the program

```bash
python summarizer.py
```

Choose an input method:

1. Type or paste an article. Press Enter on an empty line to finish.
2. Use a text file. For the included example, enter:

   ```text
   input/sample_article.txt
   ```

The result appears in the terminal and is saved as `output/summary_YYYYMMDD_HHMMSS.txt`.

## Prompt structure

The program sends two kinds of instructions:

- **System prompt:** defines the AI's role and required output: one concise summary followed by exactly three bullets.
- **User prompt:** contains the article text and asks the AI to summarize it.

This makes the output predictable and easy to demonstrate for the internship.

## GitHub submission

Create a GitHub repository named **`TXON_01`**. Publish this project from VS Code after you have run it successfully. Do not upload `.env`, `.venv/`, or files inside `output/`.

## LinkedIn video checklist

1. Show the project folder and `summarizer.py`.
2. Explain the system prompt and user prompt.
3. Run the program with the sample article.
4. Show the generated summary and three takeaways.
5. Mention that results are also saved to `output/`.
6. Tag TXON in the post.
