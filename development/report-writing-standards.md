---
title: "Report Writing Standards and Mandatory Agent Gate"
weight: 10
---

# Report Writing Standards and Mandatory Agent Gate

**Mandatory gate:** No human contributor or coding agent may create or edit any file under `reports/` until they have read this document and the matching standard guide under [standards/](standards/).

Every deliverable in `SmartDroneInspection-docs` maps to a specific Capstone (`SEP490`) milestone and international software engineering standard. Mixing abstraction levels—such as leaking backend code into customer-readable requirements or writing database migration diaries inside architecture documents—causes review failures and makes reports hard to read.

---

## 1. Mandatory Pre-Write Gate

- **STD-01 MUST** read [SmartDroneInspection-docs/AGENTS.md](../AGENTS.md) and this file before drafting or editing any file in `reports/`.
- **STD-02 MUST** open the matching standard reference in [standards/](standards/) for the report being modified:
  - **Report 3 (SRS):** [ISO/IEC/IEEE 29148 and ISO/IEC 25010](standards/srs-iso-ieee-29148-and-iso-25010.md)
  - **Report 4 (SDD):** [IEEE Std 1016 Software Design Descriptions](standards/sdd-ieee-1016.md)
  - **Report 5 (Test Docs & Workbooks):** [ISO/IEC/IEEE 29119 Software Testing](standards/testing-iso-ieee-29119.md)
  - **Reports 1, 2, 6, 7 (Intro, PM Plan, User Guides, Final Synthesis):** [ISO/IEC/IEEE 26514 and PMI PMBOK](standards/user-guides-iso-ieee-26514.md)
- **STD-03 MUST** identify the exact **target reader** and **technical depth** in Section 2 before writing a single sentence.
- **STD-04 MUST** verify every behavioral claim, UI screen/button/toggle name, chronological workflow sequence (`A -> B -> C -> D`), lifecycle transition, permission boundary, and metric against live code or authentic runtime evidence before writing—never document non-existent toggles, invert execution preconditions (such as Inspector payout before Customer payment), or use screenshots showing out-of-order states.
- **STD-05 MUST** scope edits strictly to the requested report or feature ownership slice (`FE-01`–`FE-24`); never alter or renumber another owner's sections without authorization.
- **STD-06 MUST** pass `git diff --check` plus `python -I -m unittest discover -s tools/tests -p "test_*.py" -v` before committing.
- **STD-07 MUST** follow the **Record of Changes Row Budget**: keep **1–3 consolidated milestone rows** in **Reports 1–5**, **0–1 consolidated milestone rows** in **Report 6**, and **1 consolidated milestone row** in **Report 7**, leaving remaining rows blank inside the template table rather than appending a new row on every minor edit.
- **STD-08 MUST** maintain **Automatic Index & TOC Synchronization**: keep `w:updateFields w:val="true"` and `doNotAutoCompressPictures="true"` enabled in Word exports (`tools/report_ooxml.py`), synchronize `report-7-final-project-report/07-submission-index.md`, `report-5-test-report/` index/statistics sheets, and `_index.md` metadata after version or structure updates, and refresh Word fields before final release export.
- **STD-09 MUST** enforce **DOCX Layout & Image Hygiene**: never insert forced mid-body `pageBreakBefore` breaks on subsections or individual user-guide steps (reserve hard page breaks for `level == 1` chapters), and cap portrait phone screenshots (`height > width * 1.4`) at `4_600_000` EMU and other tall diagrams at `5_400_000` EMU so headings, figures, and captions share pages cleanly without oversized whitespace.
- **STD-10 MUST** follow the **Present-State Canon (Delete Removed Features & Ban Diff Narration)**: write every report body, table, diagram (`.drawio`, `.dbml`, `.mmd`, `.png`), and test sheet strictly as a current product specification—delete removed items completely and state active rules directly without before-after contrasts.

---

## 2. Audience, Standard, and Abstraction Level Matrix

