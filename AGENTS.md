# AGENTS.md

Repository rules for authoring and maintaining `SmartDroneInspection-docs`.
Read this alongside [README.md](README.md) before editing any report or tool.

> **MANDATORY REPORT AUTHORING GATE:** Before creating or editing **any** file under `reports/`, you **MUST** read [development/report-writing-standards.md](development/report-writing-standards.md) AND the matching governing standard guide under [development/standards/](development/standards/) (`srs-iso-ieee-29148-and-iso-25010.md`, `sdd-ieee-1016.md`, `testing-iso-ieee-29119.md`, or `user-guides-iso-ieee-26514.md`). Do not write prose until you confirm the report's target audience and abstraction level.

## 1. Branch & Repository Hygiene

- Never commit directly to `main`. Create or switch to a dedicated branch (`docs/<scope>-<short-description>` or `fix/<scope>`).
- Never modify original template binaries (`tools/templates/`, `reports/report-5-test-report/template/Report5_Test Report.xlsx`) or hand-edit exported files under `reports/generated/`.
- **Record of Changes row budget:** Keep **1–3 consolidated content rows** for **Reports 1–5**, **0–1 consolidated content rows** for **Report 6**, and **1 consolidated content row** for **Report 7**, leaving the remaining rows blank to preserve the official table shell (merge incremental updates into the latest milestone row instead of adding a new row per minor edit).
- **Automatic Index & TOC sync:** Keep `w:updateFields w:val="true"` and `doNotAutoCompressPictures="true"` enabled in exported Word packages (`tools/report_ooxml.py`), synchronize `report-7-final-project-report/07-submission-index.md`, `report-5-test-report/` index/statistics, and `_index.md` metadata whenever versions or sections change, and refresh Word fields before final handover.
- Scope edits strictly to the requested report or feature owner slice (`FE-01`–`FE-24`); do not alter or renumber another owner's feature sections or test rows without coordination.

## 2. Technical Depth & Target Audience by Report

