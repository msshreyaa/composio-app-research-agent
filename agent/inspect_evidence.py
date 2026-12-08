import csv
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INPUT = ROOT / "research" / "extracted_evidence.csv"
REPORT = ROOT / "research" / "evidence_quality_report.txt"
SAMPLE = ROOT / "research" / "evidence_sample_for_review.csv"

with open(INPUT, encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

category_counts = Counter()
app_counts = Counter()
sentences = Counter()

for row in rows:
    for category in row["evidence_categories"].split("; "):
        if category:
            category_counts[category] += 1

    app_counts[row["app_name"]] += 1

    sentence = row["evidence_text"].strip().lower()
    sentences[sentence] += 1

duplicates = sum(count - 1 for count in sentences.values() if count > 1)

sample = rows[:30]

with open(SAMPLE, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(sample)

with open(REPORT, "w", encoding="utf-8") as f:
    f.write("EVIDENCE QUALITY REPORT\n")
    f.write("=======================\n\n")
    f.write(f"Total evidence clues: {len(rows)}\n")
    f.write(f"Apps represented: {len(app_counts)}\n")
    f.write(f"Unique evidence sentences: {len(sentences)}\n")
    f.write(f"Repeated sentence occurrences: {duplicates}\n\n")

    f.write("CLUES BY CATEGORY\n")
    for category, count in category_counts.most_common():
        f.write(f"{category}: {count}\n")

    f.write("\nTOP 10 APPS BY CLUE COUNT\n")
    for app, count in app_counts.most_common(10):
        f.write(f"{app}: {count}\n")

    f.write("\nBOTTOM 10 APPS BY CLUE COUNT\n")
    for app, count in app_counts.most_common()[-10:]:
        f.write(f"{app}: {count}\n")

print("\nEVIDENCE QUALITY CHECK COMPLETED")
print("Total clues:", len(rows))
print("Apps represented:", len(app_counts))
print("Unique sentences:", len(sentences))
print("Repeated sentence occurrences:", duplicates)
print("\nCLUES BY CATEGORY:")
for category, count in category_counts.most_common():
    print(category + ":", count)

print("\nReports saved:")
print(REPORT)
print(SAMPLE)
