---
title: "Report 3 - Functional Requirements"
document_type: report3-srs-section
weight: 35
source: "report3-software-requirement-specification.docx"
---

## 3. Functional Requirements

### 3.1 System Functional Overview

SmartDroneInspection delivers twenty-four product features (`FE-01` to `FE-24`) organized under four connected main flows (`MF1` to `MF4`): identity, partner and drone onboarding, building assets, airspace map, and restricted-airspace advisories (`FE-01`–`FE-04`, `FE-06`–`FE-07`); service requests, checkpoints, quotations, signed agreements, dispatch, messaging, acceptance timeouts, and notifications (`FE-08`–`FE-12`); flight permits, live field sessions, evidence processing, AI defect detection, and `DroneKnowledgeAI` case and standard retrieval (`FE-13`–`FE-17`); and inspection report publication, acceptance, Sepay and VNPay checkout, payment documents, payouts, refunds, financial ledgers, and re-inspection verification (`FE-05`, `FE-18`–`FE-24`). The product scope is limited to **building structures**; every other infrastructure domain is excluded.

The service is delivered through four web portals, one per login role, and a Customer mobile application. Each portal exposes only the navigation sections its role may reach; a section a role may not use has no route at all rather than being hidden in the interface.

#### 3.1.1 Screens Flow

The application separates its four role-scoped Web portals from its Customer-only Mobile client. After authentication, each user lands strictly inside the portal or mobile navigation flow matching their canonical role (Admin, Manager, Customer, or Inspector).

##### 3.1.1.1 Web Application Screen Flow

![Web Application Screen Flow Diagram](assets/diagrams/screen-flow-web.png)

*Figure 3.1 — Web Application Screen Flow across Public, Shared, Admin, Manager, Customer, and Inspector portals.*

##### 3.1.1.2 Mobile Application Screen Flow

![Mobile Application Screen Flow Diagram](assets/diagrams/screen-flow-mobile.png)

*Figure 3.2 — Mobile Application Screen Flow (Customer App).*

#### 3.1.2 Screen Descriptions

The screens below are the implemented application surfaces. Screenshots were captured from the running system with real project assets.

| # | Feature | Screen | Description |
| --- | --- | --- | --- |
| 1 | — | Public landing page | Introduces the service and its workflows. The Partner Inspector section below About us includes a link to the public sign-up screen. |
| 2 | FE-01, FE-04 | Customer account registration | Two-step public form collecting the Customer's account details, contact information, and initial building with interactive map coordinates for airspace screening. |
| 3 | FE-02 | Partner Inspector application | Public form collecting Inspector identity, mandatory front and back citizen ID (CCCD) photos (with automatic field pre-fill assistance and private document storage), pilot-licence details, and a licence scan for platform review. Accounts are created only after approval. |
| 4 | FE-01 | Sign-in | Credential sign-in with an email one-time-code path (Google sign-in button omitted from Web authentication forms); routes the user to the portal for their role. |
| 5 | FE-01 | Password reset | Sends a one-time code and sets a new password. |
| 6 | FE-01 | Admin dashboard | Platform-wide counts and recent activity. Applications awaiting review identifies partner inspector and drone registration applications by type. |
| 7 | FE-02, FE-03 | Onboarding reviews | Queue of partner Inspector applications and drone registration applications (Manager decides approve or reject; Admin read-only oversight view). |
| 8 | FE-01 | Platform accounts | Administrator-managed account list with activation, deactivation, and forced-password-change actions. |
| 9 | FE-06, FE-08 | Building asset catalogue | Maintains the six building categories (`FE-06`) and default inspection checkpoints per category (`FE-08`). |
| 10 | FE-02 | UAV licence classes | Maintains the pilot-licence classes used for assignment qualification. |
| 11 | FE-03 | Required drone documents | Maintains the set of registration, ownership, and technical-inspection documents an Inspector must supply. |
| 12 | FE-20, FE-21 | Finance settings | Maintains the contract deposit rate, platform commission rate, and payment-due window settings used in settlement. |
| 13 | FE-08 | Admin service requests | Read-only assignment registry letting Admin assign, reassign, or unassign Manager request ownership. |
| 14 | FE-06 | Admin buildings | Platform-wide building list across all Customer accounts. |
| 15 | FE-16 | AI settings | Maintains the system-wide AI configuration: automatic defect-confirmation threshold (`70%` default) and secondary vision fallback preference. |
| 16 | FE-14 | Manager dashboard | Workload summary for the Manager's claimed requests, inspections, and reports awaiting review. |
| 17 | FE-08, FE-09 | Manager service requests | Compact four-column queue (`Request & Asset`, `Schedule`, `Stage`, `Action`) with status chips and concise schedule ranges; claiming a request opens its commercial detail panel directly. |
| 18 | FE-10 | Manager messages | Dedicated inbox carrying the order-chat negotiation for assigned requests, with attachments. |
| 19 | FE-06 | Manager buildings | Building records across the Customer accounts the Manager serves. |
| 20 | FE-09, FE-13, FE-14 | Manager inspections | Every inspection occurrence with its assignment, acceptance timeout state, inspector-uploaded permit status (read-only), and delivery state. |
| 21 | FE-18 | Manager reports | Report queue filtered to occurrences whose report is submitted for review or already published. |
| 22 | FE-02 | Partner inspectors | Inspector roster with partner status, pilot-licence class and expiry, and linked drone eligibility. |
| 23 | FE-14, FE-19 | Inspection workspace — tracking | Occurrence summary, lifecycle position, and the role-appropriate next action. |
| 24 | FE-13 | Inspection workspace — permit | Inspector self-attested permit upload with structured metadata, effective immediately once validation passes; Manager and Admin read-only view and audit trail. |
| 25 | FE-14 | Inspection workspace — pre-flight checklist | Configurable pre-flight safety checklist recorded before the session starts. |
| 26 | FE-14 | Inspection workspace — field session | Start, complete, or abort the on-site session with optional `SmartDroneHub` live flight telemetry or log import. |
| 27 | FE-14 | Inspection workspace — post-flight checklist | Configurable post-flight checklist and target building checkpoint completion recorded at closure. |
| 28 | FE-15 | Inspection workspace — evidence | Photograph and video intake, resumable chunked MP4 upload, thumbnail review, and video keyframe extraction. |
| 29 | FE-16, FE-17, FE-24 | Inspection workspace — findings | Candidate defect proposals with confidence, confirmation filter chips, `DroneKnowledgeAI` `Draft note with AI` or batch `Draft all notes` with collapsed `References`, manual findings with bounding box, and three-way re-inspection verification. |
| 30 | FE-17, FE-18 | Inspection workspace — report | Report preparation, AI-drafted summary with `Matched Cases & Standards`, submission, and the published version. |
| 31 | FE-13, FE-14 | Inspection workspace — audit | Attributable permit upload and flight-session decision history for the occurrence. |
| 32 | FE-18, FE-22, FE-23 | Inspection workspace — review and settlement | Independent reviewer decision panel alongside the payout, refund, and receivable ledger. |
| 33 | FE-01, FE-14 | Customer dashboard | Summary of the Customer's buildings, active requests, upcoming inspections, and outstanding payment. |
| 34 | FE-08, FE-09 | Customer service requests | Create a one-time or recurring request and follow it through quotation, acceptance, agreement, and occurrence dispatch. |
| 35 | FE-10 | Customer messages | Unified messages inbox toggling between Manager order-chat threads and assigned-Inspector per-inspection threads. |
| 36 | FE-04, FE-06 | Customer buildings | Building inventory with interactive airspace map, plain-text ownership details, and uploaded reference documents. |
| 37 | FE-14, FE-24 | Customer inspections | Occurrences for the Customer with progress, re-inspection creation, and verdict-expiry alerts. |
| 38 | FE-18, FE-19, FE-20, FE-21 | Customer reports | Published reports available for review, acceptance or clarification, notice and receipt PDF download, and Sepay or VNPay payment. |
| 39 | FE-01, FE-14 | Inspector dashboard | The Inspector's assigned workload, upcoming occurrences, and credential-expiry warnings. |
| 40 | FE-11, FE-14 | Inspector inspections | Assigned occurrences with acceptance or decline timeout status, readiness state, and entry into the inspection workspace. |
| 41 | FE-03 | My drones | Drone registration applications with photographs, capabilities, checklist items, and uploaded documents. |
| 42 | FE-12 | Notifications | In-app notices with read state, deduplicated per event. |
| 43 | FE-01 | Settings | Profile, security, and notification preferences for the signed-in user. |
| 44 | FE-05 | Financial history ledger | Role-scoped financial ledgers for the Customer (deposits, payments, and receipts), Inspector (mission fees and net payouts), and Manager (platform revenue, earned commissions, and payouts). |

**Customer Mobile Application Screens (Customer role only)**

The native mobile client mirrors the Customer portal across ten focused screens without exposing staff operations or field-capture functions:

| # | Feature | Mobile Screen | Description |
| --- | --- | --- | --- |
| M1 | FE-01 | Mobile sign-in & password reset | Credential sign-in, OTP verification, Google Sign-In, and password reset using encrypted device secure storage. |
| M2 | FE-01, FE-04, FE-07 | Mobile Customer registration | Two-step onboarding capturing Customer details, building selection, interactive airspace screening, and `MSG28` restricted warnings. |
| M3 | FE-01, FE-14 | Mobile home dashboard | Summary cards for active buildings, pending requests, upcoming inspections, and payment alerts. |
| M4 | FE-04, FE-06 | Mobile buildings & detail | Customer building directory and detail view showing location and airspace advisory and reference documents (omitting internal checkpoints). |
| M5 | FE-08, FE-09, FE-10 | Mobile service requests & Order Chat | Create one-time or recurring requests, review VND quotations, accept terms, and exchange Order Chat messages with the assigned Manager. |
| M6 | FE-10, FE-14, FE-17, FE-24 | Mobile inspection detail & tracking | Lifecycle timeline, Inspection Chat with assigned Inspector, `Resolved` verdict expiry banner, and collapsible `DroneKnowledgeAI` matched-references strip. |
| M7 | FE-18, FE-19 | Mobile official report viewer | Read-only view of the `Published` inspection report, PDF export action, and pre-acceptance clarification or explicit report acceptance controls. |
| M8 | FE-19, FE-20, FE-21 | Mobile settlement & Inspector rating | In-app `Sepay` VietQR dialog, `VNPay` deep-link checkout, downloadable Payment Notice and Receipt PDFs, and dynamic Inspector rating card. |
| M9 | FE-12 | Mobile notifications | Bilingual in-app notification feed with unread badges, mark-all-as-read sync, and deep links to in-scope screens. |
| M10 | FE-01 | Mobile profile & language settings | Account summary, English and Vietnamese language switch, dark and light theme preference, and sign-out. |

![Public landing page](assets/screens/public-landing.png)

*Figure 3.3 — Public landing page.*

![Customer account registration](assets/screens/public-register-customer.png)

*Figure 3.4 — Customer registration at the account details step.*

![Partner Inspector application](assets/screens/public-register-inspector.png)

*Figure 3.5 — Public partner Inspector application.*

![Admin dashboard](assets/screens/admin-dashboard.png)

*Figure 3.6 — Administrator dashboard.*

![Manager onboarding reviews](assets/screens/admin-onboarding-reviews.png)

*Figure 3.7 — Manager partner onboarding review queue.*

![Partner inspectors roster](assets/screens/manager-partner-inspectors.png)

*Figure 3.8 — Manager partner Inspector roster.*

![Manager service requests](assets/screens/manager-service-requests.png)

*Figure 3.9 — Manager service request queue.*

![Customer buildings](assets/screens/client-assets.png)

*Figure 3.10 — Customer building inventory.*

![Inspector inspection workspace — findings](assets/screens/inspector-ws-findings.png)

*Figure 3.11 — Inspection workspace findings review.*

![Manager report review](assets/screens/manager-ws-review.png)

*Figure 3.12 — Manager report decision and publication readiness.*

##### Role-specific screen examples

These screen examples show live role-scoped workflows with sample building records and seeded accounts. Each screen appears only for an authorized role and an applicable inspection or request state.

![Administrator account directory](assets/screens/adm-platform-accounts.png)

*Figure 3.13 — Administrator account directory.*

![Administrator building category catalog](assets/screens/adm-asset-catalog.png)

*Figure 3.14 — Administrator building category catalog.*

![Administrator flight-document configuration](assets/screens/adm-flight-config-documents.png)

*Figure 3.15 — Administrator flight-document configuration.*

![Administrator audit log](assets/screens/adm-audit-logs.png)

*Figure 3.16 — Administrator audit log.*

![Manager request and dispatch workspace](assets/screens/mgr-request-quote-dispatch.png)

*Figure 3.17 — Manager request and dispatch workspace.*

![Manager request conversations](assets/screens/mgr-messages.png)

*Figure 3.18 — Manager request conversations.*

![Manager inspection queue](assets/screens/mgr-inspections.png)

*Figure 3.19 — Manager inspection queue.*

![Manager field audit](assets/screens/mgr-ws-audit.png)

*Figure 3.20 — Manager field audit.*

![Manager financial history](assets/screens/mgr-finance-history.png)

