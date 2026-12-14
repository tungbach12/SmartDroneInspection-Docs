---
title: "Report 2 Project Management Plan"
document_type: capstone-report
report_number: 2
source_docx: report2-project-management-plan.docx
---

# I. Record of Changes

| Date | A*M, D | In charge | Change Description |
| --- | --- | --- | --- |
| 08 Oct 2026 | A | Phùng Trung Quốc | Initial project management plan covering Scrum process, WBS, and milestones. |
| 27 Nov 2026 | M | Phùng Trung Quốc | Updated 24-feature scope, deliverables, risks, and milestones for final release. |
| 14 Dec 2026 | M | Phùng Trung Quốc | Aligned effort estimates and responsibility assignments for 24 features. |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

*A - Added M - Modified D - Deleted

# II. Project Management Plan

## 1. Overview

### 1.1 Scope & Estimation

The estimate covers 24 features across `MF1`–`MF4` and totals 208 man-days. Simple items change one screen or endpoint without adding persistence. Medium items add a workflow or data model, and complex items span modules and include state transitions.

| # | WBS Item | Complexity | Est. Effort (man-days) |
| --- | --- | --- | --- |
| 1 | FE-01 — Account Authentication, OTP & 4-Role Access Control | Complex | 9 |
| 2 | FE-02 — Partner Inspector Application & Qualification Management | Complex | 9 |
| 3 | FE-03 — Inspector-Owned Drone Registration & Fleet Management | Complex | 10 |
| 4 | FE-04 — Interactive Location Map & No-Fly Zone Airspace Screening | Complex | 8 |
| 5 | FE-05 — Financial History & Revenue and Payment Ledger | Medium | 6 |
| 6 | FE-06 — Building Asset Registry & Reference Documents | Complex | 8 |
| 7 | FE-07 — Restricted Airspace Advisory Warning & Immediate Onboarding | Medium | 5 |
| 8 | FE-08 — Service Requests, Inspection Checkpoints & VND Quotations | Complex | 9 |
| 9 | FE-09 — Offline Signed Contract & Occurrence Dispatch Scheduling | Complex | 10 |
| 10 | FE-10 — Messaging (Order Chat, Partner Chat & Inspection Chat) | Medium | 5 |
| 11 | FE-11 — Assignment Acceptance Timeout & Escalation Handling | Medium | 4 |
| 12 | FE-12 — System Notifications & Alert Center | Medium | 4 |
| 13 | FE-13 — Flight Permit Upload & Self-Attestation Gate | Medium | 6 |
| 14 | FE-14 — On-Site Field Session & Flight Telemetry | Complex | 10 |
| 15 | FE-15 — Field Evidence Intake & Chunked Video Processing Pipeline | Complex | 9 |
| 16 | FE-16 — AI Defect Detection & Findings Confirmation | Complex | 9 |
| 17 | FE-17 — AI Case & Standard Retrieval, Note Drafting & Report Summary | Medium | 6 |
| 18 | FE-18 — Inspection Report Compilation, Independent Review & Official Publication | Complex | 10 |
| 19 | FE-19 — Customer Report Acceptance & Clarification Workflow | Medium | 5 |
| 20 | FE-20 — Online Service Fee Payment (`Sepay` VietQR & `VNPay`) | Complex | 8 |
| 21 | FE-21 — Payment Deadlines, Invoices & Payment Document Management | Medium | 6 |
| 22 | FE-22 — Partner Inspector Payout Reconciliation | Complex | 7 |
| 23 | FE-23 — Evidence-Backed Refunds & Receivable Recovery | Complex | 8 |
| 24 | FE-24 — Post-Remediation Re-inspection & Defect Verification | Complex | 7 |
| 25 | CC-01 Shared platform services | Complex | 10 |
| 26 | CC-02 Build and deployment | Complex | 8 |
| 27 | CC-03 Quality verification | Medium | 6 |
| 28 | CC-04 Coordination and documentation | Medium | 6 |
| | **Total** | | **208** |

Four members working 20 days a month for 3.75 months have a nominal capacity of 300 person-days. The estimate uses 208 man-days, about 69% of that capacity. Section 4 identifies the owners and reviewers for each feature.

### 1.2 Project Objectives

The overall objective was to deliver a working, defensible platform covering the full inspection chain for buildings, with governance — not detection — as the differentiator. The measurable targets were:

