import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUMMARY = ROOT / "research" / "document_summary.csv"
RESULTS = ROOT / "research" / "research_results.csv"

with open(SUMMARY, encoding="utf-8", newline="") as f:
    summaries = list(csv.DictReader(f))

with open(RESULTS, encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
    headers = list(rows[0].keys())

for row in rows:
    row["evidence_notes"] = ""

    for summary in summaries:
        filename = summary["file"]

        app_name = filename.rsplit("_", 1)[0].replace("_", " ")

        if row["app_name"].lower() == app_name.lower():
            row["evidence_notes"] = (
                f"Document: {filename}; "
                f"API mentions: {summary['api_mentions']}; "
                f"OAuth mentions: {summary['oauth_mentions']}; "
                f"MCP mentions: {summary['mcp_mentions']}; "
                f"Webhook mentions: {summary['webhook_mentions']}"
            )

if "evidence_notes" not in headers:
    headers.append("evidence_notes")

with open(RESULTS, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=headers)
    writer.writeheader()
    writer.writerows(rows)

print("Research CSV updated!")
print("Total app records:", len(rows))
