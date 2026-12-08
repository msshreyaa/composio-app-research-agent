import csv

FILE = "research/research_results.csv"

updates = {
    "Salesforce": {
        "description": "Enterprise CRM platform with APIs for accessing and managing organization data.",
        "auth_methods": "OAuth 2.0; bearer access tokens",
        "access_model": "Developer Edition available free for testing; API access depends on Salesforce edition and user permissions.",
        "api_type": "REST; SOAP; Bulk; Streaming",
        "api_breadth": "Broad platform APIs for records, queries, metadata, bulk operations and events.",
        "mcp_available": "Not confirmed in reviewed official sources",
        "buildability_verdict": "High",
        "main_blocker": "Requires an API-enabled Salesforce org, suitable user permissions and OAuth app configuration.",
        "evidence_url": "https://developer.salesforce.com/docs/platform/api-rest/guide/quickstart.html; https://developer.salesforce.com/docs/platform/api-rest/guide/intro-oauth-and-connected-apps.html; https://developer.salesforce.com/docs/platform/api-rest/guide/intro-rest-compatible-editions.html"
    },
    "Salesforce Commerce Cloud": {
        "description": "Commerce platform APIs for customer-facing storefronts and merchant administration.",
        "auth_methods": "OAuth 2.1; JWT bearer access tokens",
        "access_model": "SCAPI is available to B2C Commerce customers at no extra API charge; API client and platform access setup required.",
        "api_type": "REST",
        "api_breadth": "Shopper APIs for storefronts and Admin APIs for backend operations, products and commerce management.",
        "mcp_available": "Not confirmed in reviewed official sources",
        "buildability_verdict": "Medium-High",
        "main_blocker": "Requires a B2C Commerce environment, client configuration, scopes and the correct Shopper or Admin authorization flow.",
        "evidence_url": "https://developer.salesforce.com/docs/commerce/commerce-api/guide/scapi-get-started.html; https://developer.salesforce.com/docs/commerce/commerce-api/guide/authorization"
    },
    "Binance": {
        "description": "Cryptocurrency exchange with APIs for market data, account operations and trading.",
        "auth_methods": "API key; signed requests (product-specific signing methods)",
        "access_model": "API documentation is public; account API-key creation requires identity verification, account activation and 2FA.",
        "api_type": "REST; WebSocket and other product-specific interfaces",
        "api_breadth": "Multiple product APIs covering market data, account operations, trading and streaming.",
        "mcp_available": "Not confirmed in reviewed official sources",
        "buildability_verdict": "Medium-High",
        "main_blocker": "Account verification, API permissions, signing requirements, rate limits and financial-operation safeguards.",
        "evidence_url": "https://developers.binance.com/en/docs/introduction; https://www.binance.com/en/support/faq/detail/360002502072"
    },
    "Consensus": {
        "description": "AI-powered academic research search platform for finding and retrieving scientific papers.",
        "auth_methods": "API key (x-api-key header)",
        "access_model": "API key managed through the account dashboard; API and MCP usage share plan-based monthly allowances.",
        "api_type": "REST; MCP",
        "api_breadth": "Research search API with filters for publication date, study type, sample size, citations, journal and other criteria.",
        "mcp_available": "Yes - official MCP clients can be managed through the API & MCP Dashboard.",
        "buildability_verdict": "High",
        "main_blocker": "Usage is limited by the account plan; additional usage may require a paid plan or additional billing.",
        "evidence_url": "https://help.consensus.app/en/articles/16516328-the-consensus-api"
    },
    "Otter AI": {
        "description": "AI meeting assistant that provides transcription, summaries and conversation insights.",
        "auth_methods": "API key; Bearer token",
        "access_model": "Public API available to Enterprise workspaces; admin permissions or account-manager enablement may be required.",
        "api_type": "REST",
        "api_breadth": "API provides access to channels, conversations, transcripts, audio, action items, insights, outlines and workspace details.",
        "mcp_available": "Not confirmed in reviewed official sources",
        "buildability_verdict": "Medium",
        "main_blocker": "Enterprise-plan restriction, workspace permissions and API-key access; rate limits apply.",
        "evidence_url": "https://help.otter.ai/hc/en-us/articles/36130822688279-Otter-ai-Public-API; https://help.otter.ai/hc/en-us/articles/4412365535895-Does-Otter-offer-an-open-API"
    },
    "PitchBook": {
        "description": "Financial data platform covering private companies, deals, investors and capital markets.",
        "auth_methods": "API key or authentication token (configured during API onboarding)",
        "access_model": "Separate API offering requiring a standalone contract and access arrangement with the Direct Data team.",
        "api_type": "REST",
        "api_breadth": "Relational endpoints for company and investment data, financing details, deals and related datasets.",
        "mcp_available": "Not confirmed in reviewed official sources",
        "buildability_verdict": "Medium-Low",
        "main_blocker": "Commercial contract and provider-mediated API onboarding; endpoint and data access depend on the agreement.",
        "evidence_url": "https://pitchbook.com/help/PitchBook-api"
    }
}

with open(FILE, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    rows = list(reader)

if not fieldnames:
    raise ValueError("Research CSV has no header.")

required = ["app_name"] + list(next(iter(updates.values())).keys())
missing_columns = [c for c in required if c not in fieldnames]

if missing_columns:
    raise ValueError("Missing columns in research_results.csv: " + ", ".join(missing_columns))

updated = []
found = set()

for row in rows:
    name = row.get("app_name", "").strip()
    if name in updates:
        row.update(updates[name])
        found.add(name)
        if "evidence_notes" in fieldnames:
            row["evidence_notes"] = (
                "Manually researched from official documentation. "
                "MCP marked unconfirmed where no official confirmation was established. "
                "Review findings and access conditions before final submission."
            )
        updated.append(name)

with open(FILE, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("RESEARCH CSV UPDATED")
print("Rows updated:", len(updated))
print("Apps:", ", ".join(updated))
print("Apps not found:", ", ".join(sorted(set(updates) - found)) or "None")
print("Total rows preserved:", len(rows))
print("Paygent Connect: left unchanged - identity unresolved")
print("Saved:", FILE)
