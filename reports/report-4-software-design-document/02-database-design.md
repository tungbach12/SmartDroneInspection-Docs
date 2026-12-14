---
title: "Report 4 - Database Design"
document_type: report4-sdd-section
weight: 25
source: "report4-software-design-document.docx"
---

## 2. Database Design

PostgreSQL stores 59 application tables. MinIO stores private contracts, permits, inspection evidence, and report PDFs. The backend authorizes file access through the associated record.

![Conceptual Entity Relationship Overview](assets/diagrams/erd-conceptual-overview.png)

*Figure 4.12 Conceptual Entity Relationships*

![Logical ERD 1: Users, Onboarding & Governance](assets/diagrams/erd-logical-1-users-governance.png)

*Figure 4.13 Accounts and Governance*

![Logical ERD 2: Assets, Drones & Platform Configuration](assets/diagrams/erd-logical-2-assets-drones-config.png)

*Figure 4.14 Buildings, Drones, and Settings*

![Logical ERD 3: Service Requests, Dispatch & Field Operations](assets/diagrams/erd-logical-3-requests-field-ops.png)

*Figure 4.15 Requests, Dispatch, and Field Work*

![Logical ERD 4: Evidence, AI & Inspection Reports](assets/diagrams/erd-logical-4-evidence-ai-reports.png)

*Figure 4.16 Evidence, Findings, and Reports*

![Logical ERD 5: Finance, Refunds & Receivables](assets/diagrams/erd-logical-5-finance-refunds.png)

*Figure 4.17 Payments, Payouts, and Refunds*

![Contract templates and request drafts](assets/diagrams/erd-logical-6-contracts.png)

*Figure 4.18 Contract Templates and Request Drafts*

A template version identifies the approved source document. Draft versions identify the files prepared for a specific request. A request points to the current draft for quick retrieval, while the draft history retains the template used for each generated version. The creator and deletion references identify the responsible accounts.

![Media requirements across catalog, quotation and inspection](assets/diagrams/erd-logical-7-media-requirements.png)

*Figure 4.19 Quote Items and Inspection Requirements*

A catalog item supplies the initial minimum counts. The quote records a separate agreement for each selected building. The inspection stores its requirements as a snapshot. The catalog supplies defaults through application logic, so the inspection can retain agreed counts independently of subsequent catalog edits.

**Table Descriptions**

