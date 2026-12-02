---
title: "Report 4 - Database Design"
document_type: report4-sdd-section
weight: 25
source: "report4-software-design-document.docx"
---

## 2. Database Design

**Files and Persistence Storage Description**

PostgreSQL stores structured records for building inspections. Flyway manages the schema as it changes. The database contains 53 application tables, an event outbox, and a migration history table.

MinIO stores private files such as signed contracts, chat attachments, licence and drone documents, flight permits, evidence, and report PDFs. PostgreSQL links each file to its related record. The backend checks access to that record before serving a file.

**Database Relationships**

![Conceptual Entity Relationship Overview](assets/diagrams/erd-conceptual-overview.png)

*Figure 4.8 Conceptual Entity Relationships*

The next five diagrams group related tables by the work they support.

![Logical ERD 1: Users, Onboarding & Governance](assets/diagrams/erd-logical-1-users-governance.png)

*Figure 4.9 Accounts and Governance*

![Logical ERD 2: Assets, Drones & Platform Configuration](assets/diagrams/erd-logical-2-assets-drones-config.png)

*Figure 4.10 Buildings, Drones, and Settings*

![Logical ERD 3: Service Requests, Dispatch & Field Operations](assets/diagrams/erd-logical-3-requests-field-ops.png)

*Figure 4.11 Requests, Dispatch, and Field Work*

![Logical ERD 4: Evidence, AI & Inspection Reports](assets/diagrams/erd-logical-4-evidence-ai-reports.png)

*Figure 4.12 Evidence, Findings, and Reports*

![Logical ERD 5: Finance, Refunds & Receivables](assets/diagrams/erd-logical-5-finance-refunds.png)

*Figure 4.13 Payments, Payouts, and Refunds*

![Complete SmartDroneInspection physical ERD in Compact layout](assets/diagrams/smartdrone-physical-erd-compact.png)

*Figure 4.14 Physical Database Schema*

The physical diagram covers the 53 application tables and the event outbox.

**Table Descriptions**

