---
title: "Report 4 - Database Design"
document_type: report4-sdd-section
weight: 25
source: "report4-software-design-document.docx"
---

## 2. Database Design

PostgreSQL stores 59 application tables alongside the Spring Modulith event publication registry (60 tables in total). MinIO stores private contracts, permits, inspection evidence, and report PDFs. The backend authorizes file access through the associated record.

### 2.1 Database Design Diagram

![Full physical database schema across 60 PostgreSQL tables](assets/diagrams/smartdrone-physical-erd-compact.png)

*Figure 4.10 Database Design Diagram*

The compact overview diagram shows all 59 application tables, their columns, data types, nullability indicators, primary keys, and foreign-key relationships across the PostgreSQL 17 schema, alongside the Spring Modulith event registry (`event_publication`). A fork indicates multiple related rows and key badges mark primary and foreign key columns. Section 2.2 lists every table along with its primary key and foreign-key references.

### 2.2 Table Descriptions

| No | Table | Description |
| :---: | :--- | :--- |
| 01 | `users` | Stores user accounts, sign-in information, and assigned single role (`role`). Customer accounts own their buildings and requests.<br>Primary key: `id`<br>Foreign keys: None |
| 02 | `inspector_profiles` | Stores approved Inspector qualifications, front and back citizen ID image references, partner agreement details, and payout information.<br>Primary key: `user_id`<br>Foreign keys: `user_id`, `approved_by_user_id` to `users.id` |
| 03 | `inspector_applications` | Stores prospective Inspectors' applications, required front and back citizen ID image references, and the Manager's review decision.<br>Primary key: `id`<br>Foreign keys: `reviewed_by_user_id`, `approved_user_id` to `users.id` |
| 04 | `otp_challenges` | Records one-time codes and their expiry for sign-in, registration, and password reset.<br>Primary key: `id`<br>Foreign keys: `user_id` to `users.id` |
| 05 | `auth_sessions` | Tracks sign-in sessions, token renewal, and revocation.<br>Primary key: `id`<br>Foreign keys: `user_id` to `users.id` |
| 06 | `inspector_flight_logs` | Records flights declared or recorded for an Inspector.<br>Primary key: `id`<br>Foreign keys: `inspector_user_id`, `recorded_by_user_id` to `users.id` |
| 07 | `drone_registration_applications` | Stores an Inspector's drone registration documents and the review outcome.<br>Primary key: `id`<br>Foreign keys: `inspector_user_id`, `reviewed_by_user_id` to `users.id`, `drone_id` to `drones.id` |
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
| 21 | `service_requests` | Stores the request, assigned Manager, accepted terms snapshot, inspection checkpoints, and current contract draft metadata.<br>Primary key: `id`<br>Foreign keys: `asset_id` to `assets.id`, `(accepted_quote_id, id)` to `service_request_quotes.(id, request_id)`, `owner_customer_id`, `assigned_manager_id`, `accepted_by_user_id`, `manager_assigned_by_user_id` to `users.id`, `source_inspection_id` to `inspections.id`, `contract_template_version_id` to `contract_template_versions.id`, `contract_draft_version_id` to `service_request_contract_drafts.id` |
| 22 | `service_request_deposits` | Stores 1:1 contract deposit terms, checkout order code, gateway method, and confirmation timestamp for a request.<br>Primary key: `request_id`<br>Foreign keys: `request_id` to `service_requests.id` |
| 23 | `service_request_assets` | Links each building in a single-building or multi-building service request in display order.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `asset_id` to `assets.id` |
| 24 | `service_request_messages` | Stores order messages between the Customer and the assigned Manager.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `author_user_id` to `users.id` |
| 25 | `service_request_message_attachments` | Links a file in private storage to an order message.<br>Primary key: `id`<br>Foreign keys: `message_id` to `service_request_messages.id` |
| 26 | `service_request_quotes` | Stores the current price, schedule anchor, required drone capabilities, and scope.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `issued_by_user_id`, `updated_by_user_id` to `users.id` |
| 27 | `service_request_quote_items` | Records the building, checkpoint, price and minimum photo and video counts for a quotation line.<br>Primary key: `id`<br>Foreign keys: `quote_id` to `service_request_quotes.id`, `asset_id` to `assets.id` |
| 28 | `service_request_occurrences` | Records each scheduled building visit, allocated contract deposit share, and its assigned Inspector, drone, and inspection.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `asset_id` to `assets.id`, `inspector_id`, `last_timeout_inspector_id` to `users.id`, `drone_id` to `drones.id`, `inspection_id` to `inspections.id` |
| 29 | `service_invoices` | Stores the agreed VND fee and platform commission rate applied to each scheduled visit.<br>Primary key: `occurrence_id`<br>Foreign keys: `occurrence_id` to `service_request_occurrences.id` |
| 30 | `service_payments` | Tracks gateway order codes, settlement status, due dates, and refund totals.<br>Primary key: `occurrence_id`<br>Foreign keys: `occurrence_id` to `service_invoices.occurrence_id` |
| 31 | `inspector_payouts` | Tracks when an Inspector is eligible for payment and records the settlement or refund hold.<br>Primary key: `occurrence_id`<br>Foreign keys: `occurrence_id` to `service_invoices.occurrence_id`, `inspector_id`, `payout_recorded_by_user_id` to `users.id` |
| 32 | `service_refunds` | Records refund status, monetary allocation, and transfer reference.<br>Primary key: `id`<br>Foreign keys: `occurrence_id` to `service_payments.occurrence_id`, `allocation_reconciled_by_user_id`, `initiated_by_user_id`, `completed_by_user_id`, `cancelled_by_user_id` to `users.id` |
| 33 | `inspector_receivables` | Records amounts recoverable from an Inspector when a refund follows a completed payout.<br>Primary key: `id`<br>Foreign keys: `refund_id` to `service_refunds.id`, `occurrence_id` to `service_request_occurrences.id`, `inspector_id`, `recorded_by_user_id` to `users.id` |
| 34 | `inspector_receivable_recoveries` | Records collections against the outstanding Inspector receivable.<br>Primary key: `id`<br>Foreign keys: `receivable_id` to `inspector_receivables.id`, `recorded_by_user_id` to `users.id` |
| 35 | `inspections` | Records the inspection schedule, assigned Inspector and drone, selected checkpoints, agreed media requirements in `inspection_item_requirements`, and progress.<br>Primary key: `id`<br>Foreign keys: `asset_id` to `assets.id`, `inspector_id`, `owner_customer_id`, `declined_by_inspector_id` to `users.id`, `drone_id` to `drones.id`, `source_inspection_id` to `inspections.id` |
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
| 49 | `historical_finding_cases` | Stores published findings and anonymized examples scoped by `owner_customer_id` for comparison with new findings.<br>Primary key: `id`<br>Foreign keys: None |
| 50 | `gateway_inbound_transactions` | Records authenticated payment notifications and helps detect duplicate events.<br>Primary key: `id`<br>Foreign keys: None |
| 51 | `inspection_flight_permits` | Links an inspection to its permit, validity period, and the Inspector's declaration.<br>Primary key: `inspection_id`<br>Foreign keys: `inspection_id` to `inspections.id`, `uploaded_by`, `verified_by` to `users.id` |
| 52 | `field_session_flights` | Records each flight in a field session, including telemetry provenance, timing, route, diagnostic debug logs, and video.<br>Primary key: `id`<br>Foreign keys: `field_session_id` to `field_sessions.id`, `inspection_id` to `inspections.id`, `flight_video_evidence_id` to `evidence.id` |
| 53 | `flight_airspace_violations` | Records geofence proximity warnings and restricted airspace breaches during flights.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `field_session_id` to `field_sessions.id`, `flight_id` to `field_session_flights.id`, `inspector_id`, `acknowledged_by_user_id` to `users.id`, `drone_id` to `drones.id` |
| 54 | `service_request_partner_messages` | Stores coordination messages between the Manager and Inspector for a request.<br>Primary key: `id`<br>Foreign keys: `request_id` to `service_requests.id`, `inspector_id`, `author_user_id` to `users.id` |
| 55 | `service_request_partner_message_attachments` | Links a private file to a partner message.<br>Primary key: `id`<br>Foreign keys: `message_id` to `service_request_partner_messages.id` |
| 56 | `inspector_ratings` | Records Customer and Manager scores for the Inspector after an inspection.<br>Primary key: `id`<br>Foreign keys: `inspection_id` to `inspections.id`, `inspector_id`, `rater_user_id` to `users.id` |
| 57 | `rating_criterion_configs` | Defines the rating criteria shown to Customers and Managers.<br>Primary key: `id`<br>Foreign keys: None |
| 58 | `contract_template_versions` | Stores a private document version for a contract type. Version numbers are unique within each type. A partial unique index limits each type to one active version. A deleted template must be inactive.<br>Primary key: `id`<br>Foreign keys: `created_by_user_id`, `deleted_by_user_id` to `users.id` |
| 59 | `service_request_contract_drafts` | Records a draft file and its source template. Each draft number is unique within its request.<br>Primary key: `id`<br>Foreign keys: `service_request_id` to `service_requests.id`, `template_version_id` to `contract_template_versions.id`, `created_by_user_id` to `users.id` |
| 60 | `event_publication` | Tracks Spring Modulith event delivery to each listener, including completion and retry details.<br>Primary key: `id`<br>Foreign keys: None |

**Framework tables**

The dictionary covers the 59 application tables and the Spring Modulith event registry. Flyway maintains a separate schema installation history in `flyway_schema_history`.

**Integrity rules**

The accepted quotation and its request share a composite reference. The database rejects a quote selected from another request. Template and draft references retain the source of the signed agreement. An inspection stores a checkpoint snapshot so later edits to catalog pricing and media defaults preserve the terms of dispatched work.

An inspection and version number identify one report version. The service checks authorship and review authority before publication. The gateway and external transaction ID identify incoming payment events. Settlement also requires a matching order and amount.
