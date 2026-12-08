import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [
    ("research/filtered_fetch_results_with_text.csv", "Main discovery"),
    ("research/manual_sources_fetch_results.csv", "Manual official sources"),
    ("research/alternative_sources_fetch_results.csv", "Alternative official sources")
]

OUTPUT = ROOT / "research" / "consolidated_sources.csv"
all_sources = []
seen = set()

for filename, source_type in FILES:
    path = ROOT / filename

    if not path.exists():
        print("File missing:", filename)
        continue

    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row.get("status") != "Success":
                continue

            key = (
                row.get("app_name", "").strip().lower(),
                row.get("url", "").strip().lower()
            )

            if key in seen:
                continue

            seen.add(key)

            all_sources.append({
                "app_name": row.get("app_name", ""),
                "url": row.get("url", ""),
                "source_type": source_type,
                "title": row.get("title", ""),
                "characters": row.get("characters", ""),
                "text_file": row.get("text_file", "")
            })

fields = [
    "app_name", "url", "source_type",
    "title", "characters", "text_file"
]

with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(all_sources)

apps_covered = len(set(r["app_name"] for r in all_sources))

print("\nSOURCE CONSOLIDATION COMPLETED")
print("Unique successful documents:", len(all_sources))
print("Apps with fetched documents:", apps_covered)
print("Apps without fetched documents:", 100 - apps_covered)
print("Saved:", OUTPUT)