| Report | Primary Audience | Governing Standard(s) | Technical Depth | Required Focus |
| --- | --- | --- | --- | --- |
| **Report 1** — Project Introduction | Review council, supervisor, non-technical stakeholders | SEP490 Business Case | **Low** | Problem statement, competitor comparison, product vision, value proposition, explicit exclusions (`LI-1`–`LI-8`). |
| **Report 2** — Project Management Plan | Supervisor, PM/QA reviewers, team members | **PMI PMBOK** | **Low–Medium** | WBS (`FE-01`–`FE-24` + cross-cutting), schedule, effort budget, Risk Register, RACI, quality gates, communications. |
| **Report 3** — Software Requirement Specification (SRS) | **Customers**, business reviewers, QA testers, developers | **ISO/IEC/IEEE 29148**, **ISO/IEC 25010** | **Low (Business behavior, implementation-neutral)** | Plain-language *what* the system does for each role (`Customer`, `Inspector`, `Manager`, `Admin` / `Administrator`, `System`; canonical codes defined in `§2.1` and `§3.1.3`), screen flows, verifiable NFR thresholds, `BR-*`, `MSG*`. |
| **Report 4** — Software Design Document (SDD) | Software engineers, maintainers, technical evaluators | **IEEE Std 1016** | **Architectural (Steady-state as-built)** | Viewpoint-driven architecture: package/module boundaries, normalized entity/table relationships, Class & Sequence views, core API contracts, design invariants. |
| **Report 5** — Test Documentation & Workbooks | QA lead, testers, evaluation council | **ISO/IEC/IEEE 29119-2 / -3 / -4** | **Medium (Executable UI steps & evidence)** | Test strategy/levels/techniques (`Report5` Doc); reproducible UI-action test procedures, expected screen results, truthful round statuses (`.xlsx` workbooks). |
| **Report 6** — Software User Guides | End users (4 roles) & system installer | **ISO/IEC/IEEE 26514:2022** | **Low** | Task-oriented step-by-step instructions matching visible UI labels and **visually verified** screenshot callouts (`❶ ❷ ❸`). |
| **Report 7** — Final Project Report | Thesis defense council | SEP490 Capstone Synthesis | **Layered** | Consolidated book assembling Reports 1–6 cleanly (`export_report7.py`), keeping chapters accessible except Chapter IV SDD depth. |

---

## 3. Anti-Leak & Plain-Language Rules (Preventing Developer/AI Clutter)

Agents commonly read code diffs or migration files and leak raw implementation artifacts directly into business or test documents. Apply these hard boundaries:

1. **Zero code/DB/protocol leaks in Reports 1, 2, 3, 5, 6:**
   - Never mention Java/TypeScript/Dart class names, React hooks, SQL table/column names, `JSONB`/index internals, Flyway migration IDs (`V*`), MinIO object keys, raw REST routes (`/api/v1/...`), or internal HTTP error enums in prose or test procedures.
   - Express rules from the user and business observer's perspective: *"Uploading over 25 MB is rejected with an error message"* instead of *"Throws HTTP 413 PAYLOAD_TOO_LARGE from FlightPermitPolicy"*.
2. **Zero migration diaries or verbose code dumps in Report 4 (SDD):**
   - Document the **current steady-state design**, never historical change logs (*"added in V60, altered in V61, backfilled in V64"*).
   - Document main entity/table responsibilities, keys, Class/Sequence views, primary endpoints/roles, and architectural invariants—not line-by-line boilerplate DTO fields or internal storage path formatting.