- All twenty-four atomic product features (`FE-01`–`FE-24`) accepted against their Report 3 acceptance criteria.
- `0` unauthorized or cross-scope data disclosures, verified by role, ownership, and assignment probing across all four portals.
- `0` architectural module-boundary violations across backend domain modules, enforced by automated architecture checks.
- A verified database schema baseline of 59 application tables (61 including the migration history and event registry) enforced by automated migration and persistence checks.
- `0` open Critical or High severity defects at handover, with all identified scope defects resolved and regression-verified.

**Quality**

| # | Testing Stage | Test Coverage | No. of Defects | % of Defect | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 | Reviewing | Requirement, design, and code review of every feature before merge | 6 | 25.0% | Defects caught in review before the code reached a test environment. |
| 2 | Unit Test | Domain rules, services, components, and widgets | 8 | 33.3% | Each repository records automated results separately. The test documentation identifies the scope of the recorded runs. |
| 3 | Integration Test | Controllers, repositories, migrations, storage, and outbox | 7 | 29.2% | Schema, authorization, and object-storage defects. |
| 4 | System Test | Connected end-to-end lifecycle across roles and clients | 3 | 12.5% | Cross-module sequencing and recovery-path defects. |
| 5 | Acceptance Test | Business rules and acceptance criteria per feature | 0 | 0.0% | No accepted-scope defect remained at handover. |

Milestone Timeliness (%): 92%

Allocated Effort (man-days): 208

### 1.3 Project Risks

| # | Risk Description | Impact | Possibility | Response Plans |
| --- | --- | --- | --- | --- |
| 1 | Repeated schema rewrites invalidate migration history and tests | High | High | Consolidate to a single baseline plus forward migrations; assert the applied migration set in a test so an accidental renumbering fails the build. |
| 2 | AI model integration produces unusable or unstable detections | High | Medium | Treat detection as advisory only; add a secondary vision fallback and a manual finding path; require human confirmation before any finding becomes official. |
| 3 | External payment sandbox unavailable or behaviour changes | Medium | High | Keep both gateways configuration-gated and disabled by default; support an authorised manual confirmation path so settlement is testable without a sandbox. |
| 4 | Contract drift between the four repositories | High | Medium | Keep one focused PR per repository with an explicit merge order; treat the OpenAPI surface as the contract and regression-test it. |
| 5 | Scope creep toward corrective maintenance | High | High | Bound scope explicitly to the twenty-four atomic inspection features (`FE-01`–`FE-24`); record maintenance and non-building domains explicitly as out of scope rather than partially implementing them. |
| 6 | Large video evidence destabilises upload or report rendering | Medium | Medium | Chunked resumable uploads, asynchronous transcoding with source retention, range-based streaming, and report rendering that never reads video into memory. |
| 7 | Module boundaries erode into a tangled monolith | Medium | Medium | Declare explicit inter-module dependency boundaries and enforce them with an architecture test that fails the build. |
| 8 | Test evidence becomes overstated | High | Medium | Report only executed runs with their actual counts; keep unexecuted cases `Pending`; record known defects rather than omitting them. |
| 9 | Team members unavailable during review periods | Medium | Medium | Cross-review ownership so no single person is the only holder of a feature's context. |
| 10 | Local environment inconsistency between members | Low | High | Containerise the database, storage, detection, and hub services so every member runs the same stack. |

## 2. Management Approach

![Agile Scrum project management process](assets/diagrams/proc-agile-scrum.png)

*Figure 2.1 — Agile Scrum project management process.*

### 2.1 Project Process

The SmartDroneInspection project adopted the Agile Scrum methodology as its primary project management approach. This methodology combines the structured framework of Scrum with the adaptability of Agile practices, enabling the team to maintain high delivery efficiency and responsiveness to changes across its four repositories — backend service, web portals, Customer mobile app, and documentation. Scrum was selected because:

- The project scope evolved based on supervisor feedback, domain regulations, and academic milestone requirements across the twenty-four atomic product features (`FE-01`–`FE-24`).
- The team size is small, consisting of 4 members, making Scrum lightweight, transparent, and effective.
- Incremental delivery allowed early end-to-end validation of core building-inspection workflows (`MF1` onboarding, building registry, and airspace screening, `MF2` commercial service and dispatch, `MF3` field execution and AI defect detection, and `MF4` report publication, financial ledger, and online payment settlement).
- Frequent sprint reviews and supervisor checkpoints reduced late-stage integration and API-contract rework across the web, mobile, and backend repositories.

