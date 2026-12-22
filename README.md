# Lightweight Python APIs (RapidAPI Collection)

A collection of 8 fast, developer-ready REST APIs for AI/RAG pipelines, document extraction, image/QR processing, RSS/sitemap parsing, email deliverability, and SEO/crawler audits—hosted via RapidAPI with free tiers for testing.

## Available APIs

| API | Description | RapidAPI Host | Main Endpoint(s) | Link |
| :--- | :--- | :--- | :--- | :--- |
| **Clean Markdown API** | Extract clean Markdown from web URLs, raw HTML, or PDFs | `clean-markdown-api.p.rapidapi.com` | `GET /v1/extract/url` (`url`), `POST /v1/extract/html`, `POST /v1/extract/pdf` | [View on RapidAPI](https://rapidapi.com/michaelmcbryar/api/clean-markdown-api) |
| **RSS & Sitemap Feed API** | Parse RSS/Atom feeds and XML sitemaps into structured JSON | `rss-sitemap-feed-api.p.rapidapi.com` | `GET /v1/feed/parse` (`url`, `max_items`), `GET /v1/sitemap/urls` (`url`, `max_urls`) | [View on RapidAPI](https://rapidapi.com/michaelmcbryar/api/rss-sitemap-feed-api) |
| **PDF Toolkit API** | Inspect metadata, merge, split, and rotate PDF files | `pdf-toolkit-api9.p.rapidapi.com` | `POST /v1/pdf/metadata`, `POST /v1/pdf/merge`, `POST /v1/pdf/split` (`pages`), `POST /v1/pdf/rotate` (`angle`) | [View on RapidAPI](https://rapidapi.com/michaelmcbryar/api/pdf-toolkit-api9) |
| **Image Utility API** | Generate QR codes and convert, resize, or inspect images | `image-utility-api.p.rapidapi.com` | `GET /v1/qr/generate` (`data`), `POST /v1/image/convert` (`target_format`), `POST /v1/image/resize` (`width`, `target_format`), `POST /v1/image/metadata` | [View on RapidAPI](https://rapidapi.com/michaelmcbryar/api/image-utility-api) |
| **Email & Domain Deliverability API** | Validate email addresses, audit MX/SPF/DMARC deliverability, and inspect SSL certificates | `email-domain-deliverability-api.p.rapidapi.com` | `GET /v1/email/validate` (`email`), `GET /v1/domain/deliverability` (`domain`), `GET /v1/ssl/inspect` (`domain`, `port`) | [View on RapidAPI](https://rapidapi.com/michaelmcbryar/api/email-domain-deliverability-api) |
| **HTTP Redirect & Crawler Audit API** | Trace HTTP redirect chains, security headers, canonical tags, `robots.txt`, and `llms.txt` | `http-redirect-crawler-audit-api.p.rapidapi.com` | `GET /v1/http/trace` (`url`, `max_redirects`), `GET /v1/site/robots` (`url`) | [View on RapidAPI](https://rapidapi.com/michaelmcbryar/api/http-redirect-crawler-audit-api) |
| **Site Metadata & Brand Extractor API** | Extract OpenGraph, Twitter Cards, JSON-LD, favicons, and RSS/Atom feed links | `site-metadata-brand-extractor-api.p.rapidapi.com` | `GET /v1/meta/extract` (`url`) | [View on RapidAPI](https://rapidapi.com/michaelmcbryar/api/site-metadata-brand-extractor-api) |
| **WHOIS / RDAP Domain Lookup API** | Look up registrar, IANA ID, creation/expiration/update dates, domain age, nameservers, status codes, and DNSSEC status | `whois-rdap-domain-lookup-api.p.rapidapi.com` | `GET /v1/rdap/domain` (`domain`) | [View on RapidAPI](https://rapidapi.com/michaelmcbryar/api/whois-rdap-domain-lookup-api) |

## Quickstart (Python)

Install `requests`:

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

### Example: Inspect PDF Metadata

```python
import requests

url = "https://pdf-toolkit-api9.p.rapidapi.com/v1/pdf/metadata"
headers = {
    "x-rapidapi-key": "YOUR_RAPIDAPI_KEY",
    "x-rapidapi-host": "pdf-toolkit-api9.p.rapidapi.com",
}
with open("sample.pdf", "rb") as f:
    response = requests.post(url, headers=headers, files={"file": f})
print(response.json())
```

### Example: Validate Email & Domain Deliverability

```python
import requests

url = "https://email-domain-deliverability-api.p.rapidapi.com/v1/domain/deliverability"
headers = {
    "x-rapidapi-key": "YOUR_RAPIDAPI_KEY",
    "x-rapidapi-host": "email-domain-deliverability-api.p.rapidapi.com",
}
response = requests.get(url, headers=headers, params={"domain": "example.com"})
print(response.json())
```

## Pricing & Support

Each API includes a free tier on RapidAPI for testing and integration. Open an issue in this repository for feature requests or bug reports.

## Related Projects

Tracking DePIN & bandwidth-sharing nodes alongside your homelab? Check out [depin-earnings-dashboard](https://github.com/michaelmcbryar-creator/depin-earnings-dashboard) — a zero-dependency Python + Docker dark-mode dashboard for Storj, Honeygain, Grass, EarnApp, and Traffmonetizer.
