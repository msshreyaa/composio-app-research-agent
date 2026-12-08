import csv

audit_path = "verification/initial_accuracy_audit.csv"
main_path = "research/research_results.csv"

with open(audit_path, encoding="utf-8-sig", newline="") as f:
    audit = list(csv.DictReader(f))

with open(main_path, encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    main = list(reader)
    fields = list(reader.fieldnames)

by_app = {row["app_name"].strip(): row for row in main}
updated = 0
sources_added = 0
apps_updated = set()

for item in audit:
    app = item["app_name"].strip()
    field = item["field"].strip()
    correction = (item.get("corrected_value") or "").strip()
    urls = (item.get("review_source_urls") or "").strip()

    if not correction or app not in by_app or field not in fields:
        continue

    by_app[app][field] = correction
    updated += 1
    apps_updated.add(app)

    if urls and "evidence_url" in fields:
        existing = [
            u.strip() for u in (by_app[app].get("evidence_url") or "").split(";")
            if u.strip()
        ]
        for url in urls.split(";"):
            url = url.strip()
            if url and url not in existing:
                existing.append(url)
                sources_added += 1
        by_app[app]["evidence_url"] = "; ".join(existing)

with open(main_path, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(main)

print("RESEARCH MATRIX UPDATED")
print("Correction values applied:", updated)
print("New evidence URLs added:", sources_added)
print("Apps updated:", len(apps_updated))
print("Apps:", ", ".join(sorted(apps_updated)))
print("Total rows preserved:", len(main))
print("Saved:", main_path)
