---
title: "Report 5 - Software Test Documentation"
document_type: report5-doc-section
weight: 15
source: "Report5_Test Documentation.docx"
---

# II. Testing Documentation

## 1. Scope of Testing

This document defines the testing scope, strategy, plan, and execution results for SmartDroneInspection. Verification covers all 24 product features (`FE-01` to `FE-24`) across the Spring Boot backend, the React web portal, the Flutter Customer mobile application, and external integrations for artificial intelligence (AI), Micro Air Vehicle Link (MAVLink) telemetry, and online payments.

| Feature | Function | Role | Description |
| --- | --- | --- | --- |
| `FE-01` Identity and Access | Sign-up, Email One-Time Password (OTP), Sign-in, Password Reset, and Role-Based Access Control (RBAC) | All Roles | Verify registration, OTP expiry, JSON Web Token (JWT) issuance, password reset, and strict portal and Application Programming Interface (API) role isolation. |
| `FE-02` Partner Admission | Inspector Onboarding Application and Contract Review | Applicant, Manager | Verify multi-step pilot licence submission, signed partner contract upload, and Manager approval or rejection transitions. |
| `FE-03` Drone Fleet | Drone Registration, Specifications, Documents, and Expiry Tracking | Inspector, Manager, Admin | Verify aircraft registration, Maximum Take-Off Weight (MTOW) rules under Decree 288/2025/ND-CP, document verification, and expiry reminders. |
| `FE-04` Airspace Screening | Interactive Airspace Map and Zone Evaluation | All Roles | Verify prohibited no-fly blocking, restricted-zone warnings, and safe-zone confirmation against building coordinates. |
| `FE-05` Financial Ledger | Role-Scoped Payment, Payout, and Refund History | Customer, Manager, Inspector | Verify scoped transaction lists, status filters, and masking of platform margins and internal notes from Inspectors. |
| `FE-06` Building Asset Registry and Reference Documents | Building CRUD, Coordinates, Ownership Notes, and Engineering Documents | Customer, Manager, Admin | Verify building registration, ownership isolation, duplicate-checksum document guards, and retirement guards on active inspections. |
| `FE-07` Restricted Airspace Policy | Restricted-Zone Warning and Permit Requirement Propagation | Customer, Manager, Inspector | Verify restricted-zone advisories surface during asset setup, quotation, dispatch, and flight permit checks. |
| `FE-08` Service Requests, Checkpoints, and VND Quotes | Category Checkpoints, Per-Request Checkpoints, Requests, and VND Quotations | Customer, Manager, Admin | Verify Admin category checkpoints, building default checkpoint seeding and lock, 20-day lead-time rules, active-request duplicate guards, Vietnamese Dong (VND) quote calculations, and checkpoint locking after dispatch. |
| `FE-09` Contracts and Dispatch | Signed Agreement Upload, Crew Eligibility, and Cancellation | Customer, Manager | Verify immutable accepted terms, signed contract gate, licence-class and schedule conflict checks, and post-withdrawal cancellation. |
| `FE-10` Three-Channel Messaging | Order Chat, Partner Chat, and Inspection Chat | Customer, Manager, Inspector | Verify channel isolation, 10 MiB per-file and 20 MiB per-message attachment limits, and unread badge synchronization. |
| `FE-11` Assignment Acceptance | Inspector Acceptance, Decline, Need Help Escalation, and Timeout | Inspector, Manager | Verify pending-acceptance workflow, header **Need help?** Partner Chat escalation after acceptance, backend pre-field decline flagging reassignment, post-abort decline rejection, and timeout recovery. |
| `FE-12` Notifications | In-App Bilingual Feed and Critical Email Delivery | All Roles | Verify bilingual notification generation across all workflow events, mark-as-read state checks, and Simple Mail Transfer Protocol (SMTP) email fallbacks. |
| `FE-13` Flight Permits | Self-Attested Flight Permit Upload and Validity Resets | Inspector | Verify valid permit attachment takes effect immediately via Inspector self-attestation and drone change or out-of-window reschedule invalidates the permit for re-upload. |
| `FE-14` Field Sessions and Telemetry | Multi-Flight Sessions, MAVLink Logs, and Abort Recovery | Inspector, Manager, Customer | Verify session start, telemetry ingestion, completion, and Customer visibility of stored flight logs only after report publication. |
| `FE-15` Evidence Pipeline | Image Upload, Chunked Video Upload, and Signed Media Tickets | Inspector, Manager, Customer | Verify upload validation, single-use scoped media tickets, and cross-customer access denial. |
| `FE-16` Defect Detection | YOLO11 Inference, Fallback Review, and Findings Confirmation | Inspector | Verify automated candidate detection, graceful fallback when AI is offline, manual bounding boxes, and findings baseline lock. |
| `FE-17` Knowledge Retrieval | DroneKnowledgeAI Retrieval-Augmented Generation (RAG) and Note Drafting | Inspector, Customer | Verify semantic vector search, keyword fallback, customer isolation, and clean hiding of empty mobile reference strips. |
| `FE-18` Report Publication | Draft Authoring, Independent Manager Review, and Official Publication | Inspector, Manager | Verify separation of duties (author cannot review), direct publication upon independent Manager review, and read-only enforcement for Administrators. |
| `FE-19` Report Acceptance | Customer Deliverable Review, Acceptance, and Clarification | Customer, Manager | Verify Customer access gating until `PUBLISHED`, formal acceptance timestamping, and clarification request handling. |
| `FE-20` Online Settlement | Sepay VietQR and VNPay Checkout and Webhook Verification | Customer, Manager | Verify payment initiation, signature validation, idempotent webhook ledger persistence, and amount-mismatch rejection. |
| `FE-21` Payment Deadlines and Documents | Payment Due Date, Overdue Reminders, Notice and Receipt Portable Document Format (PDF) | Customer, Manager | Verify due-date assignment on acceptance, PDF availability states (blocked prior to acceptance, payment notice while due, official receipt once settled), and single overdue reminders. |
| `FE-22` Inspector Payouts | Partner Bank Details, Sepay Payout QR, and Settlement Confirmation | Manager, Inspector | Verify bank-account prerequisite checks, payout calculation, hold enforcement during refunds, and settlement confirmation. |
| `FE-23` Refunds and Receivables | Offline Refund Allocation and Post-Payout Inspector Receivables | Manager, Inspector | Verify three-bucket commission-only refund allocation balance, immutable paid payouts, receivable recovery tracking, and masked Inspector projections. |
| `FE-24` Post-Remediation Re-inspection | Linked Re-inspection Creation, Three-Way Verification, and Verdict Expiry | Customer, Manager, Inspector, Admin | Verify role guards, duplicate open re-inspection blocking, fresh in-session evidence checks, report locks, and 14-day verdict expiry warnings. |

