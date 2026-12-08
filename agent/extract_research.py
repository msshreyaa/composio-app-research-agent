import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = PROJECT_DIR / "research" / "fetched_docs"
OUTPUT_FILE = PROJECT_DIR / "research" / "document_summary.csv"

results = []

files = list(DOCS_DIR.glob("*.txt"))

for file in files:
    text = file.read_text(encoding="utf-8").lower()

    results.append({
        "file": file.name,
        "characters": len(text),
        "api_mentions": text.count("api"),
        "oauth_mentions": text.count("oauth"),
        "mcp_mentions": text.count("mcp"),
        "webhook_mentions": text.count("webhook"),
        "access_token_mentions": text.count("access token")
    })

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    headers = [
        "file", "characters", "api_mentions",
        "oauth_mentions", "mcp_mentions",
        "webhook_mentions", "access_token_mentions"
    ]
    writer = csv.DictWriter(f, fieldnames=headers)
    writer.writeheader()
    writer.writerows(results)

print("Extraction completed!")
print("Documents analysed:", len(results))
print("Output file:", OUTPUT_FILE)