| No | Table | Description |
| :---: | :--- | :--- |
| 01 | `users` | Stores user accounts, sign-in information, and assigned roles. Customer accounts own their buildings and requests.<br>Primary key: `id`<br>Foreign keys: None |
| 02 | `inspector_profiles` | Stores approved Inspector qualifications, front and back citizen ID image references, partner agreement details, and payout information.<br>Primary key: `user_id`<br>Foreign keys: `user_id`, `approved_by_user_id` to `users.id` |
| 03 | `inspector_applications` | Stores prospective Inspectors' applications, required front and back citizen ID image references, and the Manager's review decision.<br>Primary key: `id`<br>Foreign keys: `reviewed_by_user_id`, `approved_user_id` to `users.id` |
| 04 | `otp_challenges` | Records one-time codes and their expiry for sign-in, registration, and password reset.<br>Primary key: `id`<br>Foreign keys: `user_id` to `users.id` |
| 05 | `auth_sessions` | Tracks sign-in sessions, token renewal, and revocation.<br>Primary key: `id`<br>Foreign keys: `user_id` to `users.id` |
| 06 | `inspector_flight_logs` | Records previous flights declared or recorded for an Inspector.<br>Primary key: `id`<br>Foreign keys: `inspector_user_id`, `recorded_by_user_id` to `users.id` |
| 07 | `prospective_customer_registrations` | Stores prospective Customer organization, asset category, coordinates, and admin registration oversight metadata.<br>Primary key: `id`<br>Foreign keys: `user_id`, `asset_category_id`, `reviewed_by_user_id` |
| 08 | `drone_registration_applications` | Stores an Inspector's drone registration documents and the review outcome.<br>Primary key: `id`<br>Foreign keys: `inspector_user_id`, `drone_id`, `reviewed_by_user_id` |
| 09 | `drones` | Stores each drone's owner, specifications, registration, and availability for dispatch.<br>Primary key: `id`<br>Foreign keys: `inspector_owner_id`, `owner_customer_id` to `users.id` |
| 10 | `asset_categories` | Defines the building categories Customers can use.<br>Primary key: `id`<br>Foreign keys: None |
| 11 | `inspection_items` | Defines the default inspection checkpoints for each building category.<br>Primary key: `id`<br>Foreign keys: `category_id` to `asset_categories.id` |
| 12 | `assets` | Stores buildings, their owners and locations, and the checkpoints selected for each building.<br>Primary key: `id`<br>Foreign keys: `category_id` to `asset_categories.id`, `owner_customer_id` to `users.id` |
| 13 | `asset_documents` | Links engineering drawings and other reference files to a building.<br>Primary key: `id`<br>Foreign keys: `asset_id` to `assets.id`, `uploaded_by_user_id` to `users.id` |
| 14 | `checklist_templates` | Defines the safety checks that Inspectors complete before and after flights.<br>Primary key: `id`<br>Foreign keys: None |
| 15 | `drone_document_configs` | Defines which drone registration documents are available and required.<br>Primary key: `id`<br>Foreign keys: None |
| 16 | `drone_feature_configs` | Defines the drone capabilities that can be recorded or required for an inspection.<br>Primary key: `id`<br>Foreign keys: None |
| 17 | `pilot_license_classes` | Lists the pilot licence classes the platform recognizes.<br>Primary key: `id`<br>Foreign keys: None |
| 18 | `inspection_finance_settings` | Stores Admin-configured platform commission rate, default contract deposit percentage, payment-due days, and online payment gateway toggles (`Sepay` / `VNPay`).<br>Primary key: `id`<br>Foreign keys: `updated_by_user_id` to `users.id` |
| 19 | `platform_ai_settings` | Stores the rule and confidence threshold for automatically confirming AI detection candidates.<br>Primary key: `id`<br>Foreign keys: `updated_by` |
| 20 | `service_requests` | Records a Customer's inspection request, selected checkpoints, assigned Manager, accepted terms snapshot, and non-refundable online deposit state and receipt metadata.<br>Primary key: `id`<br>Foreign keys: `asset_id` to `assets.id`, `created_by_user_id`, `accepted_by_user_id`, `assigned_manager_id`, `manager_assigned_by_user_id`, `deposit_confirmed_by_user_id`, `owner_customer_id` to `users.id`, `source_inspection_id` to `inspections.id` |
| 21 | `service_request_messages` | Stores order messages between the Customer and the assigned Manager.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `author_user_id` to `users.id` |
| 22 | `service_request_message_attachments` | Links a file in private storage to an order message.<br>Primary key: `id`<br>Foreign keys: `message_id` to `service_request_messages.id` |
| 23 | `service_request_quotes` | Stores the current price and scope. The request keeps a snapshot of the terms the Customer accepts.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `inspector_id`, `issued_by_user_id`, `updated_by_user_id` to `users.id`, `drone_id` to `drones.id` |
| 24 | `service_request_occurrences` | Records each scheduled visit, allocated contract deposit share, and its assigned Inspector, drone, and inspection.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `inspector_id` to `users.id`, `drone_id` to `drones.id`, `inspection_id` to `inspections.id` |
| 25 | `service_invoices` | Stores the agreed VND fee, snapshotted contract deposit percentage, and platform commission rate applied to each scheduled visit.<br>Primary key: `occurrence_id`<br>Foreign keys: `occurrence_id` to `service_request_occurrences.id` |
| 26 | `service_payments` | Tracks checkout, deposit/balance settlement confirmation, due date, and refunded amounts.<br>Primary key: `occurrence_id`<br>Foreign keys: `occurrence_id` to `service_invoices.occurrence_id` |
| 27 | `inspector_payouts` | Tracks when an Inspector is eligible for payment and records the settlement or refund hold.<br>Primary key: `occurrence_id`<br>Foreign keys: `occurrence_id` to `service_invoices.occurrence_id`, `inspector_id`, `payout_recorded_by_user_id` to `users.id` |
| 28 | `service_refunds` | Records a refund's amount, reference, approval history, and three-bucket commission-only allocation (`Inspector payout reduction`, `Platform commission adjustment`, `Platform absorbed amount`).<br>Primary key: `id`<br>Foreign keys: `occurrence_id` to `service_payments.occurrence_id`, `initiated_by_user_id`, `completed_by_user_id`, `cancelled_by_user_id`, `allocation_reconciled_by_user_id` to `users.id` |
| 29 | `inspector_receivables` | Records amounts recoverable from an Inspector when a refund follows a completed payout.<br>Primary key: `id`<br>Foreign keys: `refund_id` to `service_refunds.id`, `occurrence_id` to `service_request_occurrences.id`, `inspector_id`, `recorded_by_user_id` to `users.id` |
| 30 | `inspector_receivable_recoveries` | Records collections against the outstanding Inspector receivable.<br>Primary key: `id`<br>Foreign keys: `receivable_id` to `inspector_receivables.id`, `recorded_by_user_id` to `users.id` |
| 31 | `inspections` | Records the inspection schedule, assigned Inspector and drone, selected checkpoints, and progress.<br>Primary key: `id`<br>Foreign keys: `asset_id` to `assets.id`, `inspector_id`, `declined_by_inspector_id`, `owner_customer_id` to `users.id`, `drone_id` to `drones.id`, `source_inspection_id` to `inspections.id` |
| 32 | `field_sessions` | Records when on-site work starts and ends and why a session was stopped, if applicable.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `aborted_by_user_id` to `users.id` |
| 33 | `evidence` | Links inspection photos and videos to their files and tracks processing status.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `field_session_id` to `field_sessions.id`, `source_video_evidence_id` to `evidence.id` |
| 34 | `evidence_upload_sessions` | Tracks the parts and completion state of resumable video uploads.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `field_session_id` to `field_sessions.id`, `created_by_user_id` to `users.id`, `evidence_id` to `evidence.id` |
| 35 | `findings` | Stores possible and confirmed defects, with their source evidence and Inspector notes.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `evidence_id` to `evidence.id` |
| 36 | `reinspection_defect_verifications` | Links an original defect to new evidence, the follow-up verdict, and its validity period.<br>Primary key: `id`<br>Foreign keys: `reinspection_id` to `inspections.id`, `source_finding_id` to `findings.id`, `new_evidence_id` to `evidence.id` |
| 37 | `inspection_reports` | Stores report versions, review decisions, publication status, and the official PDF reference.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `reviewer_user_id` to `users.id` |
| 38 | `notifications` | Stores each user's alerts and records when they are read.<br>Primary key: `id`<br>Foreign keys: `recipient_user_id` to `users.id` |
| 39 | `audit_events` | Records important actions, the actor, and the resulting change.<br>Primary key: `id`<br>Foreign keys: `actor_user_id` to `users.id` |
| 40 | `inspector_reliability_events` | Records reliability events such as an aborted or overdue field session.<br>Primary key: `id`<br>Foreign keys: `inspector_id` to `users.id`, `inspection_id` to `inspections.id`, `field_session_id` to `field_sessions.id` |
| 41 | `platform_operations_settings` | Stores platform-wide operational policies configured by Admin: Inspector assignment acceptance timeout hours, Service Request minimum scheduling lead days, and default API request timeout seconds.<br>Primary key: `id`<br>Foreign keys: `updated_by_user_id` to `users.id` |
| 42 | `inspection_messages` | Stores messages between the owning Customer and assigned Inspector for an inspection.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `author_user_id` to `users.id` |
| 43 | `inspection_message_attachments` | Links a private file to a message in an inspection.<br>Primary key: `id`<br>Foreign keys: `message_id` to `inspection_messages.id` |
| 44 | `inspection_knowledge_chunks` | Stores searchable extracts from engineering standards that support findings.<br>Primary key: `id`<br>Foreign keys: None |
| 45 | `historical_finding_cases` | Stores published findings and anonymized examples for comparison with new findings.<br>Primary key: `id`<br>Foreign keys: None (logical links to `findings`, `inspections`, `assets`, `users`) |
| 46 | `gateway_inbound_transactions` | Records authenticated payment notifications and helps detect duplicate events.<br>Primary key: `id`<br>Foreign keys: None |
| 47 | `inspection_flight_permits` | Links an inspection to its permit, validity period, and the Inspector's declaration.<br>Primary key: `inspection_id`<br>Foreign keys: `inspection_id` to `inspections.id`, `uploaded_by`, `verified_by` to `users.id` |
| 48 | `field_session_telemetry` | Stores flight measurements, GPS traces, and the associated video for a field session.<br>Primary key: `field_session_id`<br>Foreign keys: `field_session_id` to `field_sessions.id`, `flight_video_evidence_id` to `evidence.id` |
| 49 | `service_request_partner_messages` | Stores coordination messages between the Manager and Inspector for a request.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `inspector_id`, `author_user_id` to `users.id` |
| 50 | `service_request_partner_message_attachments` | Links a private file to a partner message.<br>Primary key: `id`<br>Foreign keys: `message_id` to `service_request_partner_messages.id` |
| 51 | `inspector_ratings` | Records Customer and Manager scores for the Inspector after an inspection.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, and `inspector_id` and `rater_user_id` to `users.id` |
| 52 | `field_session_flights` | Records each flight in a field session, including its timing, route, and video.<br>Primary key: `id`<br>Foreign keys: `field_session_id` to `field_sessions.id`, `inspection_id` to `inspections.id`, and `flight_video_evidence_id` to `evidence.id` |
| 53 | `rating_criterion_configs` | Defines the rating criteria shown to Customers and Managers.<br>Primary key: `id`<br>Foreign keys: None |