| No | Table | Description |
| :---: | :--- | :--- |
| 01 | `users` | Stores user accounts, sign-in information, and assigned single role (`role`). Customer accounts own their buildings and requests.<br>Primary key: `id`<br>Foreign keys: None |
| 02 | `inspector_profiles` | Stores approved Inspector qualifications, front and back citizen ID image references, partner agreement details, and payout information.<br>Primary key: `user_id`<br>Foreign keys: `user_id`, `approved_by_user_id` to `users.id` |
| 03 | `inspector_applications` | Stores prospective Inspectors' applications, required front and back citizen ID image references, and the Manager's review decision.<br>Primary key: `id`<br>Foreign keys: `reviewed_by_user_id`, `approved_user_id` to `users.id` |
| 04 | `otp_challenges` | Records one-time codes and their expiry for sign-in, registration, and password reset.<br>Primary key: `id`<br>Foreign keys: `user_id` to `users.id` |
| 05 | `auth_sessions` | Tracks sign-in sessions, token renewal, and revocation.<br>Primary key: `id`<br>Foreign keys: `user_id` to `users.id` |
| 06 | `inspector_flight_logs` | Records flights declared or recorded for an Inspector.<br>Primary key: `id`<br>Foreign keys: `inspector_user_id`, `recorded_by_user_id` to `users.id` |
| 07 | `drone_registration_applications` | Stores an Inspector's drone registration documents and the review outcome.<br>Primary key: `id`<br>Foreign keys: `inspector_user_id`, `drone_id`, `reviewed_by_user_id` |
| 08 | `drones` | Stores each drone's owner, specifications, registration, and availability for dispatch.<br>Primary key: `id`<br>Foreign keys: `inspector_owner_id`, `owner_customer_id` to `users.id` |
| 09 | `asset_categories` | Defines the building categories Customers can use, including bilingual English and Vietnamese names and descriptions.<br>Primary key: `id`<br>Foreign keys: None |
| 10 | `inspection_items` | Defines default inspection checkpoints with bilingual English and Vietnamese labels and suggested prices and default minimum photo and video counts for each building category.<br>Primary key: `id`<br>Foreign keys: `category_id` to `asset_categories.id` |
| 11 | `airspace_zones` | Stores persistent no-fly and restricted airspace polygons, altitude ceilings, and legal authorities.<br>Primary key: `id`<br>Foreign keys: None |
| 12 | `assets` | Stores buildings, their owners, location label, polygon footprint boundary, and selected checkpoints.<br>Primary key: `id`<br>Foreign keys: `category_id` to `asset_categories.id`, `owner_customer_id` to `users.id` |
| 13 | `asset_documents` | Links engineering drawings and other reference files to a building.<br>Primary key: `id`<br>Foreign keys: `asset_id` to `assets.id`, `uploaded_by_user_id` to `users.id` |
| 14 | `checklist_templates` | Defines the safety checks that Inspectors complete before and after flights.<br>Primary key: `id`<br>Foreign keys: None |
| 15 | `drone_document_configs` | Defines which drone registration documents are available and required.<br>Primary key: `id`<br>Foreign keys: None |
| 16 | `drone_feature_configs` | Defines the drone capabilities that can be recorded or required for an inspection.<br>Primary key: `id`<br>Foreign keys: None |
| 17 | `pilot_license_classes` | Lists the pilot licence classes the platform recognizes.<br>Primary key: `id`<br>Foreign keys: None |
| 18 | `inspection_finance_settings` | Stores configured commission, deposit rate, payment deadlines, and gateway availability.<br>Primary key: `id`<br>Foreign keys: `updated_by_user_id` to `users.id` |
| 19 | `platform_ai_settings` | Stores the rule and confidence threshold for automatically confirming AI detection candidates.<br>Primary key: `id`<br>Foreign keys: `updated_by_user_id` to `users.id` |
| 20 | `platform_media_settings` | Stores server-side photo compression, thumbnail sizing, PDF image sizing, and MP4 transcoding settings.<br>Primary key: `id`<br>Foreign keys: `updated_by_user_id` to `users.id` |
| 21 | `service_requests` | Stores the request, assigned Manager, accepted terms snapshot, inspection checkpoints, and current contract draft metadata.<br>Primary key: `id`<br>Foreign keys: `contract_template_version_id` to `contract_template_versions.id`, `contract_draft_version_id` to `service_request_contract_drafts.id`, `asset_id` to `assets.id`, `accepted_by_user_id`, `assigned_manager_id`, `manager_assigned_by_user_id`, `owner_customer_id` to `users.id`, `source_inspection_id` to `inspections.id`, `(accepted_quote_id, id)` to `service_request_quotes.(id, request_id)` |
| 22 | `service_request_deposits` | Stores 1:1 contract deposit terms, checkout order code, gateway method, and confirmation timestamp for a request.<br>Primary key: `request_id`<br>Foreign keys: `request_id` to `service_requests.id` |
| 23 | `service_request_assets` | Links each building in a single-building or multi-building service request in display order.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `asset_id` to `assets.id` |
| 24 | `service_request_messages` | Stores order messages between the Customer and the assigned Manager.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `author_user_id` to `users.id` |
| 25 | `service_request_message_attachments` | Links a file in private storage to an order message.<br>Primary key: `id`<br>Foreign keys: `message_id` to `service_request_messages.id` |
| 26 | `service_request_quotes` | Stores the current price, schedule anchor, required drone capabilities, and scope.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `issued_by_user_id`, `updated_by_user_id` to `users.id` |
| 27 | `service_request_quote_items` | Records the building, checkpoint, price and minimum photo and video counts for a quotation line.<br>Primary key: `id`<br>Foreign keys: `quote_id` to `service_request_quotes.id`, `asset_id` to `assets.id` |
| 28 | `service_request_occurrences` | Records each scheduled building visit, allocated contract deposit share, and its assigned Inspector, drone, and inspection.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `asset_id` to `assets.id`, `inspector_id` to `users.id`, `drone_id` to `drones.id`, `inspection_id` to `inspections.id` |
| 29 | `service_invoices` | Stores the agreed VND fee and platform commission rate applied to each scheduled visit.<br>Primary key: `occurrence_id`<br>Foreign keys: `occurrence_id` to `service_request_occurrences.id` |
| 30 | `service_payments` | Tracks gateway order codes, settlement status, due dates, and refund totals.<br>Primary key: `occurrence_id`<br>Foreign keys: `occurrence_id` to `service_invoices.occurrence_id` |
| 31 | `inspector_payouts` | Tracks when an Inspector is eligible for payment and records the settlement or refund hold.<br>Primary key: `occurrence_id`<br>Foreign keys: `occurrence_id` to `service_invoices.occurrence_id`, `inspector_id`, `payout_recorded_by_user_id` to `users.id` |
| 32 | `service_refunds` | Records refund status, monetary allocation, and transfer reference.<br>Primary key: `id`<br>Foreign keys: `occurrence_id` to `service_payments.occurrence_id`, `initiated_by_user_id`, `completed_by_user_id`, `cancelled_by_user_id`, `allocation_reconciled_by_user_id` to `users.id` |
| 33 | `inspector_receivables` | Records amounts recoverable from an Inspector when a refund follows a completed payout.<br>Primary key: `id`<br>Foreign keys: `refund_id` to `service_refunds.id`, `occurrence_id` to `service_request_occurrences.id`, `inspector_id`, `recorded_by_user_id` to `users.id` |
| 34 | `inspector_receivable_recoveries` | Records collections against the outstanding Inspector receivable.<br>Primary key: `id`<br>Foreign keys: `receivable_id` to `inspector_receivables.id`, `recorded_by_user_id` to `users.id` |
| 35 | `inspections` | Records the inspection schedule, assigned Inspector and drone, selected checkpoints, agreed media requirements in `inspection_item_requirements`, and progress.<br>Primary key: `id`<br>Foreign keys: `asset_id` to `assets.id`, `inspector_id`, `declined_by_inspector_id`, `owner_customer_id` to `users.id`, `drone_id` to `drones.id`, `source_inspection_id` to `inspections.id` |
| 36 | `field_sessions` | Records when on-site work starts and ends and why a session was stopped, if applicable.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `aborted_by_user_id` to `users.id` |
| 37 | `evidence` | Links inspection photos and videos to their files, assigned inspection category (`inspection_item`), and processing status.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `field_session_id` to `field_sessions.id`, `source_video_evidence_id` to `evidence.id` |
| 38 | `evidence_upload_sessions` | Tracks the parts, category assignment (`inspection_item`), and completion state of resumable video uploads.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `field_session_id` to `field_sessions.id`, `created_by_user_id` to `users.id`, `evidence_id` to `evidence.id` |
| 39 | `findings` | Stores possible and confirmed defects, with their source evidence and Inspector notes.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `evidence_id` to `evidence.id` |
| 40 | `reinspection_defect_verifications` | Links an original defect to new evidence, the follow-up verdict, and its validity period.<br>Primary key: `id`<br>Foreign keys: `reinspection_id` to `inspections.id`, `source_finding_id` to `findings.id`, `new_evidence_id` to `evidence.id` |
| 41 | `inspection_reports` | Stores report versions, review decisions, publication status, and the official PDF reference.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `reviewer_user_id` to `users.id` |
| 42 | `notifications` | Stores each user's alerts and records when they are read.<br>Primary key: `id`<br>Foreign keys: `recipient_user_id` to `users.id` |
| 43 | `audit_events` | Records important actions, the actor, and the resulting change.<br>Primary key: `id`<br>Foreign keys: `actor_user_id` to `users.id` |
| 44 | `inspector_reliability_events` | Records reliability events such as an aborted or overdue field session.<br>Primary key: `id`<br>Foreign keys: `inspector_id` to `users.id`, `inspection_id` to `inspections.id`, `field_session_id` to `field_sessions.id` |
| 45 | `platform_operations_settings` | Stores assignment deadlines, scheduling lead time, client timeouts, geofence proximity buffer, and pre-flight validity window settings.<br>Primary key: `id`<br>Foreign keys: `updated_by_user_id` to `users.id` |
| 46 | `inspection_messages` | Stores messages between the owning Customer and assigned Inspector for an inspection.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `author_user_id` to `users.id` |
| 47 | `inspection_message_attachments` | Links a private file to a message in an inspection.<br>Primary key: `id`<br>Foreign keys: `message_id` to `inspection_messages.id` |
| 48 | `inspection_knowledge_chunks` | Stores searchable extracts from engineering standards that support findings.<br>Primary key: `id`<br>Foreign keys: None |
| 49 | `historical_finding_cases` | Stores published findings and anonymized examples scoped by `owner_customer_id` for comparison with new findings.<br>Primary key: `id`<br>Foreign keys: None (logical links to `findings`, `inspections`, `assets`, `users`) |
| 50 | `gateway_inbound_transactions` | Records authenticated payment notifications and helps detect duplicate events.<br>Primary key: `id`<br>Foreign keys: None |
| 51 | `inspection_flight_permits` | Links an inspection to its permit, validity period, and the Inspector's declaration.<br>Primary key: `inspection_id`<br>Foreign keys: `inspection_id` to `inspections.id`, `uploaded_by`, `verified_by` to `users.id` |
| 52 | `field_session_flights` | Records each flight in a field session, including telemetry provenance, timing, route, diagnostic debug logs, and video.<br>Primary key: `id`<br>Foreign keys: `field_session_id` to `field_sessions.id`, `inspection_id` to `inspections.id`, `flight_video_evidence_id` to `evidence.id` |
| 53 | `flight_airspace_violations` | Records geofence proximity warnings and restricted airspace breaches during flights.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `field_session_id` to `field_sessions.id`, `flight_id` to `field_session_flights.id`, `inspector_id`, `acknowledged_by_user_id` to `users.id`, `drone_id` to `drones.id` |
| 54 | `service_request_partner_messages` | Stores coordination messages between the Manager and Inspector for a request.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `inspector_id`, `author_user_id` to `users.id` |
| 55 | `service_request_partner_message_attachments` | Links a private file to a partner message.<br>Primary key: `id`<br>Foreign keys: `message_id` to `service_request_partner_messages.id` |
| 56 | `inspector_ratings` | Records Customer and Manager scores for the Inspector after an inspection.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, and `inspector_id` and `rater_user_id` to `users.id` |
| 57 | `rating_criterion_configs` | Defines the rating criteria shown to Customers and Managers.<br>Primary key: `id`<br>Foreign keys: None |
| 58 | `contract_template_versions` | Stores a private document version for a contract type. Version numbers are unique within each type. A partial unique index limits each type to one active version. A deleted template must be inactive.<br>Primary key: `id`<br>Foreign keys: `created_by_user_id` and `deleted_by_user_id` to `users.id` |
| 59 | `service_request_contract_drafts` | Records a draft file and its source template. Each draft number is unique within its request.<br>Primary key: `id`<br>Foreign keys: `service_request_id` to `service_requests.id`, `template_version_id` to `contract_template_versions.id`, `created_by_user_id` to `users.id` |

