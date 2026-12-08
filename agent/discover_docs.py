
import csv
import requests
from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent.parent
APPS_FILE = ROOT / "data" / "apps.csv"
OUTPUT_FILE = ROOT / "research" / "discovered_docs.csv"

KEYWORDS = [
    "developer", "developers", "docs",
    "documentation", "api", "mcp"
]

EXCLUDED = [
    "events", "signup", "marketplace",
    "free-trial", "zapier.com"
]

PATHS = [
    "/docs",
    "/developers",
    "/developer",
    "/api",
    "/docs/api",
    "/developers/docs"
]

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0"
})

with open(APPS_FILE, encoding="utf-8", newline="") as f:
    apps = list(csv.DictReader(f))

results = []
seen = set()

for index, app in enumerate(apps, 1):
    name = app["app_name"]
    domain = app["website_hint"].strip().rstrip("/")

    print(f"[{index}/100] Checking: {name}")

    if not domain.startswith("http"):
        domain = "https://" + domain

    from urllib.parse import urlparse
    parsed = urlparse(domain)
    host = parsed.netloc or parsed.path.split("/")[0]

    hosts = [host]

    if host.startswith("www."):
        hosts.append(host[4:])
    else:
        hosts.append("www." + host)

    homepages = []

    for candidate in dict.fromkeys(hosts):
        homepages.append(f"https://{candidate}")

    for homepage in homepages:
        try:
            response = session.get(homepage, timeout=15)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            for link in soup.find_all("a", href=True):
                link_text = link.get_text(" ", strip=True).lower()
                href = link["href"]

                if not any(
                    word in link_text or word in href.lower()
                    for word in KEYWORDS
                ):
                    continue

                url = urljoin(homepage, href)

                if any(word in url.lower() for word in EXCLUDED):
                    continue

                key = (name.lower(), url.rstrip("/").lower())

                if key not in seen:
                    seen.add(key)
                    results.append({
                        "app_name": name,
                        "homepage": homepage,
                        "discovered_url": url,
                        "link_text": link.get_text(" ", strip=True)
                    })

        except requests.RequestException:
            pass

    # Check common documentation paths
    for homepage in homepages:
        for path in PATHS:
            url = homepage.rstrip("/") + path

            try:
                response = session.get(url, timeout=10)

                if response.status_code == 200:
                    key = (name.lower(), url.rstrip("/").lower())

                    if key not in seen:
                        seen.add(key)
                        results.append({
                            "app_name": name,
                            "homepage": homepage,
                            "discovered_url": url,
                            "link_text": "Common documentation path"
                        })

            except requests.RequestException:
                pass

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
    fields = [
        "app_name",
        "homepage",
        "discovered_url",
        "link_text"
    ]

    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(results)

print("\nDISCOVERY COMPLETED")
print("Apps checked:", len(apps))
print("Unique candidate links:", len(results))
print("Apps with candidate links:", len(set(x["app_name"] for x in results)))
print("Saved:", OUTPUT_FILE)
