import csv

path = "research/research_results.csv"

updates = {
    "Notion": [
        "Workspace productivity platform for notes, documents, databases, wikis and project management.",
        "OAuth 2.0; internal integration bearer tokens; personal access tokens.",
        "Self-serve developer connections; internal connections are workspace-specific and may require workspace-owner approval depending on plan and settings. Public integrations use OAuth.",
        "REST API; webhooks; MCP",
        "APIs cover pages, blocks, databases, data sources, users, comments, search and workspace content; capabilities vary by API version.",
        "Yes - official hosted Notion MCP server; OAuth connection and scoped access to workspace content.",
        "High - documented REST API, OAuth integrations and official MCP server.",
        "Workspace connection permissions, page sharing with integrations, API rate limits and plan-dependent MCP tools.",
        "https://developers.notion.com/reference/intro; https://developers.notion.com/guides/mcp/overview; https://www.notion.com/help/create-integrations-with-the-notion-api; https://www.notion.com/releases/2026-05-13"
    ],
    "Airtable": [
        "Cloud database and no-code platform for building collaborative apps, workflows and structured business data.",
        "Personal access tokens; OAuth 2.0; legacy API keys are deprecated.",
        "Self-serve accounts; API access depends on workspace permissions and plan limits. OAuth apps require developer registration and user authorization.",
        "REST API; webhooks",
        "API covers bases, tables, records, fields, comments, users, metadata and webhooks; record and request limits vary by plan.",
        "No first-party account-connected MCP server confirmed in the reviewed official developer documentation.",
        "High - well-documented REST API and OAuth, suitable for record and workflow automation.",
        "Personal access token scopes, base-level permissions, monthly API call limits and rate limits.",
        "https://airtable.com/developers/web/api/introduction; https://airtable.com/developers/web/api/authentication; https://airtable.com/developers/web/api/scopes"
    ],
    "Linear": [
        "Issue tracking and product development platform for managing teams, projects, cycles and software workflows.",
        "Personal API keys; OAuth 2.0; OAuth tokens for MCP.",
        "Self-serve workspace and personal API keys; OAuth integrations require app registration and user authorization.",
        "GraphQL API",
        "Broad API for issues, projects, teams, cycles, users, comments, documents, labels, workflows and webhooks.",
        "Yes - official hosted remote MCP server at https://mcp.linear.app/mcp; supports searching, creating and updating issues, projects and comments.",
        "High - mature GraphQL API, SDK and official hosted MCP server.",
        "Workspace permissions, API key permissions, OAuth app configuration and API rate limits.",
        "https://linear.app/developers; https://linear.app/docs/mcp; https://linear.app/developers/oauth-2-0-authentication; https://linear.app/developers/graphql"
    ],
    "Jira": [
        "Atlassian project and issue management platform for software development, service management and business workflows.",
        "OAuth 2.0; API tokens with Basic authentication; OAuth 2.1 or API tokens for Rovo MCP; JWT for Connect apps.",
        "Cloud developer access is self-serve through Atlassian accounts and developer registration; organization admins control app access and MCP token authentication.",
        "REST API v3; GraphQL through selected Atlassian platform services",
        "Broad APIs for issues, projects, boards, users, workflows, comments, sprints, worklogs, permissions and project configuration.",
        "Yes - official Atlassian Rovo MCP server connects Jira and other Atlassian Cloud products; OAuth 2.1 by default, API-token authentication when enabled by an organization admin.",
        "High - comprehensive REST API, Forge ecosystem and official hosted MCP integration.",
        "Organization policies, admin-approved app access, API scopes, user permissions and cloud versus Data Center differences.",
        "https://developer.atlassian.com/cloud/jira/platform/rest/v3/; https://developer.atlassian.com/developer-guide/auth/; https://developer.atlassian.com/cloud/rovo-mcp/guides/authentication-and-authorization/; https://github.com/atlassian/atlassian-mcp-server"
    ],
    "Asana": [
        "Work management platform for coordinating projects, tasks, teams, goals and organizational workflows.",
        "Personal access tokens; OAuth 2.0; OAuth for MCP apps.",
        "Self-serve developer registration; users authorize integrations. Enterprise+ administrators can control MCP client access through app management.",
        "REST API",
        "Broad API for workspaces, organizations, projects, tasks, subtasks, sections, users, teams, portfolios, goals and webhooks.",
        "Yes - official hosted Asana MCP V2 server at https://mcp.asana.com/v2/mcp; generally available and OAuth authenticated.",
        "High - broad REST API and generally available official MCP server.",
        "OAuth app pre-registration, workspace distribution settings, admin restrictions and user-level permissions.",
        "https://developers.asana.com/docs/using-asanas-mcp-server; https://developers.asana.com/docs/integrating-with-asanas-mcp-server; https://developers.asana.com/docs/authentication"
    ],
    "Monday.com": [
        "Work management platform for managing projects, tasks, CRM, workflows and team collaboration.",
        "API tokens; OAuth 2.0; OAuth 2.1 for hosted MCP.",
        "Self-serve developer accounts and API tokens; custom OAuth integrations and dynamic client registration may require app configuration and customer-admin approval.",
        "GraphQL API",
        "Broad platform API for boards, items, columns, groups, users, workspaces, updates, dashboards, automations and webhooks.",
        "Yes - official hosted Platform MCP at https://mcp.monday.com/mcp for reading and writing work data; separate Apps MCP supports app development.",
        "High - broad GraphQL API, official hosted MCP and developer tooling.",
        "API complexity and daily usage limits, token/OAuth scopes, board permissions and admin approval for some third-party clients.",
        "https://developer.monday.com/; https://developer.monday.com/api-reference/docs/integrate-with-monday-mcp; https://developer.monday.com/api-reference/docs/build-on-monday-with-ai"
    ],
    "ClickUp": [
        "Productivity and project management platform for tasks, docs, goals, time tracking and team workflows.",
        "Personal API token; OAuth 2.0; OAuth 2.1 with PKCE for MCP.",
        "Self-serve API tokens for personal use; only Workspace owners or admins can create OAuth applications for integrations used by others. MCP is available on all plans.",
        "REST API",
        "Broad API for workspaces, spaces, folders, lists, tasks, comments, docs, users, goals, time tracking and webhooks.",
        "Yes - official hosted MCP server at https://mcp.clickup.com/mcp; OAuth 2.1 with PKCE and available on all plans.",
        "High - extensive REST API, webhooks, OAuth and official MCP server.",
        "Workspace permissions, owner/admin requirement for OAuth app creation, rate limits and plan-dependent feature access.",
        "https://developer.clickup.com/docs/authentication; https://developer.clickup.com/docs/connect-an-ai-assistant-to-clickups-mcp-server; https://developer.clickup.com/"
    ],
    "Coda": [
        "Collaborative document and workflow platform combining documents, tables, automations and connected applications.",
        "API tokens; OAuth 2.0 for supported MCP clients.",
        "Self-serve API tokens; access depends on document role and workspace permissions. Full MCP functionality is available to Doc Makers on paid plans; limited free usage is available to some roles.",
        "REST API",
        "API covers docs, pages, tables, rows, columns, formulas, controls, comments and document content.",
        "Yes - official Coda MCP server at https://coda.io/apis/mcp; currently beta with OAuth or restricted personal access tokens.",
        "High - documented REST API and official read/write MCP connection.",
        "MCP beta status, Doc Maker role, free-tier request limits and workspace access permissions.",
        "https://coda.io/developers/apis/v1; https://help.coda.io/hc/en-us/articles/44722661982989-Connect-to-the-Coda-MCP; https://help.coda.io/hc/en-us/articles/44722769665549-Security-recommendations-for-the-Docs-MCP"
    ],
    "Smartsheet": [
        "Work management and collaboration platform for project plans, sheets, resource management and enterprise workflows.",
        "Bearer API access tokens; OAuth 2.0.",
        "API access is restricted to Business and Enterprise plans; MCP requires Business, Enterprise or Advanced Work Management plans.",
        "REST API v2",
        "Broad API for sheets, rows, columns, cells, attachments, comments, discussions, users, groups, workspaces and reports.",
        "Yes - official hosted Smartsheet MCP server with read/write access to sheets, rows, columns and collaboration objects.",
        "High - comprehensive REST API, SDKs and official MCP server.",
        "Paid plan restriction, regional endpoints, token security, admin controls and plan-dependent feature access.",
        "https://developers.smartsheet.com/; https://developers.smartsheet.com/api/smartsheet/guides/basics/authentication; https://developers.smartsheet.com/ai-mcp/smartsheet/install-the-smartsheet-mcp-server; https://developers.smartsheet.com/api/smartsheet/openapi"
    ],
    "Harvest": [
        "Time tracking and project management platform for tracking work hours, expenses, budgets, projects and invoices.",
        "Personal access tokens; OAuth 2.0 authorization code flow.",
        "Self-serve account and personal tokens for internal scripts; third-party integrations require OAuth application registration and user consent.",
        "REST API v2",
        "API covers time entries, projects, tasks, clients, users, expenses, invoices, estimates, reports and account settings.",
        "No first-party Harvest MCP server confirmed in the reviewed official API documentation.",
        "High - clear REST API, personal tokens and OAuth support for multi-account integrations.",
        "User and account permissions, OAuth application setup, account IDs and API rate limits.",
        "https://help.getharvest.com/api-v2/; https://help.getharvest.com/api-v2/authentication-api/authentication/authentication/; https://help.getharvest.com/api-v2/introduction/overview/general/"
    ]
}

required = [
    "description", "auth_methods", "access_model", "api_type",
    "api_breadth", "mcp_available", "buildability_verdict",
    "main_blocker", "evidence_url"
]

with open(path, "r", newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    fieldnames = reader.fieldnames

updated = 0
for row in rows:
    name = row["app_name"].strip()
    if name in updates:
        for field, value in zip(required, updates[name]):
            row[field] = value
        updated += 1

with open(path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("PRODUCTIVITY BATCH UPDATED")
print("Apps updated:", updated)
print("Total rows preserved:", len(rows))
print("Saved:", path)
print(", ".join(updates.keys()))