**Framework tables**

Spring Modulith stores event deliveries in `event_publication`. Each row has an `id`, a listener, a serialized event and publication timing. Completion and retry information distinguish outstanding deliveries from completed work. Flyway records schema installations in `flyway_schema_history`. These two framework tables bring the public schema to 61 tables.

**Integrity rules**

The accepted quotation and its request share a composite reference. The database rejects a quote selected from another request. Template and draft references retain the source of the signed agreement. An inspection stores a checkpoint snapshot so later edits to catalog pricing and media defaults preserve the terms of dispatched work.

An inspection and version number identify one report version. The service checks authorship and review authority before publication. The gateway and external transaction ID identify incoming payment events. Settlement also requires a matching order and amount.

### 2.1 Entity State Lifecycles

#### 2.1.1 Service Request State Diagram

![Service Request State Model](assets/diagrams/state-service-request.png)

*Figure 4.20 Service Request State Diagram*

The request is the commercial record shared by all scheduled visits. The Manager revises the current quotation until the Customer accepts its terms. A unique request reference limits each request to one quote row. A separate uniqueness rule prevents the same building from appearing twice in the request’s building list.

Acceptance fixes the commercial terms and creates the visit schedule. Recording a signed agreement satisfies the document requirement. The deposit and assignment checks still apply to individual visits. The request reflects the aggregate assignment outcome, so an unassigned visit can require further action even when another visit already has a crew.