*Figure 3.21 — Manager financial history.*

![Inspector drone inventory](assets/screens/ins-my-drones.png)

*Figure 3.22 — Inspector drone inventory.*

![Inspector inspection queue](assets/screens/ins-inspections.png)

*Figure 3.23 — Inspector inspection queue.*

![Inspector flight permit stage](assets/screens/ins-ws-permit.png)

*Figure 3.24 — Inspector flight permit stage.*

![Inspector pre-flight checklist](assets/screens/ins-ws-preflight.png)

*Figure 3.25 — Inspector pre-flight checklist.*

![Inspector field session](assets/screens/ins-ws-flightsession.png)

*Figure 3.26 — Inspector field session.*

![Inspector post-flight checks](assets/screens/ins-ws-postflight.png)

*Figure 3.27 — Inspector post-flight checks.*

![Inspector evidence workspace](assets/screens/ins-ws-evidence.png)

*Figure 3.28 — Inspector evidence workspace.*

![Inspector view of a published report](assets/screens/ins-ws-report.png)

*Figure 3.29 — Inspector view of a published report.*

![Customer building detail](assets/screens/cus-asset-detail.png)

*Figure 3.30 — Customer building detail.*

![Customer service requests](assets/screens/cus-service-requests.png)

*Figure 3.31 — Customer service requests.*

![Customer inspection progress](assets/screens/cus-inspection-tracking.png)

*Figure 3.32 — Customer inspection progress before Manager publication.*

![Customer published report awaiting acceptance](assets/screens/cus-inspection-report.png)

*Figure 3.33 — Customer published report awaiting acceptance.*

![Customer settlement](assets/screens/cus-inspection-settlement.png)

*Figure 3.34 — Customer settlement.*

![Mobile Customer home](assets/screens/mob-home.png)

*Figure 3.35 — Mobile Customer home.*

![Mobile Customer service requests](assets/screens/mob-requests.png)

*Figure 3.36 — Mobile Customer service requests.*

![Mobile Customer inspection progress](assets/screens/mob-inspection-detail.png)

*Figure 3.37 — Mobile Customer inspection progress.*

![Mobile Customer published report](assets/screens/mob-inspection-report.png)

*Figure 3.38 — Mobile Customer published report.*

![Administrator finance and commission settings](assets/screens/admin-finance-settings.png)

*Figure 3.39 — Administrator commission, contract deposit, and payment gateway configuration.*

![Administrator operations and dispatch rules](assets/screens/adm-platform-settings-ops.png)

*Figure 3.40 — Administrator operations and dispatch scheduling rules.*

![Manager signed contract and 30% deposit summary](assets/screens/mgr-request-record-contract.png)

*Figure 3.41 — Manager signed contract scan management and 30% deposit settlement summary.*

![Manager revenue ledger with payment type filter](assets/screens/mgr-revenue-type-open.png)

*Figure 3.42 — Manager Revenue & payments ledger with payment-type filter open.*

![Manager inspector payout queue](assets/screens/mgr-payouts-clean.png)

*Figure 3.43 — Manager Inspector payouts reconciliation queue.*

![Manager refunds and adjustments dialog](assets/screens/mgr-ws-refund-3bucket-modal.png)

*Figure 3.44 — Manager refunds and adjustments workflow with contract-backed allocation.*

![Customer payment history ledger](assets/screens/cus-finance-history.png)

*Figure 3.45 — Customer Payment history showing upfront contract deposits and flight settlements.*

![Mobile Customer settlement screen](assets/screens/mob-inspection-settlement.png)

*Figure 3.46 — Mobile Customer inspection settlement with confirmed deposit deduction, report PDF, rating, and re-inspection trigger.*

#### 3.1.3 Screen Authorization

The matrix below states which roles may use each screen. A visible screen is not by itself permission to act: Customer ownership, work assignment, qualification, and separation of duties are enforced in addition to role. A section a role may not use is not routed for that role at all. The last two rows record the data-scope rule that applies across every screen.

| Screen | `ADMIN` | `MANAGER` | `CUSTOMER` | `INSPECTOR` |
| --- | :---: | :---: | :---: | :---: |
| Public landing, registration, Inspector application | X | X | X | X |
| Sign-in, password reset, account settings | X | X | X | X |
| Dashboard | X | X | X | X |
| Onboarding reviews | X | X |  |  |
| Platform accounts | X | X |  |  |
| Partner inspectors roster |  | X |  |  |
| Building asset catalogue | X |  |  |  |
| UAV licence classes | X |  |  |  |
| Required drone documents | X |  |  |  |
| Finance settings / Operations settings / AI settings | X |  |  |  |
| Service requests | X | X | X |  |
| Messages (Order chat, Partner chat & Inspection chat) |  | X | X | X |
| Buildings | X | X | X |  |
| Inspections | X | X | X | X |
| Reports | X | X | X | X |
| Financial history ledger |  | X | X | X |
| My drones |  |  |  | X |
| Notifications | X | X | X | X |
| Query All Data | X | X |  |  |
| Query Own Data |  |  | X | X |

`Query All Data` means the role may list records across the whole platform or across every Customer account it serves. `Query Own Data` means the list is restricted to the acting user's own Customer account or own work assignment. Admin and Manager are additionally subject to the ownership and assignment rules in §5.1; a Manager sees only requests they hold, and an Inspector sees only occurrences assigned to them.

#### 3.1.4 Non-Screen Functions

These capabilities have no dedicated screen of their own; they run inside a user action, on a schedule, or in response to a domain event.

| # | Feature | System Function | Description |
| --- | --- | --- | --- |
| 1 | FE-01 | One-time-code issue and verify | Issues and validates short-lived codes for registration, sign-in, and password reset, with per-IP rate limiting. |
| 2 | FE-01 | Session issuance and refresh rotation | Issues access and refresh credentials, rotates the refresh token, and records the prior hash so a replayed token can be detected. |
| 3 | FE-02 | Pilot-licence expiry sweep | A scheduled job that flags Inspectors whose licence has lapsed and notifies them and the platform. |
| 4 | FE-04 | Airspace position screening | Compares a building's coordinates with the configured airspace zones and returns a prohibited, review-required, or clear outcome. |
| 5 | FE-08 | Building-inspection item seeding | Generates the default inspection checkpoints for a building from its category on registration and displays them read-only to authorized staff (all customization happens per service request before dispatch). |
| 6 | FE-09 | Occurrence materialization | Creates the individual inspection occurrences covered by an accepted recurring agreement with month-end anchoring. |
| 7 | FE-09 | Schedule-conflict detection | Detects overlapping Inspector or drone commitments across all Customer accounts before assignment. |
| 8 | FE-08, FE-09 | Dispatch & occurrence eligibility | Revalidates pilot licence, owned active drone registration, and cross-customer schedule conflicts before saving or dispatching an occurrence assignment. |
| 9 | FE-11 | Assignment acceptance timeout monitor | Scheduled job that automatically cancels unaccepted assignments after the administrator-configured response deadline, frees crew schedules, returns the occurrence for reassignment, and notifies the owning Manager. |
| 10 | FE-12 | Duplicate-notification suppression | Ensures retried lifecycle events produce at most one notification per intended recipient. |
| 11 | FE-13 | Permit re-upload required | Invalidates the inspector-uploaded permit and requires a fresh inspector upload when the drone is changed or the schedule moves outside the permit window. |
| 12 | FE-14 | Inspection lifecycle monitor | A scheduled job that advances or flags occurrences whose scheduled window has passed without the expected session activity. |
| 13 | FE-14 | Flight-log import and normalisation | Parses an imported SRT, CSV, KML, or GPX log and normalises available position, time, altitude, speed, heading, and battery values, marking absent fields as unavailable. |
| 14 | FE-15 | Image normalization and thumbnailing | Extracts available capture metadata, normalises oversized or rotated photographs, and generates a 480 px thumbnail alongside the original. |
| 15 | FE-15 | Asynchronous video processing | Converts uploaded inspection video into a web-playable format with a poster thumbnail in the background, retaining the original until processing succeeds. |
| 16 | FE-15 | Duplicate evidence disambiguation | Detects a repeated filename in an inspection and saves it with a sequential suffix rather than rejecting the upload. |
| 17 | FE-16 | Candidate defect inference | Runs the automated building-defect detection model and optional secondary vision fallback over evidence and records candidate defects with confidence scores (`70%` default auto-confirm setting). |
| 18 | FE-17 | Knowledge indexing & retrieval preparation | Indexes confirmed findings automatically when a report is published and maintains semantic similarity search with automatic keyword-matching fallback. |
| 19 | FE-17, FE-18 | Advisory narrative & note drafting + structured report compilation | Generates advisory finding notes or single-shot executive summary with matched references, while official report sections assemble consistently from confirmed findings. |
| 20 | FE-20 | Payment gateway callback verification | Verifies the cryptographic signature or authenticated service credentials of a Sepay or VNPay callback before treating a payment as settled. |
| 21 | FE-21 | Invoice & overdue reminder scan | Captures commercial rate snapshots when a report is accepted, sets the payment due date, and sends a single overdue reminder while preserving report access. |
| 22 | FE-22, FE-23 | Payout hold & allocation reconciliation | Enforces refund holds on unpaid payouts, requires balanced refund allocations after external transfer, and tracks separate Inspector receivables for post-payout refunds. |

#### 3.1.5 Entity Relationship Diagram

Figure 3.47 presents the conceptual Entity Relationship Diagram for the building-inspection domain across identity, buildings, partner onboarding, contracting, field operations, knowledge retrieval, reporting, ratings, and financial settlement. The physical relational database schema, column definitions, constraints, and index inventory are specified in Report 4 §2.

![Conceptual Entity Relationship Diagram (Chen)](assets/erd.png)

*Figure 3.47 — Conceptual Entity Relationship Diagram (Chen).*

**Entities Description**

| # | Entity | Description |
| --- | --- | --- |
| 1 | User Account | Platform account holding a single canonical role, security lockout state, and per-user preference for secondary AI vision fallback. |
| 2 | Authentication Session | Active sign-in session tracking credential rotation and revocation state. |
| 3 | One-Time Verification Code | Short-lived verification code issued for registration, sign-in, or password reset with attempt limits and expiry. |
| 4 | Audit Event | Attributable record of an important governance, commercial, operational, or financial decision with actor, action, target, and timestamp. |
| 5 | Pilot Licence Class | Catalogue of recognized pilot-licence classes qualifying an Inspector for an aircraft weight category. |
| 6 | Building Category | Catalogue of the six building structural categories available to Customers. |
| 7 | Building Asset | Customer-owned building with location coordinates, airspace classification, plain-text ownership details (up to 1,000 characters), structural specifications, and lifecycle state. |
| 8 | Building Reference Document | Engineering blueprint or reference file attached to a building with integrity checksum verification. |
| 9 | Inspection Checkpoint | Specific structural inspection checkpoint defined for a building or service request. |
| 10 | Checklist Template | Configurable pre-flight and post-flight safety checklist item. |
| 11 | Drone | Inspector-owned registered aircraft carrying model, serial number, weight category, capabilities, and serviceability state. |
| 12 | Drone Document Requirement | Administrator-configured rule defining required and optional drone compliance documents. |
| 13 | Drone Capability Configuration | Administrator-configured catalogue of drone capabilities and safety checklist items. |
| 14 | Drone Registration Application | Inspector drone registration or renewal submission together with supporting compliance documents and Manager review outcome. |
| 15 | Inspection Occurrence | Individual scheduled building inspection carrying lifecycle status, assigned Inspector and drone, checkpoints, and timing. |
| 16 | Mission Flight Permit | Inspector self-attested flight-permit submission with document integrity metadata, validity window, altitude limit, and audit trail. |
| 17 | Field Session | On-site field work session recording start, safety confirmations, completion or abort outcome, and reviewer audit notes. |
| 18 | Field Session Sortie | Individual flight sortie recorded within a field session, linked to its flight data record. |
| 19 | Flight Telemetry | Recorded flight metrics, GPS trace, and synchronized flight video for a field session. |
| 20 | Inspection Evidence | Field photograph or video capture with processing status, capture metadata, and derived video keyframe lineage. |
| 21 | Video Upload Session | Resumable chunked upload tracking record for large inspection videos. |
| 22 | Defect Finding | Candidate or Inspector-confirmed building defect with category, bounding region, notes, and advisory confidence score where model-produced. |
| 23 | Inspection Report | Versioned inspection deliverable with lifecycle status, review feedback, advisory summary, and published PDF archive reference. |
| 24 | Inspector Reliability Event | Assignment timeout or aborted-session reliability record attributed to an Inspector. |
| 25 | Re-inspection Verification | Post-remediation verification outcome (`Resolved`, `Unresolved`, or `Inconclusive`) linking an original defect to fresh follow-up evidence and validity expiry. |
| 26 | Service Request | One-time, recurring, or re-inspection request raised for a building by its owning Customer and managed by a claimed Manager. |
| 27 | Service Quotation | Current VND quotation stating inspection scope, schedule window, required drone capabilities, and per-occurrence fee. |
| 28 | Service Occurrence | Planned inspection visit materialized under an accepted service request, linking the commercial term to execution and settlement. |
| 29 | Order Chat Message | Commercial negotiation message and optional file attachments exchanged between Customer and assigned Manager. |
| 30 | Partner Chat Message | Private pre-dispatch coordination message and optional attachments exchanged between assigned Manager and assigned Inspector. |
| 31 | Inspection Chat Message | Site-access coordination message and optional attachments exchanged between Customer and assigned Inspector for an inspection. |
| 32 | Service Invoice | Financial obligation record generated per occurrence from accepted commercial terms and configured platform commission rate. |
| 33 | Service Payment | Customer payment attempt and settlement record tracking gateway order reference, due date, overdue notice state, and refund totals. |
| 34 | Payment Callback Audit Record | Deduplicated log of inbound payment-gateway notifications for reconciliation and prevention of duplicate settlement. |
| 35 | Service Refund | Refund record tracking pending payout hold, external bank-transfer reference, and three-bucket commission-only accounting allocation (`Inspector payout reduction`, `Platform commission adjustment`, `Platform absorbed amount`). |
| 36 | Inspector Payout | Partner disbursement record tracking eligibility after Customer payment, payout hold status, and settled VietQR or manual bank transfer reference. |
| 37 | Inspector Receivable | Recoverable partner balance created when a customer refund follows an already-disbursed payout. |
| 38 | Receivable Recovery | Attributable collection record reducing an outstanding Inspector receivable. |
| 39 | Finance Settings | Platform-level settings for contract deposit rate, platform commission rate, gateway enablement, and default payment-due window. |
| 40 | AI Settings | Platform-level automated defect-detection configuration including auto-confirm threshold and secondary vision fallback controls. |
| 41 | Operations Settings | Platform-level operations configuration including the assignment-acceptance timeout window. |
| 42 | Partner Inspector Application | Public self-service partner application with pilot-licence scan and Manager approval or rejection decision. |
| 43 | Inspector Profile | Approved partner Inspector profile holding qualification details, signed partner agreement reference, and receiving bank account. |
| 44 | Imported Flight Log | Imported third-party flight track or accountable manual flight declaration preserved with source provenance. |
| 45 | Notification | Deduplicated bilingual in-app or email alert scoped to an authorized recipient with read-state tracking. |
| 46 | Engineering Standard Reference | Searchable engineering standard excerpt used by `DroneKnowledgeAI` for grounding defect notes and summaries. |
| 47 | Historical Defect Case | Customer-isolated historical defect case or anonymized benchmark example used for advisory comparison. |
| 48 | Inspector Rating | Post-completion evaluation of an assigned Inspector submitted by the Customer or Manager within the configured edit window. |
| 49 | Rating Criterion | Administrator-configured evaluation criterion scoped by rater role (Customer or Manager). |