Chapter III, Section 3.26 of the Software Requirement Specification (SRS) defines out-of-scope boundaries, including corrective maintenance execution, live aircraft piloting, and 3D reconstruction. Payment tests run against sandbox credentials and simulated gateway callbacks.

### 1.1 Test Model

SmartDroneInspection uses a workflow-driven test model organized around the four connected main flows (`MF1` to `MF4`) rather than isolated screens:

- **MF1: Onboarding, building assets, and airspace readiness (`FE-01`–`FE-04`, `FE-06`–`FE-07`).** Accounts register and authenticate, Managers approve Partner Inspectors with signed contracts, Inspectors register compliant drones, and Customers register buildings with airspace screening and restricted-zone advisories.
- **MF2: Commercial workflow and dispatch (`FE-08` to `FE-12`).** Customers open building inspection requests, Admin maintains category-standard checkpoints, Managers configure per-request checkpoints, prepare VND quotations, and record signed contracts, eligible crews are dispatched, and Inspectors accept or decline offers and coordinate post-acceptance changes through **Need help?** Partner Chat.
- **MF3: Permits, field operations, and findings (`FE-13` to `FE-17`).** Inspectors attach flight permits, complete multi-flight field sessions, upload photos or chunked video, run AI-assisted defect detection with fallback support, and confirm the findings baseline.
- **MF4: Reporting, settlement, ledger, and re-inspection (`FE-05`, `FE-18`–`FE-24`).** Inspectors author reports, independent Managers review and publish deliverables directly, Customers accept and pay remaining balances via Sepay VietQR or VNPay (unlocking Inspector payout eligibility for Manager disbursement), role-scoped financial ledgers track payments, commissions, payouts, and refunds, and post-remediation re-inspections verify prior defects with fresh evidence.

### 1.2 Test Level

#### 1.2.1 Unit Testing

Unit tests verify domain entities, value objects, state machines, service business rules, React components, and Flutter widgets in isolation with mocked dependencies.

#### 1.2.2 Integration Testing