The project was divided into short sprints aligned with the five delivery milestones (`M1`–`M5`), with each sprint focusing on a prioritized vertical slice of features, automated tests, and matching documentation updates.

### 2.2 Quality Management

To ensure project quality throughout development, the team continuously applied the following practices alongside measured verification controls:

- **Requirement Reviewing:** Every feature slice was reviewed against Report 3 functional requirements, role boundaries, and acceptance criteria before coding and during pull-request review.
- **Code Review:** Every change required peer review by a non-author across the backend, web frontend, mobile, and documentation repositories before merge.
- **Unit and Integration Testing:** Automated unit, architecture-boundary, schema-migration, and integration suites ran on every pull request — reaching `1,214` backend test declarations across `204` test classes (`1,247` parameterized invocations), `961` frontend Vitest cases across `152` spec files, `93` Flutter tests across `24` test files, and `13` SmartDroneHub pytest checks at handover.
- **Daily Stand-ups:** Short daily syncs tracked sprint progress, coordinated cross-repository merge order, and kept automated vs. manual verification records strictly accurate.

### 2.3 Training Plan

| Training Area | Participants | When, Duration | Waiver Criteria |
| --- | --- | --- | --- |
| Spring Boot 4 and Spring Modulith module boundaries | All backend contributors | Week 1–2, 12 hours | Prior production Spring Boot experience with a reviewed sample pull request |
| React 19 and strict TypeScript patterns in the existing codebase | Frontend contributors | Week 1–2, 10 hours | Two reviewed frontend pull requests without rework |
| Flutter and Riverpod state management | Mobile contributors | Week 2–3, 8 hours | A merged mobile screen with tests |
| Ultralytics YOLO training and inference integration | AI and backend contributors | Week 3, 6 hours | A successful local inference run against the delivered model |
| Aviation context: licences, permits, and airspace categories | All members | Week 1, 4 hours | None; mandatory for everyone because it underpins acceptance rules |
| Testcontainers and containerized test environments | All members | Week 2, 4 hours | A locally green integration suite |

## 3. Project Deliverables

| # | Deliverable | Due Date | Notes |
| --- | --- | --- | --- |
| D1 | Requirement specification (Report 3) | 2026-10-03 | Four roles, twenty-four atomic features (`FE-01`–`FE-24`), `BR-01`–`BR-55`, `MSG01`–`MSG50`. |
| D2 | Design document (Report 4) | 2026-10-17 | Architecture, package diagrams, 59 application tables (61 total including schema history and event records), and detailed design per feature. |
| D3 | Working platform across four repositories | 2026-11-15 | Integrated backend service, four-portal web application, Customer mobile client, and documentation tooling. |
| D4 | Automated test suites | 2026-11-17 | Backend, frontend, and mobile suites verified. |
| D5 | Test documentation and workbook (Report 5) | 2026-11-18 | Test Documentation, a Test Report workbook with 154 acceptance cases across 24 feature sheets, and a Unit Test workbook. |
| D6 | Release package and user guides (Report 6) | 2026-11-19 | Installation guide and illustrated role workflows mapped to `FE-01`–`FE-24`. |
| D7 | Project introduction and management plan (Reports 1 and 2) | 2026-11-19 | Scope, comparators, weighted WBS estimation (`208` md), and process. |
| D8 | Final project report (Report 7) | 2026-11-25 | Consolidated defence document covering all twenty-four product features across Chapters I–VI. |
| D9 | Defence slide deck | 2026-11-24 | Summarises scope, design, evidence, and demonstration. |

## 4. Responsibility Assignments

The assignment codes identify who performs (D), reviews (R), supports (S) or receives updates about (I) each task.