**Framework tables**

The Spring Modulith outbox (`event_publication`) records events until their listeners process them. Flyway records applied migrations in `flyway_schema_history`. These two framework tables accompany the 53 application tables (`54` tables modeled in the physical ERD alongside `flyway_schema_history`).

### 2.1 Database Indexing, Vector Search & Query Optimization

PostgreSQL 17 indexes enforce domain uniqueness, eliminate full-table scans on role-filtered work queues, support partial-index polling for overdue jobs and processing locks, and accelerate semantic vector similarity searches for `DroneKnowledgeAI`.

#### 2.1.1 Uniqueness & Conflict-Prevention Indexes

| Index Name | Table & Indexed Columns | Type & Enforced Invariant |
| :--- | :--- | :--- |
| `uq_drones_serial_number_global` | `drones (serial_number)` | Unique B-tree preventing duplicate airframe serial registrations across all accounts. |
| `uq_drone_registration_pending_serial` | `drone_registration_applications (serial_number)` | Partial unique index (`WHERE status = 'PENDING'`) preventing concurrent duplicate pending drone submissions. |
| `ux_gateway_inbound_gateway_external` | `gateway_inbound_transactions (gateway, external_transaction_id)` | Unique composite index guaranteeing idempotent webhook deduplication for Sepay and VNPay callbacks. |
| `uq_inspector_payouts_order_code` | `inspector_payouts (sepay_order_code)` | Unique index binding outgoing Sepay VietQR payout transfers deterministically to a single occurrence. |
| `uq_service_refunds_reference_ci` | `service_refunds`, `lower(refund_reference)` | Functional case-insensitive unique index preventing reuse of external bank refund transfer references. |
| `uq_service_refunds_request_reference_ci` | `service_refunds`, `lower(request_reference)` | Partial case-insensitive unique index preventing duplicate refund requests per case key. |
| `uq_inspector_receivable_recovery_reference_ci` | `inspector_receivable_recoveries`, `lower(external_reference)` | Case-insensitive unique index preventing duplicate external recovery bank reference logging. |
| `uq_reliability_no_show` | `inspector_reliability_events (inspection_id, inspector_id)` | Partial unique index (`WHERE event_type = 'NO_SHOW'`) preventing duplicate automatic timeout penalties. |

