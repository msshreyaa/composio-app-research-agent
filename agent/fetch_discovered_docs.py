
import csv
import requests
from bs4 import BeautifulSoup
from pathlib import Path
import time

PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_DIR / "research" / "discovered_docs.csv"
OUTPUT_DIR = PROJECT_DIR / "research" / "fetched_docs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

with open(INPUT_FILE, "r", encoding="utf-8", newline="") as file:
    links = list(csv.DictReader(file))

success = 0
failed = 0

for index, item in enumerate(links, start=1):
    app_name = item["app_name"]
    url = item["discovered_url"]

    print(f"[{index}/{len(links)}] Fetching: {app_name}")

    try:
        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=20
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for element in soup(["script", "style", "nav", "footer"]):
            element.decompose()

        title = soup.title.get_text(strip=True) if soup.title else "No title"
        page_text = soup.get_text(separator=" ", strip=True)

        safe_name = "".join(
            char if char.isalnum() else "_"
            for char in app_name
        )

        output_file = OUTPUT_DIR / f"{safe_name}_{index}.txt"

        with open(output_file, "w", encoding="utf-8") as output:
            output.write(f"App: {app_name}\n")
            output.write(f"URL: {url}\n")
            output.write(f"Title: {title}\n\n")
            output.write(page_text)

        success += 1

    except requests.RequestException as error:
        failed += 1
        print(f"Failed: {error}")

    time.sleep(1)

print("\nFetching completed!")
print(f"Total links: {len(links)}")
print(f"Successful: {success}")
print(f"Failed: {failed}")
print(f"Saved in: {OUTPUT_DIR}")