| Responsibility | Trần Hoàng Trung Hiếu (SE184212) | Phùng Trung Quốc (SE170027) | Trương Thái Như (SE180082) | Trần Tùng Bách (SE180220) | Supervisors |
| --- | :---: | :---: | :---: | :---: | :---: |
| `FE-01` Account Authentication, OTP & 4-Role Access Control | D | S | R | S | R |
| `FE-02` Partner Inspector Application & Qualification Management | D | S | R | S | I |
| `FE-03` Inspector-Owned Drone Registration & Fleet Management | D | R | S | S | R |
| `FE-04` Interactive Location Map & No-Fly Zone Airspace Screening | D | S | R | S | I |
| `FE-05` Financial History & Revenue and Payment Ledger | D | S | R | S | I |
| `FE-06` Building Asset Registry & Reference Documents | D | R | R | S | R |
| `FE-07` Restricted Airspace Advisory Warning & Immediate Onboarding | D | S | R | S | I |
| `FE-08` Service Requests, Inspection Checkpoints & VND Quotations | R | D | S | S | R |
| `FE-09` Offline Signed Contract & Occurrence Dispatch Scheduling | R | D | S | S | R |
| `FE-10` Three-Channel Messaging (Order Chat, Partner Chat & Inspection Chat) | S | D | R | S | I |
| `FE-11` Assignment Acceptance Timeout & Escalation Handling | S | D | R | S | I |
| `FE-12` System Notifications & Alert Center | S | D | S | R | I |
| `FE-13` Flight Permit Upload & Self-Attestation Gate | S | R | S | D | R |
| `FE-14` On-Site Field Session & Flight Telemetry | R | S | S | D | R |
| `FE-15` Field Evidence Intake & Chunked Video Processing Pipeline | S | S | R | D | R |
| `FE-16` AI Defect Detection & Findings Confirmation | S | R | S | D | R |
| `FE-17` AI Case & Standard Retrieval, Note Drafting & Report Summary | R | S | S | D | R |
| `FE-18` Inspection Report Compilation, Independent Review & Official Publication | R | S | R | D | R |
| `FE-19` Customer Report Acceptance & Clarification Workflow | R | S | D | S | R |
| `FE-20` Online Service Fee Payment (`Sepay` VietQR & `VNPay`) | S | S | D | R | R |
| `FE-21` Payment Deadlines, Invoices & Payment Document Management | S | R | D | S | I |
| `FE-22` Partner Inspector Payout Reconciliation | R | S | D | S | R |
| `FE-23` Evidence-Backed Refunds & Receivable Recovery | S | S | D | R | R |
| `FE-24` Post-Remediation Re-inspection & Defect Verification | R | S | D | R | R |
| `CC-01` Project coordination & supervisor liaison | D | S | S | S | R |
| `CC-02` Backend Spring Modulith & PostgreSQL and Flyway architecture | R | S | S | D | R |
| `CC-03` Customer Mobile App (Flutter) co-development & i18n | D | S | R | D | I |
| `CC-04` Automated test reconciliation, Report 5 workbook & docs standardization | R | S | D | R | R |

## 5. Project Communications

### 5.1 Communication Plan

| Communication Item | Who/ Target | Purpose | When, Frequency | Type, Tool, Method(s) |
| --- | --- | --- | --- | --- |
| Weekly progress review | Team and supervisors | Demonstrate the increment, surface blockers | Weekly, 45 minutes | Video call with live demo |
| Daily stand-up | Team | Align on the day's slice and hand-offs | Daily, 15 minutes | Chat thread |
| Pull request review | Reviewing member | Verify the slice against acceptance criteria | Per change | Git pull request with review comments |
| Requirement clarification | Owner and reviewers | Resolve ambiguity in Report 3 before coding | As needed | Issue thread with the requirement linked |
| Defect triage | Feature owner and reviewer | Classify and assign a defect | Per defect | Issue tracker |
| Milestone sign-off | Team and supervisors | Record the baseline for the next milestone | Per milestone | Written summary and tagged commit |
| Documentation handoff | Documentation owner | Keep Reports 1–7 consistent with delivery | Per milestone and at handover | Versioned report sources and final Word reports |

## 6. Configuration Management

### 6.1 Document Management

The team maintains report sources under version control and prepares the Word reports using the official templates. The Word reports embed the figures and screenshots used in each chapter.

### 6.2 Source Code Management

The backend, web, mobile, and documentation repositories have independent version histories. Each change goes through a branch and pull request. When changes span repositories, pull requests record their merge order.

### 6.3 Tools & Infrastructures

| Category | Tools / Infrastructure |
| --- | --- |
| Technology | Java 21, Spring Boot 4.1, Spring Modulith 2.1.1, React 19 with strict TypeScript, Flutter with Riverpod, Python FastAPI with Ultralytics YOLO11s |
| Database | PostgreSQL 17 with Flyway migrations; MinIO for S3-compatible object storage |
| Development Tools | IntelliJ IDEA, Visual Studio Code, Android Studio |
| Diagramming | Draw.io and dbdiagram |
| Documentation | Versioned Markdown sources and official Word templates |
| Version Control | Git with four independent repositories and pull-request review |
| Deployment server | Docker Compose stack of database, object storage, detection service, hub service, and backend |
| Project management | Issue tracker, milestone board, and a shared task backlog |