Integration tests verify API endpoints, persistence mappings, forward schema migrations, role security filters, object storage tickets, payment callbacks, and the event outbox against containerized PostgreSQL 17 and S3-compatible storage services.

#### 1.2.3 System Testing

System tests verify end-to-end connected main flows, cross-module boundaries, AI service degradation paths, and non-functional thresholds across the integrated stack.

#### 1.2.4 Acceptance Testing

Acceptance tests validate every product feature (`FE-01` to `FE-24`) against SRS business rules (`BR-01` to `BR-55`) and record multi-round execution outcomes in `Report5_Test Report.xlsx`.

#### 1.2.5 Definition of Done (DoD)

A feature or defect fix satisfies the Definition of Done when:

- Automated unit and integration tests pass with zero failures and meet the JaCoCo coverage gate.
- Spotless formatting (`spotless:check`), frontend lint (`npm run lint`), TypeScript compilation (`tsc --noEmit`), and `flutter analyze` exit with zero errors.
- Architecture module-boundary checks pass cleanly with zero cross-module violations.
- Companion acceptance cases in `Report5_Test Report.xlsx` and traceability links are updated.

#### 1.2.6 User Acceptance Testing (UAT)

UAT executes role-scoped walkthroughs across the four web portals (`ADMIN`, `MANAGER`, `CUSTOMER`, `INSPECTOR`) and the Customer mobile application on local staging builds with seeded building, drone, and payment fixtures.

### 1.3 Assumptions and Constraints

#### 1.3.1 Assumptions

- Docker Desktop is available on the test workstation to run containerized PostgreSQL 17 and local object-storage mocks during full backend verification.
- Third-party payment gateways (Sepay VietQR and VNPay sandbox) and SMTP servers are emulated through deterministic fixtures and signed webhook payloads in automated suites.
- Demonstration accounts represent each canonical role with realistic building and aircraft compliance metadata.

#### 1.3.2 Constraints

- External AI inference (FastAPI YOLO11s) and embedding services may be offline during continuous integration; tests must verify deterministic fallback paths without blocking workflows.
- Live drone flight control and civil aviation authority portals are external to the platform and are validated through uploaded permit documents and MAVLink telemetry logs.
- Native mobile testing covers the `CUSTOMER` role exclusively, matching the product boundary in the SRS.

### 1.4 Coverage Matrix (Design Domains, Roles, and Test Artefacts)

| Design Domain (Report 4) | Roles | Representative Functions | Verified By |
| --- | --- | --- | --- |
| `users` | All Roles | Registration, OTP, JWT sign-in, password reset, partner onboarding (with front and back citizen ID checks) | Authentication, onboarding integration, Web login, and Mobile auth test suites |
| `assets` | Customer, Manager, Inspector, Admin | Building CRUD, airspace advisory, drone fleet, document and feature config | Airspace advisory, building catalog, and drone registration test suites |
| `contracts` | Customer, Manager, Inspector | Service requests, VND quotes, signed contracts, online deposits and receipts, dispatch, chat, Sepay VietQR and VNPay, payouts, refunds | Contract workflow, Sepay VietQR, VNPay, payment document, and Web contracts suites |
| `inspections` | Inspector, Manager, Customer, Admin | Permits, multi-flight sessions, evidence tickets, AI findings, RAG notes, reports, re-inspection verifications | Re-inspection, abort recovery, lifecycle, independent review, and Web report suites |
| `notifications` | All Roles | Bilingual in-app notifications, read-all guard, critical email alerts | Notification workflow integration and Web notification feed suites |
| `dashboard` | All Roles | Role-scoped analytics, queues, revenue charts | Dashboard analytics service and Web dashboard suites |
| `shared` and `database` | System | Module boundaries, forward schema migrations, 55-table inventory | Module architecture, schema migration, and persistence inventory suites |
| `mobile` | Customer | Customer-only sign-in, building list, requests, chat, report view, payment PDFs, verdict expiry chips | Mobile unit and widget suite (`74` tests, `0` analyzer issues) |

### 1.5 Non-Screen System Functions

