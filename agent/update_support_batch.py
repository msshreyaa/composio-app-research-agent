import csv

path = "research/research_results.csv"

updates = {
    "Zendesk": {
        "description": "Customer service platform for ticketing, messaging, help center and customer support operations.",
        "auth_methods": "OAuth 2.0; legacy API token and Basic authentication (being retired)",
        "access_model": "Commercial plans. API access requires a verified Zendesk user; OAuth client setup requires admin or Manage APIs permissions. API tokens are being retired by April 30, 2027.",
        "api_type": "REST",
        "api_breadth": "Broad APIs for tickets, users, organizations, groups, comments, attachments, Help Center, voice and other support resources.",
        "mcp_available": "Early access - Zendesk Bridge exposes a first-party MCP server for external AI agents; availability requires EAP access and admin configuration. Zendesk's separate MCP client is generally available.",
        "buildability_verdict": "High",
        "main_blocker": "Admin configuration and user permissions; API-token retirement requires OAuth migration; first-party external-agent MCP remains in early access.",
        "evidence_url": "https://developer.zendesk.com/api-reference/introduction/security-and-auth/; https://developer.zendesk.com/documentation/authentication/api-tokens-to-oauth/; https://support.zendesk.com/hc/en-us/articles/11400026079130-Connecting-external-AI-agents-to-the-Zendesk-MCP-server-or-Zendesk-AI-agents-EAP"
    },
    "Intercom": {
        "description": "Customer messaging and support platform with shared inbox, customer data, help center and AI support automation.",
        "auth_methods": "Access token for private apps; OAuth 2.0 for public apps",
        "access_model": "Self-serve developer workspace is free for development. Production API access requires an Intercom workspace and app setup; product capabilities and plan limits vary. MCP currently supports US-hosted workspaces.",
        "api_type": "REST",
        "api_breadth": "Broad API for contacts, companies, conversations, tickets, messages, data attributes, tags, teams, admins, articles and webhooks.",
        "mcp_available": "Yes - official remote Intercom MCP server; OAuth or bearer token; currently limited to US-hosted workspaces.",
        "buildability_verdict": "High",
        "main_blocker": "Workspace region restriction for MCP; app permissions and OAuth scopes govern data access; production use depends on workspace plan and limits.",
        "evidence_url": "https://developers.intercom.com/docs/build-an-integration/learn-more/authentication; https://developers.intercom.com/docs/references/rest-api/api.intercom.io; https://developers.intercom.com/docs/guides/mcp"
    },
    "Freshdesk": {
        "description": "Customer support and helpdesk platform for ticket management, customer conversations and service operations.",
        "auth_methods": "API key using Basic authentication",
        "access_model": "Self-serve API access for Freshdesk accounts; API key is available in agent profile settings. Official MCP is generally available on supported Freshdesk plans, with plan-based action allowances.",
        "api_type": "REST",
        "api_breadth": "API covers tickets, contacts, companies, agents, groups, forums, solutions, satisfaction ratings and other helpdesk resources.",
        "mcp_available": "Yes - official Freshworks MCP server; API-key authentication; generally available on supported Freshdesk versions and Growth, Pro and Enterprise plans with usage limits.",
        "buildability_verdict": "High",
        "main_blocker": "Requires an active Freshdesk account and API key; MCP actions have plan-based quotas and role permissions.",
        "evidence_url": "https://developers.freshdesk.com/api/; https://support.freshdesk.com/support/solutions/articles/50000012670; https://support.freshdesk.com/support/solutions/articles/50000014411-freshworks-mcp-security"
    },
    "Front": {
        "description": "Customer operations platform that unifies email, messaging and other communication channels into a collaborative inbox.",
        "auth_methods": "API token; OAuth 2.0",
        "access_model": "Self-serve for Front customers. API credentials and OAuth app registration are managed through Front developer settings; available features depend on the account plan and user role.",
        "api_type": "REST",
        "api_breadth": "API covers conversations, messages, contacts, teammates, inboxes, tags, rules, channels, drafts and related customer communication resources.",
        "mcp_available": "Yes - official Front MCP server; OAuth 2.1 with PKCE; user-scoped permissions. Separate Admin MCP supports configuration management.",
        "buildability_verdict": "High",
        "main_blocker": "OAuth app registration and user authorization required; tool access inherits Front user permissions; admin configuration requires separate Admin MCP.",
        "evidence_url": "https://dev.frontapp.com/reference/introduction; https://dev.frontapp.com/docs/mcp-server; https://help.front.com/en/articles/4883136"
    },
    "Pylon": {
        "description": "B2B customer support platform for managing customer issues, accounts, conversations and support workflows.",
        "auth_methods": "Bearer API token; OAuth 2.0 for MCP",
        "access_model": "Commercial workspace required. Only Pylon admins can create API tokens. MCP uses OAuth through a Pylon account and inherits the user's permissions.",
        "api_type": "REST",
        "api_breadth": "API supports customer and account records, issues and related support data; endpoint coverage is documented in the developer API reference.",
        "mcp_available": "Yes - official hosted Pylon MCP server; OAuth only; tools cover issues, accounts, contacts, knowledge base and other organization-enabled capabilities.",
        "buildability_verdict": "High",
        "main_blocker": "Admin required to create API tokens; MCP requires interactive OAuth and available tools vary by organization, permissions and feature flags.",
        "evidence_url": "https://docs.usepylon.com/pylon-docs/developer/api; https://docs.usepylon.com/pylon-docs/developer/api/authentication; https://support.usepylon.com/articles/2407390554-connecting-to-the-pylon-mcp-server"
    },
    "LiveAgent": {
        "description": "Helpdesk platform combining ticketing, live chat, call center, social messaging and customer support tools.",
        "auth_methods": "API token; OAuth 2.1 with PKCE for MCP; bearer token for MCP",
        "access_model": "Commercial LiveAgent account required. API documentation is public, but API credentials are generated within the account. MCP access depends on account availability and permissions; some AI-agent features have selected-account rollout.",
        "api_type": "REST",
        "api_breadth": "API supports tickets, customers, agents, departments and related helpdesk operations; API v4 adds endpoints beyond earlier versions.",
        "mcp_available": "Yes - built-in LiveAgent MCP server; OAuth 2.1 with PKCE or bearer token; access follows the connected agent's permissions.",
        "buildability_verdict": "High",
        "main_blocker": "Requires an authenticated LiveAgent account and agent credentials; API v4 coverage is still expanding; some AI-agent features have staged rollout.",
        "evidence_url": "https://support.liveagent.com/840770-Complete-API-reference; https://support.liveagent.com/647358-MCP-Integration-for-agents; https://www.liveagent.com/features/mcp-server/; https://www.liveagent.com/blog/liveagent-august-2026-product-update/"
    },
    "Plain": {
        "description": "Customer support platform for managing support threads, customers, help center content and workflows.",
        "auth_methods": "Machine-user API key (Bearer); OAuth 2.0 for MCP",
        "access_model": "Commercial Plain workspace required. Machine users and API keys are configured in workspace settings. MCP uses each user's Plain account and OAuth authorization.",
        "api_type": "GraphQL",
        "api_breadth": "GraphQL API provides access to support threads, customers, users, labels, components and related workspace data.",
        "mcp_available": "Yes - official hosted Plain MCP server; OAuth only; each user connects individually and inherits their Plain permissions.",
        "buildability_verdict": "High",
        "main_blocker": "Machine-user creation and API-key permissions require workspace access; MCP requires individual user OAuth and does not support shared API-key authentication.",
        "evidence_url": "https://plain.com/docs; https://help.plain.com/article/does-the-plain-mcp-server-support-api-key-authentication-h7d83qtfdzxo4h49x4oyklwx"
    },
    "Help Scout": {
        "description": "Customer support platform providing shared inbox, customer management, knowledge base and reporting tools.",
        "auth_methods": "OAuth 2.0 authorization code; client credentials",
        "access_model": "API access is included on Standard, Plus and Pro plans. OAuth app creation and an active invited user are required. MCP is available on plans with API access.",
        "api_type": "REST",
        "api_breadth": "Inbox API covers conversations, customers, users, teams, mailboxes, tags, workflows and related resources; Docs API provides knowledge base access.",
        "mcp_available": "Yes - official Help Scout MCP; OAuth sign-in; read-only for new connections. Reports require Plus or Pro; Docs tools require a Docs API key.",
        "buildability_verdict": "High",
        "main_blocker": "Paid plan with API access required; OAuth user must be active and invited; new MCP connections are read-only and some tools need separate Docs credentials or higher plans.",
        "evidence_url": "https://developer.helpscout.com/mailbox-api/; https://developer.helpscout.com/mailbox-api/overview/authentication/; https://docs.helpscout.com/article/1779-help-scout-mcp-server"
    },
    "Gorgias": {
        "description": "Customer support helpdesk focused on ecommerce brands, customer conversations, order context and automation.",
        "auth_methods": "API key for private apps; OAuth 2.0 for public apps",
        "access_model": "Commercial Gorgias account required. Private app API keys are generated within the workspace; public integrations must use OAuth. Official MCP is included across plans in open beta.",
        "api_type": "REST",
        "api_breadth": "API covers tickets, customers, users, teams, messages, tags, macros, rules, integrations and ecommerce-related customer data.",
        "mcp_available": "Yes - official Gorgias MCP in open beta; OAuth connection; available on all plans. Some write capabilities remain gated during beta rollout.",
        "buildability_verdict": "High",
        "main_blocker": "Requires a Gorgias workspace and authorized credentials; public integrations require OAuth; some MCP write tools are still rolling out.",
        "evidence_url": "https://developers.gorgias.com/reference/authentication; https://developers.gorgias.com/reference/list-tickets; https://helpcenter.gorgias.com/en-US/connect-your-ai-assistant-to-the-gorgias-mcp-6310546; https://updates.gorgias.com/publications/gorgias-mcp-is-now-in-open-beta"
    },
    "Gladly": {
        "description": "Customer service platform centered on unified customer profiles, conversations and omnichannel support.",
        "auth_methods": "API token with Basic authentication",
        "access_model": "Enterprise customer account required. An administrator must grant the API User permission before a user can generate API tokens. Sandbox access is available through Gladly.",
        "api_type": "REST",
        "api_breadth": "REST API supports customer profiles, conversations, tasks, agents, events and webhooks; Lookup API allows external customer data to be surfaced in the agent experience.",
        "mcp_available": "No first-party Gladly MCP server confirmed in reviewed official sources. Gladly can connect to external MCP servers through its MCP connection settings.",
        "buildability_verdict": "Medium",
        "main_blocker": "Enterprise account and administrator-granted API User permission required; API token is tied to a designated agent; rate and concurrency limits apply.",
        "evidence_url": "https://developer.gladly.com/rest/; https://help.gladly.com/docs/set-up-mcp-connections"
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

print("SUPPORT BATCH UPDATED")
print("Apps updated:", updated)
print("Total rows preserved:", len(rows))
print("Saved:", path)
print(", ".join(updates.keys()))
