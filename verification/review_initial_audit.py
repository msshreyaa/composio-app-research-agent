import csv

path = "verification/initial_accuracy_audit.csv"

reviews = {
    "HubSpot": {
        "description": ("Correct", "", "CRM description is consistent with the platform documentation.", "https://developers.hubspot.com/developer-platform-basics"),
        "auth_methods": ("Partially correct", "OAuth 2.0 for public/project apps; Service Keys for account-level system-to-system integrations; legacy private app tokens for existing integrations.", "Authentication options have changed. New legacy private-app creation has been disabled; Service Keys are the recommended replacement for lightweight system-to-system integrations.", "https://developers.hubspot.com/changelog/service-keys; https://developers.hubspot.com/changelog/legacy-private-app-creation-sunset"),
        "access_model": ("Partially correct", "Account-level Service Keys require appropriate Developer Tools access; OAuth apps require app setup and user authorization.", "The original access description needs updating for the current Service Keys and Projects model.", "https://developers.hubspot.com/changelog/service-keys"),
        "api_type": ("Partially verified", "", "REST APIs are documented. Other API interfaces need endpoint-level review.", "https://developers.hubspot.com/developer-platform-basics"),
        "api_breadth": ("Partially verified", "", "The broad CRM API claim needs a more detailed endpoint-level audit.", "https://developers.hubspot.com/developer-platform-basics"),
        "mcp_available": ("Partially verified", "", "MCP was reported in the original research, but the specific remote and local server availability claims need separate source checks.", "https://developers.hubspot.com/developer-platform-basics"),
        "buildability_verdict": ("Assessment - not objectively verifiable", "", "This is our evaluation based on access, API coverage and implementation effort, not a vendor fact.", ""),
        "main_blocker": ("Partially correct", "Access depends on app type, scopes, account permissions and the selected authentication flow.", "The original blocker is plausible but needs endpoint-specific validation, especially for MCP and sensitive data.", "https://developers.hubspot.com/changelog/service-keys")
    },
    "Salesforce": {
        "description": ("Partially verified", "", "General CRM description; not independently audited in this pass.", "https://developer.salesforce.com/docs/platform/api-rest/guide/intro-oauth-and-connected-apps.html"),
        "auth_methods": ("Verified", "OAuth 2.0 using an External Client App or an existing Connected App.", "Official REST API documentation specifies OAuth 2.0. Creating new Connected Apps is restricted as of Spring 2026; External Client Apps are recommended.", "https://developer.salesforce.com/docs/platform/api-rest/guide/intro-oauth-and-connected-apps.html"),
        "access_model": ("Partially verified", "", "Developer Edition and edition-level API availability need a separate check before claiming universal free self-serve access.", "https://developer.salesforce.com/docs/platform/api-rest/guide/intro-oauth-and-connected-apps.html"),
        "api_type": ("Partially verified", "REST API confirmed; other API families require separate endpoint-level confirmation.", "REST is confirmed. The broader list of API types was not fully checked in this audit.", "https://developer.salesforce.com/docs/platform/api-rest/guide/intro-oauth-and-connected-apps.html"),
        "api_breadth": ("Partially verified", "", "Broad API capability is plausible, but the listed resource coverage needs endpoint-level sampling.", "https://developer.salesforce.com/docs/platform/api-rest/guide/intro-oauth-and-connected-apps.html"),
        "mcp_available": ("Unverified", "", "No official source was checked in this audit to establish Salesforce MCP availability.", ""),
        "buildability_verdict": ("Assessment - not objectively verifiable", "", "Our evaluation, not a vendor fact.", ""),
        "main_blocker": ("Partially correct", "Requires an authorized Salesforce org, OAuth client configuration, access tokens and appropriate permissions.", "OAuth client setup is documented; edition and permission restrictions need checking for the target use case.", "https://developer.salesforce.com/docs/platform/api-rest/guide/intro-oauth-and-connected-apps.html")
    },
    "Salesforce Commerce Cloud": {
        "description": ("Verified", "", "SCAPI is documented as the B2C Commerce API for storefronts, merchant tools and integrations.", "https://developer.salesforce.com/docs/commerce/commerce-api/guide/scapi-get-started.html"),
        "auth_methods": ("Verified", "OAuth 2.1-based authorization; JWT bearer access tokens. Shopper APIs use SLAS and Admin APIs use Account Manager.", "Official authorization documentation describes the distinct Shopper and Admin authentication flows.", "https://developer.salesforce.com/docs/commerce/commerce-api/guide/authorization"),
        "access_model": ("Verified", "Available at no extra API cost for B2C Commerce customers; requires an eligible Commerce environment and API client configuration.", "Official getting-started page explicitly states no extra API cost for B2C Commerce customers.", "https://developer.salesforce.com/docs/commerce/commerce-api/guide/scapi-get-started.html"),
        "api_type": ("Verified", "REST", "SCAPI is explicitly described as a set of RESTful APIs.", "https://developer.salesforce.com/docs/commerce/commerce-api/guide/scapi-get-started.html"),
        "api_breadth": ("Verified", "Shopper APIs for customer-facing storefront workflows and Admin APIs for merchant-facing operations.", "Official documentation distinguishes Shopper and Admin API families.", "https://developer.salesforce.com/docs/commerce/commerce-api/guide/scapi-get-started.html"),
        "mcp_available": ("Unverified", "", "No official MCP source was checked in this audit.", ""),
        "buildability_verdict": ("Assessment - not objectively verifiable", "", "Our evaluation, not a vendor fact.", ""),
        "main_blocker": ("Verified", "Requires a B2C Commerce environment, API client configuration, scopes and the correct Shopper or Admin authorization flow.", "These setup and authorization requirements are documented by Salesforce.", "https://developer.salesforce.com/docs/commerce/commerce-api/guide/authorization; https://developer.salesforce.com/docs/commerce/commerce-api/guide/authorization-for-admin-apis.html")
    },
    "Binance": {
        "description": ("Partially verified", "", "The official developer documentation confirms exchange APIs; the exact description was not fully audited.", "https://developers.binance.com/en/docs/introduction"),
        "auth_methods": ("Verified", "API key with HMAC, RSA or Ed25519 request signing; selected interfaces also use session-based authentication.", "Official Binance documentation lists these authentication mechanisms.", "https://developers.binance.com/en/docs/introduction; https://developers.binance.com/en/docs/products/spot/rest-api"),
        "access_model": ("Unverified", "", "Account verification, 2FA and regional restrictions were not independently verified in this pass.", ""),
        "api_type": ("Partially correct", "REST, WebSocket APIs and streams, FIX APIs, and SBE data format.", "The previous entry omitted FIX and SBE. SBE is a binary encoding format, not a separate API transport.", "https://developers.binance.com/en/docs/introduction"),
        "api_breadth": ("Partially verified", "", "Official docs show multiple product interfaces; detailed endpoint breadth still needs sampling.", "https://developers.binance.com/en/docs/introduction; https://developers.binance.com/en/docs/products/spot/rest-api"),
        "mcp_available": ("Unverified", "", "No official Binance MCP source was checked in this audit.", ""),
        "buildability_verdict": ("Assessment - not objectively verifiable", "", "Our evaluation, not a vendor fact.", ""),
        "main_blocker": ("Partially verified", "Signed-request requirements, API-key permissions, timestamps, rate limits and operational safeguards.", "Official Spot REST documentation confirms signed endpoints, API-key permissions and timing requirements. Account onboarding requirements remain unchecked.", "https://developers.binance.com/en/docs/products/spot/rest-api")
    },
    "Consensus": {
        "description": ("Partially verified", "", "The API documentation confirms academic research search and paper retrieval; broader product positioning was not fully audited.", "https://help.consensus.app/en/articles/16516328-the-consensus-api"),
        "auth_methods": ("Verified", "API key passed in the x-api-key request header.", "The official API instructions specify this header.", "https://help.consensus.app/en/articles/16516328-the-consensus-api"),
        "access_model": ("Verified", "API access through the account dashboard; API, MCP and web-app usage share the plan's monthly allowance.", "The official help page explains account-based key creation and plan-based usage.", "https://help.consensus.app/en/articles/16516328-the-consensus-api"),
        "api_type": ("Verified", "REST API and official MCP server.", "Official API and MCP documentation are available.", "https://help.consensus.app/en/articles/16516328-the-consensus-api; https://docs.consensus.app/docs/mcp"),
        "api_breadth": ("Partially verified", "Research search endpoint with filters including publication date, study type, sample size, citations, journal and academic field.", "The official help article documents these search capabilities; full endpoint breadth was not independently audited.", "https://help.consensus.app/en/articles/16516328-the-consensus-api"),
        "mcp_available": ("Verified", "Yes - official Consensus MCP server.", "Official MCP documentation provides the server URL and connection instructions.", "https://docs.consensus.app/docs/mcp"),
        "buildability_verdict": ("Assessment - not objectively verifiable", "", "Our evaluation, not a vendor fact.", ""),
        "main_blocker": ("Verified", "Plan-based shared usage allowance and rate limit of one request per second.", "The official API help page documents usage limits and rate limiting.", "https://help.consensus.app/en/articles/16516328-the-consensus-api")
    },
    "Otter AI": {
        "description": ("Partially verified", "", "The official API page confirms meeting conversations, transcripts and related data access; broader positioning was not fully audited.", "https://help.otter.ai/hc/en-us/articles/36130822688279-Otter-ai-Public-API"),
        "auth_methods": ("Verified", "API key using Bearer token authentication.", "Official API instructions specify the Authorization: Bearer header.", "https://help.otter.ai/hc/en-us/articles/36130822688279-Otter-ai-Public-API"),
        "access_model": ("Verified", "Public API available to Enterprise workspaces; admin permissions may be required.", "Explicitly stated in Otter's official API documentation.", "https://help.otter.ai/hc/en-us/articles/36130822688279-Otter-ai-Public-API"),
        "api_type": ("Verified", "REST", "The public API documentation describes HTTP API requests and endpoints.", "https://help.otter.ai/hc/en-us/articles/36130822688279-Otter-ai-Public-API"),
        "api_breadth": ("Verified", "Channels, conversations, transcripts, audio, action items, insights, outlines and workspace details.", "These resources are explicitly listed in the official API documentation.", "https://help.otter.ai/hc/en-us/articles/36130822688279-Otter-ai-Public-API"),
        "mcp_available": ("Unverified", "", "No official Otter MCP source was checked in this audit.", ""),
        "buildability_verdict": ("Assessment - not objectively verifiable", "", "Our evaluation, not a vendor fact.", ""),
        "main_blocker": ("Verified", "Enterprise workspace requirement, possible admin enablement and rate limit of 10 requests per second.", "The official API page documents Enterprise availability, admin permissions and rate limits.", "https://help.otter.ai/hc/en-us/articles/36130822688279-Otter-ai-Public-API")
    },
    "PitchBook": {
        "description": ("Partially verified", "", "The official API page confirms access to PitchBook company and investment data; full product description was not audited.", "https://pitchbook.com/help/PitchBook-api"),
        "auth_methods": ("Verified", "API key or authentication token, established during API onboarding.", "PitchBook's official API page describes these connection methods.", "https://pitchbook.com/help/PitchBook-api"),
        "access_model": ("Verified", "Separate API offering requiring a standalone contract; access is arranged through the Direct Data team.", "Explicitly stated in the official API page.", "https://pitchbook.com/help/PitchBook-api"),
        "api_type": ("Verified", "REST", "PitchBook explicitly describes its API as a RESTful implementation.", "https://pitchbook.com/help/PitchBook-api"),
        "api_breadth": ("Partially verified", "Relational endpoints include financing details, deal information and other entity data.", "The public page gives examples but does not expose the complete endpoint catalogue.", "https://pitchbook.com/help/PitchBook-api"),
        "mcp_available": ("Unverified", "", "No official PitchBook MCP source was checked in this audit.", ""),
        "buildability_verdict": ("Assessment - not objectively verifiable", "", "Our evaluation, not a vendor fact.", ""),
        "main_blocker": ("Verified", "Standalone commercial contract and Direct Data onboarding are required to establish API access.", "Explicitly described by PitchBook.", "https://pitchbook.com/help/PitchBook-api")
    }
}

with open(path, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    fields = list(reader.fieldnames)

for extra in ["review_source_urls"]:
    if extra not in fields:
        fields.append(extra)

updated = 0
for row in rows:
    app = row.get("app_name", "").strip()
    field = row.get("field", "").strip()

    if app in reviews and field in reviews[app]:
        status, correction, note, urls = reviews[app][field]
        row["verification_status"] = status
        row["corrected_value"] = correction
        row["review_notes"] = note
        row["review_source_urls"] = urls
        updated += 1

with open(path, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("AUDIT REVIEW UPDATED")
print("Claims reviewed:", updated)
print("Total audit rows:", len(rows))
print("Saved:", path)
print("\nStatus summary:")
from collections import Counter
counts = Counter(r["verification_status"] for r in rows)
for status, count in counts.items():
    print(status + ":", count)
