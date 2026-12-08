# Composio App Research Agent

## Project Overview
A research project evaluating the integration buildability of 100 applications across 10 categories for AI agents.

The research examines authentication, API availability and breadth, access restrictions, MCP availability, buildability and integration blockers.

## Research Methodology
The project combines Python-based automation with manual research and verification.

Workflow:
1. Organise 100 applications into 10 categories.
2. Discover candidate developer documentation URLs.
3. Fetch and prioritise documentation.
4. Score document relevance using keyword-based heuristics.
5. Extract evidence about APIs, authentication, MCP, webhooks and access restrictions.
6. Consolidate and deduplicate evidence.
7. Update the research matrix through manual research and corrections.
8. Audit a sample of claims against documentation.
9. Generate a searchable HTML case study.

## Research Results

| Metric | Result |
|---|---:|
| Applications researched | 100 |
| Categories | 10 |
| Candidate URLs discovered | 3,901 |
| Candidate URLs after filtering | 402 |
| Successful fetches in collection batch | 394 |
| Failed fetches in collection batch | 8 |
| Evidence clues extracted | 8,633 |
| Unique app-sentence pairs | 5,714 |
| Claims in verification sample | 56 |
| Apps in verification sample | 7 |

These are research and processing metrics, not an overall accuracy score.

## Verification
A sample of 56 claims across 7 applications was audited:

- 28 Verified
- 1 Correct
- 15 Partially verified
- 5 Partially correct
- 7 Assessment - not objectively verifiable

The sample is limited and is not representative of all 100 applications. Partial claims require further review.

## Technology
- Python
- Pandas
- CSV
- HTML, CSS and JavaScript
- VS Code

## Project Structure

```text
composio-app-research-agent/
├── agent/          # Research and pipeline scripts
├── data/           # Application input dataset
├── research/       # Research results matrix
├── verification/   # Claim verification audit
├── output/         # Generated HTML case study
├── index.html      # GitHub Pages entry point
├── README.md
└── .gitignore
```

## How to Run

1. Install Python 3.12 or later.
2. Clone this repository.
3. Open the project folder in a terminal.
4. Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

5. Install the required dependencies. If a `requirements.txt` file is present, run:

```powershell
pip install -r requirements.txt
```

6. Review the Python scripts inside the `agent/` directory to identify the research pipeline entry point and run the required stages in sequence.

7. To regenerate the HTML case study, run:

```powershell
python agent/build_case_study.py
```

The generated report is saved to:

`output/app_research_case_study.html`

The research scripts may require additional dependencies listed in their imports.

## View the Case Study

The `index.html` file in the repository root is the GitHub Pages entry point. The `output/` folder also contains the generated case study.

## Key Findings

- API availability alone does not guarantee integration readiness.
- Authentication and commercial access restrictions can be significant blockers.
- MCP availability varies between generally available integrations, previews, developer tooling and restricted access.
- Missing documentation should not automatically be interpreted as the absence of an API.
- Automated evidence collection supports research but does not replace human verification.

## Limitations and Future Improvements

- Expand claim-level verification across all 100 applications.
- Improve evidence-to-field traceability.
- Distinguish generally available MCP integrations from gated or preview implementations.
- Improve relevance scoring and resolve ambiguous product identities.
- Add systematic checks for outdated documentation.

## Conclusion

This project demonstrates a research-assisted approach to evaluating application integration readiness for AI agents, combining automation, structured evidence collection and human review.