Keep each deliverable at the exact abstraction level its readers expect (aligned with [README.md §5](README.md#5-c%C3%A1ch-vi%E1%BA%BFt-target-reader--gi%E1%BB%8Dng-v%C4%83n-cho-t%E1%BB%ABng-report)):

| Deliverable | Target Reader | Technical Depth | Tone & Focus |
| --- | --- | --- | --- |
| **Report 1** (`report-1-project-introduction/`) | Review council, supervisor, non-technical stakeholders | **Low** | Persuasive, business-problem and product-value focused; clear scope exclusions (`LI-1`–`LI-8`). |
| **Report 2** (`report-2-project-management-plan/`) | Supervisor, PM/QA evaluators, team members | **Low–Medium** | Quantitative, commitment-oriented PM prose (WBS, effort, risk register, quality gates, RACI). |
| **Report 3 — SRS** (`report-3-software-requirement-specification/`) | Customers, business reviewers, QA testers, developers | **Low (Business-level, non-technical)** | Clear, Customer-readable business behavior using readable Title Case role names (`Admin` / `Administrator`, `Manager`, `Customer`, `Inspector`, `System`) in prose, reserving canonical `ADMIN`, `MANAGER`, `CUSTOMER`, `INSPECTOR`, `SYSTEM` codes for `§2.1 Actors` and `§3.1.3 Screen Authorization`, alongside screen flows, `NFR-*`, `BR-*`, and `MSG*` without technical jargon. |
| **Report 4 — SDD** (`report-4-software-design-document/`) | Software engineers, maintainers, technical council | **Architectural (`as-built`, not changelog)** | Module/package boundaries, current normalized database tables & key relationships, Class & Sequence diagrams, core API contracts, and design invariants. |
| **Report 5 — Test Docs & Workbooks** (`report-5-*`) | QA lead, testers, evaluation council | **Medium** | Reproducible UI steps, truthful coverage and pass/fail evidence; no internal code walkthroughs. |
| **Report 6** (`report-6-software-user-guides/`) | End users (4 roles) & system installer | **Low** | Actionable how-to imperative steps grounded in UI labels and clean screenshots. |
| **Report 7** (`report-7-final-project-report/`) | Thesis defense council | **Layered synthesis** | Formal academic synthesis combining Reports 1–6 (`export_report7.py`); Chapters I–III & V–VI stay accessible while Chapter IV holds SDD depth. |
| **Tracking / Weekly / Review 2** | Supervisor, coordinators, Review 2 panel | **Medium (Scannable)** | Concise log/table format with verifiable commit/test references and clear decisions. |
| **Final Self-Evaluation** (`final-self-evaluation/`) | Supervisor & thesis council | **Low–Medium** | Formal Vietnamese, objective self-assessment and honest gaps. |

## 3. Do Not Leak Code Internals into Non-Code Reports (`Reports 1, 2, 3, 5, 6`)

When updating **Reports 1, 2, 3, 5, or 6** from source code, PRs, or commits, translate implementation details into **user-visible behavior and screen actions**:

- **Forbidden in prose & test procedures of `Reports 1, 2, 3, 5, 6`:**
  - Java/TypeScript/Dart class, service, controller, repository, hook, or component names (for example `ReportService`, `FlightPermitPolicy`, `VideoProcessingWorker`, `useQuery`).
  - Database table names, column names, `JSONB`/index terms, Flyway migration IDs (`V64`, `V80`), or storage object-key internals (`raw_object_key`).
  - Raw REST paths (`/api/v1/inspections/{id}/...`), HTTP error-enum identifiers (`409 FLIGHT_PERMIT_REQUIRED`), low-level protocol/infrastructure jargon (such as webhook signature internals or query scopes in **Report 3** so Customers and non-technical reviewers can read every requirement directly), or unit-test method names.
- **Put those implementation internals in `Report 4 (SDD)` ONLY at the architectural/contract level (`project-reference/` holds deep developer notes):**
  - Keep `Report 4` focused on **current steady-state design** (module responsibilities, main tables/PK/FK/unique constraints, Class/Sequence views, primary API routes & roles, and business invariants).
  - **Avoid turning Report 4 into a migration changelog or code dump:** do **not** litter prose with historical Flyway numbers (`V60`, `V61`, `V62`...), line-by-line DTO fields, boilerplate getters/setters, internal MinIO path assembly, or exhaustive raw error enums.
- **Allowed identifiers across Reports 1–7:** Define canonical role codes (`ADMIN`, `MANAGER`, `CUSTOMER`, `INSPECTOR`, `SYSTEM`) in **Report 3 `§2.1 Actors`** and **`§3.1.3 Screen Authorization`** (and in `Report 4` technical specs, `Report 5 Unit Test`, and `Report 6` role overview/UI options), while writing **readable Title Case role names** (`Admin` or `Administrator`, `Manager`, `Customer`, `Inspector`, `System` / `the system`) across Report 3 prose, use cases, NFRs, business rules, and SRS diagrams. Always preserve requirement/trace IDs (`MF1`–`MF4`, `FE-01`–`FE-24`, `BR-*`, `MSG*`, `NFR-*`, `WF*`), real product names (`SmartDroneHub`, `DroneKnowledgeAI`, `YOLO11`, `Sepay VietQR`, `VNPay`, `MinIO`, `PostgreSQL 17`), and exact on-screen UI labels (`Confirm findings baseline`, `Flight operations`).

## 4. Language & Punctuation Hygiene

- **Language:** Write **Reports 1–7**, **Project Tracking**, **Weekly Reports**, and **Review 2** in clean, consistent **English**; write `final-self-evaluation/`, `development/`, and `README.md` guides in Vietnamese.
- **Present-state prose & diagram parity (`STD-10` — zero PR-diff narration):**
  - **Delete removed features completely:** When a feature, field, schema column, workflow step, or role is removed from code, delete every trace from prose, tables, requirements, test cases, `.drawio`/`.dbml`/`.mmd` sources, and exported `.png` assets. Never retain deprecated disclaimers, strikethrough rules, or `Retired Capability` commentary in report bodies (brief release-level summaries belong only in `00-record-of-changes.md`).
  - **Assert what IS now; never narrate transitions or negate what WAS:** State active behavior directly instead of framing edits around diffs or contrasting against prior state. Strictly forbid transition/diff phrasing (`changed from ... to ...`, `moved from ... to ...`, `replaced ... with ...`, `split from ... into ...`, `switched to`, `previously`, `formerly`, `used to`, `no longer`, `was removed`, `instead of <old>`, `rather than <old>`, `VAT-free`, `without VAT`, `without waiting for <removed step>`, `without requiring <old gate>`, `without quoting <old rule>`, `without a collapsible <old control>`, `legacy <old feature>`) and Vietnamese diff narration (*"đã thay đổi theo hướng ..."*, *"không còn ... nữa mà đổi thành ..."*, *"trước đây ... nay chuyển sang ..."*, *"tách từ ... sang ..."*) across all Markdown reports, workbooks, `.drawio`, and `.dbml` files.
  - **Valid domain states vs. deleted-feature phrasing:** Keep genuine domain states and product boundaries neutral (for example, drone `Active`, `In Maintenance`, and `Retired` states; building `Retired` state; and **Out-of-Scope Domains** stating what the system excludes without recounting prior removals).
- **No slash-chaining (`A/B/C`) in prose:** Write *"PDF, PNG, JPG, or WEBP"*, *"upload or replace"*, *"Customer or Manager"* instead of `PDF/PNG/JPG/WEBP`, `upload/replace`, or `Customer/Manager`. Only use `/` for genuine paired concepts (`pass/fail`, `read-only`, HTTP paths inside `Report 4`).
- **No arbitrary `[TAG]` markers in prose or step text:** Do not add `[NOTE]`, `[WARN]`, `[UI]`, `[API]`, or `[SUPERSEDED]` prefixes in prose or steps (write *"Note:"* cleanly). Keep `[TC-XX-YY]` only where the `Test Cases` index sheet template expects it.
- **Avoid nested parentheses `(outer (inner))`, ref repetition, and arrow/enum shorthand in business reports:** Keep sentences short and readable across `Reports 1, 2, 3, 5-Documentation, 6, 7`; avoid repeating `MF1`–`MF4` prefixes or dense inline `(FE-xx)`/`(BR-xx)`/`§` tags once grouped under a parent heading or mapped in the appendix; avoid `->` arrows, `ALL_CAPS_SNAKE_CASE` status dumps, or bare/backticked ALL-CAPS role and status enums (`ADMIN`, `MANAGER`, `CUSTOMER`, `INSPECTOR`, `SYSTEM`, `OPEN`, `APPROVED`, `PAID`) in Report 3 prose and SRS diagrams outside `§2.1` and `§3.1.3` (keep technical class/method/enum specs in `Report 4` SDD and `Report 5` Unit Test method tables, `Report 6` Part 2 install commands, and frozen historical milestone logs under `weekly-project-reports/`, `review-2-*`, `project-tracking/`).
- **Word layout & image hygiene:** Reserve `w:pageBreakBefore` for level-1 chapter openings (`I. Record of Changes`, major chapter headers)—never force page breaks before mid-body sections (`3.<n> FE-*`, `3.<n>.2+`) or every manual `Step`. Cap portrait screenshot and tall diagram heights (`<= 4.6M`–`5.4M` EMU in `report_ooxml.py`) so headings, steps, images, and captions fit cleanly without oversized blank pages.
- **Markdown exporter rules:** Keep identical column counts across every row of a Markdown table, escape literal pipes (`\|`), place the numbered captions **below** both figures and tables in Word using independent, continuous sequences per document. Report 7 includes a List of Tables and a List of Figures after the contents. Keep Markdown figure identifiers local to their source report, and ensure every embedded image points to an existing `.png` file.
- **Canonical diagram sources & `.drawio` parity:** Whenever a diagram family already has an editable `.drawio` source under `diagrams/` (`use-case`, `activity`, `state`, `class`, `sequence`, `erd`, `package`, `architecture`, `context`, `screen-flow`, `process`), add every new or supplemental diagram as a new `<diagram>` tab in that `.drawio` file matching the exact format, XML primitives, fonts, and palette of existing tabs (`<mxfile pages="N">`). Never introduce off-style Mermaid-purple renders or mismatched themes in place of canonical `.drawio` tabs. Render `reports/report-4-software-design-document/assets/diagrams/smartdrone-physical-erd-compact.png` and `diagrams/smartdrone-physical-erd-compact.pdf` exclusively from `diagrams/smartdrone-physical-erd.dbml` via `dbdiagram.io` (`https://dbdiagram.io`) with **Arrange -> Compact** selected before exporting; never substitute custom HTML/CSS card grids or fallback renderers without relationship lines.
- **Diagram routing, spacing & screenshot quality:** Validate every `.drawio` tab with `drawio.mjs check` and geometry intersection checks so orthogonal/polyline edges and edge labels never cross boxes, lifelines, frames, or text (`>= 16px` peer box clearance; explicit `<Array as="points">` waypoints when avoiding intermediate nodes). For Report 6, use clean English screenshots with numbered instructions in the text. Do not add boxes, circles, arrows, or numbered overlays. Check that each control is visible at the correct workflow stage and that the image contains no test chatter or sensitive details.

## 5. Report 5 Test Case & Numbering Rules

- Write every `Test Case Procedure` in `03-features/fe-*.md` as **clear, sequential on-screen actions** (*Sign in -> Navigate -> Trigger action -> Observe outcome*) executable by a tester without reading backend code.
- Start `Test Case Procedure` with `1. ` and separate subsequent steps strictly with `<br>2. `, `<br>3. `, etc. Never place `<space><digits>. ` inside a step body (enforced by `test_report5.py`).
- **Green-field black-box authoring (`TST-07`):** Write each test case cleanly from current requirements in **`<= 4` numbered steps (`1.`–`4.`)**; never phrase steps or expected results around retired features or PR-diff fixes (*"retired approval action"*, *"without hardcoded 70%"*, *"omit VAT rows"*, *"zero maintenance UI"*), and refactor scenarios rather than appending `Step 5+` patches.
- Keep `Note` (`<= 140` characters), status values (`Passed`, `Failed`, `Pending`, `N/A`), and `YYYY-MM-DD` test dates valid and honest—never mark unexecuted cases `Passed`.
- Keep `TC-XX-YY` IDs sequential within each `FE-XX` file, align `Tester` cells to feature owners, and keep feature sheet `B2` values synchronized with `02-test-statistics/test-statistics.md` and `report-5-test-report/README.md`.

## 6. Verification Before Committing

- Follow the tiered verification rules in [development/git-and-pull-requests.md](development/git-and-pull-requests.md) §7 to avoid unnecessary local RAM/CPU overhead: run targeted exporter/unit tests for incremental commits, and run both repository-level PR checks sequentially after final documentation edits:

```powershell
git diff --check
python -I -m unittest discover -s tools/tests -p "test_*.py" -v
```
