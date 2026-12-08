---
title: "SRS Standard: ISO/IEC/IEEE 29148 and ISO/IEC 25010"
weight: 10
---

# SRS Standard: ISO/IEC/IEEE 29148 and ISO/IEC 25010

Applies to **Report 3 — Software Requirement Specification (`reports/report-3-software-requirement-specification/`)**.

---

## 1. Authoritative Basis

- **ISO/IEC/IEEE 29148** (*Systems and software engineering — Life cycle processes — Requirements engineering*): Governs how Stakeholder and Software Requirements Specifications (SRS) are elicited, written, structured, and verified.
- **ISO/IEC 25010** (*Systems and software Quality Requirements and Evaluation — SQuaRE, 2011 / 2023 revisions*): Provides the standardized product quality taxonomy for measurable Non-Functional Requirements (NFRs).

---

## 2. Core Principles Required by ISO/IEC/IEEE 29148

### 2.1 Audience & Implementation Independence ("What, not How")

- Under ISO/IEC/IEEE 29148, the SRS acts as a shared agreement bridging **Customers, domain reviewers, QA testers, and developers**. Section 1 explicitly establishes the intended audience so non-technical stakeholders (including Customers) can read and validate every requirement.
- Under Clause 5.2.5 (**Appropriate** characteristic), requirements must be **implementation-independent** ("black-box" system behavior). Specify *what* the system must do and *what* constraints apply—never dictate internal software design, database schemas, query internals, frameworks, or API plumbing.

### 2.2 Characteristics of Individual Requirements (Clause 5.2.5)

Every functional requirement (`FE-01`–`FE-24`), business rule (`BR-*`), and NFR (`NFR-*`) in Report 3 must satisfy:

| Characteristic | Definition in Standard | Practical Rule for Report 3 |
| --- | --- | --- |
| **Necessary** | Essential capability or constraint; omitting it creates a deficiency. | Exclude internal dev tooling or retired maintenance scope. |
| **Appropriate** | Minimal architectural/design constraint; maximally implementation-independent. | Describe visible user outcomes, never Java classes, SQL/JSONB columns, webhooks, or HTTP routes. |
| **Unambiguous** | Admits one clear interpretation. | Name exact actor role (`Customer`, `Inspector`, `Manager`, `Admin` / `Administrator`, `System`) in readable Title Case and exact state/condition (`Open`, `Approved`, `Payment Due`, `Paid`). |
| **Complete** | Contains all necessary inputs, preconditions, flows, and responses. | Include Trigger, Actors, Normal Case, Alternative/Abnormal Cases, and error messages (`MSG*`). |
| **Singular** | Atomic requirement without bundled unrelated behaviors. | Keep each `FE-01`–`FE-24` focused on its atomic capability. |
| **Feasible** | Achievable within cost, schedule, tech, and legal bounds. | Match verified system capabilities (`SEP490` scope & Vietnam UAV rules). |
| **Verifiable** | Provable via finite test, inspection, or demonstration. | Pair every NFR with a numeric threshold and verification method. |
| **Correct** | Factually accurate with zero contradictions across files. | Cross-check rules against live behavior and business rules table. |
| **Conforming** | Follows project syntax and section structure. | Maintain Report 3's 6-file layout (`00`–`05`) and plain-prose style. |

---

## 3. Standard SRS Outline Mapping (Clause 9 to Report 3 Files)

| ISO/IEC/IEEE 29148 Section | Report 3 File | Content Guidelines |
| --- | --- | --- |
| **1. Introduction** (Purpose, Scope, Overview, References, Glossary) | `01-overall-description.md` | Business context, product boundaries, non-technical overview, terminology without implementation details. |
| **2. Overall Description** (Product Functions, User Characteristics, Constraints, Assumptions) | `02-user-requirements.md` | Actors, Use Case list (`Verb + Object`), Screen Flow, Screen Descriptions, Role Authorization (`All Records` vs `Own Records`), Conceptual Entities. |
| **3. Specific Requirements** (External Interfaces, Functional Requirements, Usability/Performance/Attributes) | `03-functional-requirements.md` & `04-non-functional-requirements.md` | Behavioral specs per `FE-01`–`FE-24`; measurable NFRs categorized using **ISO/IEC 25010** quality characteristics (`Functional Suitability`, `Performance Efficiency`, `Compatibility`, `Interaction Capability / Usability`, `Reliability`, `Security`, `Maintainability`, `Flexibility / Portability`, `Safety`). |
| **4. Supporting Information & Traceability** | `05-requirement-appendix.md` | Business rules (`BR-01`–`BR-55`), common rules, system messages (`MSG*`), and bidirectional `FE` traceability matrix. |

---

## 4. Mandatory Customer-Readability Guardrails

- **SRS-01 MUST NOT** include database implementation terms (`PostgreSQL`, `pgvector` internals, `JSONB`, `HNSW`, table/column names), API endpoints (`/api/v1/...`), HTTP error codes (`403`/`409`), webhook signature mechanics, camelCase code identifiers (`commissionRate`, `{maxLength}`), `backend` / `endpoint` phrasing, framework names (`Flutter`, `compose`), or source filenames in Report 3 prose.
- **SRS-02 MUST** phrase access controls in user terms (*"Customers view only their own inspections"*) rather than code/query jargon (*"Query Own Data SQL predicate"*).
- **SRS-03 MUST** quantify every NFR (metric + numeric threshold + verification method) mapped to an **ISO/IEC 25010** characteristic instead of vague claims (*"fast"*, *"secure"*, *"user-friendly"*).
- **SRS-04 MUST** avoid redundant inline cross-references and code-like notation in narrative SRS sections and overview tables (`§3.1.7`, `§3.1.8`, `§3.2–§3.25`): omit repeated `MF1`–`MF4` prefixes on subsections when parent sections already group flows, avoid repeating `(FE-xx)` / `(BR-xx)` / `(§3.x)` tags in every table row or sentence when Appendix `§5.1` and `§5.4` carry full traceability, keep `FE-xx` in feature headings/traceability matrices, and express states in readable Title Case (`Open`, `Pending Assignment`, `Field Completed`, `Approved`, `Payment Due`, `Paid`) rather than `ALL_CAPS` or `SNAKE_CASE` enums or `->` chains—across both Markdown prose and Report 3 `.drawio` diagrams.
- **SRS-05 MUST** keep Report 3 strictly **present-state (`STD-10`)**: remove deleted features cleanly rather than keeping `Retired Capability` headings or `[SUPERSEDED]`/`previously`/`no longer` footnotes, and state active rules directly (for example, specify *"settlement calculates the agreed order fee less confirmed contract deposit under the platform commission rate"* instead of *"VAT-free without separate VAT rows"*, and *"summary cards display fixed role-scoped fields and clickable detail modals"* instead of *"without a collapsible Overview toggle"*).
- **SRS-06 MUST** keep canonical uppercase role codes (`ADMIN`, `MANAGER`, `CUSTOMER`, `INSPECTOR`, `SYSTEM`) **only** inside `§2.1 Actors` (paired with human names, e.g., `Administrator (ADMIN)`) and `§3.1.3 Screen Authorization` column headers; write **readable Title Case role names** (`Admin` / `Administrator`, `Manager`, `Customer`, `Inspector`, `System` / `the system`) everywhere else across Report 3 prose, use cases, NFRs, business rules (`BR-*`), traceability tables, and SRS diagrams, and avoid casual shorthand (`FYI`) or unnecessary brand-enum styling.
