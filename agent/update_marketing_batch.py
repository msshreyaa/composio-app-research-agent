import csv

path = "research/research_results.csv"

updates = {
    "Google Ads": [
        "Online advertising platform for creating, managing and measuring search, display and video advertising campaigns.",
        "OAuth 2.0; service-account authentication",
        "Enable API in Google Cloud for Test access; apply for Explorer or higher access for production usage. Access levels and quotas apply.",
        "REST API",
        "Broad advertising API covering customers, campaigns, ad groups, ads, keywords, reporting and conversions; official MCP supports account queries and limited asset operations.",
        "Yes - official Google Ads MCP server; supports account data retrieval, analysis and limited asset/label operations.",
        "High - extensive documented API and official MCP; production access requires appropriate Google Cloud API access level.",
        "Production access approval and quotas; OAuth configuration and account permissions.",
        "https://developers.google.com/google-ads/api/docs/oauth/overview; https://developers.google.com/google-ads/api/docs/api-policy/access-levels; https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server"
    ],
    "Meta Ads": [
        "Advertising platform for managing Facebook and Instagram advertising campaigns, audiences and performance.",
        "OAuth 2.0; user access tokens; system-user tokens",
        "Requires a Meta developer app and appropriate permissions for Marketing API integrations; official Ads MCP can connect through Facebook login, subject to account eligibility and rollout.",
        "Graph API / REST-style endpoints",
        "Broad Marketing API covering ad accounts, campaigns, ad sets, ads, audiences, creatives, insights and reporting.",
        "Yes - official Meta Ads MCP server; remote endpoint, currently open beta with phased account availability.",
        "High - broad API and official MCP; access and permissions need careful configuration.",
        "App review, permissions, business/ad-account access and phased MCP rollout.",
        "https://developers.facebook.com/docs/marketing-apis/; https://developers.facebook.com/docs/marketing-api/; https://www.facebook.com/business/tools/ads-mcp-server; https://mcp.facebook.com/ads"
    ],
    "LinkedIn Ads": [
        "Professional advertising platform for campaign management, audience targeting and marketing performance.",
        "OAuth 2.0",
        "Developer application is self-serve, but access to Advertising API products and permissions requires application and approval.",
        "REST API",
        "Advertising API includes ad accounts, campaigns, campaign groups, creatives, targeting, reporting and conversions.",
        "No first-party account-connected MCP server confirmed in the reviewed official documentation.",
        "Medium - documented APIs are useful, but access approval and restricted permissions add onboarding friction.",
        "LinkedIn API product approval, permissions and use-case restrictions.",
        "https://learn.microsoft.com/en-us/linkedin/marketing/quick-start; https://learn.microsoft.com/en-us/linkedin/marketing/increasing-access"
    ],
    "GoHighLevel": [
        "All-in-one CRM and marketing automation platform for agencies and businesses.",
        "OAuth 2.0; Private Integration Token",
        "Developer account and private integrations are self-serve; public marketplace distribution requires app review and approval.",
        "REST API",
        "Broad API covering contacts, conversations, messaging, calendars, appointments, payments, workflows and webhooks; official MCP supports 700+ actions.",
        "Yes - official HighLevel MCP server; users connect by signing in and approving account permissions.",
        "High - broad REST API and official MCP with substantial action coverage.",
        "OAuth scopes, account permissions and marketplace approval for public integrations.",
        "https://marketplace.gohighlevel.com/docs/intro/index.html; https://marketplace.gohighlevel.com/docs/Authorization/PrivateIntegrationsToken/index.html; https://marketplace.gohighlevel.com/docs/other/mcp/"
    ],
    "Mailchimp": [
        "Email marketing and audience management platform for campaigns, automations and customer engagement.",
        "API key; OAuth 2.0; HTTP Basic or Bearer authentication",
        "An account owner can generate an API key for their own account; third-party integrations use OAuth. Account plan and feature limits may apply.",
        "REST API",
        "Broad Marketing API covering audiences, contacts, campaigns, automations, reports, templates and e-commerce data.",
        "Documentation MCP exists for searching published developer documentation; it does not directly operate a user's Mailchimp account. No account-connected first-party MCP confirmed.",
        "High - mature REST API and straightforward authentication for account-owned integrations.",
        "API keys grant broad account access; OAuth is required for third-party account connections; role permissions apply.",
        "https://mailchimp.com/developer/marketing/api-concepts/authentication/; https://mailchimp.com/developer/marketing/api-concepts/authentication/api-keys; https://mailchimp.com/developer/marketing/build/ai-tools/mcp-server/"
    ],
    "Klaviyo": [
        "Marketing automation platform focused on email, SMS, customer profiles and e-commerce engagement.",
        "Private API key; OAuth 2.0; public API key for client-side endpoints",
        "Private keys can be created by Owner, Admin or Manager users; partner integrations use OAuth. API and account permissions apply.",
        "REST API",
        "Broad API covering profiles, lists, segments, campaigns, flows, events, metrics, templates and reporting.",
        "Yes - official hosted and local MCP server; remote endpoint supports OAuth and account-level tools.",
        "High - broad API, scoped authentication and official MCP server.",
        "Account role permissions, API scopes and rate limits.",
        "https://developers.klaviyo.com/en/docs/authenticate_; https://developers.klaviyo.com/en/reference; https://developers.klaviyo.com/en/docs/klaviyo_mcp_server; https://developers.klaviyo.com/en/docs/connect_to_the_klaviyo_mcp_server"
    ],
    "systeme.io": [
        "All-in-one platform for sales funnels, email marketing, online courses and affiliate management.",
        "API key",
        "API keys can be generated from account settings; availability and limits should be checked against the account's plan.",
        "REST API",
        "Documented API supports contacts, tags and custom fields, with additional platform automation capabilities.",
        "MCP option is referenced in the official account settings/help documentation; exact public tool coverage and access conditions need further validation.",
        "Medium - useful API for contact and marketing workflows, but narrower documented API coverage than larger marketing platforms.",
        "Limited documented API surface and incomplete public detail on MCP tool coverage and plan restrictions.",
        "https://help.systeme.io/article/2323-how-to-use-systeme-io-public-api; https://systeme.io/"
    ],
    "Pinterest": [
        "Visual discovery and social platform with APIs for Pins, boards, advertising and analytics.",
        "OAuth 2.0",
        "Developers apply for Trial access; Standard access requires an upgrade request and review, including a demonstration of the integration.",
        "REST API",
        "Broad API covering Pins, boards, media, campaigns, ads, audiences, catalogs, conversions and analytics.",
        "No generally available first-party MCP endpoint confirmed in the reviewed official developer documentation; partner-only announcements are not treated as public availability.",
        "Medium - broad API, but production access requires approval and business/account permissions.",
        "Trial versus Standard access restrictions, rate limits and app review.",
        "https://developers.pinterest.com/docs/api/v5/introduction/; https://developers.pinterest.com/docs/getting-started/set-up-authentication-and-authorization/; https://developers.pinterest.com/docs/key-concepts/access-tiers/"
    ],
    "Threads": [
        "Social platform with APIs for publishing and managing Threads content and retrieving account insights.",
        "OAuth 2.0; access tokens",
        "Requires a Meta developer app, user authorization and requested Threads permissions; additional review or access requirements may apply to production use.",
        "Graph API",
        "API supports publishing Threads posts, retrieving account and post information, managing replies and accessing insights.",
        "No first-party Threads-specific MCP server confirmed in the reviewed official documentation.",
        "Medium - useful publishing and account-management API, but narrower than a full social-platform management API.",
        "Meta app configuration, OAuth permissions, token management and platform policy restrictions.",
        "https://developers.facebook.com/docs/threads/; https://developers.facebook.com/docs/threads/get-started"
    ],
    "SendGrid": [
        "Cloud email delivery platform for transactional email, marketing campaigns and email analytics.",
        "API key; Bearer token authentication",
        "API keys are created from account settings; available sending volume and features depend on account verification and plan.",
        "REST API",
        "Broad API covering email delivery, contacts, marketing campaigns, templates, sender identities, statistics and event webhooks.",
        "No first-party account-connected MCP server confirmed in the reviewed official documentation.",
        "High - well-documented REST API, granular API-key permissions and broad email functionality.",
        "Sender identity/domain verification, API-key permissions, account limits and email compliance requirements.",
        "https://www.twilio.com/docs/sendgrid/api-reference/how-to-use-the-sendgrid-v3-api/authentication; https://www.twilio.com/docs/sendgrid/ui/account-and-settings/api-keys; https://www.twilio.com/docs/sendgrid/api-reference"
    ]
}

with open(path, "r", newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    fieldnames = reader.fieldnames

required = [
    "description", "auth_methods", "access_model", "api_type",
    "api_breadth", "mcp_available", "buildability_verdict",
    "main_blocker", "evidence_url"
]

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

print("MARKETING BATCH UPDATED")
print("Apps updated:", updated)
print("Total rows preserved:", len(rows))
print("Saved:", path)
print(", ".join(updates.keys()))
