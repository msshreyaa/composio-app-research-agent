import csv

path = "research/research_results.csv"

updates = {
    "GitHub": [
        "Developer collaboration platform for source control, code hosting, issues, pull requests, CI/CD and project automation.",
        "Fine-grained and classic personal access tokens; GitHub App installation tokens; OAuth 2.0; GITHUB_TOKEN.",
        "Self-serve developer accounts and public API documentation; GitHub Apps and organization resources require appropriate permissions and sometimes administrator approval.",
        "REST API; GraphQL API",
        "Broad API for repositories, branches, commits, issues, pull requests, users, organizations, actions, checks, packages and security alerts.",
        "Yes - official GitHub MCP Server, available as an open-source server with tools for repositories, issues, pull requests, actions and more; hosted options also exist.",
        "High - mature APIs, SDKs, GitHub CLI and official MCP server.",
        "Fine-grained permissions, organization approval, rate limits and sensitive repository access.",
        "https://docs.github.com/en/rest; https://docs.github.com/en/rest/authentication/authenticating-to-the-rest-api; https://github.com/github/github-mcp-server"
    ],
    "Vercel": [
        "Cloud platform for deploying, hosting and managing frontend applications, serverless functions and web infrastructure.",
        "Bearer access tokens; OAuth 2.0 for third-party applications.",
        "Self-serve account and personal access tokens; team resources depend on team membership and permissions.",
        "REST API",
        "API covers projects, deployments, domains, environment variables, teams, aliases, logs, integrations and build management.",
        "Yes - official remote Vercel MCP server at https://mcp.vercel.com; OAuth-based access to project and deployment tools.",
        "High - documented REST API, SDK and official remote MCP server.",
        "Team permissions, token scope, deployment permissions and beta terms for MCP.",
        "https://vercel.com/docs/rest-api; https://vercel.com/docs/sign-in-with-vercel/tokens; https://vercel.com/docs/agent-resources/vercel-mcp"
    ],
    "Netlify": [
        "Web development and hosting platform for deploying sites, managing builds, serverless functions and web applications.",
        "Personal access tokens; OAuth 2.0 for public integrations.",
        "Self-serve account and personal tokens; public integrations require OAuth application registration.",
        "REST API",
        "API covers sites, deploys, builds, domains, forms, functions, users, teams, environment variables and extensions.",
        "Yes - official Netlify MCP server package; agents can create projects, manage sites, deploy and update environment variables.",
        "High - broad REST API, official CLI and MCP server.",
        "Personal token security, team permissions, OAuth registration and Node.js runtime requirement for MCP setup.",
        "https://open-api.netlify.com/; https://docs.netlify.com/api-and-cli-guides/api-guides/get-started-with-api/; https://github.com/netlify/netlify-mcp"
    ],
    "Cloudflare": [
        "Cloud infrastructure platform for DNS, networking, security, serverless applications, storage and developer services.",
        "Scoped API tokens; Global API Key (legacy); OAuth for supported integrations.",
        "Self-serve account and API tokens; permissions depend on token scopes, account roles and product access.",
        "REST API; GraphQL Analytics API",
        "Extensive APIs for DNS, zones, Workers, Pages, R2, D1, KV, security, analytics, network and account management.",
        "Yes - official managed Cloudflare MCP servers, including a unified API MCP endpoint at https://mcp.cloudflare.com/mcp; OAuth-based access.",
        "High - broad API, official SDKs and managed MCP servers across Cloudflare services.",
        "Granular token permissions, account-level access, product-specific limits and organization security policies.",
        "https://developers.cloudflare.com/api/overview/; https://developers.cloudflare.com/fundamentals/api/get-started/; https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/"
    ],
    "Supabase": [
        "Backend-as-a-service platform built around PostgreSQL, authentication, storage, realtime, edge functions and developer tooling.",
        "Publishable and secret API keys; personal access tokens; OAuth 2.0; database credentials.",
        "Self-serve projects with free and paid plans; Management API uses scoped personal access tokens or OAuth, while project APIs use project keys and user authentication.",
        "REST API; GraphQL; PostgreSQL; Management API",
        "Broad capabilities for database, authentication, storage, realtime, edge functions, branching, logs and project administration.",
        "Yes - official hosted Supabase MCP server at https://mcp.supabase.com/mcp; OAuth authentication, project scoping and read-only mode supported.",
        "High - broad platform APIs, official SDKs, CLI and hosted MCP server.",
        "Project and organization permissions, RLS policies, service-role key risks, feature scoping and plan limits.",
        "https://supabase.com/docs/reference/api/introduction; https://supabase.com/docs/guides/ai-tools/mcp; https://supabase.com/features/mcp-server"
    ],
    "Neo4j": [
        "Graph database platform for storing, querying and analyzing connected data using the Cypher query language.",
        "Username/password Basic authentication; bearer token for OAuth/SSO-enabled deployments; Aura API credentials.",
        "Self-serve Aura and Community Edition options; Enterprise and managed deployments depend on subscription and organization permissions.",
        "Cypher query language over Bolt; HTTP APIs; Aura REST API",
        "Database operations include graph queries, schema, nodes, relationships, transactions and graph algorithms; Aura APIs manage cloud instances and projects.",
        "Yes - official Neo4j MCP server for Aura and self-managed databases; supports schema discovery and read/write Cypher, with read-only configuration available.",
        "High - mature graph query interface and official MCP server with local and remote deployment options.",
        "Database credentials, network connectivity, database permissions, deployment configuration and write-operation safeguards.",
        "https://neo4j.com/docs/mcp/current/; https://neo4j.com/docs/mcp/current/quickstart/; https://neo4j.com/docs/mcp/current/authentication/; https://neo4j.com/developer/genai-ecosystem/model-context-protocol-mcp/"
    ],
    "Snowflake": [
        "Cloud data platform for data warehousing, analytics, data engineering, data sharing and AI workloads.",
        "Key-pair JWT; OAuth 2.0; programmatic access tokens; workload identity federation.",
        "Commercial cloud service with trial options; API and database access require a Snowflake account, user, role and granted privileges.",
        "SQL API; REST APIs; SQL; Snowflake connectors and drivers",
        "Broad platform surface for SQL execution, databases, schemas, tables, warehouses, tasks, pipelines, Cortex Search, Cortex Analyst and account management.",
        "Yes - Snowflake-managed MCP server objects expose Cortex Search, Cortex Analyst, SQL execution and other configured tools; requires account setup and explicit privileges.",
        "High - extensive data APIs and a managed MCP framework integrated with Snowflake roles and privileges.",
        "Commercial account and compute costs, role-based privileges, network policies, OAuth configuration and object-level MCP permissions.",
        "https://docs.snowflake.com/en/developer-guide/snowflake-rest-api/authentication; https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents-mcp; https://docs.snowflake.com/en/sql-reference/sql/create-mcp-server"
    ],
    "MongoDB Atlas": [
        "Managed cloud database platform for MongoDB applications, clusters, search, vector search and database operations.",
        "OAuth 2.0 service accounts; HTTP Digest API keys (legacy for Atlas Admin API); database username/password; connection strings.",
        "Self-serve Atlas account and free cluster options; organization and project roles control administrative API and MCP access.",
        "REST Administration API; MongoDB Query API; MongoDB wire protocol",
        "Atlas Admin API manages organizations, projects, clusters, users, backups and networking; database drivers provide document queries, aggregation and transactions.",
        "Yes - official MongoDB MCP Server with Atlas-managed and local options; OAuth-based Atlas connection and organization-owner enablement required.",
        "High - extensive database drivers, administration API and official managed/local MCP server.",
        "Organization-owner enablement for AI clients, service-account privileges, IP access lists, database roles and usage costs.",
        "https://www.mongodb.com/docs/atlas/api/atlas-admin-api-ref/; https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/; https://www.mongodb.com/docs/mcp-server/get-started/"
    ],
    "Datadog": [
        "Observability and security monitoring platform for infrastructure, applications, logs, traces, metrics and incident response.",
        "API key and application key for REST API; OAuth 2.0; Personal Access Tokens; Service Access Tokens.",
        "Self-serve account and API key creation; paid product plans and organization permissions determine access to telemetry and features.",
        "REST API",
        "Broad APIs for metrics, logs, traces, monitors, dashboards, incidents, events, synthetics, infrastructure and security findings.",
        "Yes - official Datadog MCP server with regional endpoints; OAuth recommended, with scoped PAT or SAT supported for automated clients.",
        "High - broad API coverage and official MCP server with configurable toolsets and existing RBAC enforcement.",
        "Organization permissions, site-specific endpoints, token scopes, telemetry access controls and product subscriptions.",
        "https://docs.datadoghq.com/api/latest/; https://docs.datadoghq.com/mcp_server/; https://docs.datadoghq.com/mcp_server/setup/; https://docs.datadoghq.com/account_management/api-app-keys/"
    ],
    "Sentry": [
        "Application monitoring platform for error tracking, performance monitoring, issue triage and developer observability.",
        "Bearer authentication tokens; OAuth 2.0; legacy API keys; DSN authentication for limited endpoints.",
        "Self-serve account and internal integrations; organization and project permissions determine API access; OAuth apps require registration.",
        "REST API",
        "API covers organizations, projects, issues, events, releases, users, teams, performance data and alert rules.",
        "Yes - official Sentry MCP server at https://mcp.sentry.dev/mcp; OAuth login with optional organization and project scoping.",
        "High - documented API, SDK ecosystem and official hosted MCP server for issue investigation and project workflows.",
        "Token scopes, organization permissions, project access and region-specific API endpoints.",
        "https://docs.sentry.io/api/; https://docs.sentry.io/api/auth/; https://mcp.sentry.dev/"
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

print("DEVELOPER INFRA DATA BATCH UPDATED")
print("Apps updated:", updated)
print("Total rows preserved:", len(rows))
print("Saved:", path)
print(", ".join(updates.keys()))
