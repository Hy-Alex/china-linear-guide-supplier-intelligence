# Sample Supplier Lead Schema

This schema describes the columns used in [raw_supplier_leads.csv](/abs/path/not/available). The file is a **portfolio demo dataset** built from fictional sample suppliers for the China linear guide / linear motion sourcing theme.

None of the records should be treated as verified real suppliers. The purpose is to show how a procurement-facing supplier intelligence workflow can structure raw leads before scoring, shortlist creation, and deeper verification.

## Column Definitions

### `supplier_id`

Unique internal identifier for each lead record.

Why it matters for qualification:

- makes records easy to reference across workbook tabs, analyst notes, and evidence logs
- supports deduplication when the same supplier appears on multiple platforms
- gives procurement teams a stable handle before a legal entity name is fully normalized

### `english_name`

English-facing supplier name used in export-style directories, buyer workbooks, or analyst summaries.

Why it matters for qualification:

- helps buyers quickly scan a longlist in a familiar language
- supports matching across English websites, marketplace listings, and outreach drafts
- can reveal branding consistency or inconsistency during later verification

### `chinese_name`

Chinese company name or sample Chinese trading name associated with the supplier lead.

Why it matters for qualification:

- supports cross-checking against Chinese-language sources such as 1688 or domestic company pages
- improves identity normalization when English names vary
- helps distinguish whether multiple listings may refer to the same underlying company

### `city`

Supplier city based on the sample profile.

Why it matters for qualification:

- adds geographic context for manufacturing clusters
- helps buyers understand likely logistics patterns and regional specialization
- supports regional filtering when a client prefers suppliers near a port or existing factory base

### `province`

Chinese province or municipality associated with the sample supplier.

Why it matters for qualification:

- provides a second layer of location normalization
- helps analysts group suppliers by industrial region
- supports regional risk or sourcing-strategy decisions

### `source_platform`

The public-source channel where the lead was supposedly identified in the demo workflow, such as `Alibaba sample`, `1688 sample`, `Made-in-China sample`, or `Direct website sample`.

Why it matters for qualification:

- shows where the lead entered the pipeline
- helps analysts compare platform bias, such as marketplace-heavy versus direct-site-heavy discovery
- supports traceability when buyers ask how a supplier was found

### `website`

Supplier website or sample landing-page URL associated with the record.

Why it matters for qualification:

- provides the primary location for later evidence capture
- helps assess website quality, export readiness, and company identity consistency
- supports analyst review of catalog depth, contact structure, and technical detail

### `product_focus`

Short summary of the supplier's main linear motion offering in the sample dataset.

Why it matters for qualification:

- helps measure niche fit for the target sourcing project
- supports specialization scoring by showing whether the supplier is focused or too broad
- gives procurement users a fast way to align leads with product requirements

### `evidence_notes`

Free-text analyst note summarizing why the supplier appears relevant in the sample dataset.

Why it matters for qualification:

- captures the first-pass rationale behind keeping the lead
- supports later scoring on manufacturer probability, engineering depth, or export maturity
- creates an audit trail so shortlist decisions are not based on names alone

### `data_status`

Explicit label that the row is fictional sample data and not yet verified.

Why it matters for qualification:

- prevents accidental misuse of the demo dataset as live sourcing intelligence
- reinforces the difference between portfolio structure and verified supplier research
- helps clients understand that real-world verification would still be required before outreach

## How The Fields Work Together

Taken together, these columns support the earliest stage of supplier qualification:

- identity fields: `supplier_id`, `english_name`, `chinese_name`
- location fields: `city`, `province`
- source traceability fields: `source_platform`, `website`
- commercial relevance fields: `product_focus`, `evidence_notes`
- portfolio safety field: `data_status`

This structure is intentionally lightweight. It is designed to show how raw supplier leads can move from unstructured discovery into a review-ready procurement dataset before additional steps such as scoring, risk flags, shortlist logic, and workbook export.