The table summarizes the domain's conceptual entities across identity, buildings, partner onboarding, commercial workflow, field operations, knowledge retrieval, reporting, ratings, and financial settlement.

#### 3.1.6 Main Operational Flows (Activity Diagrams)

The five activity diagrams below illustrate the end-to-end operational behavior across `MF1A`, `MF1B`, `MF2`, `MF3`, and `MF4`, matching the implemented roles, gates, and settlement lifecycle.

![MF1A Customer Onboarding Activity Diagram](assets/diagrams/act-mf1a-customer-onboarding.png)

*Figure 3.48 — Activity Diagram (`MF1A`: Customer Onboarding & Airspace Screening).*

![MF1B Partner and Drone Onboarding Activity Diagram](assets/diagrams/act-mf1b-partner-drone.png)

*Figure 3.49 — Activity Diagram (`MF1B`: Partner Inspector & Drone Onboarding).*

![MF2 Commercial Contracting and Dispatch Activity Diagram](assets/diagrams/act-mf2-commercial-dispatch.png)

*Figure 3.50 — Activity Diagram (`MF2`: Commercial Contracting & Dispatch).*

![MF3 Permit, Field Execution and AI Activity Diagram](assets/diagrams/act-mf3-permit-field-ai.png)

*Figure 3.51 — Activity Diagram (`MF3`: Self-Attested Permit, Field Execution & AI Analysis).*

![MF4 Report, Finance and Reinspection Activity Diagram](assets/diagrams/act-mf4-report-finance-reinspection.png)

*Figure 3.52 — Activity Diagram (`MF4`: Report Publication, Customer Settlement, Payout & Re-inspection).*

#### 3.1.7 Lifecycle State Transitions

The table below consolidates the core operational, reporting, and financial lifecycles across the platform. Role, ownership, and precondition checks for each capability are detailed in §3.2–§3.25 and §5.1.

| Lifecycle Entity | Core States | Lifecycle Flow & Governing Gates |
| --- | --- | --- |
| **Service Request** | `Open`, `Quoted`, `Accepted`, `Contract Signed`, `Assigned`, `Cancelled` | - From `Open` through `Quoted` to `Accepted`: Assigned Manager issues a VND quote and the owning Customer accepts, locking terms and deposit rate.<br>- From `Accepted` through `Contract Signed` to `Assigned`: Manager records the offline signed contract, online contract deposit settles (`Paid` or waived), and occurrences are dispatched.<br>- Reopens to `Contract Signed` if occurrences unassign; moves to `Cancelled` before acceptance or if all contracted occurrences are cancelled. |
| **Planned Occurrence** | `Pending Assignment`, `Assigned`, `Cancelled` | - Moves to `Assigned` when Manager dispatches an eligible Inspector and owned active drone after contract deposit settlement.<br>- Returns to `Pending Assignment` on acceptance timeout, pre-field Inspector withdrawal, or Manager unassignment.<br>- Moves to `Cancelled` on Manager cancellation before acceptance or settlement (allocated deposit remains non-refundable). |
| **Inspection Occurrence** | `Scheduled`, `In Progress`, `Field Completed`, `Under Review`, `Completed`, `Cancelled` | - Starts `In Progress` after an effective self-attested permit and pre-flight checks; completes normally to `Field Completed` (additional sorties may reopen `In Progress` prior to baseline confirmation).<br>- On session abort, keeps `Field Completed` if an earlier sortie completed or reopens to `Scheduled`, allowing Manager reschedule, reassignment, or cancellation prior to report submission and settlement.<br>- Moves to `Under Review` on Inspector submission, returns to `Field Completed` if sent back with reasons, and finishes `Completed` on independent Manager publication. |
| **Inspection Report Version** | `Submitted`, `Returned`, `Approved`, `Published`, `Superseded` | - Author submits confirmed findings (`Submitted`); a non-author Manager either rejects with reasons (`Returned`) or approves (`Approved`) and publishes directly (`Published`).<br>- Publishing a newer revision marks the prior published version `Superseded` while preserving its audit history. |
| **Customer Payment** | `Pending`, `Payment Due`, `Paid` | - Moves to `Payment Due` when the owning Customer accepts the published report, stamping the due deadline.<br>- Moves to `Paid` only on verified Sepay VietQR or VNPay callback, or authorized Manager manual wire confirmation; overdue status triggers one reminder while preserving report access. |
| **Inspector Payout** | `Pending`, `Eligible`, `Paid` | - Becomes `Eligible` once Customer final payment is verified `Paid`.<br>- Moves to `Paid` on verified outgoing Sepay VietQR disbursement or Manager manual transfer recording, held while any active refund or unreconciled receivable exists. |
| **Service Refund** | `Initiated`, `Completed`, `Cancelled` | - `Initiated` reserves refundable balance and places a hold on any unpaid payout.<br>- Completes to `Completed` after external transfer with balanced three-bucket commission-only allocation (creating an Inspector receivable if payout was already `Paid`), or `Cancelled` with reason before transfer. |

#### 3.1.8 Key Validation and Operational Thresholds

The table below lists the quantitative validation rules, capacity caps, and configurable defaults enforced across the system.

| Feature Domain | Parameter and Rule | Bound or Default | Governing Scope |
| --- | --- | --- | --- |
| **Account Lockout & Throttling** | Failed sign-in lockout and request burst cap | Lock `15` minutes after `5` failed attempts; cap `> 10` requests per minute per IP | Protects sign-in while allowing recovery after cooldown. |
| **Building Ownership Notes** | Plain-text ownership description length | `<= 1,000` characters | Stored cleanly as plain text alongside building metadata. |
| **Service Request Lead Time** | Earliest requested inspection start date | Configurable `0–365` calendar days (default `20`, Vietnam time) | Admin-configurable internal preparation policy under Operations Settings. |
| **Contract Deposit Rate** | Non-refundable upfront deposit before dispatch | Configurable `0.00%–100.00%` (default `30.00%`) of contracted VND total | Snapshot per accepted request and allocated across recurring occurrences. |
| **Recurring Schedule Bounds** | Monthly interval and occurrence count | Interval `1–120` months; `2–100` occurrences (month-end clamped) | Prevents single-visit recurring plans or out-of-range series. |
| **Contextual Chat Limits** | Message text and attachment payload | Body `<= 4,000` chars; `<= 5` files (`PNG`, `JPG`, `WEBP`, `PDF`, or `DOCX`), `<= 10 MiB` per file, `<= 20 MiB` total | Enforced identically across Order, Partner, and Inspection Chat. |
| **Assignment Timeout** | Partner acceptance deadline | Configurable `1–720` hours (default `24` hours) | Auto-cancels unaccepted dispatches on `Scheduled` inspections and notifies Manager. |
| **Mission Flight Permit** | File size, formats, and optional max altitude | `<= 25 MB` (`PDF`, `PNG`, `JPG`, or `WEBP`); optional altitude `1–2,000 m` | Effective immediately on self-attested validation; no restricted-zone ceiling cap; Manager and Admin read-only. |
| **Field Safety Checklists** | Mandatory pre-flight and post-flight checks | `8` pre-flight checks + safety note; `4` post-flight checks | Required before starting and completing any field session. |
| **Offline Flight Log Import** | Supported telemetry file size and formats | `<= 15 MB` (`SRT`, `CSV`, `KML`, `GPX`) | Missing sensor columns stay `unavailable` without fabrication. |
| **Photo & Video Evidence** | Upload sizes, resizing, and media tickets | Photos `<= 10 MB` (`1,920 px` default max edge, `480 px` thumb); Video `<= 2 GiB` in `10 MiB` chunks (`1080p` transcode); `5-minute` signed playback ticket | Supports category tagging, resumable chunked upload, and duplicate filename numbering. |
| **AI Detection & Retrieval** | Auto-confirm threshold and reference caps | Default `70%` confidence threshold; up to `3` refs per finding, `4` per summary, `6` anonymized benchmark cases | Strictly advisory; manual findings never invent AI confidence scores. |
| **Compliance Expiry Alerts** | Pilot licence and drone registration notices | Deduplicated reminders at `30`, `7`, `1`, and `0` days before expiry | Delivered via in-app alerts and best-effort bilingual email. |
| **Inspector Rating Window** | Score scale and post-submission edit window | Scale `1–5` across Admin-configured criteria; editable within `7` days | Available once `Completed`; at most one rating each from Customer and Manager. |
| **Invoice Due & Platform Fee** | Payment due window and commission rate | Due window default `15` days post-acceptance; platform commission `15%` | Single overdue reminder after due date; never revokes published report access. |
| **Re-inspection Verdict Validity** | `Resolved` validity window and warning lead | Valid `90` days from verification (`14`-day early warning on Web and Mobile) | Blocks report authoring, submission, or publication once expired. |

---

### 3.2 `FE-01` — Account Authentication, OTP & 4-Role Access Control

- **Function trigger**: A prospective Customer registers a Customer account and its first building, a user signs in by password, email one-time code, or Customer mobile Google sign-in, updates profile information, resets password, or ends an active session, or Admin manages platform accounts.
- **Actors**: All Roles (Admin, Manager, Customer, Inspector); prospective Customer; automated identity service.
- **Function description**: Authenticate users securely across web and mobile portals, maintain active session controls and lockout protection, and enforce strict four-role access and scope separation across every role workspace and service action.
- **Screen layout (mock-up)**: Public landing, customer registration, credential and email OTP sign-in, password reset, Admin platform accounts console, and Account settings (`Profile`, `Security`, and `Notification` tabs). See Figure 3.4 and Figure 3.6.
- **Requirements**:
  - **Create an account** in the landing page's Partner Inspector section opens the same Customer sign-up screen as the main landing page's **Sign up** link.
  - Recognized human login roles are Admin, Manager, Customer, and Inspector. Every user holds exactly one role.
  - Password sign-in locks an account for fifteen minutes after five consecutive failed attempts; sign-in and one-time-code actions enforce request rate limiting.
  - Consolidated OTP challenges (registration, sign-in, password reset) expire after their window, enforce attempt caps, and reject reuse after consumption; Web registration delivers OTP via email only.
  - Customer mobile retains Google sign-in support, whereas Web sign-in and registration forms present standard email, password, and Email OTP flows only.
  - Authenticated users may update their own full name and phone number in Account Settings; email and role remain read-only. Security-sensitive changes (password change, deactivation, role update) revoke active sessions while retaining attributable history.
  - Customer access is restricted to its own buildings and records, Inspector to its own assigned occurrences and owned drones, Manager to claimed requests and operational oversight, and Admin to platform governance (without bypassing separation of duties or issuing quotes or reports). Denied sections present no routes or actions in web or mobile interfaces.
