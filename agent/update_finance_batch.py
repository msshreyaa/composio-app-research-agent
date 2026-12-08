import csv

path = "research/research_results.csv"

updates = {
    "Stripe": [
        "Financial infrastructure platform for online payments, billing, subscriptions, Connect and financial services.",
        "Secret API keys; restricted API keys; OAuth 2.0 for Connect integrations; Bearer authentication.",
        "Self-serve developer account and test mode; live payments require account activation and business verification. Connect platforms require OAuth onboarding.",
        "REST API",
        "Broad API covering customers, payment intents, charges, refunds, products, prices, subscriptions, invoices, payouts, balances, disputes and webhooks.",
        "Yes - official hosted Stripe MCP server at https://mcp.stripe.com; OAuth connection with permissions controlled by the connected account.",
        "High - mature REST API, SDKs, test mode and official hosted MCP server.",
        "Live account verification, restricted API-key permissions, PCI/security requirements and connected-account authorization.",
        "https://docs.stripe.com/api; https://docs.stripe.com/keys; https://docs.stripe.com/mcp; https://docs.stripe.com/connect"
    ],
    "Plaid": [
        "Financial data connectivity platform enabling applications to connect bank accounts and access financial data and payment services.",
        "Client ID and secret; API credentials in request body or PLAID-CLIENT-ID and PLAID-SECRET headers; OAuth for selected services.",
        "Self-serve developer account and free Sandbox; Production access requires review and approval, with product-specific commercial terms and usage limits.",
        "JSON over HTTPS API; REST-style POST endpoints",
        "Broad APIs for Auth, Transactions, Identity, Balance, Investments, Liabilities, Assets, Statements, Payments and Link; product availability depends on country and approval.",
        "Yes - Plaid Dashboard MCP for production diagnostics and analytics; local AI coding toolkit MCP for documentation, mock data and sandbox development. Neither is a general MCP interface for operating end-user bank accounts.",
        "High - comprehensive API and SDKs; strong financial data integration potential, subject to production approval.",
        "Production approval, regional/product eligibility, financial institution coverage, compliance requirements and commercial pricing.",
        "https://plaid.com/docs/api/; https://plaid.com/docs/resources/mcp/; https://plaid.com/docs/quickstart/; https://support.plaid.com/hc/en-us/articles/16110110883479-How-are-Sandbox-Production-Trial-plan-and-Limited-Production-different"
    ],
    "Paygent Connect": [
        "Product identity remains unresolved; public sources found several unrelated products named Paygent, but none could be reliably matched to the exact Paygent Connect entry.",
        "Not established for the exact product.",
        "Not established; no matching official product onboarding or access terms verified.",
        "Not established.",
        "Public API endpoints and capabilities could not be verified for the exact product.",
        "Not established; unrelated Paygent-branded MCP products are not treated as evidence for Paygent Connect.",
        "Unverified - cannot assign a reliable buildability verdict until the intended vendor or product is identified.",
        "Ambiguous product identity and absence of a verified official developer reference.",
        "https://paygent.co.jp/; https://api.paygent.tech/docs"
    ],
    "iPayX": [
        "FX audit platform that analyzes foreign-exchange transactions, identifies hidden bank spreads and estimates currency-conversion costs.",
        "Bearer API key issued through the iPayX dashboard.",
        "Account signup and API-key generation are documented; API access is subject to commercial terms and fees. Partner integrations are supported.",
        "REST API; native MCP integration for Microsoft Copilot Studio.",
        "API accepts FX transaction data and returns structured audit results, FX scores, spreads and estimated costs; webhooks support audit-completion and alert events.",
        "Yes - native MCP integration documented for Microsoft Copilot Studio; this is distinct from a broadly documented, general-purpose hosted MCP endpoint.",
        "Medium-High - documented REST API, Bearer authentication, webhooks and native MCP integration; narrower domain-specific functionality.",
        "Early-stage product, commercial access terms, limited public endpoint breadth and MCP client-specific integration.",
        "https://www.ipayx.ai/developers; https://www.ipayx.ai/docs/api; https://www.ipayx.ai/partners"
    ],
    "QuickBooks": [
        "Accounting and financial management software for small and medium-sized businesses, covering bookkeeping, invoicing, expenses and reporting.",
        "OAuth 2.0 authorization code flow; client ID and client secret; access and refresh tokens.",
        "Self-serve Intuit developer account and sandbox; production apps require registration, user consent and applicable Intuit review or partner requirements. Premium APIs are restricted to partner tiers.",
        "REST API; GraphQL for selected newer services",
        "Broad accounting API covering customers, vendors, invoices, bills, payments, accounts, items, reports, journal entries and related accounting records.",
        "Yes - Intuit Developer MCP supports developer onboarding, app creation, scope configuration, OAuth setup and sandbox API calls. It is not a general-purpose MCP server for operating a customer's QuickBooks accounting data.",
        "High - broad accounting API, sandbox, OAuth and official developer MCP tooling.",
        "OAuth implementation, app review and production requirements, user consent, partner-tier restrictions for premium APIs and rate limits.",
        "https://developer.intuit.com/app/developer/qbo/docs/; https://developer.intuit.com/app/developer/qbo/docs/develop/authentication-and-authorization/oauth-2.0; https://static.developer.intuit.com/output_html/qbo/docs/mcp-connector.html; https://static.developer.intuit.com/output_html/qbo/docs/learn/explore-the-quickbooks-online-api.html"
    ],
    "Xero": [
        "Cloud accounting platform for invoicing, bookkeeping, bank reconciliation, payroll integrations and financial reporting.",
        "OAuth 2.0 authorization code flow with PKCE; client credentials for eligible single-organisation apps.",
        "Self-serve developer registration and demo company; production access requires user consent and follows Xero app and plan rules. Remote MCP is included on paid plans; free plans can use the demo organisation.",
        "REST API; webhooks; hosted MCP",
        "Broad Accounting API for invoices, contacts, payments, bank transactions, accounts, journals, reports, payroll and related organisation data; additional APIs cover other Xero products.",
        "Yes - official hosted Xero Developer Remote MCP at https://api.xero.com/mcp/v1; supports reading and writing authorised organisation data through OAuth 2.0 and PKCE.",
        "High - broad API, demo environment, SDKs and official account-connected MCP server.",
        "OAuth consent, organisation connection limits, paid-plan MCP access, API rate limits and careful confirmation before financial writes.",
        "https://developer.xero.com/documentation/api/accounting/overview; https://developer.xero.com/documentation/guides/oauth2/overview; https://developer.xero.com/documentation/guides/remote-mcp/overview; https://developer.xero.com/faq"
    ],
    "Brex": [
        "Financial operations platform for businesses covering corporate cards, expenses, reimbursements, bill pay and business banking.",
        "Bearer user API tokens; OAuth 2.0 for partner integrations and MCP connections.",
        "Developer API access must be enabled by an account admin or card admin; developer API agreement must be accepted. Partner integrations follow a separate onboarding process.",
        "REST API; hosted MCP",
        "APIs cover users, cards, transactions, expenses, reimbursements, transfers, vendors, payments and accounting workflows.",
        "Yes - official Brex MCP server at https://api.brex.com/mcp; OAuth or scoped API-token authentication. MCP is in beta/early access and must be enabled by an administrator.",
        "High - documented REST APIs and official account-connected MCP server.",
        "Admin enablement, Developer API agreement, early-access availability, user roles and token scopes.",
        "https://developer.brex.com/; https://developer.brex.com/guides/authentication; https://developer.brex.com/docs/mcp; https://www.brex.com/support/using-brex-in-ai-apps"
    ],
    "Ramp": [
        "Financial operations platform for corporate cards, expense management, bill payments, procurement and spend controls.",
        "OAuth 2.0; client credentials; authorization code and refresh token grants; user-scoped OAuth for MCP.",
        "Existing customers can create developer apps with admin access; sandbox access can be requested by developers without a Ramp account. Partner distribution requires developer onboarding.",
        "REST API; hosted MCP",
        "Broad APIs for transactions, cards, users, vendors, bills, reimbursements, transfers, banking, procurement and spend management.",
        "Yes - official hosted Ramp MCP at https://mcp.ramp.com/mcp; signed-in user permissions determine available tools, with full-access and read-only modes.",
        "High - extensive REST API, sandbox, OAuth and official account-connected MCP server.",
        "Admin-created developer credentials, scope and role restrictions, sandbox approval, redirect URI allowlisting and feature-specific plan requirements.",
        "https://docs.ramp.com/developer-api; https://docs.ramp.com/developer-api/v1/authorization; https://docs.ramp.com/developer-api/v1/ramp-mcp; https://support.ramp.com/accessing-the-developer-api/"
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

print("FINANCE BATCH UPDATED")
print("Apps updated:", updated)
print("Total rows preserved:", len(rows))
print("Saved:", path)
print(", ".join(updates.keys()))
print("Previously researched Binance and PitchBook rows preserved.")