#### 2.1.2 Scheduled Occurrence State Diagram

![Scheduled Occurrence State Model](assets/diagrams/state-occurrence.png)

*Figure 4.21 Scheduled Occurrence State Diagram*

Each visit has a stable index within its request. A unique pair of request ID and occurrence index prevents duplicate visit numbers. A separate unique inspection reference ensures that a dispatched inspection can belong to only one occurrence.

An Inspector may decline an offered visit or let its acceptance window expire. The Manager can then make a fresh assignment against the same occurrence. This retains the visit’s identity and financial references. Cancelling a visit closes that occurrence while the service evaluates the remaining schedule separately.

#### 2.1.3 Inspection State Diagram

![Inspection State Model](assets/diagrams/state-inspection.png)

*Figure 4.22 Inspection State Diagram*

Dispatch creates a scheduled inspection. Assignment acceptance controls who can enter field work. The permit belongs to the inspection, and a unique inspection ID prevents parallel permit records for the same visit. A drone change or a schedule outside the document’s validity period requires a fresh permit check.

The inspection reaches field completion when a session completes. Report preparation requires active evidence and a confirmed findings baseline. A re-inspection also requires an assessment of each targeted defect. A return or withdrawal makes revision possible, while publication makes the deliverable available for Customer review.

#### 2.1.4 Field Session State Diagram

