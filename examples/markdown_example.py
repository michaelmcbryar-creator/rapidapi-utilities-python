import os, requests
API_KEY = os.environ.get("RAPIDAPI_KEY", "YOUR_RAPIDAPI_KEY")
r = requests.get(
    "https://clean-markdown-api.p.rapidapi.com/v1/extract/url",
    headers={"x-rapidapi-key": API_KEY, "x-rapidapi-host": "clean-markdown-api.p.rapidapi.com"},
    params={"url": "https://example.com"},
    timeout=15,
)
r.raise_for_status()
print(r.json().get("markdown", ""))
