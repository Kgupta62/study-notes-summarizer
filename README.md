# 📚 Smart Study Notes Summarizer

> Turn long notes, PDFs, and web articles into concise summaries and key points — powered by AI.

## Features

- **Multiple inputs** — summarize raw text, uploaded PDFs, or web article URLs
- **Key points extraction** — get a clean bullet-point breakdown alongside the summary
- **Adjustable length** — choose Short, Medium, or Detailed output
- **Long-document handling** — automatically chunks large documents to stay within token limits
- **Clean UI** — a simple, distraction-free Streamlit interface

## Tech Stack

Python · Streamlit · OpenAI API · PyMuPDF · BeautifulSoup

## Setup

1. Clone the repository:

   ```bash
   git clone <your-repo-url>
   cd study-notes-summarizer
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Configure your API key. Copy the example env file and add your key:

   ```bash
   cp .env.example .env
   ```

   Then open `.env` and set `OPENAI_API_KEY`. You can generate a key at [platform.openai.com](https://platform.openai.com/api-keys).

## Run

```bash
streamlit run app.py
```

## Usage

1. Choose your input type — paste text, upload a PDF, or enter an article URL.
2. Pick a summary length: Short, Medium, or Detailed.
3. Click summarize and get your concise summary plus key points.

## Demo

<!-- Add a screenshot or GIF here -->

*Tip: add a screenshot or short GIF of the app in action to showcase the interface.*

## How It Works

The app extracts text from the chosen source (PDF, raw text, or URL), then chunks it if it exceeds the model's token limit. Each chunk is summarized individually with `gpt-4o-mini`, the partial summaries are combined, and a final pass produces the polished summary and key points.

## Resume Bullet

> Built an AI-powered study notes summarizer using Python, Streamlit, and the OpenAI API to condense lengthy PDFs, articles, and notes into concise summaries and key points.