![Field Session State Model](assets/diagrams/state-field-session.png)

*Figure 4.23 Field Session State Diagram*

A session identifies one period of field work. Its flights have separate identifiers, allowing the Inspector to record several flights against one set of session checklists. Completing a flight records flight-level data. Completing the session records the outcome of the field visit.

An abort records a reason. If another session already completed, the inspection retains that earlier field result. Otherwise the inspection returns to the schedule. This distinction allows the Manager to recover an interrupted attempt while preserving completed work and its evidence.

#### 2.1.5 Report Version State Diagram

![Report Version State Diagram](assets/diagrams/state-inspection-report.png)

*Figure 4.24 Report Version State Diagram*

The pair of inspection ID and version number uniquely identifies a report version. The author can withdraw a submission for revision. The Manager can return the submitted version with a reason. Resubmission presents the revised content for review, and approval publishes the reviewed document.

A Customer clarification reopens the published version and increments the count on the inspection. The limit therefore applies across versions. The service checks ownership, acceptance, payment and the two-request limit before recording the reason. A subsequent publication supersedes any other currently published version for that inspection.

#### 2.1.6 Customer Payment State Diagram

![Customer Payment State Diagram](assets/diagrams/state-service-payment.png)

*Figure 4.25 Customer Payment State Diagram*

A payment shares its occurrence key with the invoice. The invoice records the commercial snapshot. The payment tracks the amount due, active gateway order and settlement result. The Customer’s acceptance of the published deliverable starts the payment window.

A change of gateway affects the unpaid order. Processing an incoming event requires the current order reference and expected amount. A partial unique index on the gateway and external transaction ID protects against repeated provider references when an external ID is present. An overdue reminder leaves the balance outstanding.

#### 2.1.7 Inspector Payout State Diagram

![Inspector Payout State Model](assets/diagrams/state-inspector-payout.png)

*Figure 4.26 Inspector Payout State Diagram*

An Inspector payout shares the invoice’s occurrence key and identifies the Inspector entitled to the transfer. The Customer payment and Inspector transfer are separate financial events. Confirming Customer settlement makes the payout eligible when refund checks permit release.

An initiated refund can place an unpaid payout on hold. The service evaluates all outstanding refunds for that occurrence before restoring eligibility. A unique non-null payout order code distinguishes transfer attempts for reconciliation. A completed transfer retains its recorded amount and reference.

#### 2.1.8 Video Upload Session State Diagram

![Video Upload Session State Diagram](assets/diagrams/state-evidence-upload-session.png)

*Figure 4.27 Video Upload Session State Diagram*

A multipart upload and the resulting evidence have different responsibilities. The upload session tracks the transfer and its progress. The evidence record identifies the file attached to the inspection and its processing result. The distinction lets a retry target the processing stage after the original file has arrived.

An open session exposes uploaded part numbers so the client can send missing parts. The storage service verifies the assembled video before the application saves evidence. Expiry and cancellation abort the multipart upload. The worker records the processing result. The Inspector can retry a failed transcode for the saved evidence.

#### 2.1.9 Service Refund State Diagram

![Service Refund State Diagram](assets/diagrams/state-service-refund.png)

*Figure 4.28 Service Refund State Diagram*

A refund references the payment for one occurrence. The initiating account records the request. Completion records the transfer reference and allocation, while cancellation records a reason and the responsible account. A case-insensitive unique index prevents reuse of a supplied request reference with a different letter case.

Allocation separates the platform commission, the Inspector’s share and the amount absorbed by the platform. A partner amount requiring recovery creates a receivable. Each recovery entry records part of that obligation, allowing a reviewer to reconcile repayments against the original refund.

Reconciliation records missing allocations on a completed refund. Completion, cancellation, and reconciliation recheck the unpaid payout hold against all initiated refunds and completed refunds awaiting allocation.
