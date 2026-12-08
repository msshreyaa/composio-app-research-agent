
import pandas as pd
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "research" / "research_results.csv"
AUDIT_FILE = ROOT / "verification" / "initial_accuracy_audit.csv"
OUTPUT_DIR = ROOT / "output"
OUTPUT_FILE = OUTPUT_DIR / "app_research_case_study.html"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load research files
df = pd.read_csv(DATA_FILE).fillna("")
audit = pd.read_csv(AUDIT_FILE).fillna("")

def find_column(frame, names):
    for name in names:
        if name in frame.columns:
            return name
    return None

name_col = find_column(df, ["app_name", "name", "app"])
category_col = find_column(df, ["category", "app_category"])

if not name_col:
    raise ValueError(f"App name column not found. Available columns: {list(df.columns)}")

fields = [
    "description", "auth_methods", "access_model", "api_type",
    "api_breadth", "mcp_available", "buildability_verdict",
    "main_blocker", "evidence_url"
]

# Category summary
if category_col:
    category_counts = df[category_col].value_counts().to_dict()
else:
    category_counts = {"Unspecified": len(df)}

category_html = "".join(
    f"<tr><td>{escape(str(k))}</td><td>{v}</td></tr>"
    for k, v in category_counts.items()
)

# Verification audit summary
status_col = find_column(audit, ["verification_status"])
audit_counts = audit[status_col].value_counts().to_dict() if status_col else {}

audit_html = "".join(
    f"<tr><td>{escape(str(k))}</td><td>{v}</td></tr>"
    for k, v in audit_counts.items()
)

# Build app matrix
matrix_rows = []

for _, row in df.iterrows():
    cells = [
        f"<td>{escape(str(row.get(name_col, '')))}</td>",
        f"<td>{escape(str(row.get(category_col, 'Not specified') if category_col else 'Not specified'))}</td>"
    ]

    for field in fields:
        value = str(row.get(field, ""))

        if field == "evidence_url" and value.strip():
            links = []
            for url in value.split(";"):
                url = url.strip()
                if url.startswith(("https://", "http://")):
                    safe_url = escape(url, quote=True)
                    links.append(
                        f'<a href="{safe_url}" target="_blank" rel="noopener noreferrer">Source</a>'
                    )
            display = " · ".join(links) if links else escape(value)
        else:
            display = escape(value)

        cells.append(f"<td>{display}</td>")

    matrix_rows.append("<tr>" + "".join(cells) + "</tr>")

matrix_html = "\n".join(matrix_rows)

# Completeness
core_fields = [field for field in fields if field != "evidence_url"]
complete_rows = sum(
    all(str(row.get(field, "")).strip() for field in core_fields)
    for _, row in df.iterrows()
)

