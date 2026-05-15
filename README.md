# China Supplier Intelligence Workflow

Lightweight procurement research workflow for evaluating Chinese industrial suppliers, structuring qualification signals, and producing shortlist-ready outputs for sourcing teams.

This repository is positioned as a supplier intelligence portfolio project, not a generic scraping demo. The emphasis is on manufacturer qualification support, export-readiness assessment, and buyer-facing research delivery.

## Project Overview

Industrial sourcing teams rarely struggle with a lack of supplier names. They struggle with fragmented information, inconsistent company identities, mixed manufacturer and trader listings, and weak comparability across public sources.

This project shows how a focused China supplier intelligence workflow can turn scattered marketplace listings, supplier websites, and public company signals into a structured procurement research output. The result is a lightweight system for longlist creation, shortlist prioritization, and first-pass manufacturer qualification support.

## Business Problem

For industrial buyers, early-stage sourcing research is often messy:

- supplier information is distributed across Alibaba, 1688, Made-in-China, and supplier-owned sites
- true manufacturers and trading companies are frequently mixed together
- export readiness is difficult to assess from public signals alone
- technical relevance and catalog focus are not easy to compare at scale
- procurement teams need a reviewable shortlist, not a pile of browser tabs

This repository demonstrates a practical way to structure that ambiguity into a repeatable sourcing workflow.

## Workflow Overview

The workflow is designed to support procurement decision-making rather than technical data extraction for its own sake.

1. Define a target component niche and sourcing scenario.
2. Collect supplier candidates from relevant public B2B channels.
3. Normalize company identity, product focus, and source traceability.
4. Score manufacturer probability, export readiness, and commercial usability.
5. Flag trader risk, weak evidence, and low-specialization profiles.
6. Export a buyer-facing workbook with longlist, shortlist, rationale notes, and source references.

Supporting notes:

- methodology: [docs/methodology.md](docs/methodology.md)
- workflow summary: [docs/workflow_overview.md](docs/workflow_overview.md)
- scoring framework: [docs/supplier_scoring.md](docs/supplier_scoring.md)

## Supplier Intelligence Features

- manufacturer qualification signals for first-pass supplier screening
- export readiness indicators for international B2B evaluation
- structured supplier comparison for sourcing and procurement review
- shortlist-oriented scoring logic with transparent rationale notes
- source traceability that supports analyst review and client delivery
- AI-assisted research workflow positioning for B2B sourcing operations

## Manufacturer Vs Trader Logic

One of the most important parts of industrial supplier research is separating likely factories from intermediaries. This repository frames that problem as a supplier evaluation workflow rather than a binary label.

Signals that usually strengthen manufacturer confidence:

- focused product range within a coherent industrial niche
- evidence of workshop, machining, testing, or production capability
- technical specifications, tolerances, drawings, or engineering language
- OEM, customization, or application-support references
- consistent company identity across public platforms and company sites

Signals that often increase trader risk:

- very broad unrelated catalogs
- marketplace-heavy presence with weak company-site support
- generic sales copy with little technical depth
- inconsistent naming, branding, or location details
- no visible evidence of production capability

The goal is not to claim final certainty. The goal is to help buyers decide which suppliers deserve deeper review, outreach, samples, or audits.

## Qualification Workflow

This project is built around a simple qualification pipeline:

1. Source a relevant lead.
2. Normalize company and product information.
3. Capture visible qualification evidence.
4. Score the supplier using a lightweight procurement framework.
5. Apply risk flags in parallel with the score.
6. Move strong candidates into a shortlist for buyer review.

The qualification logic is intentionally lightweight. It is meant to support research operations and internal triage, not replace direct supplier verification.

## Example Output Tables

The curated deliverable layer is stored under [sample_output](sample_output/README.md). Runtime exports generated locally stay in `output/`.

Example buyer-facing structures:

| Table | Purpose |
| --- | --- |
| `supplier_master` | structured longlist with source traceability and scoring columns |
| `shortlist` | prioritized review set for sourcing or procurement follow-up |
| `source_evidence` | analyst-friendly record of public signals and qualification notes |
| `scoring_logic` | transparent explanation of the evaluation framework |
| `method_notes` | limitations, assumptions, and intended buyer use |

Illustrative previews:

- [sample_output/sample_tables/supplier_master_preview.md](sample_output/sample_tables/supplier_master_preview.md)
- [sample_output/sample_tables/shortlist_preview.md](sample_output/sample_tables/shortlist_preview.md)
- [sample_output/sample_tables/export_readiness_preview.md](sample_output/sample_tables/export_readiness_preview.md)

## Screenshots

The screenshot section is designed to show a procurement-facing analyst workflow rather than code or architecture.

### Shortlist / Procurement Decision Layer

Selective shortlist view showing which suppliers were advanced, which were held back, and how the first-pass procurement decision layer is presented.

![Shortlist workbook view](sample_output/screenshots/02-shortlist.png)

### Workflow Example / Analyst Reasoning

Visible handoff flow from raw lead through qualification signals and risk notes into a shortlist decision, optimized for analyst-style reasoning and LinkedIn presentation.

![Workflow example workbook view](sample_output/screenshots/03-workflow-example.png)

### Supplier Master / Supplier Intelligence Depth

Longlist-style supplier master sheet showing sourcing depth, qualification texture, and the broader research context behind the shortlist.

![Supplier master workbook view](sample_output/screenshots/01-supplier-master.png)

## Repository Structure

```text
china-linear-guide-supplier-intelligence/
|-- README.md
|-- requirements.txt
|-- docs/
|   |-- methodology.md
|   |-- workflow_overview.md
|   |-- supplier_scoring.md
|   `-- buyer_use_cases.md
|-- sample_output/
|   |-- README.md
|   |-- screenshots/
|   `-- sample_tables/
|-- workflow/
|   |-- README.md
|   |-- qualification_logic/
|   |-- scoring_framework/
|   `-- export_readiness/
|-- output/
|   `-- china_linear_guide_supplier_intelligence_sample.xlsx
`-- src/
    `-- export_sample_workbook.py
```

Notes on positioning:

- `sample_output/` is the curated portfolio layer for GitHub and LinkedIn presentation
- `output/` remains the raw/generated runtime folder for local exports
- `src/` is intentionally kept secondary to the sourcing workflow narrative

## Technical Stack

The implementation is intentionally lightweight:

- Python for structured research processing and workbook export
- pandas and openpyxl for tabular shaping and Excel delivery
- markdown documentation for methodology, scoring, and workflow clarity

The business value is in the qualification logic and deliverable structure, not in complex software architecture.

## LinkedIn-Ready Summary

Built a lightweight China supplier intelligence workflow for procurement and sourcing teams, focused on manufacturer qualification support, export-readiness screening, structured supplier comparison, and shortlist-oriented research delivery. The project demonstrates how Python and AI-assisted research operations can turn fragmented public supplier information into a usable B2B sourcing workflow.

## Future Improvements

- add polished workbook screenshots that look like procurement analyst deliverables
- expand category templates beyond linear motion and automation components
- strengthen manufacturer-vs-trader signal documentation with more evidence patterns
- add richer buyer-facing sample outputs for shortlist review and qualification notes
- extend the AI-assisted research layer for analyst note generation and evidence summarization

## Running The Demo Export

Generate the sample workbook with:

```bash
python src/export_sample_workbook.py
```

This writes the runtime workbook to `output/china_linear_guide_supplier_intelligence_sample.xlsx`.
