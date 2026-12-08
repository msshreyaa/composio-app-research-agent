import csv
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent

APPS_FILE = ROOT / "data" / "apps.csv"
INPUT_FILE = ROOT / "research" / "document_relevance_review.csv"
OUTPUT_FILE = ROOT / "research" / "prioritized_document_queue.csv"
MISSING_FILE = ROOT / "research" / "apps_without_candidate_docs.csv"

with open(APPS_FILE, encoding="utf-8", newline="") as f:
    apps = list(csv.DictReader(f))

with open(INPUT_FILE, encoding="utf-8", newline="") as f:
    documents = list(csv.DictReader(f))

grouped = defaultdict(list)

for doc in documents:
    grouped[doc["app_name"]].append(doc)

selected = []

for app in apps:
    name = app["app_name"]
    candidates = grouped.get(name, [])

    candidates.sort(
        key=lambda d: (
            d["relevance"] == "HIGH",
            d["relevance"] == "MEDIUM",
            int(d["relevance_score"] or 0),
            int(d["characters"] or 0)
        ),
        reverse=True
    )

    for rank, doc in enumerate(candidates[:3], 1):
        selected.append({
            "app_name": name,
            "category": app["category"],
            "priority_rank": rank,
            "title": doc["title"],
            "url": doc["url"],
            "relevance": doc["relevance"],
            "relevance_score": doc["relevance_score"],
            "matched_signals": doc["matched_signals"],
            "text_file": doc["text_file"]
        })

missing = [
    {
        "app_name": app["app_name"],
        "category": app["category"]
    }
    for app in apps
    if not grouped.get(app["app_name"])
]

fields = [
    "app_name", "category", "priority_rank", "title", "url",
    "relevance", "relevance_score", "matched_signals", "text_file"
]

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(selected)

with open(MISSING_FILE, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["app_name", "category"])
    writer.writeheader()
    writer.writerows(missing)

print("\nRESEARCH QUEUE CREATED")
print("Total apps:", len(apps))
print("Apps with candidate documents:", len(grouped))
print("Apps without candidate documents:", len(missing))
print("Documents selected for review:", len(selected))
print("Queue saved:", OUTPUT_FILE)
print("Missing apps saved:", MISSING_FILE)