#### 2.1.2 Operational Worklist, Polling & Vector Indexes

| Index Name | Table & Indexed Columns | Type & Query Purpose |
| :--- | :--- | :--- |
| `ix_inspection_knowledge_chunks_hnsw` | `inspection_knowledge_chunks (embedding vector_cosine_ops)` | `HNSW` vector index powering sub-second semantic lookup over engineering standard chunks (`384`-dim vectors). |
| `ix_historical_finding_cases_hnsw` | `historical_finding_cases (embedding vector_cosine_ops)` | `HNSW` vector index backing customer-isolated & anonymized historical defect retrieval (`FE-17`). |
| `ix_service_requests_owner_created`, `ix_service_requests_assigned_manager` | `service_requests (owner_customer_id / assigned_manager_id, created_at DESC)` | Composite descending indexes accelerating paginated Customer and Manager service request lists. |
| `ix_inspections_inspector_assignment_status`, `ix_inspections_scheduled_overdue` | `inspections (...) WHERE status = 'SCHEDULED'` | Partial B-tree indexes speeding Inspector offer queues and background timeout/overdue sweeps. |
| `ix_service_payments_overdue` | `service_payments (payment_due_at, overdue_reminder_sent_at)` | Supports single-pass daily overdue payment reminder scans without scanning already settled invoices. |
| `ix_evidence_processing_queue` | `evidence (processing_status, processing_locked_at, created_at)` | Partial/composite queue index enabling atomic background worker video-transcode claim & retry handling. |
| `ix_reinspection_verif_valid_until` | `reinspection_defect_verifications (verdict, resolved_valid_until)` | Accelerates 14-day pre-expiry notifications and 90-day `Resolved` verdict expiration checks (`FE-24`). |

