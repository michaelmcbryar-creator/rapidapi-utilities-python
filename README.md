# Lightweight Python APIs (RapidAPI Collection)

A collection of fast, developer-ready REST APIs for AI/RAG pipelines, document extraction, image processing, and RSS feeds—hosted via RapidAPI with free tiers for testing.

## Available APIs

| API | What It Does | RapidAPI Link |
| :--- | :--- | :--- |
| **Clean Markdown API** | Converts public URLs or raw HTML into clean, LLM-ready Markdown + article metadata. | [View on RapidAPI](https://rapidapi.com/michaelmcbryar-creator/api/clean-markdown-api) |
| **PDF Toolkit API** | Extracts page-by-page text, Markdown, and structured JSON tables from uploaded PDFs. | [View on RapidAPI](https://rapidapi.com/michaelmcbryar-creator/api/pdf-toolkit-api) |
| **Image Utility API** | Lightweight image conversion, resizing, compression, and metadata extraction. | [View on RapidAPI](https://rapidapi.com/michaelmcbryar-creator/api/image-utility-api) |
| **RSS Feed API** | Parses and normalizes RSS/Atom feeds into clean, structured JSON. | [View on RapidAPI](https://rapidapi.com/michaelmcbryar-creator/api/rss-feed-api) |

## Quickstart (Python)

```bash
pip install requests
```

### Example: URL to Clean Markdown
```python
import requests

url = "https://clean-markdown-api.p.rapidapi.com/v1/extract/url"
headers = {
    "x-rapidapi-key": "YOUR_RAPIDAPI_KEY",
    "x-rapidapi-host": "clean-markdown-api.p.rapidapi.com",
}
response = requests.get(url, headers=headers, params={"url": "https://example.com"})
print(response.json()["markdown"])
```

### Example: PDF to Markdown & Tables
```python
import requests

url = "https://pdf-toolkit-api.p.rapidapi.com/v1/extract/pdf"
headers = {
    "x-rapidapi-key": "YOUR_RAPIDAPI_KEY",
    "x-rapidapi-host": "pdf-toolkit-api.p.rapidapi.com",
}
with open("sample.pdf", "rb") as f:
    response = requests.post(url, headers=headers, files={"file": f})
print(response.json())
```
