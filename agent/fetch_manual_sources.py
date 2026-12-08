import csv
import re
import requests
from bs4 import BeautifulSoup
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = ROOT / "research" / "discovered_docs.csv"
OUTPUT_FILE = ROOT / "research" / "manual_sources_fetch_results.csv"
TEXT_DIR = ROOT / "research" / "fetched_manual_sources"

TEXT_DIR.mkdir(parents=True, exist_ok=True)

with open(INPUT_FILE, encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

sources = [
    r for r in rows
    if r["link_text"] == "Official documentation - manually researched"
]

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0"})

results = []

for index, item in enumerate(sources, 1):
    app = item["app_name"]
    url = item["discovered_url"]

    print(f"[{index}/{len(sources)}] Fetching: {app}")

    result = {
        "app_name": app,
        "url": url,
        "status": "Failed",
        "http_status": "",
        "title": "",
        "characters": 0,
        "text_file": "",
        "error": ""
    }

    try:
        response = session.get(url, timeout=25)
        result["http_status"] = response.status_code
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.get_text(" ", strip=True) if soup.title else ""

        for tag in soup(["script", "style", "noscript", "svg"]):
            tag.decompose()

        content = re.sub(
            r"\s+", " ", soup.get_text(" ", strip=True)
        ).strip()

        filename = (
            f"{index:02d}_{re.sub(r'[^a-zA-Z0-9]+', '_', app)}.txt"
        )
        text_path = TEXT_DIR / filename

        text_path.write_text(
            f"APP: {app}\nURL: {url}\nTITLE: {title}\n\n{content}",
            encoding="utf-8"
        )

        result["status"] = "Success"
        result["title"] = title
        result["characters"] = len(content)
        result["text_file"] = str(text_path.relative_to(ROOT))

    except Exception as e:
        result["error"] = str(e)[:250]

    results.append(result)

fields = list(results[0].keys()) if results else []

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(results)

print("\nMANUAL SOURCE FETCH COMPLETED")
print("Sources:", len(sources))
print("Successful:", sum(r["status"] == "Success" for r in results))
print("Failed:", sum(r["status"] == "Failed" for r in results))
print("Saved:", OUTPUT_FILE)