### 2.2 Referential Integrity, Immutable Snapshots & Domain Constraints

To preserve financial traceability, compliance history, and legal defensibility even when platform-wide settings change later, core workflow tables capture immutable point-in-time snapshots enforced through database `CHECK` and foreign-key `RESTRICT` constraints:

| Snapshot / Constraint | Owning Table | Enforced Domain Invariant |
| :--- | :--- | :--- |
| Accepted Terms & Deposit Rate Snapshot | `service_requests` | Locks quoted VND fee, occurrence count, cadence months, and Admin-configured `deposit_rate` (`0.00%–100.00%`) at `accept`. Subsequent settings changes affect only new quotations. |
| Commission-Only Invoice Snapshot | `service_invoices` | Stores per-occurrence contract total, allocated `deposit_deducted_amount`, and snapshotted `platform_commission_rate` at invoice creation. |
| Three-Bucket Refund Allocation Check | `service_refunds` | Guarantees `inspector_payout_reduction + platform_commission_adjustment + platform_absorbed_amount == refund_amount` in whole VND before transitioning to `COMPLETED`. |
| Immutable Historical Payouts & Recoveries | `inspector_payouts`, `inspector_receivables` | Once `payout_status = 'PAID'`, rows remain immutable (`ON DELETE RESTRICT`); subsequent refunds generate positive `inspector_receivables` recovered via explicit manual recovery records. |
| Author-Reviewer Segregation | `inspection_reports` | Foreign keys bind `created_by_user_id` and `reviewer_user_id`; service logic rejects self-review (`authorId != reviewerId`) and enforces unique `(inspection_id, version_no)`. |
| Evidence-Backed Re-Inspection Verdict | `reinspection_defect_verifications` | Ties `reinspection_id`, `source_finding_id`, and `new_evidence_id` under referential integrity so `Resolved` verdicts verify fresh in-session evidence (`valid_until <= 90` days). |

### 2.3 Core Aggregate Table Column Dictionary

The condensed column dictionary below documents the non-trivial keys, precision financial decimals, state discriminators, and compliance storage bindings derived from the PostgreSQL 17 release schema.

#### 2.3.1 Identity, Onboarding & Configuration Columns

| Table & Column | PostgreSQL Type | Key / Nullability / Default | Schema Constraints |
| :--- | :--- | :--- | :--- |
| `users.normalized_email` | `varchar(320)` | `NOT NULL, UNIQUE` | Canonical lookup identifier across all four human roles. |
| `users.roles`, `otp_verified` | `varchar(255)` / `boolean` | `NOT NULL` | Enforces role assignment and email OTP activation prior to access. |
| `users.status`, `auth_version`, `lockout_until` | `varchar` / `int` / `timestamptz` | `NOT NULL` / `NULLABLE` | Account activation state, global token revocation, and brute-force lockout. |
| `auth_sessions.token_hash`, `client_type` | `varchar(64)` / `varchar(16)` | `UNIQUE` / `NOT NULL` | Tracks active `WEB` and `MOBILE` refresh tokens (`previous_token_hash` rotation). |
| `auth_sessions.expires_at`, `revoked_at` | `timestamptz` | `NOT NULL` / `NULLABLE` | Controls 7-day refresh sliding bounds and forced logout across devices. |
| `inspector_applications.citizen_id` | `varchar(32)` | `NOT NULL` | KYC government ID verified during Manager onboarding review. |
| `inspector_applications.pilot_license_number` | `varchar(128)` | `NOT NULL` | Candidate remote pilot certificate cross-checked against scan. |
| `inspector_profiles.pilot_license_class` | `varchar(64)` | `NULLABLE` | Governs weight-category matching in drone and dispatch checks. |
| `inspector_profiles.pilot_license_expires_at` | `timestamptz` | `NULLABLE` | Monitored by daily licence expiry alerts and dispatch eligibility. |
| `inspection_finance_settings.commission_rate` | `"numeric(5,2)"` | `NULLABLE` | Global platform commission percentage snapshotted per invoice. |
| `inspection_finance_settings.deposit_rate` | `"numeric(5,2)"` | `NOT NULL` | Default upfront contract deposit percentage copied onto quotes. |
| `platform_operations_settings.assignment_acceptance_timeout_hours` | `integer` | `NOT NULL` | Maximum partner response window before automatic revocation (`24h`). |
| `platform_operations_settings.service_request_lead_days` | `integer` | `NOT NULL` | Minimum lead days enforced on Customer and re-inspection dates (`20d`). |
| `platform_ai_settings.auto_confirm_enabled`, `auto_confirm_threshold` | `boolean` / `numeric(5,2)` | `NOT NULL` | Gates automatic YOLO11 defect confirmation (default `70.00%`). |
| `rating_criterion_configs.rater_role`, `code` | `varchar(16)` / `varchar(64)` | `NOT NULL` | Role-scoped sub-criteria config for Customer vs Manager ratings. |
| `notifications.event_type`, `deduplication_key` | `varchar(96)` / `varchar(192)` | `NOT NULL` / `UNIQUE` | Event inbox classifier preventing duplicate reminders per milestone. |
| `audit_events.action`, `aggregate_type`, `aggregate_id` | `varchar` / `uuid` | `NOT NULL` | Immutable governance log binding actor transitions and `trace_id`. |
| `event_publication.listener_id`, `event_type`, `completion_attempts` | `text` / `integer` | `NOT NULL` / `NULLABLE` | Spring Modulith transactional outbox tracking reliable domain listeners. |