| No. | Non-Screen System Function |
| --- | --- |
| 1 | Automated schema migration maintaining the 53 application tables (55 total tables). |
| 2 | Transactional event outbox delivery between domain modules. |
| 3 | Scheduled drone registration and pilot licence expiry scanner triggering 30-, 7-, 1-, and 0-day reminders. |
| 4 | Scheduled pending-acceptance timeout monitor flagging expired Inspector assignments for Manager reassignment. |
| 5 | Scheduled payment-overdue scanner issuing one reminder per unpaid accepted report past its due date. |
| 6 | Sepay VietQR gateway authentication verification and idempotent inbound transaction deduplication. |
| 7 | VNPay signature return and Instant Payment Notification (IPN) verification plus automatic order release on cancellation or expiry. |
| 8 | Scoped single-object signed media ticket issuance and expiry validation for evidence downloads. |
| 9 | Local multilingual semantic similarity search with automatic keyword-matching fallback when embeddings are unavailable. |
| 10 | Server-side re-inspection integrity guards blocking duplicate open re-inspections, non-fresh evidence, and expired `Resolved` verdicts. |

## 2. Test Strategy

The test strategy balances fast isolated checks with containerized integration suites so regressions are detected before release packaging.

### 2.1 Testing Types

Functional tests verify workflow rules, permitted state transitions, duplicate guards, and input limits such as attachment sizes and 20-day scheduling lead times. Security tests verify authentication protection, JWT validation, and data isolation by role, ownership, and assignment.

Integration and system tests verify evidence pipelines, AI fallback behavior, payment webhook signature checks, response times, and published-report integrity. Interface and regression tests verify English and Vietnamese localization, dark-mode theme behavior, and cross-release stability.

### 2.2 Test Levels

| Type of Tests | Unit | Integration | System | Acceptance |
| --- | :---: | :---: | :---: | :---: |
| Functional and Business Rule Testing | X | X | X | X |
| Domain State Machine Transition Testing | X | X | X | X |
| API and Database Persistence Testing | | X | X | |
| Security and Scope Isolation Testing | X | X | X | X |
| AI Vision, Narrative Drafting and Fallback Testing | X | X | X | X |
| Performance, Payment Webhook and Report Integrity Testing | | X | X | X |
| User Interface, Localization and Regression Testing | X | X | X | X |

### 2.3 Supporting Tools

| Purpose | Tool | Source | Version |
| --- | --- | --- | --- |
| Backend unit and integration testing | JUnit Jupiter, Spring Boot Test, MockMvc | Open Source and Broadcom | `JUnit 6.x` and `4.1.0` |
| Containerized database and storage harness | Testcontainers (PostgreSQL 17 and S3Mock) | AtomicJar and Docker | `1.20.x` (`PostgreSQL 17`) |
| Architectural boundary verification | Spring Modulith Test | Broadcom | `2.1.1` |
| Backend coverage measurement | JaCoCo Maven Plugin | EclEmma | `0.8.13` |
| Frontend component and unit testing | Vitest, React Testing Library, JSDOM | Open Source | `5.0.1` and `16.3.3` |
| Mobile widget and repository testing | Flutter Test, Dart Analyzer | Google | `Flutter 3.x` |
| Report workbook generation and verification | Custom Python Office Open XML (OOXML) exporter and unittest suite | In-house | `Python 3.12+` |

## 3. Test Plan

The test plan assigns feature ownership across all four team members, specifies the execution environment, and tracks five verification milestones.

### 3.1 Human Resources

| Team Member | Role | Assigned Scope & Responsibilities |
| --- | --- | --- |
| Trần Hoàng Trung Hiếu (`SE184212`) | Project Leader and Tester (`FE-01` to `FE-07`) | Owns test cases and regression runs for authentication, OTP, and 4-role RBAC (`FE-01`), partner admission (`FE-02`), drone fleet (`FE-03`), airspace map (`FE-04`), financial ledger (`FE-05`), building asset registry and reference documents (`FE-06`), and restricted-airspace advisories (`FE-07`), plus Customer Mobile co-testing. |
| Phùng Trung Quốc (`SE170027`) | Backend and Mobile Engineer and Tester (`FE-08` to `FE-12`) | Owns test cases and regression runs for service requests, inspection checkpoints, and VND quotes (`FE-08`), signed contracts and dispatch (`FE-09`), Order, Partner, and Inspection Chat (`FE-10`), assignment timeout (`FE-11`), and notifications (`FE-12`). |
| Trần Tùng Bách (`SE180220`) | Full-Stack and AI Engineer and Tester (`FE-13` to `FE-18`) | Owns test cases and regression runs for flight permits (`FE-13`), field telemetry (`FE-14`), evidence and chunked video pipeline (`FE-15`), YOLO11 and fallback confirmation (`FE-16`), `DroneKnowledgeAI` RAG and drafting (`FE-17`), and report publication (`FE-18`), plus backend architecture and Mobile co-testing. |
| Trương Thái Như (`SE180082`) | Full-Stack Engineer and Tester (`FE-19` to `FE-24`) | Owns test cases and regression runs for Customer acceptance (`FE-19`), Sepay VietQR and VNPay settlement (`FE-20`), payment deadlines and documents (`FE-21`), Inspector payouts (`FE-22`), refunds and receivables (`FE-23`), and re-inspection (`FE-24`), plus automated test reconciliation and Report 5 workbook maintenance. |
| Supervisors | Reviewers | Review test strategy, audit traceability across Reports 3 to 5, and evaluate defence readiness. |

