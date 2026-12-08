import csv
import re
import requests
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
INPUT = ROOT / "research" / "discovered_docs.csv"
OUTPUT = ROOT / "research" / "alternative_sources_fetch_results.csv"
TEXT_DIR = ROOT / "research" / "fetched_alternative_sources"

TEXT_DIR.mkdir(parents=True, exist_ok=True)

with open(INPUT, encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

sources = [
    r for r in rows
    if r["link_text"] == "Alternative official documentation - web researched"
]

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0"})

results = []

for i, item in enumerate(sources, 1):
    print(f"[{i}/{len(sources)}] {item['app_name']}")

    result = {
        "app_name": item["app_name"],
        "url": item["discovered_url"],
        "status": "Failed",
        "http_status": "",
        "title": "",
        "characters": 0,
        "text_file": "",
        "error": ""
    }

    try:
        response = session.get(item["discovered_url"], timeout=25)
        result["http_status"] = response.status_code
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.get_text(" ", strip=True) if soup.title else ""

        for tag in soup(["script", "style", "noscript", "svg"]):
            tag.decompose()

        content = re.sub(r"\s+", " ", soup.get_text(" ", strip=True)).strip()

        filename = f"{i:02d}_{re.sub(r'[^a-zA-Z0-9]+', '_', item['app_name'])}.txt"
        path = TEXT_DIR / filename

        path.write_text(
            f"APP: {item['app_name']}\nURL: {item['discovered_url']}\nTITLE: {title}\n\n{content}",
            encoding="utf-8"
        )

        result.update({
            "status": "Success",
            "title": title,
            "characters": len(content),
            "text_file": str(path.relative_to(ROOT))
        })

    except Exception as e:
        result["error"] = str(e)[:250]

    results.append(result)

with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(results[0].keys()) if results else [])
    writer.writeheader()
    writer.writerows(results)

print("\nALTERNATIVE SOURCE FETCH COMPLETED")
print("Total:", len(results))
print("Successful:", sum(r["status"] == "Success" for r in results))
print("Failed:", sum(r["status"] == "Failed" for r in results))
print("Saved:", OUTPUT)
