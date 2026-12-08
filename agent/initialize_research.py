
import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

APPS_FILE = PROJECT_DIR / "data" / "apps.csv"
SCHEMA_FILE = PROJECT_DIR / "research" / "research_schema.csv"
OUTPUT_FILE = PROJECT_DIR / "research" / "research_results.csv"

# Read the research template headers
with open(SCHEMA_FILE, "r", encoding="utf-8", newline="") as file:
    headers = next(csv.reader(file))

# Read the original list of 100 apps
with open(APPS_FILE, "r", encoding="utf-8", newline="") as file:
    apps = list(csv.DictReader(file))

# Create one empty research row for each app
with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=headers)
    writer.writeheader()

    for app in apps:
        writer.writerow({
            "app_name": app["app_name"],
            "category": app["category"]
        })

print("Research dataset initialized successfully!")
print(f"Total apps: {len(apps)}")
print(f"Output saved at: {OUTPUT_FILE}")