evidence_rows = (
    df["evidence_url"].astype(str).str.strip().ne("").sum()
    if "evidence_url" in df.columns else 0
)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Composio App Research Case Study</title>
<style>
* {{ box-sizing: border-box; }}
body {{
    margin: 0;
    font-family: Arial, sans-serif;
    background: #f4f6fa;
    color: #202b3c;
    line-height: 1.6;
}}
header {{
    background: #14213d;
    color: white;
    padding: 55px 8%;
}}
header h1 {{ font-size: 34px; margin: 0 0 12px; }}
header p {{ max-width: 850px; color: #dce5f5; }}
main {{ max-width: 1250px; margin: auto; padding: 30px 5%; }}
section {{
    background: white;
    padding: 26px;
    margin: 22px 0;
    border-radius: 12px;
    box-shadow: 0 3px 14px rgba(0,0,0,.05);
}}
h2 {{ color: #173b70; margin-top: 0; }}
.stats {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
    gap: 14px;
}}
.stat {{ background: #edf3fb; padding: 20px; border-radius: 10px; }}
.stat strong {{ display: block; font-size: 27px; color: #174a8b; }}
table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
th, td {{
    border: 1px solid #e1e6ee;
    padding: 10px;
    text-align: left;
    vertical-align: top;
}}
th {{ background: #eaf0f8; position: sticky; top: 0; }}
.table-wrap {{ overflow-x: auto; max-height: 650px; }}
input {{
    width: 100%;
    padding: 12px;
    border: 1px solid #cbd5e1;
    border-radius: 7px;
    margin: 10px 0 16px;
}}
a {{ color: #1765b1; }}
.note {{
    background: #fff6df;
    border-left: 4px solid #d49a22;
    padding: 14px;
}}
footer {{ text-align: center; padding: 25px; color: #667085; }}
@media print {{
    body {{ background: white; }}
    section {{ box-shadow: none; break-inside: avoid; }}
}}
</style>
</head>
<body>
<header>
<h1>Researching the Buildability of 100 Apps</h1>
<p>A structured research project exploring API access, authentication,
MCP availability, access restrictions and the feasibility of building
agent integrations across 10 application categories.</p>
<p><strong>Project:</strong> Composio AI Product Operations Research Assignment</p>
</header>

<main>
<section>
<h2>1. Executive Summary</h2>
<p>
This project evaluates 100 applications to understand how practical it is
to build agent integrations for them. The research examines developer
documentation, authentication methods, API capabilities, access models,
MCP availability and potential integration blockers.
</p>
<p>
The research combines automated source discovery and evidence collection
with manual review and corrections. The resulting matrix is a research
resource, not a guarantee that every integration is immediately buildable.
</p>
</section>

<section>
<h2>2. Research at a Glance</h2>
<div class="stats">
<div class="stat"><strong>{len(df)}</strong>Applications researched</div>
<div class="stat"><strong>{len(category_counts)}</strong>Categories</div>
<div class="stat"><strong>{complete_rows}</strong>Rows with core fields populated</div>
<div class="stat"><strong>{evidence_rows}</strong>Rows with evidence URL references</div>
<div class="stat"><strong>{len(audit)}</strong>Claims in verification sample</div>
</div>
</section>

<section>
<h2>3. Application Categories</h2>
<table>
<thead><tr><th>Category</th><th>Applications</th></tr></thead>
<tbody>{category_html}</tbody>
</table>
</section>

<section>
<h2>4. Research Dimensions</h2>
<ul>
<li><strong>Authentication:</strong> OAuth, API keys, tokens, Basic authentication and other methods.</li>
<li><strong>Access model:</strong> Self-serve, paid plans, enterprise access, approval or waitlist requirements.</li>
<li><strong>API type:</strong> REST, GraphQL, SDKs, command-line interfaces and other developer surfaces.</li>
<li><strong>API breadth:</strong> Range of documented capabilities and resources.</li>
<li><strong>MCP availability:</strong> Official or documented MCP options and their restrictions.</li>
<li><strong>Buildability:</strong> Practical feasibility and the main known integration blocker.</li>
<li><strong>Evidence:</strong> Documentation and source references used during research.</li>
</ul>
</section>

<section>
<h2>5. Research Workflow</h2>
<ol>
<li>Organised 100 applications into 10 categories.</li>
<li>Discovered candidate developer documentation and source URLs.</li>
<li>Filtered and prioritised candidate URLs for collection.</li>
<li>Fetched documentation pages and scored relevance using keyword heuristics.</li>
<li>Extracted evidence clues about APIs, authentication, MCP, webhooks and access restrictions.</li>
<li>Consolidated and deduplicated evidence.</li>
<li>Updated research rows through category-wise research batches and manual corrections.</li>
<li>Reviewed a sample of claims against supporting documentation.</li>
</ol>
</section>

<section>
<h2>6. Pipeline Results</h2>
<table>
<tbody>
<tr><th>Metric</th><th>Observed result</th></tr>
<tr><td>Candidate URLs discovered</td><td>3,901</td></tr>
<tr><td>Candidate URLs after filtering</td><td>402</td></tr>
<tr><td>Successful fetches in collection batch</td><td>394</td></tr>
<tr><td>Failed fetches in that batch</td><td>8</td></tr>
<tr><td>High relevance documents</td><td>202</td></tr>
<tr><td>Medium relevance documents</td><td>111</td></tr>
<tr><td>Low relevance documents</td><td>81</td></tr>
<tr><td>Evidence clues extracted</td><td>8,633</td></tr>
<tr><td>Unique app-sentence pairs after deduplication</td><td>5,714</td></tr>
<tr><td>Duplicate occurrences removed</td><td>2,919</td></tr>
</tbody>
</table>
<p class="note">
These figures describe collection and processing activity. Relevance scores
are heuristic, and fetch success is not the same as research accuracy.
Extracted evidence clues are not automatically verified facts.
</p>
</section>

<section>
<h2>7. Verification Audit</h2>
<p>A sample of 56 claims across 7 applications was checked against documentation.</p>
<table>
<thead><tr><th>Verification status</th><th>Claims</th></tr></thead>
<tbody>{audit_html}</tbody>
</table>
<p class="note">
The sample is limited and not representative of all 100 applications.
Partially verified and partially correct claims still need further review.
Seven assessment claims were classified as not objectively verifiable.
These results should not be presented as a final accuracy percentage.
</p>
</section>

<section>
<h2>8. Research Limitations and Open Questions</h2>
<ul>
<li>A populated field does not mean every claim has been independently verified.</li>
<li>Missing documentation does not prove that an application has no API or MCP.</li>
<li>Some APIs require paid plans, enterprise agreements, approval or customer access.</li>
<li>MCP availability can mean hosted MCP, developer tooling, preview access or documentation-only support.</li>
<li>Keyword-based relevance scoring can prioritise irrelevant pages or miss useful documentation.</li>
<li>Some application identities or product documentation remain ambiguous.</li>
</ul>
<h3>Applications requiring additional review</h3>
<ul>
<li><strong>Copper:</strong> MCP access has beta or early-access restrictions.</li>
<li><strong>Fanbasis:</strong> Public developer documentation is insufficient to confirm capabilities.</li>
<li><strong>Sherlock:</strong> Product identity needs confirmation.</li>
<li><strong>Paygent Connect:</strong> Product identity remains unresolved.</li>
<li><strong>YouTube Transcript:</strong> Exact application or vendor needs confirmation.</li>
</ul>
</section>

<section>
<h2>9. Complete Application Research Matrix</h2>
<p>Search by application name, category, API, authentication, MCP or buildability.</p>
<input id="search" type="text" placeholder="Search the application matrix..." onkeyup="filterTable()">
<div class="table-wrap">
<table id="matrix">
<thead>
<tr>
<th>Application</th><th>Category</th><th>Description</th><th>Authentication</th>
<th>Access Model</th><th>API Type</th><th>API Breadth</th><th>MCP Availability</th>
<th>Buildability Verdict</th><th>Main Blocker</th><th>Evidence</th>
</tr>
</thead>
<tbody>{matrix_html}</tbody>
</table>
</div>
</section>

<section>
<h2>10. Key Takeaways</h2>
<ul>
<li>API existence alone does not establish integration readiness.</li>
<li>Authentication, commercial access and permission restrictions can be as important as API breadth.</li>
<li>MCP availability needs careful interpretation; a preview or developer tool is not necessarily generally available.</li>
<li>Automated research helps discover and organise evidence, but human verification remains essential.</li>
<li>Uncertainty should be recorded explicitly instead of turning missing evidence into a negative conclusion.</li>
</ul>
</section>

<section>
<h2>11. Conclusion</h2>
<p>
The project produced a structured research matrix covering 100 applications
and a repeatable research pipeline to support source discovery, evidence
collection and review. It also identified limitations requiring human
judgement, particularly around access restrictions, MCP maturity and
uncertain product identities.
</p>
<p>
The next improvement would be deeper claim-level verification, clearer
evidence-to-field traceability and a more systematic way to distinguish
generally available integrations from gated or limited access.
</p>
</section>
</main>

<footer>Composio App Research Project · Research matrix and methodology</footer>

<script>
function filterTable() {{
    const input = document.getElementById("search").value.toLowerCase();
    const rows = document.querySelectorAll("#matrix tbody tr");
    rows.forEach(row => {{
        row.style.display = row.innerText.toLowerCase().includes(input) ? "" : "none";
    }});
}}
</script>
</body>
</html>
"""

OUTPUT_FILE.write_text(html, encoding="utf-8")

print("CASE STUDY GENERATED SUCCESSFULLY")
print(f"Applications included: {len(df)}")
print(f"Audit claims included: {len(audit)}")
print(f"Saved to: {OUTPUT_FILE}")