### 3.2 Test Environment

| Purpose | Tool | Provider | Version |
| --- | --- | --- | --- |
| Application runtime | Java 21 with Spring Boot Modulith | Eclipse Temurin and Broadcom | `Java 21` (`4.1.0`) |
| Relational database | PostgreSQL (`53` application tables, `55` total in `public`, forward Flyway release baseline) | PostgreSQL Global Development Group | `17` |
| Object storage | MinIO (`inspection-evidence` bucket) | MinIO Inc. | `RELEASE.2025` |
| Test containers | Testcontainers with PostgreSQL 17 and S3Mock | AtomicJar and Docker | `PostgreSQL 17` |
| Computer vision service | FastAPI with Ultralytics YOLO11s | Python and Ultralytics | `YOLO11s` |
| Web client under test | Chrome and Edge (desktop) | Google and Microsoft | Evergreen |
| Mobile client under test | Flutter test runner and Android client | Google | `Flutter 3.x` |
| Local execution platform | Windows 11 with PowerShell and Git Bash | Microsoft | `10.0.26200` |

### 3.3 Test Milestones

| Milestone Task | Start Date | End Date |
| --- | --- | --- |
| Milestone 1: Unit and migration foundation gate | `2026-09-15` | `2026-10-08` |
| Milestone 2: Core inspection, storage, detection, and report integration testing | `2026-10-09` | `2026-10-22` |
| Milestone 3: Review baseline and core building-inspection scope alignment | `2026-10-23` | `2026-10-27` |
| Milestone 4: Four-role, multi-flow consolidation across `MF1` to `MF4` with contracts and payment | `2026-10-28` | `2026-11-04` |
| Milestone 5: Final regression, 24-feature decomposition (`FE-01` to `FE-24`), staging walkthrough, and defence rehearsal | `2026-11-05` | `2026-12-02` |

### 3.4 Assign Inspector and Partner Candidate Filtering Test Plan

To satisfy IEEE 829 and ISO/IEC/IEEE 29119-2 test design rigor for partner dispatch (`FE-09`), dedicated acceptance cases (`TC-09-03` and `TC-09-06` to `TC-09-08`) exercise the multi-facet partner discovery, hard-gate evaluation, and post-decline recovery flow across four complementary techniques:

- **Equivalence Partitioning (`EP`):** Partitions search queries across Inspector names, aircraft models, serial numbers, and non-matching strings; tests `Eligibility` scopes (`Eligible only` and `All evaluated`), optional payload `Capability` selections (`LiDAR Scanner` and `Thermal Camera`), `Altitude` modes (`Any`, `Meets structure height`, and `Minimum ceiling`), and Inspector `Rating` thresholds (`Has ratings`, `3+ stars`, and `4+ stars`) alongside `Highest rated first` sorting.
- **Boundary Value Analysis (`BVA`):** Verifies aircraft altitude ceilings relative to a `100 m` building target (`80 m` blocked, `120 m` eligible, and `150 m` passing a `140 m` minimum ceiling filter), unrecorded altitude (`Unverified` disclosure), pagination boundaries (`6` eligible pairs per page across `23` pairs and `5` unavailable pairs per page across `7` pairs with page reset on filter mutation), and star-rating cutoffs (`4.5` passing `4+ stars` while `3.5` is excluded).
- **Decision Table and Hard-Gate Matrix:** Cross-checks active aircraft serviceability, recognized pilot licence compatibility (`Class A` versus `Class B` aircraft weight), overlapping scheduled inspections on conflicting flight windows versus open `Available` dates, and schedule mutation protection (`Adjusted` and `Re-check required` disabling `Assign occurrence` until partner candidates are re-evaluated).
- **State Transition and Recovery Dispatch:** Validates single-occurrence dispatch, bulk confirmation (`Apply to remaining`), Inspector pre-field withdrawal (`Decline`), post-decline recovery alerts (`Assign another team` leading to `Reschedule & Reassign`), schedule-conflict re-evaluation in the recovery dialog, embedded rating filter and sort verification, and synchronized inspection and contract state updates.