#### 2.3.2 Building Assets, Airspace & Drone Fleet Columns

| Table & Column | PostgreSQL Type | Key / Nullability / Default | Schema Constraints |
| :--- | :--- | :--- | :--- |
| `assets.asset_code`, `owner_customer_id` | `varchar(64)` / `uuid` | `NOT NULL` | Customer-visible building code and strict tenant owner boundary. |
| `assets.latitude`, `longitude` | `"numeric(9,6)"` | `NULLABLE` | Coordinates evaluated against Vietnam airspace no-fly zones. |
| `assets.structure_height_meters`, `footprint_area_square_meters` | `"numeric(8,2)"` / `"numeric(12,2)"` | `NULLABLE` | Structural height checked against permitted UAV flight ceilings and site footprint. |
| `assets.inspection_items` | `jsonb` | `NOT NULL` | Configurable building checkpoint template array copied onto service requests. |
| `assets.status` | `varchar(24)` | `NOT NULL` | Lifecycle state (`ACTIVE` or `ARCHIVED`) gating new service requests. |
| `asset_categories.code` | `varchar(64)` | `NOT NULL, UNIQUE` | Classifies building types and default inspection checkpoints. |
| `asset_documents.object_key`, `checksum_sha256` | `varchar(1000)` / `char(64)` | `UNIQUE` / `NOT NULL` | Content-addressed MinIO reference drawings and photo integrity hash. |
| `drones.serial_number` | `varchar(128)` | `NOT NULL, UNIQUE` | Global unique airframe serial enforced at fleet approval (`uq_drones_serial_number_global`). |
| `drones.serviceability`, `registration_expires_at` | `varchar(24)` / `timestamptz` | `NOT NULL` / `NULLABLE` | Operational readiness (`ACTIVE`, `IN_MAINTENANCE`, `RETIRED`) and CAAV expiry. |
| `drones.mtow_kg`, `max_altitude_meters` | `"numeric(6,2)"` / `"numeric(8,1)"` | `NULLABLE` | Payload weight class and flight ceiling verified during crew matching. |
| `drones.max_wind_resistance_mps`, `optical_zoom_level` | `"numeric(4,1)"` / `varchar(32)` | `NULLABLE` | Environmental operating limit and camera sensor metadata for quotes. |
| `drones.payload_metadata`, `features`, `image_file_keys` | `jsonb` | `NULLABLE` | Airframe capability tags, gimbal payload, and private MinIO gallery keys. |
| `drone_feature_configs.code`, `category`, `is_active` | `varchar` / `boolean` | `UNIQUE` / `NOT NULL` | Canonical airframe capability catalog filtering eligible quote/dispatch pairs. |
| `drone_document_configs.code`, `is_required`, `is_active` | `varchar(64)` / `boolean` | `UNIQUE` / `NOT NULL` | Governs active mandatory document types during drone registration. |
| `drone_registration_applications.registration_expires_at` | `timestamptz` | `NOT NULL` | Airframe registration expiry enforced across partner dispatch. |
| `inspector_flight_logs.flight_code`, `flight_duration_minutes` | `varchar(64)` / `integer` | `NOT NULL` | Verified partner pilot flight history and `safety_incident` audit flag. |

