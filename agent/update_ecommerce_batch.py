import csv

path = "research/research_results.csv"

updates = {
    "Shopify": [
        "E-commerce platform for creating online stores, managing products, orders, payments and customer experiences.",
        "OAuth 2.0; access tokens; custom app credentials",
        "Merchants can create custom apps for their stores; public app distribution and protected data access require Shopify review and approval where applicable.",
        "GraphQL Admin API; REST Admin API (legacy); Storefront API",
        "Broad APIs for products, orders, customers, inventory, fulfillment, discounts, payments and storefront operations.",
        "Shopify MCP for merchant store management is documented as coming soon and not publicly available. Shop MCP is available for buyer-side product discovery and checkout, not merchant account administration.",
        "High - mature APIs and strong developer ecosystem; merchant MCP availability remains a limitation.",
        "Protected customer data approval, API scopes, app distribution requirements and merchant MCP not yet publicly available.",
        "https://shopify.dev/docs/api/usage/authentication; https://shopify.dev/docs/api/usage/access-scopes; https://shopify.dev/docs/api/shopify-mcp; https://shopify.dev/docs/agents/shop-mcp"
    ],
    "WooCommerce": [
        "Open-source WordPress e-commerce platform for managing products, orders, customers and online stores.",
        "Consumer key and consumer secret; HTTP Basic authentication; OAuth 1.0a; WordPress Application Password for MCP",
        "Self-serve for store owners with WordPress and WooCommerce access; API keys are generated in the store dashboard and permissions follow the selected WordPress user.",
        "REST API; WordPress REST API; GraphQL through extensions",
        "Broad store API covering products, orders, customers, coupons, shipping, taxes, reports and webhooks.",
        "Yes - official WooCommerce abilities exposed through the WordPress MCP Adapter; currently developer preview and requires installation of the adapter plugin.",
        "High - open-source platform, broad REST API and official MCP abilities for product and order operations.",
        "Requires a self-hosted or managed WordPress store, correct user permissions, HTTPS and MCP Adapter setup.",
        "https://developer.woocommerce.com/docs/apis/rest-api/; https://developer.woocommerce.com/docs/apis/rest-api/authentication/; https://developer.woocommerce.com/docs/features/mcp/"
    ],
    "BigCommerce": [
        "E-commerce platform providing hosted storefronts, commerce APIs and store-management tools.",
        "OAuth 2.0; API account access tokens; X-Auth-Token",
        "Merchants create store-level API accounts; public apps require developer registration and merchant authorization. MCP requires store-owner enablement and user scopes.",
        "REST API; GraphQL Storefront API; GraphQL Admin API",
        "Broad APIs for catalog, products, orders, customers, inventory, payments, content, shipping, storefronts and webhooks.",
        "Yes - Storefront MCP is generally available; Store Management MCP is in early access. Docs MCP is separate and only searches documentation.",
        "High - extensive API coverage and official shopper and administrator MCP capabilities.",
        "Store owner must enable MCP; management access requires administrator-granted user scopes and plan-based rate limits.",
        "https://docs.bigcommerce.com/developer/api-reference/rest/admin/overview; https://docs.bigcommerce.com/developer/docs/overview/api-fundamentals/api-accounts; https://docs.bigcommerce.com/developer/api-reference/mcp/overview; https://docs.bigcommerce.com/developer/api-reference/mcp/store-management"
    ],
    "Salesforce Commerce Cloud": [
        "Enterprise commerce platform for building and managing digital storefronts, product catalogs and shopping experiences.",
        "OAuth 2.1; SLAS tokens; JWT; Account Manager authentication",
        "Developer access requires a Commerce Cloud environment and appropriate Salesforce account and client configuration; production use depends on customer licensing and permissions.",
        "REST APIs; Shopper APIs; Admin APIs; GraphQL in selected services",
        "Broad Shopper and Admin APIs for products, baskets, checkout, orders, inventory, customers and commerce operations.",
        "Yes - B2C DX MCP server provides developer access to SCAPI and storefront development workflows; developer preview, not generally available.",
        "Medium-High - substantial commerce APIs and an emerging developer MCP, but enterprise provisioning adds friction.",
        "Commerce Cloud environment, OAuth scopes, client permissions, licensing and preview-only MCP availability.",
        "https://developer.salesforce.com/docs/commerce/commerce-api/guide/scapi-get-started.html; https://developer.salesforce.com/docs/commerce/commerce-solutions/guide/authorization.html; https://developer.salesforce.com/docs/commerce/commerce-api/references/about-commerce-api/about.html"
    ],
    "Magento": [
        "Open-source and enterprise e-commerce platform, now part of Adobe Commerce, for customizable online stores.",
        "OAuth 1.0a; admin and customer bearer tokens; session authentication; Adobe IMS OAuth 2 for Commerce as a Cloud Service",
        "Self-hosted Magento Open Source can be installed and configured by developers; Adobe Commerce Cloud requires a commercial license and appropriate Adobe access.",
        "REST API; GraphQL; SOAP",
        "Broad APIs for catalog, products, customers, carts, checkout, orders, inventory, pricing and store configuration.",
        "No first-party merchant-operation MCP server confirmed in the reviewed official Adobe Commerce documentation.",
        "High - extensive APIs and customization options; deployment and integration setup require technical expertise.",
        "Hosting and version differences, role-based ACL permissions, integration configuration and deployment complexity.",
        "https://developer.adobe.com/commerce/webapi/get-started/; https://developer.adobe.com/commerce/webapi/get-started/authentication/; https://developer.adobe.com/commerce/webapi/rest/reference/"
    ],
    "Squarespace": [
        "Website-building platform with integrated e-commerce, product, inventory and order management.",
        "API keys; OAuth 2.0",
        "Custom application API keys require a Commerce Advanced plan; OAuth extensions require registration and approval through Squarespace.",
        "REST Commerce APIs",
        "APIs cover products, inventory, orders, fulfillments, transactions, profiles and form submissions.",
        "No first-party account-connected MCP server confirmed in the reviewed official developer documentation.",
        "Medium - useful commerce APIs, but access depends on plan and approved OAuth integration for extensions.",
        "Commerce Advanced plan requirement for custom applications and OAuth client registration for extensions.",
        "https://commerce-apis.squarespace.com/commerce-apis/authentication-and-permissions; https://commerce-apis.squarespace.com/oauth"
    ],
    "Ecwid": [
        "E-commerce platform for adding online stores and shopping functionality to websites and social channels.",
        "OAuth 2.0; secret access token; public access token",
        "Developers can create custom apps and authorize individual stores; public apps require app development and merchant installation.",
        "REST API",
        "Broad store APIs for products, orders, customers, categories, discounts, shipping, payments, store settings and reports.",
        "No first-party account-connected MCP server confirmed in the reviewed official developer documentation.",
        "High - straightforward REST API, OAuth support and store-specific tokens with permission scopes.",
        "Store-specific authorization, app permissions, token security and API rate limits.",
        "https://docs.ecwid.com/api-reference; https://docs.ecwid.com/get-started/make-your-first-api-request; https://docs.ecwid.com/develop-apps/app-settings"
    ],
    "Gumroad": [
        "E-commerce platform for creators to sell digital products, memberships, subscriptions and other products.",
        "Access token; Bearer token authentication",
        "Creators can generate API access from their Gumroad account; API access is tied to the account and its permissions.",
        "REST API",
        "API supports products, sales, subscribers, subscriptions, offers, license keys and related creator-commerce operations.",
        "No first-party account-connected MCP server confirmed in the reviewed official documentation.",
        "Medium - useful creator-commerce API, but narrower than full commerce platforms.",
        "Limited API coverage relative to enterprise commerce systems; account token security and platform limits.",
        "https://gumroad.com/api"
    ],
    "Amazon Selling Partner": [
        "Amazon marketplace API platform for automating seller and vendor operations, listings, orders and inventory.",
        "Login with Amazon OAuth 2.0; AWS Signature Version 4 for request signing; Restricted Data Token for sensitive data",
        "Developers must register through the Solution Provider Portal and request roles; public apps require Amazon approval for Appstore distribution, while private apps can self-authorize.",
        "REST API; GraphQL through Data Kiosk",
        "Broad APIs for orders, listings, catalog, pricing, inventory, shipping, finances, reports, notifications and fulfillment.",
        "No first-party account-connected MCP server confirmed in the reviewed official SP-API documentation.",
        "Medium-High - extensive APIs and sandbox support, but onboarding, role approval and request signing add significant complexity.",
        "Developer registration, role qualification, seller authorization, restricted data requirements and rate limits.",
        "https://developer-docs.amazon.com/sp-api/docs/onboarding-overview; https://developer-docs.amazon.com/sp-api/docs/roles-in-the-selling-partner-api; https://developer-docs.amazon.com/sp-api/docs/role-mappings-for-types"
    ],
    "Fanbasis": [
        "Creator-commerce platform for selling digital products, memberships, subscriptions and experiences.",
        "Public developer authentication details not established from the official documentation reviewed.",
        "Public self-serve API access and third-party developer onboarding could not be confirmed; vendor confirmation is required.",
        "Public API type not established from reviewed official sources.",
        "Public API endpoint coverage and supported commerce resources could not be independently verified.",
        "No first-party MCP server confirmed in the reviewed official sources.",
        "Low-Medium - potential commerce workflow integration, but public API availability and capabilities remain unverified.",
        "Insufficient public developer documentation; need confirmation of API access, authentication, scopes and commercial requirements.",
        "https://fanbasis.com"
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

print("ECOMMERCE BATCH UPDATED")
print("Apps updated:", updated)
print("Total rows preserved:", len(rows))
print("Saved:", path)
print(", ".join(updates.keys()))
