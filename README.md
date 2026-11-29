# TXON_01 — Local Text Summarizer

A beginner-friendly Python project for **TXON AI Engineer Internship, Level 01, Week 01, Task 01**.

The program accepts short articles typed in the terminal or read from a local `.txt` file. It uses a free Hugging Face model running on your Mac to generate a concise summary and three bullet-point takeaways.

## Why this project runs locally

The internship guide refers to a free Hugging Face API. The current hosted Hugging Face Inference Providers service required paid credits for this account. To keep the project fully free, this version downloads a public pretrained Hugging Face model once and runs it locally. No API key, paid plan, or payment details are required.

## Project structure

```text
TXON_01/
├── input/
│   └── sample_article.txt    # Example article
├── output/                   # Reserved for saved summaries
├── .gitignore                # Keeps generated files out of Git
├── README.md                 # Project instructions
├── requirements.txt          # Python packages
└── summarizer.py             # Main program
```

## What you will learn

- Reading text from the terminal or a local file
- Loading a pretrained Hugging Face model with the Transformers pipeline
- Generating a concise summary locally
- Formatting output as three clear takeaways
- Using Git commits to record project progress

## Requirements

- Python 3.10 or newer
- Internet access for the first model download (about 1.2 GB)
- About 3 GB of free disk space for the model and Python packages
- Visual Studio Code (recommended)

Later runs use the downloaded local model. The article text is processed on your Mac and is not sent to a paid API.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the program

```bash
python summarizer.py
```

Choose one input method:

1. Type or paste an article. Press Enter on an empty line to finish.
2. Read a file. Use the included example path:

   ```text
   input/sample_article.txt
   ```

The first run downloads `sshleifer/distilbart-cnn-12-6`, a pretrained Hugging Face summarization model. This may take several minutes. The program then prints a summary and exactly three takeaways in the terminal.

## GitHub submission

The project folder follows the requested name: **`TXON_01`**. Create a GitHub repository with the same name, then publish this local Git repository through VS Code. Do not upload `.venv/` or generated result files.

## LinkedIn walkthrough checklist

Show the article input, explain the `summarizer.py` flow, run the program, and show the summary with the three takeaways. Explain that the project uses a pretrained Hugging Face model locally because the hosted API required paid credits. Tag TXON as requested in the internship guide.