#### 2.3.3 Service Requests, Contracts & Finance Ledger Columns

| Table & Column | PostgreSQL Type | Key / Nullability / Default | Schema Constraints |
| :--- | :--- | :--- | :--- |
| `service_requests.requested_from`, `requested_until` | `date` | `NOT NULL` | Scheduling date window and recurrence anchor (`timezone`, `window_start`). |
| `service_requests.accepted_terms_snapshot`, `inspection_items` | `jsonb` | `NULLABLE` / `NOT NULL` | Immutable commercial acceptance payload and locked inspection targets. |
| `service_requests.deposit_rate`, `deposit_status`, `deposit_amount` | `numeric` / `varchar` | `NOT NULL` / `NULLABLE` | Quoted contract upfront deposit rate (`30%`), confirmation status, and VND due. |
| `service_requests.deposit_receipt_object_key`, `deposit_receipt_checksum` | `varchar` | `NULLABLE` | MinIO object path and SHA-256 digest of generated A4 deposit receipt PDF. |
| `service_requests.deposit_remittance_status` | `varchar(32)` | `NOT NULL` | Tracks optional partner remittance review status for verified deposits. |
| `service_request_quotes.price_per_occurrence_vnd`, `scope_snapshot` | `numeric(15,2)` / `varchar` | `NOT NULL` | Versioned VND quote price and snapshotted technical scope (`required_drone_feature_codes`). |
| `service_request_occurrences.planned_start_at`, `planned_end_at` | `timestamptz` | `NOT NULL` | Concrete occurrence window verified for partner schedule conflicts. |
| `service_request_occurrences.inspector_id`, `drone_id` | `uuid` | `NULLABLE` | Active dispatched crew assignment for the inspection occurrence. |
| `service_request_messages.request_id`, `body` | `uuid` / `varchar(4000)` | `NOT NULL` | Customer–Manager Order Chat message row (with `service_request_partner_messages` isolating partner coordination). |
| `service_invoices.total_price` | `"numeric(15,2)"` | `NULLABLE` | Snapshotted VND contract total per occurrence. |
| `service_invoices.commission_rate` | `"numeric(5,2)"` | `NULLABLE` | Snapshotted commission rate locked at invoice generation. |
| `service_invoices.report_accepted_at` | `timestamptz` | `NULLABLE` | Customer acceptance timestamp starting the payment due window. |
| `service_payments.payment_status`, `payment_method` | `varchar` | `NOT NULL` / `NULLABLE` | Settlement state (`PENDING`, `PAID`, `FAILED`) and channel (`SEPAY`, `VNPAY`, `MANUAL_WIRE`). |
| `service_payments.deposit_amount`, `balance_amount`, `payment_due_at` | `"numeric(15,2)"` / `timestamptz` | `NULLABLE` | Allocated deposit deduction, remaining VND payable, and due-date cutoff. |
| `service_payments.payos_order_code` | `bigint` | `UNIQUE` | Primary unique gateway order sequence in `service_payments`. |
| `service_payments.refunded_amount` | `"numeric(15,2)"` | `NOT NULL` | Cumulative refunded VND tracked against `service_invoices`. |
| `gateway_inbound_transactions.gateway`, `external_id`, `amount` | `varchar` / `bigint` | `NOT NULL` / `NULLABLE` | Idempotent webhook capture verifying Sepay/VNPay callbacks before settlement. |
| `inspector_payouts.payout_status`, `final_payout_amount` | `varchar` / `numeric` | `NOT NULL` / `NULLABLE` | Disbursement state (`PAID` immutable) and commission-deducted VND payout. |
| `inspector_payouts.payout_order_code`, `payout_reference`, `payout_recorded_at` | `bigint` / `varchar` / `timestamptz` | `UNIQUE` / `NULLABLE` | Unique Sepay VietQR payout order key and confirmed disbursement audit stamp. |
| `inspector_payouts.payout_held_for_refund` | `boolean` | `NOT NULL` | Hold guard pausing payout while a refund review is open. |
| `service_refunds.inspector_payout_reduction` | `"numeric(15,2)"` | `NULLABLE` | Bucket 1: withheld payout share reducing pending net payout. |
| `service_refunds.platform_commission_adjustment` | `"numeric(15,2)"` | `NULLABLE` | Bucket 2: reversed platform commission share matching `commission_rate`. |
| `service_refunds.platform_absorbed_amount` | `"numeric(15,2)"` | `NULLABLE` | Bucket 3: platform-absorbed refund balance when recovery applies. |
| `inspector_receivables.refund_id`, `assessed_amount` | `uuid` / `"numeric(15,2)"` | `NOT NULL, UNIQUE` | Post-payout partner receivable tracked until manual recovery (`source_reference`). |
| `inspector_receivable_recoveries.receivable_id`, `amount`, `external_reference` | `uuid` / `numeric` / `varchar` | `NOT NULL` | Records manual recovery settlements reducing open Inspector receivables. |

