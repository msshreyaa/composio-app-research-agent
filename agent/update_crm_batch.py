import csv

path = "research/research_results.csv"

updates = {
    "Pipedrive": {
        "description": "Sales CRM for managing leads, contacts, organizations, deals and sales activities.",
        "auth_methods": "API token; OAuth 2.0",
        "access_model": "Self-serve with a Pipedrive account; personal API tokens are available in the app. OAuth app registration is required for marketplace integrations. Native MCP is available on all plans, subject to plan-based token limits.",
        "api_type": "REST",
        "api_breadth": "Broad sales CRM API covering leads, deals, people, organizations, activities, users, products, notes, webhooks and related resources.",
        "mcp_available": "Yes - official native MCP server; OAuth connection; all plans, with usage limits based on plan.",
        "buildability_verdict": "High",
        "main_blocker": "API tokens are tied to a user and company; OAuth apps require registration; access remains subject to user permissions and plan-based usage limits.",
        "evidence_url": "https://developers.pipedrive.com/docs/api/v1; https://pipedrive.readme.io/docs/core-api-concepts-authentication; https://www.pipedrive.com/en/features/mcp-server"
    },
    "Attio": {
        "description": "Modern, customizable CRM platform for managing customer relationships, companies, people and go-to-market workflows.",
        "auth_methods": "Workspace API access token; OAuth 2.0",
        "access_model": "API keys and MCP are available on all plans. Workspace admins must create and scope API keys. OAuth apps require developer setup; publication is needed for users in other workspaces to authorize an app.",
        "api_type": "REST",
        "api_breadth": "Broad REST API for records, objects, attributes, lists, list entries, notes, tasks, comments, meetings, call recordings and webhooks.",
        "mcp_available": "Yes - official hosted Attio MCP; available on all plans and to all workspace members; authenticated actions respect workspace permissions.",
        "buildability_verdict": "High",
        "main_blocker": "Workspace admin required to create API keys; tokens need correct scopes. Cross-workspace OAuth apps require publication approval.",
        "evidence_url": "https://attio.com/platform/developers; https://attio.com/help/reference/apps/generating-an-api-key; https://attio.com/help/reference/attio-ai/attio-mcp; https://attio.com/legal/attio-developer-terms"
    },
    "Twenty": {
        "description": "Open-source, customizable CRM for managing people, companies, opportunities and custom business objects.",
        "auth_methods": "Bearer API key; OAuth for user-authorized access",
        "access_model": "Self-serve on Twenty Cloud or self-hosted. API keys are created in workspace Developer settings by users with the Developers permission. Custom API-key roles require the Organization plan on Twenty Cloud.",
        "api_type": "REST; GraphQL",
        "api_breadth": "Core API supports CRUD and queries for people, companies, opportunities and custom objects; Metadata API manages objects, fields and relations. REST and GraphQL are available.",
        "mcp_available": "Yes - workspace MCP endpoint on Twenty Cloud and self-hosted deployments; supports OAuth or API-key authentication.",
        "buildability_verdict": "High",
        "main_blocker": "Developer permission is required to create API keys; role permissions constrain access; self-hosted deployments require a reachable configured endpoint.",
        "evidence_url": "https://github.com/twentyhq/twenty/blob/main/packages/twenty-docs/developers/extend/api.mdx; https://github.com/twentyhq/twenty/blob/main/packages/twenty-docs/user-guide/ai/capabilities/mcp.mdx"
    },
    "Podio": {
        "description": "Work management and collaboration platform built around customizable workspaces, apps and items.",
        "auth_methods": "OAuth 2.0; app authentication; access and refresh tokens",
        "access_model": "API is available to both free and paid Podio accounts without an additional API charge within base rate limits. A Podio account and registered API application are required. Higher API limits may require a paid add-on.",
        "api_type": "REST",
        "api_breadth": "Broad API covering workspaces, organizations, apps, items, users, files, comments, tasks and webhooks; documentation describes the API as exposing the functionality used by the Podio frontend.",
        "mcp_available": "Beta - official hosted Podio MCP server at mcp.podio.com; read and write tools are available for evaluation, but behavior and limits may change.",
        "buildability_verdict": "High",
        "main_blocker": "OAuth application registration and user/app authorization are required; rate limits apply; MCP remains in beta.",
        "evidence_url": "https://developers.podio.com/; https://developers.podio.com/authentication; https://developers.podio.com/index/faq; https://www.progress.com/podio/documentation/using-podio/ai-and-mcp/podio-mcp-server-integration-guide"
    },
    "Zoho CRM": {
        "description": "CRM platform for managing leads, contacts, accounts, deals, sales activities and customer workflows.",
        "auth_methods": "OAuth 2.0 authorization code; self-client; client credentials; bearer access and refresh tokens",
        "access_model": "Self-serve with a Zoho CRM account and registered OAuth client. API credits and concurrency limits vary by CRM edition. MCP requires an account, compatible AI client and appropriate user permissions.",
        "api_type": "REST",
        "api_breadth": "Extensive CRM API for modules and records, metadata, search and query, bulk operations, users, workflow configuration and other CRM resources.",
        "mcp_available": "Yes - official Zoho CRM MCP; OAuth sign-in; actions are limited by CRM user permissions and consume the same API credits as standard API calls.",
        "buildability_verdict": "High",
        "main_blocker": "OAuth scopes, organization-specific tokens, edition-based API credits and concurrency limits; user permissions constrain MCP actions.",
        "evidence_url": "https://www.zoho.com/crm/developer/docs/api/v8/oauth-overview.html; https://www.zoho.com/crm/developer/docs/api/v8/auth-request.html; https://www.zoho.com/crm/developer/docs/api/v8/api-limits.html; https://www.zoho.com/crm/developer/docs/mcp/overview.html"
    },
    "Close": {
        "description": "Sales CRM focused on leads, contacts, opportunities and multichannel sales activities.",
        "auth_methods": "API key via HTTP Basic Auth; OAuth 2.0",
        "access_model": "Self-serve for Close customers. API keys can be generated in Settings > Developer > API Keys. OAuth applications are used for integrations where individual users authorize access.",
        "api_type": "REST",
        "api_breadth": "Broad sales API for leads, contacts, opportunities, activities, calls, emails, SMS, meetings and custom fields.",
        "mcp_available": "Yes - official remote MCP server at mcp.close.com/mcp; supports OAuth 2.0 Dynamic Client Registration and API-key authentication with explicit read/write scopes.",
        "buildability_verdict": "High",
        "main_blocker": "Requires a Close account and authorized user credentials; MCP scopes distinguish read, safe write and destructive write access.",
        "evidence_url": "https://developer.close.com/api/overview/; https://developer.close.com/integrations; https://developer.close.com/mcp/; https://help.close.com/integrations/close-mcp-server"
    },
    "Copper": {
        "description": "CRM platform for managing people, companies, leads, opportunities and customer relationships.",
        "auth_methods": "API key with user email; OAuth 2.0 for partner integrations",
        "access_model": "Self-serve API-key generation is available to Copper admins. OAuth integration registration requires contacting Copper's partner team. Official MCP is announced with a beta/waitlist; general availability is not confirmed.",
        "api_type": "REST",
        "api_breadth": "REST API covers most Copper resources, including people, companies, leads, opportunities and activities, with create, read, update and delete operations.",
        "mcp_available": "Announced / waitlist - Copper's official MCP page describes a limited beta and waitlist; general availability and broader AI-client support are not confirmed.",
        "buildability_verdict": "Medium-High",
        "main_blocker": "API-key creation requires an admin; OAuth requires partner registration with Copper; native MCP access is not yet confirmed as generally available.",
        "evidence_url": "https://developer.copper.com/; https://developer.copper.com/introduction/authentication.html; https://developer.copper.com/introduction/oauth/index.html; https://www.copper.com/mcp"
    },
    "DealCloud": {
        "description": "Relationship intelligence and deal management platform for private capital and financial services organizations.",
        "auth_methods": "API key; OAuth 2.0 client credentials bearer token",
        "access_model": "Commercial enterprise platform. API access must be enabled by an organization admin through user-group permissions. MCP requires a DealCloud with Celeste license and designated MCP permissions.",
        "api_type": "REST",
        "api_breadth": "Broad REST APIs organized around authentication, user management, schema, data, backups, publications and relationship intelligence; tenant-specific Swagger documentation is available.",
        "mcp_available": "Yes - official DealCloud MCP, but gated by Celeste licensing and user-group permissions. Read access is provided by default; write tools can be enabled by an administrator.",
        "buildability_verdict": "Medium-Low",
        "main_blocker": "Commercial license and tenant access are required; API permissions must be enabled by admins; MCP specifically requires Celeste licensing and MCP access assignment.",
        "evidence_url": "https://api.docs.dealcloud.com/docs; https://api.docs.dealcloud.com/docs/apikeys; https://api.docs.dealcloud.com/docs/token; https://api.docs.dealcloud.com/mcp/getting-started; https://api.docs.dealcloud.com/mcp/connections"
    }
}

with open(path, encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    fields = list(reader.fieldnames)

updated = 0
for row in rows:
    name = row["app_name"].strip()
    if name in updates:
        for field, value in updates[name].items():
            row[field] = value
        updated += 1

with open(path, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("CRM BATCH UPDATED")
print("Apps updated:", updated)
print("Total rows preserved:", len(rows))
print("Saved:", path)
print("Apps:", ", ".join(updates.keys()))
