import csv

path = "verification/initial_accuracy_audit.csv"

updates = {
    ("Binance", "access_model"): (
        "Verified",
        "Public API documentation; API-key creation requires identity verification, a Spot-account deposit to activate the account, and 2FA.",
        "https://www.binance.com/en-IN/support/faq/detail/360002502072"
    ),
    ("PitchBook", "mcp_available"): (
        "Verified",
        "Yes - PitchBook Data MCP is live and available to customers upon request; access is commercially gated.",
        "https://pitchbook.com/media/press-releases/pitchbook-launches-an-agentic-platform-assistant-and-new-pitchbook-data-mcp-to-meet-investors-rapidly-evolving-workflow-needs"
    )
}

with open(path, encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    fields = list(reader.fieldnames)

if "review_source_urls" not in fields:
    fields.append("review_source_urls")

for row in rows:
    key = (row["app_name"].strip(), row["field"].strip())
    if key in updates:
        status, correction, url = updates[key]
        row["verification_status"] = status
        row["corrected_value"] = correction
        row["review_notes"] = "Verified against official documentation."
        row["review_source_urls"] = url

with open(path, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("FINAL UNVERIFIED CLAIMS UPDATED")
print("Rows updated:", len(updates))
print("Saved:", path)
