import csv
import re
import requests
from bs4 import BeautifulSoup
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = ROOT / "research" / "filtered_docs.csv"
OUTPUT_FILE = ROOT / "research" / "filtered_fetch_results_with_text.csv"
TEXT_DIR = ROOT / "research" / "fetched_filtered_docs"

TEXT_DIR.mkdir(parents=True, exist_ok=True)

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0"})

with open(INPUT_FILE, encoding="utf-8", newline="") as f:
    urls = list(csv.DictReader(f))

results = []

for index, item in enumerate(urls, 1):
    app = item["app_name"]
    url = item["discovered_url"]

    print(f"[{index}/{len(urls)}] Fetching: {app}")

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
        response = session.get(url, timeout=20)
        result["http_status"] = response.status_code
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.get_text(" ", strip=True) if soup.title else ""
        for tag in soup(["script", "style", "noscript", "svg"]):
            tag.decompose()

        page_text = soup.get_text(" ", strip=True)
        page_text = re.sub(r"\s+", " ", page_text).strip()

        filename = f"{index:03d}_{re.sub(r'[^a-zA-Z0-9]+', '_', app)}.txt"
        text_path = TEXT_DIR / filename

        text_path.write_text(
            f"APP: {app}\nURL: {url}\nTITLE: {title}\n\n{page_text}",
            encoding="utf-8"
        )

        result["status"] = "Success"
        result["title"] = title
        result["characters"] = len(page_text)
        result["text_file"] = str(text_path.relative_to(ROOT))

    except Exception as e:
        result["error"] = str(e)[:250]

    results.append(result)

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
    writer.writeheader()
    writer.writerows(results)

successful = sum(r["status"] == "Success" for r in results)

print("\nCONTENT EXTRACTION COMPLETED")
print("Total URLs:", len(results))
print("Successful:", successful)
print("Failed:", len(results) - successful)
print("Text files saved:", TEXT_DIR)
print("Results saved:", OUTPUT_FILE)
