import pandas as pd
from pathlib import Path

file_path = Path("research/research_results.csv")
df = pd.read_csv(file_path)

updates = {
    "NotebookLM": {
        "description": "AI research assistant for analysing sources and generating answers from notebooks; Google documents a Gemini Notebook API and remote MCP server.",
        "auth_methods": "Google OAuth 2.0 access token with notebook scope; Google Cloud project required.",
        "access_model": "Requires Google Cloud API enablement and eligible Google account authentication; API availability and account eligibility should be checked against current Google documentation.",
        "api_type": "Official REST API and remote MCP over Streamable HTTP.",
        "api_breadth": "Notebook creation and management, source ingestion, notebook metadata and source listing; documented MCP exposes seven tools.",
        "mcp_available": "Yes - official Google Gemini Notebook remote MCP server.",
        "buildability_verdict": "High - official API and MCP support core notebook and source workflows.",
        "main_blocker": "Google Cloud project setup, OAuth scope and account eligibility; documented API scope is narrower than the complete consumer NotebookLM experience.",
        "evidence_url": "https://developers.google.com/notebook/docs/mcp; https://docs.cloud.google.com/gemini/enterprise/notebooklm-enterprise/docs/api-notebooks"
    },
    "Fathom": {
        "description": "AI meeting assistant that records meetings and provides summaries, transcripts and action items.",
        "auth_methods": "User-level API keys; OAuth app registration for partner integrations; MCP uses account sign-in.",
        "access_model": "Public API documentation is available; API keys are created by users. MCP access depends on plan and trial eligibility.",
        "api_type": "Public REST API and official MCP integration.",
        "api_breadth": "Meeting insights including summaries, transcripts and action items; access is limited by the user's meeting permissions.",
        "mcp_available": "Yes - official Fathom MCP integration.",
        "buildability_verdict": "High - public API and MCP enable meeting-data workflows.",
        "main_blocker": "User-level meeting permissions, API rate limits and plan-dependent MCP access.",
        "evidence_url": "https://help.fathom.video/en/articles/8368641; https://help.fathom.video/en/articles/11497793; https://help.fathom.video/en/articles/14649409"
    },
    "Reducto": {
        "description": "Agentic document-processing platform for parsing, extracting, splitting, classifying and editing documents.",
        "auth_methods": "Bearer API key for REST API; OAuth sign-in for hosted MCP.",
        "access_model": "Requires a Reducto account and API credentials or MCP sign-in; usage is subject to account access and service pricing.",
        "api_type": "REST API, SDKs and hosted remote MCP server.",
        "api_breadth": "Document parsing, structured extraction, splitting, classification, editing and asynchronous processing with webhooks.",
        "mcp_available": "Yes - official hosted Reducto MCP server.",
        "buildability_verdict": "High - documented API, SDKs and MCP support document-processing agents.",
        "main_blocker": "Account/API-key access and usage costs; some workflows also require the Reducto CLI.",
        "evidence_url": "https://docs.reducto.ai/quickstart; https://docs.reducto.ai/"
    },
    "Devin": {
        "description": "AI software-engineering agent that works on coding tasks in managed development environments.",
        "auth_methods": "Service-user API key or personal access token; Bearer authentication using cog_ credentials for current API/MCP access.",
        "access_model": "Requires a Devin organisation/account; service-user credentials and permissions are managed by organisation administrators.",
        "api_type": "REST API and official MCP support.",
        "api_breadth": "Programmatic session management and organisation workflows; available operations and permissions depend on API version and principal.",
        "mcp_available": "Yes - Devin MCP authentication is documented; current MCP access requires supported cog_ credentials.",
        "buildability_verdict": "High - API and MCP provide programmatic access to coding-agent workflows.",
        "main_blocker": "Organisation access, service-user setup, RBAC permissions and correct credential type.",
        "evidence_url": "https://docs.devin.ai/api-reference/authentication; https://docs.devin.ai/llms.txt"
    },
    "Higgsfield": {
        "description": "AI image and video generation platform with developer APIs and agent integrations.",
        "auth_methods": "API key for developer API; MCP and CLI use an authenticated Higgsfield account.",
        "access_model": "API requires a separate API account, payment method and prepaid USD balance; MCP requires an active paid subscription.",
        "api_type": "REST API, Python/TypeScript SDKs, webhooks and MCP/CLI integrations.",
        "api_breadth": "Image and video generation across multiple models; asynchronous jobs, status tracking, output retrieval and cost estimation.",
        "mcp_available": "Yes - official Higgsfield MCP endpoint and agent integrations.",
        "buildability_verdict": "High - API supports product integrations while MCP supports agent-driven generation.",
        "main_blocker": "Prepaid API costs and separate billing/access from the consumer subscription; generated files have limited retention.",
        "evidence_url": "https://higgsfield.ai/creator-hub/help-center/integrations/what-is-the-higgsfield-api; https://higgsfield.ai/creator-hub/help-center/integrations/how-do-i-connect-higgsfield-to-ai-agent"
    },
    "Mermaid CLI": {
        "description": "Open-source command-line tool that converts Mermaid diagram definitions into SVG, PNG and PDF files.",
        "auth_methods": "No service authentication required for local CLI use; dependencies and local runtime access are required.",
        "access_model": "Open-source package installable through npm; local execution rather than a hosted account-based service.",
        "api_type": "Local CLI and Node.js programmatic interface; no hosted REST or GraphQL API documented.",
        "api_breadth": "Diagram rendering from Mermaid definitions and Markdown; output formats include SVG, PNG and PDF.",
        "mcp_available": "No official MCP server identified in the reviewed project documentation.",
        "buildability_verdict": "Medium - useful as a local agent tool, but not a hosted SaaS integration.",
        "main_blocker": "Requires a local Node.js environment and rendering dependencies; no hosted API or official MCP documented.",
        "evidence_url": "https://github.com/mermaid-js/mermaid-cli"
    },
    "YouTube Transcript": {
        "description": "Product identity unresolved: the app name does not uniquely identify a transcript provider.",
        "auth_methods": "Unverified - cannot attribute authentication to a provider without confirming the product identity.",
        "access_model": "Unverified - vendor and plan requirements have not been established.",
        "api_type": "Unverified - transcript API documentation found for similarly named providers, but no exact product match established.",
        "api_breadth": "Unverified - do not attribute another provider's transcript, batch, translation or webhook capabilities to this app.",
        "mcp_available": "Unverified - no exact vendor match established.",
        "buildability_verdict": "Not assessable - product identity needs confirmation.",
        "main_blocker": "Ambiguous app name; a website or vendor identifier is required before assessing API, authentication or MCP support.",
        "evidence_url": "https://www.youtubetranscript.dev/api-docs; https://youtubetranscript.net/api"
    },
    "Grain": {
        "description": "AI meeting intelligence platform for recordings, transcripts, notes, action items and sales workflows.",
        "auth_methods": "Personal Access Token, Workspace Access Token and OAuth 2.0; Bearer token authentication.",
        "access_model": "Personal tokens are available on all plans; workspace-wide tokens require admin access and Business or Enterprise plans; OAuth workspace-wide access requires verification and admin approval.",
        "api_type": "Public REST API, webhooks and official MCP integration.",
        "api_breadth": "Read meeting data, manage recordings, transcripts, notes, clips, playlists, tags and sharing; receive real-time events through webhooks.",
        "mcp_available": "Yes - official Grain MCP server using OAuth; access follows workspace permissions and plan restrictions.",
        "buildability_verdict": "High - public API, webhooks and MCP support meeting-data automation.",
        "main_blocker": "Workspace permissions and plan restrictions; workspace-wide access requires admin approval or elevated plan access.",
        "evidence_url": "https://support.grain.com/en/articles/18792556-grain-api; https://developers.grain.com/mcp/; https://developers.grain.com/authentication.html"
    }
}

fields = [
    "description",
    "auth_methods",
    "access_model",
    "api_type",
    "api_breadth",
    "mcp_available",
    "buildability_verdict",
    "main_blocker",
    "evidence_url"
]

updated = []

for app_name, values in updates.items():
    mask = df["app_name"].astype(str).str.strip().eq(app_name)

    if mask.sum() != 1:
        raise ValueError(
            f"Expected exactly one row for {app_name}, found {mask.sum()}"
        )

    for field in fields:
        df.loc[mask, field] = values[field]

    updated.append(app_name)

df.to_csv(file_path, index=False)

print("AI / RESEARCH / MEDIA BATCH UPDATED")
print("Apps updated:", len(updated))
print("Total rows preserved:", len(df))
print("Saved:", file_path)
print(", ".join(updated))
print("Previously researched Consensus and Otter AI rows preserved.")
