import os, sys, requests

if len(sys.argv) < 2:
    raise SystemExit("Usage: python pdf_example.py <file.pdf>")

API_KEY = os.environ.get("RAPIDAPI_KEY", "YOUR_RAPIDAPI_KEY")
with open(sys.argv[1], "rb") as f:
    r = requests.post(
        "https://pdf-toolkit-api9.p.rapidapi.com/v1/pdf/metadata",
        headers={
            "x-rapidapi-key": API_KEY,
            "x-rapidapi-host": "pdf-toolkit-api9.p.rapidapi.com",
        },
        files={"file": f},
        timeout=30,
    )
r.raise_for_status()
print(r.json())
