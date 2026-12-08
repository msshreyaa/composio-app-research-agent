import csv
import re
from collections import defaultdict

source = "research/extracted_evidence.csv"
output = "research/deduplicated_evidence.csv"

groups = defaultdict(lambda: {
    "evidence_categories": set(),
    "evidence_text": "",
    "source_titles": set(),
    "source_urls": set(),
    "source_files": set(),
    "occurrences": 0
})

with open(source, "r", encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        app = row["app_name"].strip()
        sentence = re.sub(r"\s+", " ", row["evidence_text"]).strip()

        if not app or not sentence:
            continue

        key = (app, sentence)
        item = groups[key]

        item["evidence_text"] = sentence
        item["occurrences"] += 1

        for field in ["evidence_categories", "source_titles", "source_urls", "source_files"]:
            value = row.get(field, "").strip()
            if value:
                target = "evidence_categories" if field == "evidence_categories" else field
                item[target].add(value)

with open(output, "w", encoding="utf-8-sig", newline="") as f:
    fields = [
        "app_name", "evidence_categories", "evidence_text",
        "source_titles", "source_urls", "source_files", "occurrences"
    ]
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()

    for (app, sentence), item in sorted(groups.items()):
        writer.writerow({
            "app_name": app,
            "evidence_categories": "; ".join(sorted(item["evidence_categories"])),
            "evidence_text": sentence,
            "source_titles": "; ".join(sorted(item["source_titles"])),
            "source_urls": "; ".join(sorted(item["source_urls"])),
            "source_files": "; ".join(sorted(item["source_files"])),
            "occurrences": item["occurrences"]
        })

print("DEDUPLICATION COMPLETED")
print("Original clues: 8633")
print("Unique app-sentence pairs:", len(groups))
print("Duplicates removed:", 8633 - len(groups))
print("Saved:", output)
