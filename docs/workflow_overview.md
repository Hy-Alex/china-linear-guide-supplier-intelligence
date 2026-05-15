# Workflow Overview

## Purpose

This document summarizes the operating model behind the repository. The goal is to present the project as a lightweight supplier intelligence workflow for procurement teams, not as a developer-first automation package.

## Operating Idea

The workflow combines structured public-source research with a simple qualification framework. It is designed for the stage before RFQs, samples, audits, and formal supplier onboarding.

The outcome is a buyer-facing research asset that helps teams:

- compare supplier candidates more consistently
- distinguish likely manufacturers from probable traders
- identify export-ready profiles faster
- build internal shortlists with rationale and risk notes

## Workflow Stages

### 1. Sourcing Scope Definition

Start with a narrow component category, sourcing objective, and buyer use case. This keeps the research commercially relevant and reduces noisy lead collection.

Examples:

- backup suppliers for linear guides
- initial landscape for ball screw sourcing
- export-ready manufacturers for OEM machinery components

### 2. Public Source Collection

Capture supplier candidates from public channels that buyers already use in fragmented ways:

- Alibaba
- 1688
- Made-in-China
- supplier-owned English websites
- supplier-owned Chinese websites
- public product catalogs

### 3. Supplier Normalization

Normalize the visible supplier profile into a structured record:

- company names
- Chinese and English identity fields
- location
- product focus
- website or source URL
- evidence notes

This stage improves comparability and reduces duplicate or confusing records.

### 4. Qualification Layer

Apply a practical first-pass evaluation framework across factors such as:

- manufacturer probability
- export maturity
- engineering depth
- catalog specialization
- website quality
- commercial clarity

This is not a legal or technical approval step. It is a triage step that helps buyers decide where to spend their time.

### 5. Risk Flag Layer

Track visible concerns outside the numeric score so analysts and buyers can quickly understand where verification effort is needed.

Examples:

- likely trading company
- low specialization confidence
- marketplace-led sourcing trail
- weak evidence quality
- inconsistent company identity

### 6. Buyer-Facing Delivery

Package the research into a workbook or structured export that supports internal review.

Typical buyer-facing tabs include:

- supplier master
- shortlist
- scoring logic
- source evidence
- method notes

## Why This Positioning Matters

Most sourcing stakeholders do not want a technical explanation of how data was collected. They want a workflow that improves supplier visibility and makes qualification decisions easier to defend internally.

That is why this repository emphasizes:

- procurement research operations
- manufacturer qualification support
- structured supplier comparison
- shortlist-oriented outputs
- transparent methodology and limitations

## Relationship To The Code

The code exists to support the workflow, not the other way around. `src/` remains intentionally lightweight and secondary in the presentation of the repository.
