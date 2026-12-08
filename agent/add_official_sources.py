import csv
from pathlib import Path

root = Path(__file__).resolve().parent.parent
apps_file = root / "data" / "apps.csv"
output_file = root / "research" / "discovered_docs.csv"

urls = {
    "Salesforce Commerce Cloud": [
        "https://developer.salesforce.com/docs/commerce/commerce-api/guide/scapi-get-started.html"
    ],
    "DataForSEO": [
        "https://docs.dataforseo.com/v3/"
    ],
    "Monday.com": [
        "https://developer.monday.com/api-reference",
        "https://developer.monday.com/api-reference/docs/authentication"
    ],
    "Binance": [
        "https://developers.binance.com/en/docs/introduction"
    ],
    "PitchBook": [
        "https://pitchbook.com/help/PitchBook-api"
    ],
    "Consensus": [
        "https://help.consensus.app/en/articles/16516328-the-consensus-api"
    ],
    "Grain": [
        "https://developers.grain.com/"
    ]
}

with open(apps_file, encoding="utf-8", newline="") as f:
    apps = {r["app_name"]: r for r in csv.DictReader(f)}

with open(output_file, encoding="utf-8", newline="") as f:
    existing = list(csv.DictReader(f))
    fields = list(existing[0].keys()) if existing else [
        "app_name", "homepage", "discovered_url", "link_text"
    ]

seen = {(r["app_name"].lower(), r["discovered_url"].lower()) for r in existing}
added = 0

for app, links in urls.items():
    for url in links:
        key = (app.lower(), url.lower())
        if key in seen:
            continue
        existing.append({
            "app_name": app,
            "homepage": "",
            "discovered_url": url,
            "link_text": "Official documentation - manually researched"
        })
        seen.add(key)
        added += 1

with open(output_file, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(existing)

print("Official documentation links added:", added)
print("Total candidate links:", len(existing))
print("Saved:", output_file)
