import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INPUT = ROOT / "research" / "discovered_docs.csv"
OUTPUT = ROOT / "research" / "filtered_docs.csv"

PRIORITY = [
    "docs",
    "developers",
    "developer",
    "api",
    "mcp"
]

with open(INPUT, encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

selected = []
seen = set()

for row in rows:
    app = row["app_name"]
    url = row["discovered_url"].lower()

    if (app, url.rstrip("/")) in seen:
        continue

    score = sum(word in url for word in PRIORITY)

    if score == 0:
        continue

    row["priority_score"] = score
    selected.append(row)
    seen.add((app, url.rstrip("/")))

selected.sort(
    key=lambda x: (x["app_name"].lower(), -int(x["priority_score"]))
)

final = []
counts = {}

for row in selected:
    app = row["app_name"]
    counts[app] = counts.get(app, 0) + 1

    if counts[app] <= 5:
        final.append(row)

with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
    fields = [
        "app_name", "homepage", "discovered_url",
        "link_text", "priority_score"
    ]
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(final)

print("Filtering completed!")
print("Original links:", len(rows))
print("Filtered links:", len(final))
print("Apps covered:", len(set(x["app_name"] for x in final)))
print("Saved:", OUTPUT)
