import csv
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parent.parent
file = root / "research" / "research_results.csv"

with open(file, encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

print("TOTAL APPS:", len(rows))
print("APPS WITH DESCRIPTIONS:", sum(bool(r["description"]) for r in rows))
print("APPS WITH EVIDENCE NOTES:", sum(bool(r.get("evidence_notes", "")) for r in rows))
print("\nCATEGORY COUNTS:")

for category, count in Counter(r["category"] for r in rows).items():
    print(category, ":", count)

print("\nRESEARCH FIELDS STILL EMPTY:")
for field in ["auth_methods", "access_model", "api_type",
              "api_breadth", "mcp_available",
              "buildability_verdict", "main_blocker", "evidence_url"]:
    filled = sum(bool(r[field].strip()) for r in rows)
    print(f"{field}: {filled}/100 filled")
