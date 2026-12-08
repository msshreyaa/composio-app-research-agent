import csv
import re
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
INPUT = ROOT / "research" / "consolidated_sources.csv"
OUTPUT = ROOT / "research" / "extracted_evidence.csv"
MISSING = ROOT / "research" / "apps_without_fetched_sources.csv"
APPS_FILE = ROOT / "data" / "apps.csv"

PATTERNS = {
    "API": r"\b(api|rest api|graphql|endpoint|api reference)\b",
    "Authentication": r"\b(authentication|authorization|oauth|api key|access token|bearer token|basic auth|jwt)\b",
    "MCP": r"\b(mcp|model context protocol|mcp server)\b",
    "Webhooks": r"\b(webhook|webhooks)\b",
    "Access restrictions": r"\b(contact sales|enterprise only|paid plan|approval required|subscription|pricing|free tier|developer account)\b",
    "API capabilities": r"\b(crud|read|write|create|update|delete|search|query|rate limit|sdk)\b"
}

with open(INPUT, encoding="utf-8", newline="") as f:
    sources = list(csv.DictReader(f))

evidence = []
apps_with_sources = set()

for index, source in enumerate(sources, 1):
    app = source["app_name"]
    apps_with_sources.add(app)

    text_path = ROOT / source["text_file"]

    if not text_path.exists():
        continue

    content = text_path.read_text(encoding="utf-8", errors="ignore")
    content = re.sub(r"\s+", " ", content)

    sentences = re.split(r"(?<=[.!?])\s+", content)

    for sentence in sentences:
        sentence = sentence.strip()

        if len(sentence) < 25:
            continue

        matched = [
            label for label, pattern in PATTERNS.items()
            if re.search(pattern, sentence, re.IGNORECASE)
        ]

        if matched:
            evidence.append({
                "app_name": app,
                "evidence_categories": "; ".join(matched),
                "evidence_text": sentence[:1000],
                "source_title": source["title"],
                "source_url": source["url"],
                "source_file": source["text_file"]
            })

fields = [
    "app_name", "evidence_categories", "evidence_text",
    "source_title", "source_url", "source_file"
]

with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(evidence)

with open(APPS_FILE, encoding="utf-8", newline="") as f:
    all_apps = list(csv.DictReader(f))

missing = [
    {"app_name": app["app_name"], "category": app["category"]}
    for app in all_apps
    if app["app_name"] not in apps_with_sources
]

with open(MISSING, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["app_name", "category"])
    writer.writeheader()
    writer.writerows(missing)

app_counts = defaultdict(int)
for item in evidence:
    app_counts[item["app_name"]] += 1

print("\nEVIDENCE EXTRACTION COMPLETED")
print("Documents processed:", len(sources))
print("Apps with source documents:", len(apps_with_sources))
print("Apps without source documents:", len(missing))
print("Evidence clues extracted:", len(evidence))
print("Apps with at least one clue:", len(app_counts))
print("Evidence file:", OUTPUT)
print("Missing apps file:", MISSING)
