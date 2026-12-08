import csv
import os

source = "research/research_results.csv"
output = "verification/initial_accuracy_audit.csv"

fields_to_check = [
    "description", "auth_methods", "access_model", "api_type",
    "api_breadth", "mcp_available", "buildability_verdict",
    "main_blocker"
]

with open(source, encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

audit = []

for row in rows:
    if not row.get("evidence_url", "").strip():
        continue

    for field in fields_to_check:
        claim = row.get(field, "").strip()
        if claim:
            audit.append({
                "app_name": row["app_name"],
                "field": field,
                "current_claim": claim,
                "evidence_url": row["evidence_url"],
                "verification_status": "Pending",
                "corrected_value": "",
                "review_notes": ""
            })

os.makedirs("verification", exist_ok=True)

with open(output, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "app_name", "field", "current_claim", "evidence_url",
        "verification_status", "corrected_value", "review_notes"
    ])
    writer.writeheader()
    writer.writerows(audit)

print("AUDIT SHEET CREATED")
print("Claims to verify:", len(audit))
print("Apps included:", len(set(r["app_name"] for r in audit)))
print("Saved:", output)