- **Normal cases**: Authorized users sign in with password and OTP, land on their single role portal, manage profile, password, and active sessions cleanly, and cannot reach unauthorized portal paths.
- **Abnormal cases**: Repeated invalid credentials trigger temporary lockout; excessive request bursts are throttled; replayed sessions or consumed OTP codes are refused; cross-role or cross-customer access attempts are blocked.

---

### 3.3 `FE-02` — Partner Inspector Application & Qualification Management

- **Function trigger**: A prospective partner Inspector submits a public application, or Manager reviews it, records the signed partner contract, or updates qualification records (Admin retains read-only visibility).
- **Actors**: Public applicant, Manager, Inspector, Admin (read-only view).
- **Function description**: Admit qualified partner drone pilots through a platform-reviewed self-service application (requiring identity verification and pilot licence credentials prior to account approval) and maintain pilot licence classes, expiry dates, scans, signed partner contracts, and flight logs.
- **Screen layout (mock-up)**: Multi-step public Inspector application form, Onboarding Reviews queue (`Inspector Applications` tab), Partner Inspectors roster, Admin UAV Licence Classes screen, and Inspector profile security and qualification panel. The application keeps the illustration visible as the form scrolls on desktop and presents the form in a single column on mobile. See Figure 3.5 and Figure 3.8.
- **Requirements**:
  - Public application collects identity, contact details, mandatory front and back citizen ID (CCCD) images (`PNG`, `JPEG`, or `WEBP` up to `10 MB` with automatic field pre-fill assistance stored in private document storage), Email OTP verification, pilot-licence number, recognized licence class, future expiry date, and a verified licence scan stored in private document storage.
  - The web application requires a licence expiry date after today before sending the email OTP. Submission requires a future expiry even when the application is sent directly.
  - Each uploaded identity photo displays its saved status. Scanning can fill the citizen ID number and an empty full name field. The applicant enters the residential address or operating area manually. If scanning yields no details to fill, the form prompts the applicant to enter them manually.
  - Submission creates no login account immediately. Only an attributable approval decision by Manager provisions an active Inspector account and qualification profile together while carrying both citizen ID images onto the approved Inspector profile; rejection requires a written reason, notifies the applicant, and deletes the rejected licence and citizen ID scans, while Admin has read-only oversight visibility (Manager, Admin, and the owning Inspector may view the active Inspector's stored ID scans).
  - The review dialog offers approval and rejection to the Manager while an application is pending review. Selecting **Reject** opens the required **Rejection reason** field. The Manager can cancel or enter a reason and select **Confirm rejection**. The dialog shows the approval status for approved applications.
  - Applicant emails must be unique across existing accounts and open pending applications.
  - Drone ownership is not a precondition of partner admission. After admission, Manager records the offline signed partner contract scan against the approved application, and Inspector or Manager may renew licence details while Manager records flight history logs.
  - A scheduled licence-expiry sweep checks active Inspector licences and flags lapsed credentials, sending duplicate-free alerts and blocking dispatch readiness until renewed.
- **Normal cases**: A prospective Inspector captures or uploads both front and back CCCD images plus licence details and scan; Manager inspects both CCCD photos and the licence scan, approves the application (provisioning the account and retaining scans on the Inspector profile), and records the signed partner contract.
- **Abnormal cases**: Missing front or back CCCD photo, non-image CCCD upload (`PDF` rejected as unsupported file type), duplicate email, missing or corrupt licence scan, expired licence at application time, unrecognized licence class, rejection without reason, or non-Manager approval or contract-upload attempt (including Admin) is rejected.

---

### 3.4 `FE-03` — Inspector-Owned Drone Registration & Fleet Management

- **Function trigger**: An approved Inspector submits, renews, maintains, or retires an owned drone, or Admin configures required drone documents and capability checklists, or Manager reviews a pending drone application (Admin retains read-only queue visibility).
- **Actors**: Inspector, Manager, Admin (configuration and read-only view).
- **Function description**: Maintain administrator-configurable drone compliance rules and allow partner Inspectors to register owned drones with photographs, outdoor capabilities, and required documents for Manager review prior to mission dispatch.
- **Screen layout (mock-up)**: Inspector `My drones` fleet inventory and registration modal, Onboarding Reviews `Drone Registrations` tab, and Admin Flight & Drone Configuration (`Required Documents` and feature checklist tabs). See Figure 3.7.
- **Requirements**:
  - Admin maintains required and optional drone compliance documents (registration and ownership documents active and required by default; technical inspection document configurable) and configurable drone capability and safety checklist items.
  - Inspector submissions require identifying serial, model, and manufacturer data, at least one real aircraft photograph, outdoor flight capabilities (wind resistance, optical zoom, thermal or RTK), selected safety checklist items, and all required supporting documents.
  - The web registration form requires a registration expiry date after today for new and resubmitted applications. The rule applies to manually entered and automatically extracted dates.
  - Aircraft weight categories follow Decree 288/2025/ND-CP Article 4; airframes at `>= 2.0 kg` require the assigned Inspector to hold a recognized Class B pilot licence (Article 27), whereas Class A covers known airframes `< 2.0 kg`. Unknown weight or unknown licence class fails eligibility.
  - Duplicate serial numbers belonging to another owner or submitting a second pending update while one is already pending review are rejected.
  - Inspectors may renew active drone registrations or switch owned drone serviceability between Active, In Maintenance, and Retired (reactivating a retired aircraft cleanly when returning it to service, while Admin-suspended drones remain locked and retired drones must be reactivated before submitting a renewal application). Only active, approved, non-expired drones owned by the assigned Inspector are selectable at dispatch.
- **Normal cases**: Admin configures required documents; Inspector registers a supported aircraft with real photos and required files; Manager approves the drone, enabling assignment.
- **Abnormal cases**: Missing photo or required document, duplicate external serial, Class A pilot paired with heavy drone, expired registration, retired or suspended serviceability, or non-Manager approval or rejection attempt (including Admin) blocks progression.

---

### 3.5 `FE-04` — Interactive Location Map & No-Fly Zone Airspace Screening

- **Function trigger**: A Customer pins an initial building location during account registration or adds or edits a building, or any authorized user evaluates coordinates and altitude against Vietnam airspace zones.
- **Actors**: Public applicant, Customer, Admin, Manager, Inspector, System.
- **Function description**: Screen building and mission coordinates against platform-configured prohibited (`No-Fly Zone`), restricted (`Restricted Zone`), and clear (`Clear Zone`) airspace regions using interactive maps on Web and Mobile alongside platform distance checks.
- **Screen layout (mock-up)**: Interactive coordinate picker modal on the Web portal, customer registration step-2 map preview, and mobile airspace advisory summary card. See Figure 3.4 and Figure 3.10.
- **Requirements**:
  - Airspace evaluation validates latitude (`[-90, 90]`) and longitude (`[-180, 180]`), measures proximity against active airspace polygons, and classifies locations into Clear Zone, Restricted Zone, or No-Fly Zone.
  - Coordinates falling inside a No-Fly Zone block self-service Customer registration and building creation.
  - Coordinates in a Restricted Zone attach advisory warning `MSG28` (naming the zone, authority, altitude ceiling, and `cambay.mod.gov.vn`) while permitting immediate registration and building creation or update.
  - Every UI surface explicitly states that airspace screening is an internal advisory check and does not grant statutory or military aviation clearance (`MSG27`, `MSG28`).
- **Normal cases**: User selects coordinates on the interactive map, inspects live zone classification and buffers, and proceeds when outside prohibited airspace.
- **Abnormal cases**: Out-of-bounds coordinates fail validation; prohibited zone coordinates fail closed and never create an active building.

---

### 3.6 `FE-05` — Financial History & Revenue and Payment Ledger

- **Function trigger**: An authenticated Customer, Inspector, or Manager opens their role-scoped financial history view or inspects per-occurrence invoice, payment, and payout summaries.
- **Actors**: Customer, Inspector, Manager.
- **Function description**: Provide each non-admin operational role with a dedicated, permission-scoped financial ledger tracking Customer deposits, settlements, and downloadable receipts, Inspector mission earnings and net payouts, and Platform Manager revenue, earned commissions, payouts, and refund adjustments.
- **Screen layout (mock-up)**: Dedicated role-scoped Financial History ledger pages and occurrence financial detail panels across Customer, Inspector, and Manager portals.
- **Requirements**:
  - Customer **Payment history** lists only occurrences belonging to the signed-in Customer account, displaying agreed VND totals, confirmed upfront contract deposits (`Sepay VietQR`, `VNPay`, or waived `0%`) in `Contract deposits (upfront)` alongside `Flight settlements`, payment due dates and statuses, gateway transaction references, and inline PDF deposit and settlement receipt preview and download actions, while hiding internal partner payout and receivable figures.
  - Inspector **Payment history** lists only occurrences assigned to the signed-in Inspector, displaying receiving VietQR bank account details, mission gross fee, platform commission (`15%`), hold status, net disbursed payout amount, and transfer reference.
  - Manager **Revenue & payments** aggregates platform collected cash, earned commission revenue, and total net payout, with search, **Type** filter across `All types`, `Contract deposits (30%)`, and `Remaining settlements`, status filter, method filter, and sort controls across managed occurrences.
  - The Manager dashboard's **Monthly revenue** card and the Admin dashboard's **Platform volume** card show full amounts in Vietnamese đồng using the selected language's number separators.
  - Unauthenticated users or callers attempting to read another Customer's or unassigned occurrence's financial record are refused.
- **Normal cases**: Customer audits deposits, flight settlements, and PDF receipts, Inspector verifies net earnings and payout status, and Manager filters transactions by payment type and reconciles collected cash and commission totals.
- **Abnormal cases**: Cross-role or cross-customer ledger queries (such as a Customer opening Manager revenue totals or an Inspector inspecting a colleague's occurrence) are rejected.

---

### 3.7 `FE-06` — Building Asset Registry & Reference Documents

- **Function trigger**: Admin maintains the six building categories. Customer creates, updates, uploads reference documents for, or retires a building. Manager or Admin views authorized building records.
- **Actors**: Customer, Admin, Manager.
- **Function description**: Maintain the building-only asset inventory, structural specifications, plain-text ownership metadata, and duplicate-free engineering reference documents under the airspace gate.
- **Screen layout (mock-up)**: Customer `Assets` register and detail view, New or Edit Building modal, Admin `Asset Catalog` and category dialog, and Admin and Manager building directories. See Figure 3.10.
- **Requirements**:
  - Supported asset categories are restricted exclusively to the six platform-managed **building categories**. Non-building infrastructure categories cannot be registered (`MSG23`). Updating a category does not mutate existing building records retroactively.
  - Building ownership details are stored as dedicated plain text (up to `1,000` characters) alongside structural specifications so users can enter readable ownership notes directly without special formatting.
  - Asset creation validates a unique building code for the owning Customer and enforces the No-Fly Zone gate. Category checkpoint templates, read-only building default seeding, and per-request checkpoints are governed separately under service requests (`FE-08`).
  - Reference documents compute cryptographic file checksums, reject empty or duplicate-checksum files for the same building, store files in private storage, and allow download exclusively after ownership and role authorization checks.
  - Retiring an active building preserves all historical inspections while blocking new service requests.
- **Normal cases**: Customer creates an active building with plain-text ownership details, uploads unique PDF or PNG CAD blueprints, views category and building details in Web and Mobile, and later retires the building.
- **Abnormal cases**: Duplicate building code, duplicate file checksum, empty file, prohibited coordinates, another Customer's document read, or service request on a retired building is rejected.

---

### 3.8 `FE-07` — Restricted Airspace Advisory Warning & Immediate Onboarding

- **Function trigger**: A prospective Customer registers an account with an initial building in a restricted airspace zone, a Customer creates or edits a building or service request in a restricted zone, or Manager or Inspector views building and inspection airspace advisories.
- **Actors**: Prospective Customer, Customer, Manager, Inspector, System.
- **Function description**: Surface amber `MSG28` advisory warnings (zone name, governing authority, ceiling altitude `<= X m AGL`, and `https://cambay.mod.gov.vn` reference) whenever building coordinates lie in restricted airspace, activating verified Customer accounts directly while enforcing the hard No-Fly Zone gate and Inspector mission flight-permit gate.
- **Screen layout (mock-up)**: Coordinate picker and Customer registration map amber `Alert` banner (`MSG28`), post-registration notice on Sign-In (Web & Mobile), Service Request inline alert, and Building and Overview `Restricted airspace · <= Xm AGL` badge.
- **Requirements**:
  - Customer registration whose initial building coordinates fall in restricted (or unclassified) airspace after valid OTP activates the Customer account and initial building immediately while returning the airspace classification and advisory notice (`MSG28`) instead of holding the account for pre-approval.
  - Coordinates falling inside a No-Fly Zone fail closed and prevent registration, building creation, and building updates.
  - Airspace screening serves uniformly as an immediate warning-only advisory check on Restricted Zones and a hard block on No-Fly Zones across all portals and mobile.
- **Normal cases**: Customer pins restricted-zone coordinates, sees the amber `MSG28` permit-requirement banner, activates the account and building immediately after OTP verification, sees the amber reminder when creating a Service Request, and Inspector and Manager view the restricted-airspace badge prior to mission permit upload.
- **Abnormal cases**: Pinning No-Fly Zone coordinates disables submission in the interface and rejects creation on the server; malformed or out-of-range coordinates fail validation.

---

### 3.9 `FE-08` — Service Requests, Inspection Checkpoints & VND Quotations

- **Function trigger**: Admin configures default inspection checkpoints for building categories. Customer creates a one-time or recurring request for an active building; an active Manager claims it (or Admin assigns or reassigns Manager ownership); and the Manager configures per-request checkpoints and issues or updates a VND quotation.
- **Actors**: Customer, Manager, Admin (category checkpoint catalog and assignment oversight only).
- **Function description**: Govern category-seeded and per-request inspection checkpoints alongside one-time and monthly recurring inspection demand with deterministic scheduling bounds, single-Manager request ownership, and active VND quotation negotiation.
- **Screen layout (mock-up)**: Admin `Asset Catalog` category-checkpoint editor, compact 4-column desktop request list (`Request & Asset`, `Schedule`, `Stage`, `Action`) with service-type chip, compact time range (`08:00 – 17:00`), occurrence count summary, role-scoped non-collapsible Request Summary card with clickable `Asset`, `Checkpoints`, `Customer`, and `Inspector` read-only modals, immediate detail opening after Manager claim, quote summary card, and streamlined Manager `Request review` and quote workspace embedding a compact single-row **Inspection Checkpoints** summary and popup configurator. See Figure 3.9.
- **Requirements**:
  - Admin configures standard inspection checkpoint templates per building category in the Asset Catalog; updating a category template applies to future buildings without retroactively mutating existing buildings' seeded checkpoints.
  - When a new building is created, the system seeds default inspection checkpoints from its chosen category. Customer building screens on web and mobile omit checkpoint management, while authorized staff view the seeded building checkpoints read-only in web building detail and configure any request-specific adjustments per service request inside `Request review`.
  - Customer creates requests by selecting the target date(s) within the standard `08:00 – 17:00` operational window. One-time requests specify a single date; recurring requests specify `1–120` month intervals and either **`Fixed count`** (`2–100` occurrences) or **`On an end date`** (where the UI date picker enforces a minimum end date yielding at least `2` occurrences, up to `100`). Auto-generated titles use concise readable patterns (such as `<Building> · Monthly inspection`).
  - First requested inspection date must meet the Admin-configured minimum scheduling lead time (`0–365` calendar days, default `20`) in Vietnam business time (`Asia/Ho_Chi_Minh`). Admin configures this value under Platform Settings (*Operations & Dispatch*); Web and Mobile clients read the active lead-time setting automatically before request submission.
  - While an `Open` request is unclaimed, active Managers see it in the request queue; once a Manager claims it atomically, the request opens immediately in that Manager's commercial workspace and disappears from other Managers' queues on refresh, while any stale or concurrent claim attempt fails cleanly (`MSG31`). Only the assigned Manager may view negotiation details or quote or dispatch; Admin sees an assignment oversight registry to assign, reassign, or unassign Managers with audit logging and never quotes or negotiates.
  - The assigned Manager may cancel an open or quoted request that cannot proceed (updating the request status in the outer list to `Cancelled` and unlocking the building immediately). An accepted request cannot be cancelled through this action.
  - The assigned Manager configures per-request **Inspection Checkpoints** inside the `Request review` popup before any occurrence is dispatched (alongside or prior to saving the quotation). Existing building checkpoints act as selectable suggestions alongside Admin-configured building-category templates and custom items. Once any occurrence is dispatched, or the request becomes assigned or cancelled, checkpoint edits are locked.
  - Manager maintains a single active VND quotation per request using explicit start and end date-time schedule inputs. The first quoted occurrence may be on or after the Customer-requested start date but never earlier. A one-time quote may move to a later date; an end-date recurring quote keeps the Customer-selected end date and must retain `2–100` occurrences; a count-based recurring term shifts with the new first date. Any date change requires a revised quote and explicit Customer acceptance. The quote deliberately does not select a partner Inspector or drone; partner eligibility is evaluated for the concrete occurrence during dispatch.
  - Fixed role-scoped Request Summary cards display clean read-only context: Manager sees clickable `Customer` (read-only contact modal), `Inspector` (`Unassigned`, `Pending acceptance`, `Pending reassignment`, or accepted Inspector summary opening a read-only modal—or selector menu when `> 1`), clickable `Checkpoints` modal, `Requested window`, and clickable `Asset` modal; Customer sees read-only `Service manager`, `Location`, clickable `Checkpoints` modal, `Requested window`, and clickable `Asset` modal showing asset specs including `Structure height` and `Footprint area`.
  - The Manager's Inspector summary shows the displayed Inspector's profile photo when available and the Inspector's initial otherwise.
- **Normal cases**: Customer creates a recurring request; Manager claims it, configures per-request checkpoints from building suggestions, category templates, or custom entries via the `Request review` popup, saves a VND quote with start and end date-times (moving the first inspection later when required), and Customer reviews and accepts the revised terms while inspecting compact Asset and Checkpoints popups in Overview.
- **Abnormal cases**: Start date inside the configured lead time (default `20` days), multi-day range on a one-time request, fewer than 2 or more than 100 recurring occurrences, a quote earlier than the Customer-requested date, an end-date recurring revision that leaves fewer than two occurrences, checkpoint mutation by an unassigned Manager or after dispatch starts, concurrent Manager claim (`MSG31`), or Admin commercial mutation attempt is refused. An expired partner credential at dispatch of a planned occurrence is rejected.

---

### 3.10 `FE-09` — Offline Signed Contract & Occurrence Dispatch Scheduling

- **Function trigger**: A Customer accepts the active VND quotation, Manager uploads the executed offline paper contract scan, and Manager dispatches eligible Inspector and drone pairs to materialized occurrences (or recovers an aborted field session).
- **Actors**: Customer, Manager, Inspector, Automated System.
- **Function description**: Lock accepted commercial terms into an immutable snapshot, materialize recurring inspection occurrences, record offline signed paper contracts, collect non-refundable online contract deposits via Sepay VietQR or VNPay with downloadable official PDF deposit receipt proof, and dispatch qualified Inspectors and owned drones without cross-customer double-booking.
- **Screen layout (mock-up)**: Quote acceptance action with configured contract deposit preview, four-stage Contract Lifecycle Stepper, Signed Paper Contract card, Contract Deposit card (`View receipt` and `Download` PDF actions, Sepay VietQR or VNPay checkout, pending order cancellation, and transaction summary), Step 4 Customer crew-dispatch tracking guidance with direct `Messages` action, Partner Candidate selection panel (search by Inspector name, drone model, or serial number; `Filters` for `Eligibility`, `Altitude` covering `Any altitude`, `Meets structure height`, or `Minimum ceiling` in metres, `Capability`, `Rating`, and `Sort by` for `Default order` or `Highest rated first`; unavailable-pair disclosure; and detail modal covering `Eligibility checks`, `Capability fit`, `Declines`, and `Aborts`), `Apply this team to the remaining` bulk modal, `Assign another team` decline-recovery action, and Manager abort recovery dialog (`Reschedule`, `Reassign`, `Cancel`).
- **Requirements**:
  - Before acceptance, the Customer web quote review displays a deposit preview based on the current Admin setting. At 0%, it explains that the deposit is waived. If the setting cannot be displayed, the screen states that the rate will be confirmed on acceptance.
  - Quotation acceptance verifies the latest quote version, stores an immutable snapshot of agreed terms plus the currently active Admin-configured contract deposit rate (`0.00%–100.00%`, default `30.00%`), computes the single contract deposit on the contracted total (full quote total for one-time or per-occurrence price multiplied by total occurrences for recurring), and creates each inspection occurrence from the accepted first date using month-end date clamping (`Jan 31` to `Feb 28` or `29`, then `Mar 31`). A revised first date is only effective after the Customer accepts the updated quote. Partner Inspector and drone eligibility is evaluated at dispatch, not frozen into the quote.
  - Manager uploads the offline signed agreement (`PDF`, `DOCX`, `JPEG`, or `PNG`) to private storage, moving the request to `Contract Signed`; before any occurrence is dispatched, the assigned Manager may replace that uploaded contract scan cleanly (purging the prior file best-effort), while replacement locks once dispatch starts. Dispatch remains blocked until the non-refundable online contract deposit reaches `Paid`.
  - Contract deposits settle strictly online (`Sepay VietQR` or `VNPay`, or automatically `Paid` as waived when set to `0%`), initiated by the owning Customer or assigned Manager and confirmed automatically upon gateway verification, unlocking Step 4 immediately once settled. Settling the deposit allocates its share cleanly across all active occurrences (with any rounding remainder absorbed by the final flight). All deposits are non-refundable, including if an occurrence or contracted request is later cancelled. For every settled deposit, owning Customer, assigned Manager, and read-only Admin can preview an official PDF deposit receipt inline (`View receipt`) or download it from Step 3, Customer and Manager Financial History, and Mobile, displaying the contract total, deposit percentage and amount, payment method, gateway reference, order code, and confirmed timestamp; meanwhile Customer Step 4 (`Preparing schedule` and `Assigned`) shows contextual crew-scheduling guidance with a direct `Messages` action.
  - Before dispatching any occurrence, the system verifies active Inspector status, valid pilot licence matching the drone's Decree 288 weight class, active owned approved drone with current registration, and zero cross-customer schedule conflicts. Dispatch propagates the request-configured inspection checkpoints onto the created inspection occurrence for flight documentation and report compilation, falling back to the building's default checkpoints only when the request has no custom selection.
  - Recurring engagements support bulk assignment (`Apply this team to the remaining`), validating each remaining unassigned occurrence independently and reporting skipped conflicts cleanly.
  - The assigned Manager may cancel an individual occurrence after contract signing, subject to the inspection and settlement states. Cancelling all remaining occurrences transitions the contracted request to `Cancelled` (making the building eligible for a new request); cancelling every remaining unassigned occurrence while at least one assigned occurrence remains promotes the request from `Contract Signed` to `Assigned`.
  - When the Inspector declines during `Pending Acceptance`, escalates via `Need help?`, or withdraws before field work, the inspection remains `Scheduled` (or `Field Completed` after reassignment prior to resuming field work) with the assignment marked declined and flagged as requiring Manager reassignment. The assigned Manager can reassign the crew or cancel the occurrence with a reason. Cancellation cancels the occurrence, clears the reassignment flag, and preserves both the Inspector's withdrawal reason and the Manager's cancellation reason.
  - Reassignment of an accepted occurrence returns it to pending Inspector acceptance. When an inspection is in `Field Completed` (for example after completing Flight 1 and aborting Flight 2), Manager may still reschedule, reassign, or cancel (preserving completed flight history) provided no field session is open, no report is `Submitted`, `Approved`, or `Published`, and the occurrence is neither accepted nor paid; newly reassigned Inspectors confirm `Accept mission` or `Decline mission` from `Field Completed` before resuming field work. Once a report is submitted or published, dispatch recovery and cancellation are blocked.
- **Normal cases**: Customer accepts quote, occurrences materialize, Manager uploads signed paper contract and dispatches eligible crew (single or bulk) cleanly, and occurrences enter `Scheduled` (`Pending Acceptance`).
- **Abnormal cases**: Dispatch before signed contract upload, conflicting Inspector or drone schedule for another Customer, expired credentials at occurrence start, unowned drone, or attempting dispatch recovery while a session is open or after report submission or settlement is rejected.

---

### 3.11 `FE-10` — Messaging (Order Chat, Partner Chat & Inspection Chat)

- **Function trigger**: Customer and assigned Manager exchange pre-contract commercial messages on a request; Customer and assigned Inspector exchange per-inspection site-access messages on a dispatched occurrence; or the assigned Manager and an assigned or active Partner Inspector coordinate execution details in a private per-request **Partner Chat**.
- **Actors**: Customer, Manager, Inspector.
- **Function description**: Provide strictly isolated contextual chat channels — commercial **Order Chat** (Customer ↔ assigned Manager), operational **Inspection Chat** (Customer ↔ assigned Inspector), and partner coordination **Partner Chat** (assigned Manager ↔ assigned Inspector per service request) — with verified attachment validation and read receipts.
- **Screen layout (mock-up)**: Unified Customer `Messages` inbox switching between `Service requests` (Order Chat) and `Inspector` (Inspection Chat) tabs; Manager `Messages` inbox switching between `Customers` (Order Chat) and `Inspectors` (Partner Chat) tabs plus a Step 4 Dispatch `Messages` entry; Inspector `Messages` inbox switching between `Customers` (Inspection Chat) and `Managers` (Partner Chat) tabs; and Customer Mobile chat screens.
- **Requirements**:
  - **Order Chat** exclusively connects the owning Customer and the single assigned Manager on that service request.
  - **Inspection Chat** exclusively connects the owning Customer and the assigned Inspector on that inspection occurrence, remaining completely isolated from commercial pricing and explicitly inaccessible to Admin and Manager.
  - **Partner Chat** exclusively connects the request's assigned Manager and an Inspector linked to an occurrence on that service request (or currently dispatched to that Customer), remaining completely inaccessible to Customer, Admin, uninvolved Managers, and uninvolved Inspectors.
  - All three channels enforce a message body limit (`<= 4,000` characters, optional only when attachments exist) and up to `5` verified attachments (`PNG`, `JPG`, `WEBP`, `PDF`, or `DOCX`, `10 MiB` per file and `20 MiB` total per message) stored privately with integrity checksums and file-type validation (`MSG34`).
  - Admin and uninvolved Managers, Inspectors, or other Customers are refused read, write, and attachment download access. Chat messages never alter quotation terms.
- **Normal cases**: Customer negotiates quote terms with Manager in Order Chat; Manager coordinates dispatch logistics with the assigned Inspector in Partner Chat; Inspector coordinates rooftop access with Customer in Inspection Chat on Web or Mobile.
- **Abnormal cases**: Oversized or disallowed attachment types (`MSG34`), blank text with zero files (`MSG02`), Customer or Admin attempting to read or post in Partner Chat, Manager attempting to read Inspection Chat, or another Customer's download request fails closed.

---

### 3.12 `FE-11` — Assignment Acceptance Timeout & Escalation Handling

- **Function trigger**: A dispatched inspection remains awaiting partner acceptance longer than the administrator-configured acceptance window without an Inspector response, or Admin updates the timeout setting.
- **Actors**: Admin, Manager, Inspector, System.
- **Function description**: Enforce a bounded response deadline for partner inspection assignments so unaccepted missions automatically release crew schedules and escalate back to the owning Manager.
- **Screen layout (mock-up)**: Admin Operations Settings (`1–720` hours, default `24`h), Inspector assignment accept and decline actions, workspace `Need help?` Manager escalation, Manager contracts and inspections warning badges, and escalation deep-link notifications.
- **Requirements**:
  - Admin configures the assignment acceptance deadline (`1–720` hours, default `24` hours) in Operations Settings. Non-administrators cannot change this setting.
  - When a `Scheduled` dispatch in `Pending Acceptance` exceeds the configured timeout window from its assignment timestamp, the scheduled timeout monitor atomically cancels the unaccepted inspection, clears the crew reservation, returns the occurrence to `Pending Assignment` (reopening an assigned parent request so a new crew can be chosen), and records which Inspector timed out and when. (`Field Completed` inspections preserve Flight 1 history and wait for explicit Manager action rather than auto-cancelling.)
  - Duplicate-free timeout escalation notifications alert both the owning Manager (linking straight to the request detail for reassignment) and the timed-out Inspector, plus an audit entry.
  - While an inspection awaits confirmation (`Pending Acceptance`), the assigned Inspector selects **Accept mission** or **Decline mission** with a non-blank reason. After acceptance, Stage 1 manages flight-permit upload and routes crew or schedule requests to the owning Manager through workspace header **Need help?** Partner Chat escalation (while pre-field cancellation remains available when `Scheduled` or `Field Completed` after reassignment before new field work starts and is blocked once a field session has started).
  - A successful **Decline mission** releases reservations for the Inspector and drone immediately. A Manager can book either resource for another request in the same time window if it meets the usual eligibility and schedule checks. The original occurrence retains the decline reason and remains available for Manager reassignment or cancellation.
- **Normal cases**: Admin sets timeout policy; if an Inspector fails to respond within the window on a scheduled mission, the monitor cleanly unassigns the occurrence, notifies Manager and Inspector, and enables immediate crew re-dispatch; an accepted Inspector needing schedule help escalates via `Need help?` in Partner Chat.
- **Abnormal cases**: The system rejects timeouts below `1` or above `720` hours, refuses acceptance after timeout cancellation, refuses pre-field cancellation while a field session is open, and blocks cancellation once field work has started for the current assignment even after an abort.

---

### 3.13 `FE-12` — System Notifications & Alert Center

- **Function trigger**: Operational lifecycle events occur across contracts and finance (request created, Manager assigned, reassigned, or unassigned, quote issued, updated, or accepted, signed contract uploaded with upfront deposit reminder, online contract deposit settled notifying Customer, assigned Manager, and active Admins, report accepted, payout settled, refund or receivable updated), inspections and reports (assignment issued notifying both assigned Inspector and owning Customer, assignment accepted, declined, cancelled, timed out, rescheduled, or overdue, flight permit uploaded, field session completed or aborted, video processing ready or failed, report submitted, returned, withdrawn, approved, or published, clarification requested, Inspector rated), fleet and onboarding (drone submitted, approved, or rejected, 30-, 7-, 1-, and 0-day drone registration and pilot-licence expiry reminders, partner application updated, approved, or rejected), or account security (account status or role change, password change or reset, bulk session revocation), or a user opens Notifications or chat inboxes.
- **Actors**: All Login Roles (Admin, Manager, Customer, Inspector), System.
- **Function description**: Deliver reliable, deduplicated, role- and scope-isolated in-app notifications, bulk mark-all-as-read synchronization, localized unread counters across all three chat channels and in-app alerts, and critical email notices for onboarding, expiry, and security events.
- **Screen layout (mock-up)**: Top-bar Notification Bell unread badge and popover, localized Notifications inbox on Web and Customer Mobile, category badges, **Mark all as read** action (covering in-app alerts and all three chat channels), and role-appropriate deep links to the linked record.
- **Requirements**:
  - Lifecycle transitions emit transactional notifications asynchronously and deduplicate per intended recipient and event key so retried background jobs never generate duplicate alerts.
  - Critical bilingual (Vietnamese and English) in-app alerts cover all five operational pillars: contracts and finance, inspections, video, and reporting, drone and licence compliance, partner onboarding, and account security.
  - For critical milestones (partner application decisions, 30-, 7-, 1-, and 0-day drone registration and licence expiry reminders, and account security changes), the platform also dispatches best-effort bilingual email notifications when mail delivery is configured, without failing or rolling back core business transactions if mail delivery is unavailable.
  - Web and Mobile views render notification titles and bodies cleanly in the user's active locale (`vi` or `en`); marking all notifications as read updates unread state and timestamps consistently across devices.
  - The Notification Bell and Notifications view show unread counts and previews for the signed-in user's conversations in the active workspace. Customers see Order Chat and Inspection Chat. Managers see Order Chat and Partner Chat. Inspectors see Inspection Chat and Partner Chat. Administrators receive system alerts.
  - Selecting a chat notification opens the exact conversation and its tab, including when Messages is already open. Chat access follows role, Customer ownership, and assignment authorization.
- **Normal cases**: Domain transitions produce one bilingual notice per authorized recipient even on retry; critical milestones also send best-effort email alerts; Web and Mobile display the user's locale cleanly; selecting **Mark all as read** clears unread badges and deep links navigate directly within authorized scope.
- **Abnormal cases**: Replayed events or scheduled daily expiry scans never insert duplicate notifications; mail-server unavailability logs a warning without failing core workflow persistence; reading or marking another user's notifications or navigating to an unauthorized or external redirect target is refused.

---

### 3.14 `FE-13` — Flight Permit Upload & Inspector Self-Attestation Gate

- **Function trigger**: An assigned Inspector uploads or replaces the aviation flight permit in Workspace Stage 1; a drone change or an out-of-window reschedule invalidates the current permit and requires an inspector re-upload.
- **Actors**: Inspector (uploader and accountable self-attestor), Manager, Admin (read-only view and audit trail), System.
- **Function description**: Enforce documented mission flight-permit submission (`<= 25 MB`, verified file signature and integrity checksum, structured permit metadata). The assigned Inspector uploads the permit and is responsible for it; the upload becomes effective immediately once validation passes, with no Manager or Admin approval. A valid, effective permit gates the start of any on-site field session, and Manager and Admin access is limited to read-only viewing and the audit trail.
- **Screen layout (mock-up)**: Inspector Workspace Stage 1 has the permit upload and validation card (**Save flight permit**, **View permit document**, and **Replace permit**) plus workspace header **Need help?** escalation to the assigned Manager. Manager and Admin can read the permit and audit trail.
- **Requirements**:
  - Permit upload is restricted to the assigned Inspector while the inspection is `Scheduled`; the service verifies a non-empty file (`<= 25 MB`), valid file signature (`PDF`, `PNG`, `JPG`, or `WEBP`), integrity checksum, permit number, issuing authority, validity dates covering the planned mission schedule, optional maximum altitude when supplied (`1–2,000 m`), assigned drone serial number match, and active pilot licence plus drone registration. The Inspector's upload is the self-attestation that these details are accurate.
  - Maximum altitude remains optional (`1–2,000 m` when supplied) across both Clear Zones and Restricted Zones without enforcing a restricted-zone altitude ceiling cap on permit upload.
  - A permit that passes validation becomes effective immediately with no `Pending Review` state and no Manager or Admin approval or rejection action; airspace classification (including `Clear Zone`) never changes this rule.
  - Manager and Admin have read-only access to the permit and its audit trail only: they cannot approve, reject, or verify it. Permit actions remain attributable to the assigned Inspector.
  - Reassigning a different drone or rescheduling outside the permit's validity window invalidates the permit and requires the assigned Inspector to re-upload a valid permit (`MSG42`). Upload or replacement is locked once field work begins.
  - After mission acceptance, Stage 1 manages the mission permit while Inspectors needing reassignment or schedule adjustments notify the assigned Manager through **Need help?** Partner Chat escalation; pre-field cancellation preserves a written reason when invoked before field work, returns the occurrence for Manager reassignment or cancellation, and locks once field work begins.
  - After acceptance, the Inspector workspace header shows the **Restricted Zone** badge without its altitude suffix. Pre-acceptance guidance appears while the assignment is awaiting a response.
- **Normal cases**: Inspector uploads a valid permit PDF with matching drone serial and validity dates; the permit is effective immediately, unlocking Stage 2 Pre-flight and Session Start, and the upload is recorded in the audit trail; Manager and Admin can view it read-only.
- **Abnormal cases**: Corrupt, oversized, or mismatched file, missing metadata or altitude outside `1–2,000 m`, permit dates outside the mission window, drone serial mismatch, or replacement after field start is rejected; invalidating changes (a different drone or an out-of-window reschedule) require a fresh inspector re-upload; no permit approve, reject, or review action exists for any role.

---

### 3.15 `FE-14` — On-Site Field Session & Flight Telemetry

- **Function trigger**: Assigned Inspector completes pre-flight checklist and starts, completes, or aborts a field session, connects read-only `SmartDroneHub` flight telemetry, imports an offline log, submits a manual flight declaration, or users open Dashboards and Calendar.
- **Actors**: Inspector, Manager, Customer, Admin, `SmartDroneHub`.
- **Function description**: Execute accountable on-site field sessions gated by valid inspector-uploaded permits and safety checklists, capture read-only flight telemetry, traces, and mission MP4 video (or log and manual fallbacks without fabrication), handle aborts, and surface operational schedule and dashboard views.
- **Screen layout (mock-up)**: Pre-flight safety checklist tab, Flight Operation console (with live `SmartDroneHub` telemetry and gimbal status), Post-flight target building checkpoint verification, four-role Dashboards, and the Inspector Schedule Calendar.
- **Requirements**:
  - Session start verifies that the inspection is `Scheduled` or `Field Completed` (with no report submitted or published), a valid inspector-uploaded permit is in effect and covers the actual flight time, the assigned drone serial matches, pilot and drone credentials remain current, the detailed drone-agnostic pre-flight safety checklist (8 pre-flight checks) plus a non-blank safety note are completed, and no other session is already active.
  - Active sessions support recording multiple flights or sorties with telemetry linked per sortie, and while an inspection remains `Field Completed` prior to findings baseline confirmation, the assigned Inspector may open additional field sessions or days and inspect aggregated multi-day totals.
  - Active sessions may optionally connect to `SmartDroneHub` in strictly read-only telemetry mode (flight status, mode, GPS coordinates, altitude, speed, heading, battery, waypoint, and gimbal status; never sending flight actuation commands), saving the flight trace and synchronizing mission MP4 video.
  - Only the assigned Inspector may read live telemetry during an active session. The owning Customer can follow inspection progress and may read flight summaries and traces once the inspection report is published.
  - When live telemetry is absent, Inspectors may import `SRT`, `CSV`, `KML`, or `GPX` flight logs (`<= 15 MB`) preserving missing fields as unavailable without fabrication, or submit an accountable manual flight declaration (reason, duration, altitude, note) clearly badged separately from measured telemetry.
  - Completion records the detailed post-flight safety checklist (4 post-flight checks) and building checkpoints and moves the mission to `Field Completed`. Aborting requires a written reason, records a reliability event against the Inspector, preserves `Field Completed` when an earlier sortie finished (or reopens to `Scheduled`), and notifies Managers to reschedule, reassign, or cancel. Role-scoped Dashboards count only confirmed findings, and the Inspector Schedule Calendar shows `Month`, `Week`, and `Agenda` views with abort alerts.
- **Normal cases**: Inspector completes pre-flight checks, connects live telemetry via SmartDroneHub, flies mission, and completes post-flight items to reach `Field Completed`.
- **Abnormal cases**: Starting without a valid inspector-uploaded permit (`MSG37`, `MSG40`), expired permit or credentials, corrupt or position-less log import (`MSG45`), or missing safety or abort notes is rejected.

---

### 3.16 `FE-15` — Field Evidence Intake & Chunked Video Processing Pipeline

- **Function trigger**: Assigned Inspector selects an upload category, uploads photographs or large MP4 videos, reassigns a capture category, promotes video keyframes, or authorized users view thumbnails or stream playback via scoped tickets.
- **Actors**: Inspector, Manager, Customer, Admin, System.
- **Function description**: Handle reliable field photograph and large MP4 video intake organized by inspection category (`Upload category` or `Others (Uncategorized)`), with capture-metadata preservation, image normalization, resumable chunked uploads, background playback transcoding, duplicate filename auto-numbering, and secure time-limited media streaming.
- **Screen layout (mock-up)**: Inspector Workspace Stage 5 (`Field Evidence`) with `Upload category` selector (`Others (Uncategorized)` option), `Choose files` and `Upload` controls, underline category scope tabs, capture search and filters (`File type`, `Evidence status`), single active capture preview bar (`View on map`, `Move to category`, `Delete evidence`), and video player with keyframe capture dialog.
- **Requirements**:
  - Photographs (`<= 10 MB`) preserve available capture metadata (GPS, timestamp, orientation) before upright resizing to the configured target edge (`1,920 px` default, Admin-configurable) and generating a `480 px` thumbnail. Missing camera metadata is disclosed rather than fabricated.
  - Inspectors can choose an inspection category or `Others (Uncategorized)` during direct photo upload or resumable chunked upload, filter the evidence register by category scope tab, and reassign an active capture via `Move to category` while keeping linked findings intact.
  - Videos (`<= 2 GiB`) upload through resumable `10 MiB` chunks, retaining the raw upload safely until background conversion produces a web-playable `1080p` MP4 rendition and a `480 px` poster image (failed conversions remain retryable).
  - Duplicate filenames within the inspection auto-number cleanly (`name (1).ext`, `name (2).ext`) and notify the uploader (`MSG17`).
  - Extracted video keyframes (`<= 1280×720`) promote into standalone linked evidence items. Stored media streams only through short-lived (`5-minute`) signed media tickets bound strictly to one evidence record and authorized user scope, supporting seekable playback.
- **Normal cases**: Inspector selects a category, uploads crisp building photos and large MP4 inspection footage (resuming cleanly if network drops), adjusts capture categories cleanly, extracts keyframes, and authorized reviewers stream 1080p video smoothly.
- **Abnormal cases**: Oversized or corrupt image, unsupported file type, requesting playback before video processing finishes (`MSG43`), expired or tampered playback token, or cross-customer stream attempt fails closed.

---

### 3.17 `FE-16` — AI Defect Detection & Findings Confirmation

- **Function trigger**: Assigned Inspector triggers batch, single-image, or video-frame detection, filters candidates, edits, accepts, rejects, or adds manual findings, or confirms the findings baseline; or Admin configures AI threshold.
- **Actors**: Inspector, Admin, Automated Defect Detection Service, Optional Secondary Vision Fallback.
- **Function description**: Run automated building-defect detection across five structural defect classes (`crack`, `leakage`, `abscission`, `corrosion`, `bulge`) with optional secondary Vision fallback and require explicit Inspector human confirmation before findings become official.
- **Screen layout (mock-up)**: Stage 6 (`Defect Findings`) underline category scope tabs, unified `Search captures & findings` field, segmented status filter bar (`All active`, `Unconfirmed`, `Confirmed`, `Removed`), `Draft all notes` and `Analyze all images` actions, compact capture-grouped cards (`Move to category`, progressive `+ Location`, `Show detected regions`, finding rows), Admin `AI Settings` (`70%` default threshold), and Profile vision-fallback opt-out toggle.
- **Requirements**:
  - Automated detection runs the primary building-defect model; if the primary detector is unavailable or returns no detections and the acting user allows secondary fallback, a secondary external Vision model runs automatically. Users who opt out in Account Settings never invoke external Vision fallback.
  - Candidate findings start as unconfirmed advisory proposals unless the administrator-configured auto-confirm threshold (`70%` default) applies. Re-analyzing replaces only unreviewed pending suggestions while preserving already-confirmed findings.
  - Inspectors can add manual findings (with no invented AI confidence score) and draw or adjust normalized defect bounding boxes on imagery.
  - Inspectors can filter captures and findings across underline category tabs, `Search captures and findings`, segmented confirmation chips (`All active`, `Unconfirmed`, `Confirmed`, `Removed`), and optional advanced filters, expand per-capture location fields (`+ Location`) cleanly when needed, and move captures between inspection categories via `Move to category`.
  - Confirming the findings baseline requires zero unreviewed pending findings (or explicit zero-defect acknowledgement). Any subsequent edit to findings or evidence clears the confirmation lock until re-confirmed, and findings become read-only once a report is submitted or published.
- **Normal cases**: Inspector runs batch AI detection, filters `Unconfirmed` proposals, inspects boxes, adds any missed defect manually, and confirms the official findings baseline.
- **Abnormal cases**: Unauthorized caller running detection, confirming while unreviewed proposals remain (`MSG21`), editing findings while a report is under review, or complete detector outage still allows full manual finding entry.

---

### 3.18 `FE-17` — AI Case & Standard Retrieval, Note Drafting & Report Summary

- **Function trigger**: Inspector views finding references or clicks `Draft note with AI` or batch `Draft all notes`, or generates an inspection report's AI Executive Summary, or Customer opens Mobile inspection detail, or a report publishes.
- **Actors**: Inspector, Customer, Manager, Admin, Automated System (`DroneKnowledgeAI`, Advisory Narrative Service).
- **Function description**: Ground Inspector finding notes and report summaries in customer-isolated historical defect cases and seeded engineering standards (`TCVN 9343:2012`, `TCVN 9361:2012`, `EN 1504-9`, `ISO 12944-5`, `ASTM C1583`) using multilingual semantic similarity with automatic keyword-matching fallback.
- **Screen layout (mock-up)**: Finding-card `Draft note with AI` button and collapsed `References` disclosure, toolbar `Draft all notes (N)`, report `AI Executive Summary` with `Matched Cases & Standards` footer, and Customer Mobile collapsible matched-references strip.
- **Requirements**:
  - **Recommendations & Note Drafting**: Each finding displays up to three matched historical cases or engineering standards and lets the Inspector generate a localized bilingual draft note individually (`Draft note with AI`) or in batch (`Draft all notes`), indicating whether semantic similarity or keyword fallback was used. Drafted notes populate only the editable input field and never auto-save or auto-confirm findings.
  - **Customer Isolation**: Historical case matching restricts results strictly to the current Customer account plus anonymized benchmark cases (`6` benchmark cases with zero customer personal data), and always excludes the current inspection from matching itself.
  - **Indexing & Fallback**: Semantic similarity search indexes newly confirmed findings automatically when a report is published (including re-inspection resolution outcomes). If the semantic search service is unavailable, retrieval degrades cleanly to keyword-based matching without blocking workflows.
  - **Report Summary Grounding**: The inspection report summary retrieves up to four compact matched historical cases and engineering standard references for reader context, while Customer Mobile hides the strip cleanly when no references apply. Corrective-maintenance repair knowledge bases remain out of scope.
- **Normal cases**: Inspector drafts bilingual standard-grounded technical notes individually or in batch, reviews references, and generates an executive summary linked to matched cases and standards; Customer sees matched standards read-only on published deliverables.
- **Abnormal cases**: Cross-customer case exposure, self-matching within the current inspection, or temporary retrieval service unavailability (handled by automatic keyword fallback or `MSG19`) never blocks findings or reporting workflows.

---

### 3.19 `FE-18` — Inspection Report Compilation, Independent Review & Official Publication

- **Function trigger**: Assigned Inspector opens Report tab, prepares and submits a report version after findings confirmation, or an independent Manager approves, publishes, or returns a submitted version (Admin retains read-only visibility), or an authorized reader downloads the rendered PDF.
- **Actors**: Inspector, Manager, Customer, Admin (read-only view).
- **Function description**: Consistently compile versioned inspection reports from confirmed findings and field telemetry, enforce independent non-author Manager review (`Submitted`, `Returned`, `Approved`, `Published`, `Superseded`), publish immutable official versions, and generate A4 PDFs on demand without buffering video bytes.
- **Screen layout (mock-up)**: Stage 7 (`Report` authoring panel with single-shot advisory narrative draft and PDF preview), Manager `Reports` review queue, Manager Workspace `Review` screen (Approve, Return-with-Reason, and Publish; Admin sees read-only inspection without decision actions), and Customer `Reports` archive. See Figure 3.12.
- **Requirements**:
  - **Compilation & Submission**: Report sections compile consistently from a fixed numbered structure using only confirmed findings, evidence metadata, and field session data once the findings baseline is confirmed; opening the screen never submits automatically, and report generation never loads video files into memory. Authors may request a single advisory narrative draft clearly marked advisory before explicitly submitting the report for review.
  - **Independent Review & Publication**: Only a Manager who is not the report author independently approves and publishes the report directly or returns it with a mandatory written reason (reverting the inspection for revision); Admin holds read-only view access only and cannot review or publish. Prior published versions remain preserved in history as `Superseded`.
  - **Web Report Revision**: When returning a report, the Manager selects Review & Submit, Defect Findings, or Field Evidence and explains the requested change. The Inspector can read the reason and navigate to that step. Re-inspection findings or evidence revisions lead to Defect Verification. A changed summary creates a new version for review, while a historical returned version remains read-only.
  - **Customer Visibility & PDF**: Customers see only `Published` report versions (never `Submitted`, `Returned`, or un-published `Approved` drafts). Normalized evidence photographs and confirmed findings render on demand into cached A4 PDFs stored privately.
- **Normal cases**: Inspector prepares report `v1`, edits optional advisory summary, and submits; another Manager reviews side-by-side evidence and confirmed findings, approves it, and publishes `v1`. The Customer can download the official PDF before making the final payment.
- **Abnormal cases**: Submitting before findings confirmation (`MSG33`), author attempting self-review or self-publication, Admin or non-Manager attempting review or publication, returning without reason (`MSG15`), or Customer requesting an unpublished draft fails closed.

---

### 3.20 `FE-19` — Customer Report Acceptance & Clarification Workflow

- **Function trigger**: An owning Customer inspects a published inspection report version on Web or Mobile and chooses to accept the official deliverable or request clarification or revision before acceptance.
- **Actors**: Customer, Manager, Inspector.
- **Function description**: Record explicit Customer acceptance of a specific published report version to unlock billing settlement, and restrict pre-acceptance clarification requests strictly to the owning Customer account.
- **Screen layout (mock-up)**: Customer Web official report deliverable viewer and settlement card, Manager and Inspector acceptance badge, and Customer Mobile `Report` and `Settlement` tabs (`#1: Accept official report`).
- **Requirements**:
  - Accepting a report verifies that the referenced version is `Published`, records acceptance against that exact version, stamps the acceptance timestamp on the invoice, and transitions payment status to `Payment Due`.
  - Before acceptance, only the owning Customer may submit a pre-acceptance clarification request (Manager, Admin, Inspector, or another Customer cannot invoke clarification or acceptance). Acceptance cannot occur on unpublished versions or twice on an already-accepted occurrence.
  - Once an inspection reaches `Completed` with an assigned Inspector, the owning Customer (on Web or Customer Mobile) and Manager may each submit at most one Inspector rating scored `1–5` overall and across Admin-configured role criteria, editable within `7` days of creation. Aggregate rating summaries appear on Partner Candidate selection and Inspection detail while Customer views hide other Customers' comments, and submitting a rating notifies stakeholders.
- **Normal cases**: Owning Customer reviews published `v1` on Web or Mobile, optionally sends pre-acceptance clarification, clicks **Accept report** to move cleanly into settlement, and rates the Inspector after completion.
- **Abnormal cases**: Non-owning Customer, Manager, Admin, or Inspector invoking acceptance or clarification, accepting an unpublished or superseded version, or submitting clarification or rating edits outside the permitted window is rejected.

---

### 3.21 `FE-20` — Online Service Fee Payment (`Sepay` VietQR & `VNPay`)

- **Function trigger**: After report acceptance (`Payment Due`), Customer initiates `Sepay` VietQR or `VNPay` checkout, payment gateways send verified confirmation callbacks, or Manager confirms manual payment or clears an unpaid gateway order.
- **Actors**: Customer, Manager, `Sepay`, `VNPay`.
- **Function description**: Process VND inspection fee settlement through configuration-gated online payment gateways with verified callback authentication and safe fallback to authorized manual confirmation.
- **Screen layout (mock-up)**: Step 2 of Customer Settlement card on Web and Customer Inspection detail on Mobile (Sepay VietQR dialog with copyable transfer code or VNPay launch, displaying the calculated localized `Amount due`), Customer or Manager unpaid-order reset action, Manager manual wire confirmation, and Finance Settings gateway switches.
- **Requirements**:
  - Initiating online checkout is allowed only after report acceptance (`Payment Due`) and validates whole-VND payable totals. Online checkout supports Sepay VietQR and VNPay across Web and Customer Mobile: Sepay generates a VietQR payment code carrying the occurrence transfer code and authenticates incoming bank-transfer notifications, checking the receiving account number, rejecting mismatched transfer amounts, and persisting every processed notification without duplicate settlement; Web and Mobile clients display the QR and bank details, refresh status automatically, and close cleanly once `Paid`. VNPay verifies its callback cryptographic signature and redirects Web or Customer Mobile back to the settlement screen, confirming settlement only after verified gateway confirmation (`Paid`), and receipt PDFs render the recorded settlement confirmation timestamp.
  - The final settlement amount is derived from the invoice and confirmed deposit: when a contract deposit is paid, each inspection owes only the remaining balance after its allocated share of the deposit (for example, `70%` under the default `30%` rate or `75%` under a `25%` rate). Customer Web and Mobile display this calculated balance under the localized `Amount due` label. Records with a `0%` waived deposit or no prior deposit use the full agreed contract total. Checkout presents the exact payable balance as read-only (Customer confirms via gateway) and both gateway callbacks and manual Manager wire confirmations validate strictly against that expected balance against the immutable invoice and deposit records.
  - Switching between unpaid online gateways (Sepay or VNPay) or retrying checkout while `Payment Due` automatically releases the prior unpaid online order reference so customers switch cleanly between VietQR and VNPay; unresolved manual wire orders remain guarded (`MSG49`). Cancelled or timed-out online orders also release automatically, while any late or superseded callbacks are logged in the payment audit ledger for reconciliation cleanly preventing double settlement. Assigned Managers and owning Customers retain explicit unpaid-order cleanup actions when needed.
  - Simulated Sepay confirmation for deposits and final payments is disabled by default. It is available only for explicitly enabled local testing and does not replace real payment confirmation.
  - Both gateways may be disabled by configuration; when enabled in `Payment Due` after report acceptance, an authorized Manager may also record an attributable manual wire confirmation. Verified Customer settlement makes the Partner Inspector payout eligible, but does not send it.
- **Normal cases**: Customer pays via Sepay VietQR or VNPay, a verified callback arrives, payment marks `Paid`, and stakeholders are notified (`MSG47`).
- **Abnormal cases**: Payment attempt before report acceptance, switching gateway while a manual wire order is still pending (`MSG49`), forged callback credentials or signature or mismatched transfer amount, or duplicate or superseded gateway callback is handled cleanly without double-counting.

---

### 3.22 `FE-21` — Payment Deadlines, Invoices & Payment Document Management

- **Function trigger**: Customer report acceptance creates and stamps an invoice and due deadline; a daily background check monitors unpaid due windows; or an authorized Customer, Manager, or assigned Inspector downloads the payment notice or receipt PDF.
- **Actors**: Customer, Manager, Inspector, System.
- **Function description**: Snapshot commission and commercial terms onto per-occurrence invoices, enforce configurable payment-due deadlines with a single overdue reminder while preserving report access, and generate role-scoped non-tax-invoice payment notice and receipt PDFs. The published report PDF is an inspection record available to in-scope actors from publication onward.
- **Screen layout (mock-up)**: Payment-due countdown badge in Customer and Manager views, the Web settlement card for Managers and Admins showing the agreed order total, earned platform commission, and net Inspector share, the Customer Web card showing the contract total, confirmed deposit deduction, and **Amount to pay** balance, and actions to download a payment notice or receipt as a PDF across Web and Mobile.
- **Requirements**:
  - Every service invoice captures the agreed VND price and configured platform commission percentage (default `15%`) at creation time.
  - Accepting a report stamps the payment due date as `accepted date + configured window` (`15` days by default). When an unpaid invoice passes its due date, the system sends at most one overdue reminder notification to the owning Customer and active Managers while preserving `Payment Due` state and published report access. Once payment is confirmed, the Customer can download the payment receipt and the Inspector payout becomes eligible.
  - Requesting the payment document PDF is refused before report acceptance (`MSG48`), renders an internal A4 Payment Notice while payment is due (showing the due date and exact amount due), and renders a Payment Receipt once paid (showing the full amount paid, recorded method, available gateway order reference, and recorded confirmation timestamp). Both PDFs present the stored commission-only contract total along with the paid deposit and installment breakdown when a deposit is confirmed, carry an internal non-tax-invoice notice, keep payment state read-only, and restrict access to the owning Customer, assigned Inspector, Manager, and Admin. A paid receipt remains available regardless of live gateway availability.
- **Normal cases**: Customer reads the published report and its official PDF from publication onward, accepts it (`due +15d` stamped), downloads the notice PDF, pays later, and downloads the verified receipt PDF on Web or Mobile.
- **Abnormal cases**: Requesting payment document before report acceptance (`MSG48`), another Customer or unassigned Inspector requesting the document, or repeated daily checks firing duplicate overdue alerts is prevented cleanly.

---

### 3.23 `FE-22` — Partner Inspector Payout Reconciliation

- **Function trigger**: The Customer's final payment is confirmed, making the Partner Inspector payout eligible for the assigned Manager to settle.
- **Actors**: Manager, Inspector, Customer.
- **Function description**: Settle the Inspector's net earnings separately from report publication and Customer collection. Require complete Inspector bank details, reconcile verified outgoing Sepay transfers or Manager-recorded manual transfers, and respect refund holds and role-based access.
- **Screen layout (mock-up)**: Manager `Inspector Payout` and `Inspector payouts` views show the eligible net amount, the Inspector's receiving account, and Sepay VietQR or manual settlement actions. Inspectors configure their receiving account in their profile.
- **Requirements**:
  - The payout stays `Pending` while Customer payment is outstanding, even after report publication. Confirmed Customer payment makes it `Eligible`. It becomes `Paid` only after a verified outgoing Sepay transfer for the correct amount or attributable Manager confirmation.
  - Inspectors configure their complete receiving bank details (standardized VietQR bank name, account number, account holder, and optional branch) before any payout link or disbursement can be created, using the Inspector's registered account rather than a platform merchant account. Manager, Admin, and Inspector views display those bank details cleanly while Customer views mask them.
  - Final payable amount is capped after verified refund reductions, and any active pending refund or unreconciled historical refund holds payout disbursement until resolved or released.
  - Finance views hide internal platform commission, payout references, bank account details, and receivable and recovery ledgers from Customer users while showing Manager and Inspector permitted fields cleanly.
- **Normal cases**: The Manager publishes the report. The Customer accepts it and settles the balance. The Manager pays the now-eligible Inspector using Sepay VietQR or records a manual transfer. The payout is marked `Paid` after confirmation.
- **Abnormal cases**: Payout is blocked while Customer payment is outstanding, the Inspector's bank details are incomplete, or a refund hold is active. An outgoing transfer with a mismatched amount or account does not settle payout. Customers cannot perform payout actions or view Inspector bank details.

---

### 3.24 `FE-23` — Evidence-Backed Refunds & Receivable Recovery

- **Function trigger**: A Manager initiates a refund against a captured payment, completes it after offline external bank transfer with exact accounting allocation, cancels an untransferred pending refund, reconciles an older refund record individually, or records collection against a post-payout Inspector receivable.
- **Actors**: Manager, Inspector.
- **Function description**: Track multi-stage offline-transferred refunds with exact three-bucket commission-only financial allocations, handle untransferred cancellations and historical row reconciliations, and record attributable post-payout Inspector receivables while keeping paid payouts immutable and recording recoveries explicitly.
- **Screen layout (mock-up)**: Manager Settlement Console separate sections for Refund Initiation, Refund Completion or Cancellation, Historical Allocation Reconciliation (by refund), and Inspector Receivable Recovery ledger.
- **Requirements**:
  - **Initiation**: Initiating a refund verifies remaining refundable balance and request uniqueness, creates an `Initiated` refund record, reserves the amount, and immediately places a hold on any unpaid payout.
  - **Completion & Allocation**: After offline external bank transfer, completing the refund requires a globally unique external reference and an exact three-bucket allocation (`Inspector payout reduction + Platform commission adjustment + Platform absorbed amount == Refund amount`). Cancelling an untransferred refund requires a written reason and is forbidden once completed (`MSG15`).
  - **Historical Reconciliation**: Historical completed refunds lacking breakdown allocations are reconciled individually with a transfer evidence reference and note.
  - **Receivables & Recovery**: A refund against an already-disbursed payout leaves the paid payout immutable and creates an attributable Inspector receivable. Recoveries are recorded separately against the receivable balance under concurrency protection through explicit manual recovery records. Assigned Inspector views expose a masked refund summary showing only payout reduction and receivable impact while hiding platform absorption, commission adjustments, and internal notes.
- **Normal cases**: Manager initiates refund, executes external bank transfer, and completes it with exact 3-bucket allocation; if post-payout, tracks the receivable and logs a manual recovery reference.
- **Abnormal cases**: Refund exceeding captured payment (`MSG50`), allocation sum mismatch, duplicate external reference, cancelling a completed refund, over-recovering a receivable, or Customer or Inspector invoking refund actions is refused.

---

### 3.25 `FE-24` — Post-Remediation Re-inspection & Defect Verification

- **Function trigger**: A Customer or Manager opens a follow-up re-inspection against a completed inspection with a `Published` report; assigned Inspector verifies each prior finding three ways; Web and Mobile surface `Resolved` verdict expiry warnings.
- **Actors**: Customer, Manager, Inspector, Admin.
- **Function description**: Reuse `MF2`–`MF4` flows to verify physical remediation outcomes (`Resolved`, `Unresolved`, `Inconclusive`) on each originally confirmed defect, enforcing fresh in-session evidence and verdict validity windows.
- **Screen layout (mock-up)**: Customer Inspections Re-inspection creation action, Before-vs-After defect verification cards, early `Resolved` verdict expiry banner on Web and Customer Mobile.
- **Requirements**:
  - Creating a re-inspection linked to a prior inspection is permitted only for the owning Customer or Manager against a completed inspection with a published report (Inspector and Admin creation blocked), initializing one verification record per originally confirmed finding.
  - Each source inspection can have one active follow-up. A pending MF2 re-inspection request reserves the follow-up before dispatch, and any competing follow-up request or quick re-inspection attempt (including concurrent submissions) is rejected as a duplicate active follow-up. A quick re-inspection releases the follow-up when completed or cancelled. A dispatched MF2 follow-up remains active until its remaining occurrences are cancelled or their reports are accepted.
  - Editing verification verdicts is restricted to the assigned Inspector, refused while the re-inspection is still scheduled or in flight (must be `Field Completed`), and locked once a report version is submitted or published.
  - Marking any defect `Resolved` requires fresh evidence captured inside a **completed** field session **of that re-inspection**, taken during that session's start-to-end flight window and never reused from the original inspection.
  - Every `Resolved` verdict records verification time and a derived validity expiration timestamp; both Web and Customer Mobile warn early (`14` days before expiry), while server checks block report preparation, submission, or publication whenever any `Resolved` verdict has expired.
- **Normal cases**: Customer schedules a post-remediation re-inspection from **Service Payment** on the original paid report, submits the linked follow-up service request through quotation, contract, and dispatch, and the Inspector completes a new field session with fresh evidence, marks defects `Resolved` with Before and After proof, and submits and publishes within the validity window.
- **Abnormal cases**: Creating a second active follow-up for the same source, creating a re-inspection from an incomplete inspection or as an Inspector, submitting `Resolved` without fresh in-session capture, editing after report submission, or attempting publication after verdict expiry fails closed.

---

### 3.26 Out-of-Scope Domains

The application scope is limited to **building inspection** as described in §1. The following are outside the delivered product:

- **Non-building infrastructure.** Bridges, viaducts, power transmission lines and towers, ground-mounted solar farms, roads, dams, tunnels, ports, and pipelines are not supported. The inspection-item catalogue, the defect classes (`crack`, `leakage`, `abscission`, `corrosion`, `bulge`), and the report template are all built for building surfaces and building rooftop assets.
- **Corrective maintenance execution.** Work-order creation from published defects, repair scoping, repair cost estimation, field repair execution, maintenance completion reporting, maintenance acceptance, and cost reconciliation are not part of the application. The service ends at report acceptance and payment; the Customer arranges corrective work outside the platform. What the platform does provide is the re-inspection loop (`FE-24`), reusing `MF2`–`MF4` to assess prior defects three ways (`Resolved`, `Unresolved`, `Inconclusive`).
- **Aircraft control.** The platform does not pilot, guide, or command an aircraft, and does not act as a ground control station.
- **Photogrammetric reconstruction.** Three-dimensional point-cloud and mesh generation are out of scope. Two-dimensional photographs and video, and the defect annotations derived from them, are in scope.
- **Inspection knowledge retrieval is in scope; maintenance knowledge is not.** `DroneKnowledgeAI` maintains an index of engineering standards and customer-isolated historical defect cases for advisory inspection use (`FE-17`). A corrective-maintenance repair knowledge base, repair-scope or cost-norm advising, external CMMS integration, and work-order execution remain outside the application.
- **Mobile coverage for non-customer roles.** The mobile application serves the Customer role only; Inspectors and platform staff use the web portals.
