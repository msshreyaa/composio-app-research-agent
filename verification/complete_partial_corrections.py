import csv

path = "verification/initial_accuracy_audit.csv"

updates = {
    ("Salesforce", "description"): (
        "Enterprise cloud CRM platform for managing customer, sales and business data.",
        "https://www.salesforce.com/; https://developer.salesforce.com/docs/platform/api-rest/guide/intro-what-is-rest-api.html"
    ),
    ("Salesforce", "access_model"): (
        "Developer Edition provides a free development environment; API availability depends on Salesforce edition and user API permissions.",
        "https://developer.salesforce.com/docs/platform/api-rest/guide/intro-rest-compatible-editions.html"
    ),
    ("Salesforce", "api_breadth"): (
        "Broad platform API surface covering records, queries, metadata, analytics, bulk operations, GraphQL and event integrations.",
        "https://help.salesforce.com/s/articleView?id=platform.integrate_what_is_api.htm"
    ),
    ("HubSpot", "api_type"): (
        "REST APIs across CRM, marketing, CMS, automation and other platform services.",
        "https://developers.hubspot.com/developer-platform-basics"
    ),
    ("HubSpot", "api_breadth"): (
        "Broad REST API surface for CRM objects, contacts, companies, deals, tickets, associations, webhooks and other platform services.",
        "https://developers.hubspot.com/docs/api-reference/overview"
    ),
    ("Binance", "description"): (
        "Cryptocurrency exchange providing APIs for market data, account management, trading and real-time data streams.",
        "https://developers.binance.com/en/docs/introduction"
    ),
    ("Binance", "api_breadth"): (
        "APIs cover public market data, account information, order placement and management, trading, and real-time user and market streams.",
        "https://developers.binance.com/en/docs/products/spot/rest-api; https://github.com/binance/binance-spot-api-docs"
    ),
    ("PitchBook", "description"): (
        "Private and public capital markets data and research platform covering companies, investors, deals, funds and financial activity.",
        "https://pitchbook.com/data"
    ),
    ("Otter AI", "description"): (
        "AI meeting assistant that records and transcribes conversations and generates summaries, action items and meeting insights.",
        "https://otter.ai/"
    ),
    ("Consensus", "description"): (
        "AI-powered academic search engine that helps users find, understand and synthesize scientific research.",
        "https://help.consensus.app/en/articles/9922673-how-consensus-works"
    )
}

with open(path, encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    fields = list(reader.fieldnames)

if "review_source_urls" not in fields:
    fields.append("review_source_urls")

count = 0
for row in rows:
    key = (row["app_name"].strip(), row["field"].strip())
    if key in updates:
        correction, urls = updates[key]
        row["corrected_value"] = correction
        row["review_source_urls"] = urls
        row["review_notes"] = "Correction populated with official product or developer documentation."
        count += 1

with open(path, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("CORRECTIONS POPULATED")
print("Rows updated:", count)
print("Saved:", path)