3. **Clean punctuation & prose hygiene across all reports:**
   - **Ban slash-chaining (`A/B/C`)** in sentences and procedures. Write *"PDF, PNG, JPG, or WEBP"* or *"Customer or Manager"* rather than `PDF/PNG/JPG/WEBP` or `Customer/Manager`. Keep `/` only for established compounds (*read-only*, *pass/fail*, HTTP paths inside Report 4 specs).
   - **Ban synthetic `[TAG]` markers** such as `[NOTE]`, `[WARN]`, `[UI]`, or `[SUPERSEDED]` in prose and step text; write *"Note:"* in plain prose. Retain `[TC-XX-YY]` only in the `Test Cases` index sheet where the template expects it.
   - **Avoid nested parentheses** `(... (...))`, repeated `(MFx)`/`(FE-xx)`/`(BR-xx)` cross-ref clutter when parent sections or appendix tables already establish traceability, arrow chains (`->`), or `ALL_CAPS` / `ALL_CAPS_SNAKE_CASE` code-like status and role identifiers in business prose (`Reports 1, 2, 3, 5-Documentation, 6`) and SRS `.drawio` diagrams (in Report 3, keep canonical uppercase role codes `ADMIN`, `MANAGER`, `CUSTOMER`, `INSPECTOR`, `SYSTEM` only inside `§2.1 Actors` and `§3.1.3 Screen Authorization`, and write readable Title Case `Admin` / `Administrator`, `Manager`, `Customer`, `Inspector`, `System` / `the system` everywhere else; similarly express states in Title Case such as `Open`, `Approved`, `Payment Due`, `Paid`, and avoid camelCase variable names, `backend` / `endpoint` terms, or informal shorthand such as `FYI`); preserve technical class/method/enum specs in `Report 4` and `Report 5 Unit Test`, command lines in `Report 6` Part 2 Install, and frozen historical snapshots under `weekly-project-reports/`, `review-2-*`, and `project-tracking/`. Exported Word/Excel files render inline code formatting as plain text, so backticks never excuse code-style uppercase tokens in prose.
   - **No PR-diff test phrasing (`TST-07`):** Write `Report 5` test cases as green-field black-box QA scenarios (`<= 4` steps), never testing deleted code or diff negatives (*"retired approval action"*, *"without hardcoded 70%"*, *"omit VAT rows"*).
   - **Consistent domain names:** Always use the 4 human login roles (`Administrator` / `Admin` [`ADMIN`], `Manager` [`MANAGER`], `Customer` [`CUSTOMER`], `Inspector` [`INSPECTOR`]) and `System` [`SYSTEM`] (using natural Title Case in customer-readable prose and canonical codes in actor/RBAC tables and technical specs), 4 workflows (`MF1`–`MF4`), 24 features (`FE-01`–`FE-24`), and verified integration names (`SmartDroneHub`, `DroneKnowledgeAI`, `YOLO11`, `Sepay VietQR`, `VNPay`, `MinIO`, `PostgreSQL 17`).

---

## 4. Present-State Canon (`STD-10` — No Diff Narration or Stale Traces)

When code or requirements change, AI assistants frequently carry PR-diff framing into prose and leave stale diagram labels behind. Every deliverable (`Reports 1–7`, `Report 5` workbooks, `.drawio`, `.dbml`, `.mmd`, and exported `.png` assets) follows three non-negotiable rules outside `Record of Changes` and frozen historical folders (`weekly-project-reports/`, `review-2-*`):

