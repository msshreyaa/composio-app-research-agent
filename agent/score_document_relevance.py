import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = ROOT / "research" / "filtered_fetch_results_with_text.csv"
OUTPUT_FILE = ROOT / "research" / "document_relevance_review.csv"

SIGNALS = {
    "API documentation": [
        "api reference", "api documentation", "rest api",
        "graphql api", "api endpoint", "api endpoints",
        "developer api", "api overview"
    ],
    "Authentication": [
        "oauth", "api key", "access token", "bearer token",
        "basic authentication", "authentication", "authorization",
        "client secret", "jwt"
    ],
    "MCP": [
        "model context protocol", "mcp server",
        "mcp integration", "mcp"
    ],
    "Developer resources": [
        "developer documentation", "developer portal",
        "sdk", "webhooks", "rate limits", "api guides"
    ],
    "Access and pricing": [
        "free tier", "self serve", "self-serve",
        "contact sales", "enterprise plan", "paid plan",
        "developer account", "approval required"
    ]
}

WEIGHTS = {
    "API documentation": 3,
    "Authentication": 2,
    "MCP": 3,
    "Developer resources": 2,
    "Access and pricing": 1
}

with open(INPUT_FILE, encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

results = []

for row in rows:
    if row["status"] != "Success":
        continue

    text_path = ROOT / row["text_file"]

    if not text_path.exists():
        continue

    content = text_path.read_text(encoding="utf-8", errors="ignore").lower()

    matched = []
    score = 0

    for category, keywords in SIGNALS.items():
        found = [word for word in keywords if word in content]

        if found:
            matched.append(category + ": " + ", ".join(found))
            score += WEIGHTS[category]

    if score >= 6:
        relevance = "HIGH"
    elif score >= 3:
        relevance = "MEDIUM"
    else:
        relevance = "LOW"

    results.append({
        "app_name": row["app_name"],
        "title": row["title"],
        "url": row["url"],
        "characters": row["characters"],
        "relevance_score": score,
        "relevance": relevance,
        "matched_signals": " | ".join(matched),
        "text_file": row["text_file"]
    })

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
    fields = [
        "app_name", "title", "url", "characters",
        "relevance_score", "relevance",
        "matched_signals", "text_file"
    ]
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(results)

print("\nRELEVANCE CHECK COMPLETED")
print("Documents analysed:", len(results))
print("HIGH relevance:", sum(r["relevance"] == "HIGH" for r in results))
print("MEDIUM relevance:", sum(r["relevance"] == "MEDIUM" for r in results))
print("LOW relevance:", sum(r["relevance"] == "LOW" for r in results))
print("Saved:", OUTPUT_FILE)
print("\nNote: These are automated relevance scores, not verified research findings.")