#### 2.3.4 Field Executions, Evidence, AI Findings & Reports Columns

| Table & Column | PostgreSQL Type | Key / Nullability / Default | Schema Constraints |
| :--- | :--- | :--- | :--- |
| `inspections.status`, `findings_confirmed_at` | `varchar(32)` / `timestamptz` | `NOT NULL` / `NULLABLE` | 6-state inspection workflow and findings baseline lock timestamp. |
| `inspection_flight_permits.permit_number`, `drone_serial` | `varchar(120)` | `NULLABLE` | Self-attested flight permit metadata checked against flight window and serial. |
| `inspection_flight_permits.max_altitude_m`, `file_sha256` | `integer` / `varchar(64)` | `NULLABLE` | Declared permit altitude ceiling and SHA-256 verification digest. |
| `field_sessions.started_at`, `ended_at`, `abort_reason` | `timestamptz` / `varchar` | `NULLABLE` | Two-outcome field session telemetry bounds (`COMPLETED` or `ABORTED`). |
| `field_session_flights.telemetry_source`, `distance_flown_meters` | `varchar(64)` / `numeric(10,2)` | `NULLABLE` | SmartDroneHub stream or imported track metrics (`max_altitude_meters`). |
| `evidence.object_key`, `size_bytes` | `varchar(1000)` / `bigint` | `NOT NULL, UNIQUE` | Immutable MinIO key and byte size for photos and fast-start MP4 videos. |
| `evidence.processing_status`, `raw_object_key`, `thumbnail_object_key` | `varchar` | `NOT NULL` / `NULLABLE` | Drives resumable FFmpeg MP4 transcode pipeline and preview card rendering. |
| `findings.defect_label`, `severity`, `bounding_box` | `varchar` / `jsonb` | `NOT NULL` / `NULLABLE` | Confirmed defect classification, severity tier, and normalized box coordinates. |
| `findings.status`, `model_name`, `confidence` | `varchar` / `numeric(6,5)` | `NOT NULL` / `NULLABLE` | Records confirmation state, YOLO/Vision model identifier, and confidence score. |
| `inspection_reports.version_no`, `status` | `integer` / `varchar(32)` | `NOT NULL` | Sequential version per inspection (`SUBMITTED`, `RETURNED`, `PUBLISHED`). |
| `inspection_reports.reviewer_user_id`, `return_reason`, `published_at` | `uuid` / `varchar` / `timestamptz` | `NULLABLE` | Non-author Manager reviewer FK, return notes, and direct publication timestamp. |
| `inspector_ratings.rater_role`, `overall_score`, `criterion_scores` | `varchar(16)` / `integer` / `jsonb` | `NOT NULL` | Per-mission Customer or Manager rating (`1–5`) and criterion breakdown map. |
| `reinspection_defect_verifications.resolution_status`, `valid_until` | `varchar` / `timestamptz` | `NOT NULL` / `NULLABLE` | Re-inspection verdict (`RESOLVED` / `UNRESOLVED`) and 90-day expiry window. |
| `inspection_knowledge_chunks.standard_code`, `embedding` | `varchar(64)` / `vector(384)` | `NOT NULL` / `NULLABLE` | Indexed TCVN/ISO/EN engineering rules queried by pgvector cosine search. |
| `historical_finding_cases.source_finding_id` | `uuid` | `UNIQUE` | Deduplicated pgvector RAG index link (`asset_category_code`, `defect_label`). |