1. **Delete removed capabilities completely:** Remove every reference to discontinued fields, DB columns, UI toggles, roles, or workflows from prose, tables, test sheets, diagrams, and captions. Never preserve `"Retired Capability"` disclaimers, `[SUPERSEDED]` markers, or *"before removal"* notes in report bodies.
2. **State what IS today; forbid diff-transition and negative-diff phrasing:** Never frame edits around git diffs, refactor directions, or before-after contrasts. Strictly forbid both transition phrases (`changed from ... to ...`, `moved from ... to ...`, `replaced ... with ...`, `split from ... into ...`, `updated from ... to ...`, `switched to`, Vietnamese *"đã thay đổi theo hướng ..."*, *"không còn ... nữa mà đổi thành ..."*, *"trước đây ... nay chuyển sang ..."*) and negative-diff phrases (`previously`, `formerly`, `used to`, `no longer`, `was removed`, `replaced the former`, `VAT-free`, `without VAT`, `without separate VAT rows`, `without waiting for <removed gate>`, `without requiring <old gate>`, `without quoting <old rule>`, `without a collapsible <old control>`, `instead of <old>`, `rather than <old>`, `legacy <feature>`). Keep valid domain lifecycle states distinct (`Active`, `In Maintenance`, `Retired` for drones or buildings; neutral **Out-of-Scope Domains** boundaries).
3. **Maintain source-diagram and screenshot parity:** Update `.drawio` tabs, `smartdrone-physical-erd.dbml`, Mermaid definitions, and exported `.png` screenshots in lockstep whenever entities, fields, or UI labels change. When a `diagrams/*.drawio` source exists for that diagram type, add any new or supplemental diagram as a new `<diagram>` tab matching the original tab format and style (`STD-11`) rather than substituting off-style Mermaid-purple renders. Generate `reports/report-4-software-design-document/assets/diagrams/smartdrone-physical-erd-compact.png` and `diagrams/smartdrone-physical-erd-compact.pdf` by importing `diagrams/smartdrone-physical-erd.dbml` on **`dbdiagram.io`**, choosing **Arrange -> Compact**, and exporting PNG/PDF directly (never substitute custom HTML/CSS card grids).
4. **Enforce clean diagram routing, spacing, and UI callout discipline:** Check every diagram for zero orthogonal/polyline crossings over boxes or text and maintain clear spacing (`>= 16px` between peer nodes, explicit `<Array as="points">` detours around intermediate shapes). For Report 6 UI callouts, follow strictly `1:1` prose-marker-to-box matching (`❶ ❷`), target the exact step controls (never box whole pages/tables just to explain every screen region), capture authentic English UI states matching the step's point in the lifecycle without test-fixture names or informal chat data, and visually verify zero clipped text or backdrop spillover.

| Anti-Pattern (`Before/After or Transition Diff Prose`) | Clean Present-State Rewrite (`STD-10`) |
| --- | --- |
| *"Customer Web displays Amount to pay without a separate VAT row or fixed percentage, and Manager publishes without waiting for Inspector payout."* | *"Customer Web displays the agreed order fee less confirmed contract deposit as **Amount to pay** (computing balances directly from stored rates); Manager approves and publishes the deliverable for Customer review, while Inspector payout unlocks independently after confirmed Customer settlement."* |
| *"Request Summary cards render cleanly without a collapsible Overview toggle."* | *"Request Summary renders a persistent 4-column role-scoped card with clickable detail modals (`Asset`, `Checkpoints`, `Customer`, `Inspector`)."* |
| *"Completes refund using 3 buckets instead of the former 5-part VAT/TNCN allocation and records legacy unallocated reconciliations."* | *"Completes refund with an exact three-bucket commission-only allocation (`Inspector payout reduction + Platform commission adjustment + Platform absorbed amount = Refund amount`) and supports individual allocation reconciliation for unallocated completed refunds."* |
| *"Deposit columns were split out of `service_requests` into `service_request_deposits`, `users.roles` moved to scalar `role`, and `Move to category` moved from the bottom to the top bar."* | *"`service_request_deposits` stores 1:1 deposit terms and settlement records linked to `service_requests`; `users.role` stores each account's canonical role; the `Field Evidence` preview header provides the **Move to category** control above the active media viewer."* |
| *Leaving `vat_rate`, `tncn_rate`, `5-part`, or `MAINTENANCE_ENGINEER` inside `.drawio` / `.dbml` / `unit-test-data.json` after updating prose.* | *"Remove dropped fields/roles from `.drawio` tabs, DBML, and exported `.png` files, and update `Report5_Unit Test` method lists to match live `src/test/java` methods."* |

---

## 5. Standard Guides Directory

- [srs-iso-ieee-29148-and-iso-25010.md](standards/srs-iso-ieee-29148-and-iso-25010.md) — **Report 3 (SRS)** normative requirements & quality-model rules.
- [sdd-ieee-1016.md](standards/sdd-ieee-1016.md) — **Report 4 (SDD)** viewpoint-driven software design rules.
- [testing-iso-ieee-29119.md](standards/testing-iso-ieee-29119.md) — **Report 5** testing process, template, and reproducible UI step rules.
- [user-guides-iso-ieee-26514.md](standards/user-guides-iso-ieee-26514.md) — **Reports 1, 2, 6, 7** user assistance, project management, and thesis synthesis rules.
