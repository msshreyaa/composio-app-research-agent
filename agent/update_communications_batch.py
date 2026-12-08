import csv

path = "research/research_results.csv"

updates = {
    "Slack": {
        "description": "Business messaging and collaboration platform for channels, direct messages, files and workflow automation.",
        "auth_methods": "OAuth 2.0; bot tokens; user tokens; app-level tokens",
        "access_model": "Self-serve developer platform. Developers can create apps and use free sandbox workspaces; production installation may require workspace-admin approval and scopes. API rate limits vary by method and app distribution.",
        "api_type": "HTTP RPC-style Web API; Events API; Socket Mode",
        "api_breadth": "Extensive methods for messages, conversations, users, files, reactions, search, workflows, admin and enterprise data; real-time events and interactive features.",
        "mcp_available": "Yes - official hosted Slack MCP server at mcp.slack.com/mcp; OAuth 2.0; workspace-admin approval may be required.",
        "buildability_verdict": "High",
        "main_blocker": "OAuth scopes and workspace-admin approval; rate limits and restricted access to some workspace or enterprise data.",
        "evidence_url": "https://docs.slack.dev/apis/web-api/; https://docs.slack.dev/authentication/installing-with-oauth/; https://docs.slack.dev/ai/slack-mcp-server/"
    },
    "Twilio": {
        "description": "Cloud communications platform providing programmable SMS, voice, video, messaging and contact-center APIs.",
        "auth_methods": "API key and secret; Account SID and Auth Token (Basic); OAuth 2.0 for supported products",
        "access_model": "Self-serve account and trial available. API credentials are created in Twilio Console. Trial accounts have product and usage restrictions; paid usage and regulatory requirements apply to some services and destinations.",
        "api_type": "REST; product-specific WebSocket and event interfaces",
        "api_breadth": "Broad APIs across messaging, SMS, voice, phone numbers, video, conversations, Verify, Lookup, account management and other communications products.",
        "mcp_available": "Yes - official Twilio Docs MCP in public beta; read-only documentation search and retrieval across public API specifications. It does not authenticate to a Twilio account or execute API actions.",
        "buildability_verdict": "High",
        "main_blocker": "Account credentials and product-specific permissions; trial restrictions, regional and regulatory requirements, rate limits and usage costs. Documentation MCP cannot execute account operations.",
        "evidence_url": "https://www.twilio.com/docs/iam/api; https://www.twilio.com/docs/usage/requests-to-twilio; https://www.twilio.com/docs/ai/mcp"
    },
    "Zoho Cliq": {
        "description": "Team communication platform for business messaging, channels, bots, calls and workflow collaboration.",
        "auth_methods": "OAuth 2.0; application tokens for selected integration components",
        "access_model": "Self-serve Zoho developer platform. Developers register applications in Zoho API Console; organization and user permissions govern access. MCP setup requires Zoho credentials and a configured MCP server.",
        "api_type": "REST",
        "api_breadth": "REST API v3 covers chats, messages, channels, users, bots, slash commands, functions, extensions, datastores and programmable chat operations.",
        "mcp_available": "Yes - official Zoho Cliq MCP through Zoho MCP; OAuth and user-level permissions; tools can be configured for channels, threads, users, messages and bots.",
        "buildability_verdict": "High",
        "main_blocker": "OAuth client registration, organization permissions and API scopes; MCP tools must be configured and authorized in Zoho MCP.",
        "evidence_url": "https://www.zoho.com/cliq/help/restapi/v3/introduction/; https://www.zoho.com/cliq/help/restapi/v3/oauth/; https://www.zoho.com/cliq/help/platform/zoho-cliq-mcp.html; https://www.zoho.com/cliq/help/platform/zoho-cliq-mcp-tools.html"
    },
    "Lark": {
        "description": "Enterprise collaboration suite combining messaging, meetings, calendar, documents, email and workplace applications.",
        "auth_methods": "App ID and App Secret; tenant_access_token; user_access_token; OAuth 2.0",
        "access_model": "Self-serve developer platform with custom app creation. Apps need relevant permissions and may require organization-admin approval or publication for tenant-wide use. API access is governed by app scopes and tenant policies.",
        "api_type": "REST",
        "api_breadth": "Broad Open Platform APIs for messaging, contacts, calendar, documents, drive, tasks, approval, meetings, Base and organization management.",
        "mcp_available": "Yes - official Lark OpenAPI MCP on GitHub; beta status. Requires creating a Lark app and granting the required API permissions.",
        "buildability_verdict": "High",
        "main_blocker": "App creation, permission scopes and tenant-admin approval; access tokens expire and must be refreshed; official MCP remains in beta.",
        "evidence_url": "https://open.larksuite.com/document/server-docs/getting-started/terminology; https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/tenant_access_token; https://github.com/larksuite/lark-openapi-mcp"
    },
    "Pumble": {
        "description": "Team messaging and collaboration platform with channels, direct messages, calls and integrations.",
        "auth_methods": "API key; user token and bot token for MCP app integration",
        "access_model": "API addon is available on all plans. Workspace owners, admins and members can install it and generate API keys. Custom MCP apps require workspace app configuration and selected scopes.",
        "api_type": "REST",
        "api_breadth": "Documented API supports messaging, reactions and selected workspace operations; MCP tools additionally cover channels, users, messages, threads, scheduled messages and calls.",
        "mcp_available": "Yes - official hosted Pumble MCP at mcp.pumble.com/mcp; requires a custom workspace app, app key, user or bot token and selected scopes.",
        "buildability_verdict": "High",
        "main_blocker": "API addon must be installed; MCP app and user/bot scopes must be configured; available tools depend on granted permissions.",
        "evidence_url": "https://pumble.com/help/integrations/automation-workflow-integrations/api-keys-integration/; https://pumble.com/help/integrations/automation-workflow-integrations/how-to-use-the-pumble-mcp-server/"
    },
    "Discord": {
        "description": "Community communication platform built around servers, text and voice channels, direct messages and developer bots.",
        "auth_methods": "Bot token; OAuth 2.0 bearer token; Basic authentication for OAuth token endpoints",
        "access_model": "Self-serve developer portal and bot creation. Bots can be added to servers with appropriate permissions; privileged intents and app verification may be required for broader distribution or access.",
        "api_type": "REST HTTP API; Gateway WebSocket API",
        "api_breadth": "Broad platform API for guilds, channels, messages, users, roles, permissions, interactions, webhooks, applications and real-time events.",
        "mcp_available": "No official Discord MCP server confirmed. Community-built MCP servers exist and generally use Discord bot tokens and granted server permissions.",
        "buildability_verdict": "High",
        "main_blocker": "Bot must be installed in the target server with required permissions; privileged intents and verification can restrict access; community MCP servers require separate security review.",
        "evidence_url": "https://discord.com/developers/docs/reference; https://discord.com/developers/docs/topics/oauth2; https://discord.com/developers/docs/topics/gateway"
    },
    "Telegram": {
        "description": "Cloud messaging platform with bot automation, channels, groups and developer interfaces.",
        "auth_methods": "Bot API token; MTProto API ID and API hash for client applications",
        "access_model": "Self-serve. Bot tokens are created through BotFather and Bot API documentation is public. Bots are limited by bot permissions and cannot access arbitrary user conversations; MTProto client applications require API credentials.",
        "api_type": "HTTP-based Bot API; MTProto client API",
        "api_breadth": "Bot API supports messages, chats, groups, channels, files, inline queries, payments, business features, commands and webhooks; MTProto exposes broader Telegram client functionality.",
        "mcp_available": "No official Telegram MCP server confirmed in reviewed official documentation; third-party MCP implementations exist.",
        "buildability_verdict": "High",
        "main_blocker": "Bot access is limited to chats where the bot is present and permitted; user privacy, bot API limits and restrictions on certain group or channel operations apply.",
        "evidence_url": "https://core.telegram.org/bots/api; https://core.telegram.org/bots/features; https://core.telegram.org/api/obtaining_api_id"
    },
    "WhatsApp Business": {
        "description": "Business messaging platform for customer communication, notifications, support and commerce through WhatsApp.",
        "auth_methods": "Meta access tokens; system-user access tokens; OAuth-based Embedded Signup for partner onboarding",
        "access_model": "Self-serve test setup through Meta developer tools, but production requires a Meta business portfolio, WhatsApp Business Account, phone-number registration and relevant permissions. Business verification, app review or Tech Provider onboarding may be required depending on use case.",
        "api_type": "REST Graph API; webhooks",
        "api_breadth": "Cloud API supports sending and receiving messages, templates, media, phone-number management and calling; Business Management API manages business accounts and assets.",
        "mcp_available": "No official Meta-hosted WhatsApp Business MCP server confirmed in reviewed official documentation; third-party integrations may wrap the Graph API.",
        "buildability_verdict": "Medium-High",
        "main_blocker": "Business onboarding, phone-number registration, access-token permissions, template approval, messaging policies and usage-based pricing.",
        "evidence_url": "https://developers.facebook.com/documentation/business-messaging/whatsapp/overview; https://whatsappbusiness.com/developers/developer-hub/"
    },
    "Aircall": {
        "description": "Cloud phone system and business communications platform for sales and customer support teams.",
        "auth_methods": "Basic authentication using API ID and token; OAuth 2.0",
        "access_model": "Aircall customer account required. Basic credentials are generated in the dashboard for internal integrations; OAuth is used for apps serving multiple Aircall customers and marketplace distribution.",
        "api_type": "REST; webhooks; MCP integrations for Aircall AI Agents",
        "api_breadth": "Public API covers calls, users, contacts, numbers, teams, tags and related call data; webhooks support real-time synchronization.",
        "mcp_available": "No first-party Aircall MCP server for direct account operations confirmed. Aircall AI Agents can connect to external/private MCP servers; Aircall's developer FAQ says it does not currently offer its own MCP server.",
        "buildability_verdict": "High",
        "main_blocker": "Aircall account and credentials required; OAuth partner review for marketplace distribution; rate limits and call-data pagination; external MCP connections may need Aircall-side configuration.",
        "evidence_url": "https://developer.aircall.io/docs/authentication; https://developers.aircall.io/; https://developer.aircall.io/docs/mcp-faqs"
    },
    "Vonage": {
        "description": "Communications API platform for SMS, voice, video, verification, messaging and programmable communication workflows.",
        "auth_methods": "API key and secret; JWT; Basic authentication for selected APIs; application credentials",
        "access_model": "Self-serve developer account and API credentials. Some products require a Vonage application, verified phone number, account funding, regional compliance or additional onboarding.",
        "api_type": "REST; WebSocket and product-specific real-time interfaces",
        "api_breadth": "Broad APIs for SMS, voice, messaging, video, numbers, verification, conversations, reports and account management.",
        "mcp_available": "Yes - official Vonage MCP Server and API bindings; exposes communication capabilities to AI agents. Authentication and tool availability depend on the selected API and permissions.",
        "buildability_verdict": "High",
        "main_blocker": "Product-specific authentication, account funding, phone-number and regional compliance requirements; JWT application setup and API permissions may be needed.",
        "evidence_url": "https://developer.vonage.com/en/getting-started/concepts/authentication; https://developer.vonage.com/en/mcp-server/overview; https://developer.vonage.com/en/mcp-server/technical-details"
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

print("COMMUNICATIONS BATCH UPDATED")
print("Apps updated:", updated)
print("Total rows preserved:", len(rows))
print("Saved:", path)
print(", ".join(updates.keys()))
