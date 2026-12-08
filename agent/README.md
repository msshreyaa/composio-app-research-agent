# Composio App Research Agent

## Project Overview

This project explores the buildability of AI agent integrations across 100 applications in 10 categories.

The objective is to understand how accessible each application's developer ecosystem is by researching its APIs, authentication methods, access restrictions, MCP availability, API capabilities and potential integration blockers.

The project combines Python-based research automation, documentation discovery, evidence extraction, manual research and claim-level verification.

## Research Objectives

For each application, the research examines:

- Application category and description
- Authentication methods (OAuth, API keys, tokens and others)
- API access model (self-serve, paid, enterprise or restricted)
- API type and breadth
- Official or documented MCP availability
- Integration buildability verdict
- Main integration blocker
- Supporting evidence URLs

## Research Coverage

The research covers 100 applications across 10 categories:

1. CRM and Sales
2. Support and Helpdesk
3. Communications and Messaging
4. Marketing, Ads, Email and Social
5. Ecommerce
6. Data, SEO and Scraping
7. Developer, Infrastructure and Data Platforms
8. Productivity and Project Management
9. Finance and Fintech
10. AI, Research and Media

## Research Pipeline

The Python research workflow includes:

1. Application categorisation and source discovery.
2. Candidate documentation URL collection.
3. URL filtering and prioritisation.
4. Documentation fetching.
5. Keyword-based relevance scoring.
6. Evidence extraction for APIs, authentication, MCP, webhooks and access restrictions.
7. Evidence consolidation and deduplication.
8. Manual research updates and corrections.
9. Sample claim verification against documentation.
10. Generation of a searchable HTML research case study.

## Pipeline Results

| Metric | Result |
|---|---:|
| Applications researched | 100 |
| Candidate URLs discovered | 3,901 |
| Candidate URLs after filtering | 402 |
| Successful fetches in collection batch | 394 |
| Failed fetches in collection batch | 8 |
| Evidence clues extracted | 8,633 |
| Unique app-sentence pairs after deduplication | 5,714 |
| Duplicate occurrences removed | 2,919 |
| Claims in verification sample | 56 |
| Applications in verification sample | 7 |

These figures describe research and processing activity, not overall research accuracy.

## Verification

A sample of 56 claims across 7 applications was reviewed against supporting documentation.

The audit recorded:

- 28 Verified
- 1 Correct
- 15 Partially verified
- 5 Partially correct
- 7 Assessment - not objectively verifiable

The sample is limited and does not represent a verified accuracy score for all 100 applications. Partial claims require further review.

## Key Research Insights

- Having an API does not automatically mean an integration is easy to build.
- Authentication and commercial access restrictions can be major blockers.
- MCP availability varies: some implementations are generally available, while others are limited to previews, developer tooling or restricted access.
- Missing documentation should not automatically be interpreted as the absence of an API.
- Automated evidence collection helps organise research, but human verification remains necessary.

## Technology

- Python
- Pandas
- CSV-based research datasets
- Documentation fetching and evidence extraction
- HTML, CSS and JavaScript
- VS Code

## Project Structure

```text
composio-app-research-agent/
│
├── agent/
│   └── Research and pipeline scripts
│
├── data/
│   └── apps.csv
│
├── research/
│   └── research_results.csv
│
├── verification/
│   └── initial_accuracy_audit.csv
│
└── output/
    └── app_research_case_study.html
```

Additional scripts and supporting files are maintained in the project folders.

## View the Case Study

Open:

`output/app_research_case_study.html`

The case study contains the research summary, category breakdown, pipeline metrics, verification audit, limitations and searchable 100-application research matrix with evidence links.

## Limitations and Future Improvements

- Expand claim-level verification across all 100 applications.
- Improve evidence-to-field traceability.
- Distinguish generally available MCP integrations from gated or preview implementations.
- Improve automated relevance scoring.
- Resolve ambiguous application identities and documentation gaps.
- Add more systematic checks for outdated or unsupported documentation.

## Conclusion

This project demonstrates a research-assisted approach to evaluating the integration readiness of applications for AI agents.

It combines automation with manual investigation to turn scattered developer documentation into a structured research matrix, while keeping access restrictions, uncertainty and verification limitations visible.