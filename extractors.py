import io

import fitz
import requests
from bs4 import BeautifulSoup


def from_pdf(file_bytes):
    text = []
    with fitz.open(stream=file_bytes, filetype="pdf") as doc:
        for page in doc:
            text.append(page.get_text())
    result = "\n".join(text).strip()
    if not result:
        raise ValueError("Couldn't read any text from this PDF. It might be scanned images.")
    return result


def from_text(raw):
    result = (raw or "").strip()
    if not result:
        raise ValueError("The text box is empty.")
    return result


def from_url(url):
    url = (url or "").strip()
    if not url:
        raise ValueError("Please enter a URL.")
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    resp = requests.get(url, timeout=20, headers={"User-Agent": "Mozilla/5.0"})
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    paragraphs = [p.get_text(" ", strip=True) for p in soup.find_all("p")]
    result = "\n".join(p for p in paragraphs if p).strip()
    if not result:
        result = soup.get_text(" ", strip=True)
    if not result:
        raise ValueError("Couldn't extract readable text from that page.")
    return result
