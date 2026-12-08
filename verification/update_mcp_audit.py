import csv

path = "verification/initial_accuracy_audit.csv"

updates = {
    ("Salesforce", "mcp_available"): (
        "Verified",
        "Yes - official hosted Salesforce MCP Server, with access controlled by registered agent, org permissions and billing configuration.",
        "https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/salesforce-mcp-server.html"
    ),
    ("HubSpot", "mcp_available"): (
        "Verified",
        "Yes - remote HubSpot MCP server for CRM data and a separate Developer MCP server for local app development.",
        "https://developers.hubspot.com/docs/apps/developer-platform/build-apps/integrate-with-the-remote-hubspot-mcp-server"
    ),
    ("Binance", "mcp_available"): (
        "Verified",
        "Yes - official Binance Agentic MCP endpoint; access depends on authorization scopes, account eligibility and regional availability.",
        "https://www.binance.com/en/support/faq/detail/7a6e676e36fb455d96478932cb12d9f3"
    ),
    ("Consensus", "mcp_available"): (
        "Verified",
        "Yes - official Consensus MCP server; supports OAuth connections and plan-based usage.",
        "https://docs.consensus.app/docs/mcp"
    ),
    ("Otter AI", "mcp_available"): (
        "Verified",
        "Yes - official Otter MCP server using OAuth; available integrations and workspace permissions may vary.",
        "https://help.otter.ai/hc/en-us/articles/35287607569687-Otter-MCP-Server"
    ),
    ("Salesforce Commerce Cloud", "mcp_available"): (
        "Partially verified",
        "Salesforce offers a hosted MCP server across Salesforce clouds, but specific Commerce Cloud tool coverage needs confirmation.",
        "https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/salesforce-mcp-server.html"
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
        status, correction, url = updates[key]
        row["verification_status"] = status
        row["corrected_value"] = correction
        row["review_notes"] = "Updated after checking official product documentation."
        row["review_source_urls"] = url
        count += 1

with open(path, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("MCP AUDIT CORRECTED")
print("Rows updated:", count)
print("Saved:", path)
