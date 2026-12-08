import csv

path = "research/research_results.csv"

updates = {
    "DataForSEO": [
        "SEO data platform providing search engine results, keyword research, backlinks, on-page analysis and business data.",
        "HTTP Basic authentication using API login and API password.",
        "Self-serve account registration; API credentials are generated in the dashboard. API requests consume account balance, with trial and sandbox options.",
        "REST API",
        "Broad API covering SERP, keywords, backlinks, on-page analysis, business data, domain analytics and related SEO datasets.",
        "Yes - official DataForSEO MCP server and CLI; supports documentation discovery and authenticated API requests.",
        "High - broad documented API and official MCP integration.",
        "API credentials, usage costs, balance management and endpoint-specific rate limits.",
        "https://docs.dataforseo.com/v3/; https://docs.dataforseo.com/v3/auth/; https://dataforseo.com/help-center/dataforseo-new-mcp-server-and-cli-connection-a-quickstart-guide; https://github.com/dataforseo/mcp-server-typescript"
    ],
    "SE Ranking": [
        "SEO platform for keyword research, competitor analysis, backlink monitoring, website audits and rank tracking.",
        "API key using Token authorization; MCP supports OAuth and API-key authentication.",
        "Standalone Data API product with a trial; API access and credits depend on the selected subscription or API package.",
        "REST API",
        "Data API and Project API cover keywords, backlinks, domains, competitors, audits, rankings, AI search and project management.",
        "Yes - official SE Ranking MCP server at api.seranking.com/mcp; connects an authorized account to AI assistants.",
        "High - broad SEO APIs and an official hosted MCP integration.",
        "Subscription eligibility, API credits, plan limits and account authorization.",
        "https://seranking.com/api/data/getting-started/; https://help.seranking.com/hc/en-us/articles/22447958135068-Getting-Started-with-SE-Ranking-s-API; https://seranking.com/api/integrations/mcp/"
    ],
    "Ahrefs": [
        "SEO and marketing intelligence platform for backlinks, organic search, keywords, rankings and website performance.",
        "Bearer API key; OAuth for Ahrefs Connect integrations; hosted MCP account authorization.",
        "API and MCP access require a Lite or higher subscription; API usage consumes monthly API units.",
        "REST API v3",
        "Broad API covering Site Explorer, Keywords Explorer, SERP, Site Audit, Rank Tracker, Brand Radar, batch analysis and related reports.",
        "Yes - official hosted Ahrefs MCP server; available to Lite plan and higher users.",
        "High - extensive SEO data API and hosted MCP access.",
        "Paid subscription requirement, API unit limits, workspace permissions and usage costs.",
        "https://docs.ahrefs.com/en/api/docs/introduction; https://docs.ahrefs.com/en/api/docs/api-keys-creation-and-management; https://docs.ahrefs.com/en/mcp/docs/introduction; https://help.ahrefs.com/en/articles/6559232-about-api-v3"
    ],
    "MrScraper": [
        "Web scraping platform for extracting website content, structured data, screenshots and search results.",
        "API token in x-api-token header; hosted MCP supports OAuth 2.1 or API-key fallback.",
        "Self-serve account and token creation through the dashboard; API usage and scraping capacity depend on account limits.",
        "REST API",
        "API covers web search, HTML and Markdown scraping, screenshots, structured JSON extraction, scraper management and analytics.",
        "Yes - official hosted MCP server at mcp.mrscraper.com/mcp; exposes scraping, search, screenshot and account-status tools.",
        "High - documented REST endpoints and an official hosted MCP server.",
        "Account requirement, API usage limits and OAuth scopes for scraping and account tools.",
        "https://docs.mrscraper.com/docs/api/overview; https://docs.mrscraper.com/docs/api/authentication; https://docs.mrscraper.com/docs/getting-started/mcp-server"
    ],
    "Apify": [
        "Cloud platform for building, running and scaling web scraping and browser automation workflows called Actors.",
        "API token; OAuth 2.0 for hosted MCP account connection.",
        "Self-serve account with free usage allowance and paid usage tiers; running Actors and accessing account data requires authentication.",
        "REST API",
        "Broad platform API for Actors, tasks, runs, datasets, key-value stores, requests queues, schedules and webhooks.",
        "Yes - official Apify MCP server; supports Actor discovery, execution, storage access and documentation tools.",
        "High - comprehensive REST API, official SDKs and official MCP integration.",
        "Usage-based pricing, Actor permissions, API token security and rate limits.",
        "https://docs.apify.com/integrations/api; https://docs.apify.com/mcp; https://docs.apify.com/platform/integrations"
    ],
    "Firecrawl": [
        "Web data platform for searching, scraping, crawling, mapping and extracting structured information from websites.",
        "Bearer API key; hosted MCP also supports OAuth account sign-in and limited keyless access.",
        "Self-serve account and API key; limited Search, Scrape and Parse tools can be used without a key, while full capabilities require account authentication.",
        "REST API",
        "API covers search, scrape, crawl, map, extract, parse, browser interaction and website monitoring.",
        "Yes - official hosted Firecrawl MCP server; keyless access provides limited tools, while OAuth or API key enables the broader tool surface.",
        "High - broad API, official MCP and multiple authentication options.",
        "Usage credits, rate limits and authentication requirements for advanced tools.",
        "https://docs.firecrawl.dev/api-reference/introduction; https://docs.firecrawl.dev/mcp-server; https://github.com/firecrawl/firecrawl-mcp-server"
    ],
    "Bright Data": [
        "Web data infrastructure platform offering proxies, web scraping, browser automation and structured data collection.",
        "API token; HTTP authentication and token-based credentials for MCP connections.",
        "Self-serve account and API token; free MCP allowance and paid usage options are available, with product-specific pricing and restrictions.",
        "REST APIs; hosted MCP and local MCP server",
        "Broad capabilities across SERP data, web scraping, browser automation, structured datasets, social and e-commerce data extraction.",
        "Yes - official Bright Data MCP server; hosted and local options expose search, scraping, structured extraction and browser tools.",
        "High - extensive scraping infrastructure, APIs and a feature-rich official MCP server.",
        "Usage costs, request limits, account token management and access to advanced scraper/browser tools.",
        "https://docs.brightdata.com/ai/mcp-server/overview; https://github.com/brightdata/brightdata-mcp; https://brightdata.com/pricing/mcp-server"
    ],
    "Sherlock": [
        "Product identity is not conclusively established from the app name alone; a commonly known Sherlock project is an open-source username search CLI.",
        "Not established for the exact product selected in this assignment.",
        "Not established; requires confirmation of the intended Sherlock product and its official website.",
        "Not established for the exact product; the commonly known Sherlock username-search project is a local CLI rather than a hosted API.",
        "Public API surface and supported integration capabilities remain unverified for the intended product.",
        "Not established; no first-party MCP server can be confirmed without resolving the product identity.",
        "Unverified - do not assign a definitive toolkit verdict until the intended product is identified.",
        "Ambiguous product identity and insufficient verified official developer documentation.",
        "https://github.com/sherlock-project/sherlock"
    ],
    "Waterfall.io": [
        "B2B data enrichment platform combining multiple data vendors to find prospects, verified emails, phone numbers and job changes.",
        "API key passed in the x-api-key request header.",
        "Commercial, usage-based API; pricing is based on returned enrichment results and volume, with onboarding and developer support available.",
        "REST API",
        "API covers prospect discovery, contact enrichment, phone enrichment, email verification and job-change tracking.",
        "No first-party MCP server confirmed in the reviewed official sources.",
        "Medium-High - useful enrichment API with a unified schema, but no confirmed official MCP integration.",
        "Commercial pricing, API access arrangement and limited public information about integration permissions and rate limits.",
        "https://www.waterfall.io/; https://www.waterfall.io/product/contact-enrich"
    ],
    "Clay": [
        "Go-to-market automation and data enrichment platform for finding prospects, enriching records and building sales workflows.",
        "API key; OAuth 2.0 for hosted MCP connections.",
        "Self-serve workspace and API-key creation; workspace plans, credit budgets and administrator-controlled permissions affect access.",
        "REST API; hosted MCP",
        "Public REST API and CLI support workspace data operations; MCP exposes find-and-enrich tools, custom functions and workflows.",
        "Yes - official Clay MCP server; supports connecting AI tools to a signed-in Clay workspace with admin-controlled access.",
        "High - public API, CLI and official MCP offer multiple integration paths.",
        "Workspace permissions, credit limits, API-key security and plan-based feature availability.",
        "https://agent-docs.clay.com/faq/does-clay-have-a-public-api-or-cli-for-developers; https://university.clay.com/docs/mcp-settings; https://university.clay.com/docs/connect-to-clay-mcp; https://university.clay.com/docs/guide-find-clay-api-key"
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

print("DATA SEO SCRAPING BATCH UPDATED")
print("Apps updated:", updated)
print("Total rows preserved:", len(rows))
print("Saved:", path)
print(", ".join(updates.keys()))
