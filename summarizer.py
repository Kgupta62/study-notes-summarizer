import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = "gpt-4o-mini"
CHUNK_CHARS = 12000

LENGTH_GUIDE = {
    "Short": "a 2-3 sentence summary and 3-5 key points",
    "Medium": "a one-paragraph summary and 5-8 key points",
    "Detailed": "a thorough multi-paragraph summary and 8-12 key points",
}


def _client():
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("OPENAI_API_KEY is not set. Add it to your .env file.")
    return OpenAI(api_key=key)


def _chunk(text):
    return [text[i:i + CHUNK_CHARS] for i in range(0, len(text), CHUNK_CHARS)]


def _ask(client, system, user):
    resp = client.chat.completions.create(
        model=MODEL,
        temperature=0.3,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    )
    return resp.choices[0].message.content.strip()


def summarize(text, length="Medium"):
    client = _client()
    guide = LENGTH_GUIDE.get(length, LENGTH_GUIDE["Medium"])

    chunks = _chunk(text)
    if len(chunks) > 1:
        partials = []
        for idx, chunk in enumerate(chunks, 1):
            partials.append(_ask(
                client,
                "You are a study assistant. Summarize the notes clearly and faithfully.",
                f"Summarize part {idx} of {len(chunks)} of these notes:\n\n{chunk}",
            ))
        text = "\n\n".join(partials)

    system = (
        "You are a study assistant that turns notes into clear revision material. "
        "Be accurate, use plain language, and never invent facts."
    )
    user = (
        f"From the study material below, produce {guide}.\n\n"
        "Format your answer in Markdown as:\n"
        "## Summary\n<the summary>\n\n## Key Points\n- point\n- point\n\n"
        f"Study material:\n\n{text}"
    )
    return _ask(client, system, user)
