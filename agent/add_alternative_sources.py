import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "research" / "discovered_docs.csv"

new_sources = {
    "Salesforce Commerce Cloud": [
        "https://developer.salesforce.com/docs/commerce/commerce-api/references",
        "https://developer.salesforce.com/docs/commerce/commerce-api/guide/authorization",
        "https://developer.salesforce.com/docs/commerce/commerce-api/guide/authorization-for-admin-apis.html"
    ],
    "Binance": [
        "https://developers.binance.com/en/docs/introduction",
        "https://developers.binance.com/en/docs/products/spot/rest-api"
    ],
    "PitchBook": [
        "https://pitchbook.com/help/PitchBook-api"
    ],
    "Consensus": [
        "https://help.consensus.app/en/articles/16516328-the-consensus-api"
    ],
    "QuickBooks": [
        "https://developer.intuit.com/app/developer/qbo/docs/",
        "https://developer.intuit.com/app/developer/qbo/docs/develop/authentication-and-authorization/oauth-2.0",
        "https://developer.intuit.com/app/developer/qbo/docs/get-started/get-client-id-and-client-secret"
    ],
    "Otter AI": [
        "https://help.otter.ai/hc/en-us/articles/36130822688279-Otter-ai-Public-API"
    ]
}

with open(FILE, encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    existing = list(reader)

seen = {
    (r["app_name"].strip().lower(), r["discovered_url"].strip().lower())
    for r in existing
}

added = 0

for app, links in new_sources.items():
    for url in links:
        key = (app.lower(), url.lower())

        if key in seen:
            continue

        existing.append({
            "app_name": app,
            "homepage": "",
            "discovered_url": url,
            "link_text": "Alternative official documentation - web researched"
        })

        seen.add(key)
        added += 1

with open(FILE, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(existing)

print("\nALTERNATIVE SOURCES ADDED")
print("New links:", added)
print("Total candidate links:", len(existing))
print("Paygent Connect: still unresolved")
print("Original records preserved")
print("Saved:", FILE)
