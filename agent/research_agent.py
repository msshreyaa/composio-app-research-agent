import csv
import requests
from bs4 import BeautifulSoup
from pathlib import Path
import time

ROOT = Path(__file__).resolve().parent.parent
APPS_FILE = ROOT / "data" / "apps.csv"
LINKS_FILE = ROOT / "research" / "discovered_docs.csv"
OUTPUT_FILE = ROOT / "research" / "automated_research.csv"

def fetch_page(url):
    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=20
    )
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    for tag in soup(["script", "style", "nav", "footer"]):
        tag.decompose()

    return soup.get_text(" ", strip=True).lower()

keywords = {
    "oauth": ["oauth", "oauth 2.0"],
    "api_key": ["api key", "api-key"],
    "basic_auth": ["basic authentication", "basic auth"],
    "access_token": ["access token", "bearer token"],
    "mcp": ["model context protocol", "mcp server"],
    "webhooks": ["webhook", "webhooks"],
    "rest": ["rest api", "restful api"],
    "graphql": ["graphql"]
}

with open(APPS_FILE, encoding="utf-8", newline="") as f:
    apps = list(csv.DictReader(f))

with open(LINKS_FILE, encoding="utf-8", newline="") as f:
    links = list(csv.DictReader(f))

results = []

for i, app in enumerate(apps, 1):
    name = app["app_name"]
    app_links = [
        x for x in links
        if x["app_name"].lower() == name.lower()
    ]

    print(f"[{i}/100] Researching {name}")

    texts = []
    successful_urls = []
    errors = []

    for item in app_links:
        url = item["discovered_url"]
        try:
            texts.append(fetch_page(url))
            successful_urls.append(url)
        except requests.RequestException as error:
            errors.append(f"{url}: {error}")
        time.sleep(0.5)

    combined = " ".join(texts)

    clues = []
    for label, terms in keywords.items():
        if any(term in combined for term in terms):
            clues.append(label)

    results.append({
        "app_name": name,
        "category": app["category"],
        "documentation_pages_found": len(app_links),
        "pages_fetched": len(successful_urls),
        "auth_and_api_clues": "; ".join(clues) if clues else "No clues found",
        "evidence_urls": "; ".join(successful_urls),
        "fetch_errors": "; ".join(errors),
        "research_status": "Needs manual verification"
    })

headers = [
    "app_name", "category", "documentation_pages_found",
    "pages_fetched", "auth_and_api_clues", "evidence_urls",
    "fetch_errors", "research_status"
]

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=headers)
    writer.writeheader()
    writer.writerows(results)

print("\nRESEARCH COMPLETED")
print("Apps processed:", len(results))
print("Apps with fetched pages:", sum(r["pages_fetched"] > 0 for r in results))
print("Output:", OUTPUT_FILE)