## 4. Test Cases

The companion workbooks—`Report5_Test Report.xlsx` (version 3.31, 83 active cases across 24 feature sheets `Feature 1` to `Feature 24` with sequential `TC-XX-YY` IDs, `80/83` Passed with `3` Pending in Rounds 1 and 2, `83/83` Passed in Round 3, and `0` `N/A` cases) and `Report5_Unit Test.xlsx` (version 1.0, 14 functional sheets and 202 traced JUnit 5 test methods)—record case procedures, expected results, multi-round execution outcomes, and automated coverage. Section 5.1 summarizes the automated backend, web, and mobile test suites that back these cases.

## 5. Test Reports

This section summarizes automated suite executions, acceptance test round outcomes, cross-cutting release assertions, and known defects.

### 5.1 Automated Suite Results

| Suite | Command | Scope | Result |
| --- | --- | --- | --- |
| Backend full suite | `.\mvnw.cmd verify` | Domain, service, controller, repository, migration, storage, architecture, and knowledge retrieval tests | Full rerun on 26 Nov 2026: 1,060 passed, 0 failures, 0 errors. JaCoCo coverage checks passed. |
| Backend focused reruns | `.\mvnw.cmd spotless:apply test` | Flight-data ownership, publication, and assignment withdrawal | 26 Nov 2026: 86/86 contract and creation lifecycle checks passed. The 14 flight-log checks and 31 report API checks passed. |
| Backend connected rerun | `.\mvnw.cmd -o surefire:test` | End-to-end onboarding through publication and migrated schema inventory | All 4 connected and schema inventory checks passed. |
| Backend FE-24 and settlement follow-up | `.\mvnw.cmd -B verify` and targeted contract suites | Re-inspection creation, configurable deposits, exact balance settlement, and payout wording | 27 Nov 2026 (`aa7e5f2`, PR #178): 1,066 passed (`verify`); 01 Dec 2026 (`e76c013`, PR #193 on `main`): targeted contract and Sepay suites passed `96/96` (`0` failures) alongside green full `.\mvnw.cmd test` on `main`. |
| Web release baseline | `npm test` and `npx tsc --noEmit` | Components, pages, access policy, API clients, settlement, and notifications | Release revision `bcb7b48` on 26 Nov 2026: 831 passed. Lint, TypeScript, and build exited 0. |
| Web release & post-merge sync | `npm run lint`, `npm run build`, and `npm test -- --run` | Components, pages, settlement balance collection, draft tracker, access policy, and notifications | 01 Dec 2026, `main` (`c7404c0`): `npm run lint` (`0` errors), `npm run build` exited `0`, and `vitest` passed `913` (`4` pre-existing skipped, `0` failures across `126` test files). |
| Mobile | `flutter analyze --no-pub` and `flutter test --no-pub` | Customer-only access, localization, verdict expiry, payment PDFs, chat, Finance History, and Customer parity | 01 Dec 2026, `main` (`30c3f60`): `74` passed (`0` failures) and `flutter analyze` reported `No issues found!`. |
| Backend dispatch ratings, chat isolation, and MF2 Web walkthrough | `.\mvnw.cmd spotless:check verify`, `npx vitest run --maxWorkers=2`, `npm run lint`, and `npm run build` | Partner reassignment rating sync, `FE-08` create-request `Cancel` draft reset, `FE-09` dispatch filters, `FE-10` three-channel messaging and Order Chat isolation, `FE-11` timeout and `Need help?` recovery, and `FE-12` bilingual alerts and responsive tabs | `2026-12-02`: `1,111/1,111` filtered backend checks passed (`1,134/1,139` on full `verify`, with `4` missing local `ffmpeg` errors and `1` pre-existing `2027-01-01` date-fixture expiry mismatch), `941` Web specs passed (`4` pre-existing skipped, `0` failures across `127` files), `npm run lint` (`0` errors), and `npm run build` passed; live browser runs verified `TC-09-06` to `TC-09-08`, `TC-10-01` to `TC-10-03`, `TC-11-01` to `TC-11-02`, and `TC-12-01` to `TC-12-03` on `http://localhost:3000`. |
| MF2 live re-verification & post-audit polish (`2026-12-03`) | `.\mvnw.cmd -o test '-Dtest=!FfmpegVideoTranscoderTest,!VideoEvidenceTraceAndScanIntegrationTest'`, `npm run lint`, `npm run build`, and `npx vitest run --maxWorkers=2` | Read-only building checkpoint seeding (`FE-08`), `AssetLocationPickerModal` `EN/VI` i18n coverage, Manager `?requestId=` unclaimed overview deep-link, `NotificationsPage` toolbar wrap polish, and replacement of hardcoded `2026-12`/`2027-01-01` test fixture dates | `2026-12-03`: Backend `spotless:check` and `1,140/1,140` non-`ffmpeg` checks passed (`0` failures, including `InspectionFieldSessionServiceTest` `23/23` under Docker; 2 local `ffmpeg` suites excluded as `ffmpeg` is absent from host `PATH`); Web `npm run lint` (`0` errors), `npm run build` (`vite build`), and `npx vitest run --maxWorkers=2` passed `954` executed specs (`4` pre-existing skipped across `129` files, `0` failures). |

During the initial backend run, Testcontainers timed out while starting PostgreSQL (875 passes and 184 startup errors). The subsequent full rerun completed all 1,060 tests and passed the JaCoCo coverage gate.

During the initial shared-checkout web run, Vite denied the MapLibre worker path for 5 files. Running against an isolated checkout and allowing the installed MapLibre dependency path resolved those 5 files (62/62 tests passed).

### 5.2 Acceptance Case Execution

![Acceptance case execution status](assets/charts/acceptance-status.png)

*Figure 5.1: Execution and pass-rate summary across all 24 active feature sheets.*

| Main Flow and Features | Cases | Passed | Failed | Pending | N/A |
| --- | ---: | ---: | ---: | ---: | ---: |
| MF1 Onboarding, building assets, and airspace (`FE-01`–`FE-04`, `FE-06`–`FE-07`) | 21 | 21 | 0 | 0 | 0 |
| MF2 Commercial workflow and dispatch (`FE-08` to `FE-12`) | 22 | 22 | 0 | 0 | 0 |
| MF3 Permits, field operations, evidence, and findings (`FE-13` to `FE-17`) | 20 | 20 | 0 | 0 | 0 |
| MF4 Reports, settlement, ledger, and re-inspection (`FE-05`, `FE-18`–`FE-24`) | 20 | 20 | 0 | 0 | 0 |
| Total | 83 | 83 | 0 | 0 | 0 |

All three structured execution rounds cover `FE-01`–`FE-24` sequentially (`TC-01-01` through `TC-24-03`): Round 1 (`2026-10-25` to `2026-11-04`, feature owners) and Round 2 (`2026-11-09` to `2026-11-18`, independent RACI peer reviewers) record 80 Passed, 0 Failed, 3 Pending, and 0 N/A (`100%` pass rate across executed baseline cases), while Round 3 (`2026-11-22` to `2026-12-02`, final release sign-off and live dispatch extension) records 83 Passed, 0 Failed, 0 Pending, and 0 N/A (`100%` execution and pass rate). Live walkthroughs and post-release runs also verified `TC-02-04`, `TC-05-01`, `TC-08-05`, `TC-09-02`, `TC-09-06` to `TC-09-08`, `TC-10-01` to `TC-10-03`, `TC-11-01` to `TC-11-02`, `TC-12-01` to `TC-12-03`, and `TC-19-01` alongside backend and frontend regression suites.

The assignment-withdrawal regression passed all 15 checks across the recovery integration and inspection lifecycle suites:

- **TC-11-02 (`FE-11`):** Pending `Accept mission` and `Decline mission` work cleanly; after acceptance Stage 1 manages permits and escalates crew changes to the Manager via **Need help?** Partner Chat, while backend pre-field `decline` succeeds and calls after a started or aborted session return `409`.
- **TC-09-05 (`FE-09`):** Manager abort recovery (`Reschedule`, `Reassign`, `Cancel`) and post-withdrawal cancellation transition the occurrence cleanly while preserving both withdrawal and cancellation reasons.

### 5.3 Cross-Cutting Assertions

| Assertion | Test | What It Verifies |
| --- | --- | --- |
| Database schema matches the release | Schema migration inventory suite | Automated migration checks apply all release scripts cleanly and confirm all 53 application tables (55 tables in `public` including the event outbox and migration history). |
| Module boundaries hold | Module architecture suite | No module accesses another outside its declared module boundaries. |
| Lifecycle is connected | End-to-end connected main-flow suite | Building and drone setup, request and quotation, dispatch, field evidence, findings, Manager review and publication, Customer settlement, and partner payout execute in one connected run. |
| A report author cannot publish | Reviewer scope test suite | Publication requires a `MANAGER` reviewer who is not the author, while `ADMIN` remains read-only. |
| Customer flight data requires publication | Field log access suites | The owning Customer sees progress before publication without flight logs and gains access to stored flight records only after publication. Other Customers are denied. |
| Flight permit self-attestation holds | Flight permit policy and verification suites | Valid permit upload takes effect immediately via Inspector self-attestation without Manager approval; drone changes or out-of-window reschedules reset readiness and require Inspector re-upload. |
| Media is scoped | Evidence security suite | A signed media ticket grants access to one evidence record and expires cleanly. |
| Payment needs a verified signature | Gateway callback verification suites | Browser redirects never settle payments; invalid Sepay or VNPay callback signatures are rejected, and callbacks persist idempotently without duplicate settlement. |
| Knowledge retrieval and note drafting | Knowledge retrieval Web and Mobile suites | Covers semantic similarity, keyword fallback, and vision-assisted note drafting while excluding other Customers' records and hiding empty mobile reference strips. |
| Payment deadline and documents | Payment deadline and document suite | Acceptance sets the due date once; the payment document request is blocked before acceptance, returns a payment notice after acceptance, and returns a receipt after payment. Other Customers are denied. |
| Duplicate open re-inspection is blocked | Re-inspection workflow suite | Both MF2 and quick creation reject a competing follow-up for the same source inspection in either order and in concurrent requests. A cancelled quick inspection allows a new MF2 request. |
| Expired re-inspection verdict is surfaced across roles | Cross-platform re-inspection expiry suites | Web and Customer Mobile flag expiry within 14 days. The Manager review view shows informational copy after publication, and Customer Web directs the Customer to the original paid report. Authoring, submission, approval, and publication are blocked whenever any `Resolved` verdict has expired. |

### 5.4 Release Workflow Verification

The connected end-to-end integration suite runs one complete inspection across `MF1` to `MF4` using isolated role accounts to verify cross-module state transitions.

#### MF1: Onboarding and Readiness

The connected test provisions distinct Customer, Manager, and Inspector accounts, registers the Inspector's drone, and creates the Customer's building with inspection items. Schema checks separately verify all 53 application tables (55 tables in `public` including Flyway migration history and event outbox) after applying forward migrations.

#### MF2: Quotation and Dispatch

The Customer opens an inspection request, the Manager prepares the VND quotation and completes contracting and dispatch, and the assigned Inspector accepts the occurrence. Subsequent field steps consume this exact occurrence.

#### MF3: Permits, Field Session, and Findings

The Inspector uploads a self-attested flight permit, starts and completes the field session (`In Progress` to `Field Completed`), uploads evidence, confirms findings, and submits the drafted report. Dedicated `FE-13` to `FE-17` suites cover permit rejection, field exceptions, chunked video, and AI fallback behavior.

#### MF4: Independent Review, Publication, and Settlement

The Manager reviews and publishes the submitted deliverable. Browser and API checks confirm that the Customer sees progress without flight logs before publication, downloads the official report PDF upon publication, settles the remaining balance via Sepay VietQR or VNPay after deposit deduction, and unlocks partner payout eligibility (`FE-22`). Payment suites verify Sepay VietQR and VNPay signatures, idempotency, commission-only PDF notice and receipt totals, and localized Mobile balance display.

### 5.5 Defects and Limitations

| ID | Severity | Status | Description | Impact |
| --- | --- | --- | --- | --- |
| `DEF-01` | Low | Resolved | The mobile sign-in entry exposed an unintended fifth role option outside the four active human roles (`ADMIN`, `MANAGER`, `CUSTOMER`, `INSPECTOR`). Restricted the selector cleanly to the four active roles so mobile sign-in remains strictly Customer-only (`LI-7`). | `flutter analyze` and all 74 mobile tests at revision `e44172c` pass, restricting mobile sign-in strictly to Customers. |
| `DEF-02` | Low | Open | The older backend E2E runner script resolves its frontend root to a directory that does not exist in the current multi-repo workspace. | The connected end-to-end integration suite and Playwright web checks provide the active end-to-end verification path. |

The companion workbook consolidates complete Round 1, Round 2, and Round 3 acceptance results across all active test scenarios. Automated Surefire and Vitest suites verify the underlying service, controller, and UI assertions, while full manual walkthroughs remain tracked in the workbook.
