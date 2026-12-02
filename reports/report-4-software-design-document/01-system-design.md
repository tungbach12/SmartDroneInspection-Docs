---
title: "Report 4 - System Design"
document_type: report4-sdd-section
weight: 15
source: "report4-software-design-document.docx"
---

# II. Software Design Document

## 1. System Design

### 1.1 System Architecture

The web portal and mobile app reach the inspection backend through Nginx. The system coordinates building inspections and follow-up visits.

![SmartDroneInspection system architecture](assets/diagrams/arch-system-architecture.png)

*Figure 4.1 System Architecture*

**Component responsibilities**

| Component | Technology | Primary Responsibility |
| :--- | :--- | :--- |
| Web Portal | React 19 and TypeScript | Provides web workspaces for all four roles. |
| Customer Mobile App | Flutter | Gives Customers access to inspection services. |
| Proxy and Web Container | Nginx | Routes API requests and serves portal files. |
| API Backend | Java 21 and Spring Boot | Runs the inspection workflow and checks access. |
| Relational Database | PostgreSQL 17 with pgvector | Stores records and supports searches for related cases and standards. |
| Object Storage | MinIO | Stores private documents, media, and reports. |
| AI Inference | FastAPI, YOLO11, and FastEmbed | Detects possible defects and prepares text for similarity searches. |
| Flight Data | SmartDroneHub | Provides read-only flight data and video. |
| Identity Provider | Google OAuth 2.0 | Lets users sign in with Google. |
| Payment Services | Sepay and VNPay | Handle customer payments. Sepay also supports Inspector payouts. |
| External AI Service | OpenAI-compatible API | Provides backup detection and drafts report text. |
| Maps and Geocoding | Google map tiles and Nominatim | Shows building locations and looks up addresses. |

### 1.2 Package Diagram

#### 1.2.1 Backend Package Diagram

![Backend package diagram](assets/diagrams/pkg-backend.png)

*Figure 4.2 Backend Package Diagram*

**Package Descriptions**

| No | Package | Description |
| :---: | :--- | :--- |
| 01 | users | Manages accounts, sign-in, sessions, and Inspector applications and qualifications. |
| 02 | contracts | Manages service requests, quotations, contracts, dispatch, and settlement. |
| 03 | assets | Manages buildings, checkpoints, airspace checks, drone registration, and fleet records. |
| 04 | inspections | Manages permits, field sessions, evidence, findings, reports, and re-inspections. |
| 05 | notifications | Sends in-app notifications and emails about changes in the inspection workflow. |
| 06 | dashboard | Collects the metrics shown in each role's dashboard. |
| 07 | infrastructure | Connects the backend to storage, video processing, AI, flight telemetry, and payment services. |
| 08 | shared | Provides common security rules, error handling, upload validation, and interfaces used across modules. |

#### 1.2.2 Web Portal Package Diagram

![Web portal package diagram](assets/diagrams/pkg-web-portal.png)

*Figure 4.3 Web Portal Package Diagram*

**Package Descriptions**

| No | Package | Description |
| :---: | :--- | :--- |
| 01 | `app` | Defines portal navigation, route access, and the application layout. |
| 02 | `features/landing` | Displays the public home page and links to the role workspaces. |
| 03 | `features/auth` | Provides registration, sign-in, and session recovery. |
| 04 | `features/dashboard` | Shows the work summary and metrics for the signed-in role. |
| 05 | `features/notifications` | Displays alerts and opens the related request, inspection, or report. |
| 06 | `features/admin` | Provides account administration, platform settings, and review queues. |
| 07 | `features/assets` | Provides building management, airspace guidance, and drone registration screens. |
| 08 | `features/contracts` | Provides request, chat, quotation, dispatch, and finance workspaces. |
| 09 | `features/inspections` | Supports permit upload, field sessions, flight data, evidence, and finding review. |
| 10 | `features/reports` | Provides screens for report drafting, review, publication, and customer access. |
| 11 | `features/pets3d` | Displays the optional 3D companion in the portal. |
| 12 | `shared` | Provides common API access, maps, translations, and interface components. |

#### 1.2.3 Mobile App Package Diagram

![Customer mobile app package diagram](assets/diagrams/pkg-mobile-app.png)

*Figure 4.4 Customer Mobile App Package Diagram*

**Package Descriptions**

| No | Package | Description |
| :---: | :--- | :--- |
| 01 | `main.dart` and the app router | Start the app and route Customers to the available screens. |
| 02 | `core` | Provides network access, secure storage, and application settings. |
| 03 | `features/auth` | Handles sign-in and restores sessions for Customer accounts. |
| 04 | `features/dashboard` | Summarizes the Customer's buildings, requests, and inspections. |
| 05 | `features/notifications` | Lists updates and opens the related records. |
| 06 | `features/profile` | Displays account details and language preferences. |
| 07 | `features/assets` | Shows the Customer's buildings, locations, and inspection checkpoints. |
| 08 | `features/contracts` | Lets Customers submit service requests, view details, and send order messages. |
| 09 | `features/inspections` | Shows inspection progress, chat, findings, and published reports. |
| 10 | `shared` and `l10n` | Provide reusable interface components and English and Vietnamese translations. |

### 1.3 REST API Endpoints Summary

All web and Customer mobile clients access backend modules behind Nginx over `/api/v1` JSON and multipart endpoints using JWT bearer authentication, CSRF and CORS protection where applicable, and controller or service-level role, ownership, and assignment guards. Pre-authenticated payment-gateway webhooks verify cryptographic HMAC signatures or bearer API credentials and idempotency keys before mutating financial state.

#### 1.3.1 Identity, Partner Onboarding & Governance (`users` Module)

| Module Endpoint | Method | Role & Ownership Scope | Responsibility |
| :--- | :--- | :--- | :--- |
| `/api/v1/auth`, `/api/v1/auth/oauth2` | `GET`, `POST`, `PATCH` | Public + Authenticated | Customer & partner registration, OTP challenges, credential sign-in, Google OAuth2 exchange, password setup/reset, token rotation, logout-all, and avatar upload. |
| `/api/v1/mobile/auth` | `POST` | `CUSTOMER` (Mobile) | Mobile-specific credential login, initial password setup, refresh rotation, and session termination. |
| `/api/v1/users/me` | `GET`, `PATCH`, `PUT` | Authenticated user | Self-service profile edits, pilot-licence updates, AI fallback preference opt-in/out, and VietQR receiving bank details. |
| `/api/v1/platform/users` | `GET`, `POST`, `PUT`, `PATCH` | `ADMIN` | Account directory, provisioning, role updates, account status toggle, and password reset triggers. |
| `/api/v1/inspector-applications` | `GET`, `POST` | Public + `MANAGER` / `ADMIN` (read-only) | Partner onboarding application intake with front/back citizen ID and licence scans, decision workflow, rejected-scan cleanup, and signed contract archival. |
| `/api/v1/platform/inspectors` | `GET`, `POST`, `PUT`, `DELETE` | `MANAGER`, `ADMIN` (read), owner `INSPECTOR` | Partner roster, profile updates, CCCD/licence/contract preview, A4 contract PDF template generation, and flight log entries. |
| `/api/v1/pilot-license-classes`, `/api/v1/admin/audit-logs` | `GET`, `POST`, `PUT`, `DELETE` | `ADMIN` (`audit-logs` read-only) | Licence class catalogue management and filterable privileged-action audit trail queries. |

#### 1.3.2 Building Assets, Airspace & Drone Fleet (`assets` Module)

| Module Endpoint | Method | Role & Ownership Scope | Responsibility |
| :--- | :--- | :--- | :--- |
| `/api/v1/assets`, `/api/v1/assets/{assetId}` | `GET`, `POST`, `PUT`, `PATCH` | `CUSTOMER` (owner), `MANAGER`, `ADMIN` | Building creation, updates, default checkpoint seeding/locking before first inspection, and building retirement. |
| `/api/v1/assets/{assetId}/documents` | `GET`, `POST` | Owning `CUSTOMER`, `MANAGER`, `ADMIN` | SHA-256 deduplicated reference document uploads and authorized byte-stream downloads. |
| `/api/v1/asset-categories` | `GET`, `POST`, `PUT`, `DELETE` | `ADMIN` (write), Authenticated (read) | Six canonical building categories and standard per-category inspection checkpoint templates. |
| `/api/v1/airspace/zones`, `/api/v1/airspace/evaluate` | `GET`, `POST` | Public + Authenticated | Active Vietnam restricted/no-fly airspace zones and Haversine/polygon coordinate screening. |
| `/api/v1/drones` | `GET`, `POST`, `PUT`, `PATCH` | `INSPECTOR` (owner), `MANAGER`, `ADMIN` | Fleet listing, paged queries, dispatch-eligible drone selection, serviceability transitions (`ACTIVE`/`IN_MAINTENANCE`/`RETIRED`), and registration renewal. |
| `/api/v1/drone-registration-applications` | `GET`, `POST`, `DELETE` | `INSPECTOR` (submit), `MANAGER` (decide), `ADMIN` | Drone registration/resubmission with photos & compliance docs, spec extraction (`presets`/`extract-specs`), and approval/rejection workflow. |
| `/api/v1/drone-document-configs`, `/api/v1/drone-feature-configs` | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` | `ADMIN` (write), Authenticated (read) | Configurable required/optional aircraft documents and technical capabilities evaluated during dispatch. |

#### 1.3.3 Requests, Contracts, Dispatch & Settlement (`contracts` Module)

| Module Endpoint | Method | Role & Ownership Scope | Responsibility |
| :--- | :--- | :--- | :--- |
| `/api/v1/contracts/requests`, `/{requestId}` | `GET`, `POST` | `CUSTOMER`, `MANAGER`, `ADMIN` (read/assign) | Service request creation (one-time/recurring), manager claim, manager assignment/unassignment, and open/quoted cancellation. |
| `.../{requestId}/inspection-items`, `/quote`, `/accept`, `/signed-contract` | `GET`, `PUT`, `POST` | Owning `CUSTOMER` (accept), assigned `MANAGER` | Per-request checkpoints, VND quotation issuance, acceptance snapshot (`depositRate`), paper contract upload, pre-dispatch scan replacement, and download. |
| `.../{requestId}/deposit` | `GET`, `POST` | Owning `CUSTOMER`, assigned `MANAGER`, `ADMIN` (read) | Contract deposit Sepay VietQR link, VNPay checkout URL, pending order cancel, and official A4 deposit receipt PDF. |
| `.../{requestId}/partner-candidates`, `.../occurrences/{occId}/assign` | `POST` | Assigned `MANAGER` | Filtered partner Inspector + drone eligibility lookup, single occurrence assignment, and bulk remaining dispatch. |
| `.../{requestId}/messages`, `/api/v1/contracts/partner-messages` | `GET`, `POST` | Customer <-> Manager / Manager <-> Inspector | Role-isolated Order Chat and private Partner Chat with validated attachments (`<= 10 MiB/file`, `<= 20 MiB/msg`). |
| `.../occurrences/{occId}/accept-report`, `/confirm-payment`, `/sepay`, `/vnpay`, `/record-payout` | `POST`, `GET` | Owning `CUSTOMER`, assigned `MANAGER` | Report acceptance, remaining balance checkout links, unpaid order reset, manual wire collection, and eligible Inspector payouts. |
| `.../refunds`, `.../receivables`, `/finance-history` | `POST`, `GET` | `MANAGER` (refunds/payouts), role-scoped history | 3-bucket commission-only refund workflow, legacy reconciliation, manual receivable recovery, and Customer/Inspector/Manager ledgers. |
| `/api/v1/contracts/admin/finance-settings`, `/api/v1/platform/operations-settings` | `GET`, `PUT` | `ADMIN` (`client-timeout` readable by clients) | Commission rate (`commissionRate`), default deposit rate, payment-due days, gateway flags, minimum lead days, and acceptance timeout hours. |
| `/api/v1/webhooks/sepay`, `/api/v1/webhooks/vnpay` | `POST`, `GET` | Pre-authenticated Gateway Signatures | Idempotent Sepay incoming/outgoing webhooks and VNPay HMAC Return/IPN settlement verification. |

#### 1.3.4 Field Execution, AI & Reports (`inspections`, `notifications`, `dashboard` Modules)

| Module Endpoint | Method | Role & Ownership Scope | Responsibility |
| :--- | :--- | :--- | :--- |
| `/api/v1/inspections`, `/{inspectionId}/flight-permit`, `/schedule`, `/assignment`, `/accept`, `/decline` | `GET`, `POST`, `PUT` | Assigned `INSPECTOR`, assigned `MANAGER`, owner `CUSTOMER` | Queue listings, self-attested flight permits (`APPROVED` / `PENDING_REVIEW` reset), reschedule, reassignment, pre-field withdrawal, and manager recovery. |
| `/api/v1/inspections/{id}/field-sessions`, `/flights` | `GET`, `POST`, `PUT`, `DELETE` | Assigned `INSPECTOR`, staff/owner read | Safety checklists, sortie management, read-only SmartDroneHub telemetry, `SRT`/`CSV`/`KML`/`GPX` import, manual declarations, and session abort. |
| `.../evidence`, `/findings`, `/knowledge-recommendations` | `GET`, `POST`, `PUT`, `DELETE` | Assigned `INSPECTOR` (write), scoped read | Resumable chunked video upload, signed media tickets & Range streaming, YOLO11 + Vision analysis, baseline confirm lock, and hybrid RAG recommendations/drafts. |
| `.../report`, `.../reinspections`, `.../reinspection-verifications` | `GET`, `POST`, `PUT` | `INSPECTOR` (author), non-author `MANAGER` (review/publish), `CUSTOMER` (accept/clarify) | Versioned report assembly, advisory AI summary, direct `Approve & Publish`, payment notice/receipt/report A4 PDFs, clarification, and re-inspection verdicts. |
| `.../inspector-rating`, `/admin/rating-criteria`, `/ai-settings` | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` | `CUSTOMER`/`MANAGER` (rate), `ADMIN` (settings) | Sub-criterion post-completion Inspector ratings, configurable criteria, and AI auto-confirm confidence policy. |
| `/api/v1/notifications`, `/api/v1/dashboard/analytics` | `GET`, `PATCH`, `PUT`, `POST` | Authenticated role/recipient scope | Deduplicated bilingual alerts, unread counters, mark-read updates, and role-specific operational KPIs. |

### 1.4 Deployment & Container Architecture

SmartDroneInspection deploys as a container-composed modular monolith supported by dedicated persistence, object storage, and AI vision runtime services. The single-process Spring Boot application enforces strict synchronous transactional boundaries between PostgreSQL state transitions and MinIO object metadata while keeping video transcoding and LLM or YOLO inference decoupled.

![Deployment and Container Architecture](assets/diagrams/arch-deployment-containers.png)

*Figure 4.5 Deployment and Container Architecture*

| Service Container | Runtime / Stack | Port & Network Boundary | Stateful Storage & Operational Role |
| :--- | :--- | :--- | :--- |
| `frontend-web` / Reverse Proxy | React 19 (Vite) behind Nginx | Public HTTPS `:443` / HTTP `:3000` -> `/api/v1` proxy | Stateless SPA assets; forwards REST, multipart chunking, and Range playback headers cleanly. |
| `backend` | Java 21, Spring Boot 4.1, Spring Modulith | Internal `:8080` (Health: `/actuator/health`) | Core REST API, Flyway migration runner, domain services, Modulith outbox, and scheduled monitors. |
| `postgres` | PostgreSQL 17 with `pgvector` extension | Internal `:5432` | Persistent volume storing `53` application tables, `event_publication`, `flyway_schema_history`, and HNSW vectors. |
| `minio` | S3-Compatible Object Storage | Internal `:9000` (API) / `:9001` (Console) | Private bucket `inspection-evidence` isolating scans, contracts, permits, videos, thumbnails, and cached PDFs. |
| `ai-vision` | Python 3.11 + FastAPI + Ultralytics YOLO11s | Internal `:8000` | Stateless GPU/CPU inference service returning bounding boxes across 5 canonical structural defect classes. |
| `smartdrone-hub` | Companion Ground-Station Telemetry Bridge | Read-only REST/WS bridge (optional) | Supplies live MAVLink status, GPS track coordinates, and post-sortie MP4 clips without aircraft command channels. |

### 1.5 Security, RBAC & Signed Media Ticket Flow

Authorization follows defense-in-depth across JWT stateless verification, Spring Security role checks, and domain service queries verifying `ownerCustomerId`, `inspectorId`, `assignedManagerId`, or report authorship. Binary files stored in MinIO never use public bucket URLs or expose long-lived JWT tokens in HTML `<video>` / `<img>` tags; instead, authorized callers receive short-lived HMAC-signed media tickets bound to the exact `evidenceId` and media variant.

![Security RBAC and Signed Media Ticket Flow](assets/diagrams/arch-security-media-flow.png)

*Figure 4.6 Security RBAC and Signed Media Ticket Flow*

| Control Layer | Enforcement Mechanism | Verification Scope |
| :--- | :--- | :--- |
| Stateless Token & Session Hygiene | Signed JWT + refresh rotation tracking (`auth_sessions`) | Validates cryptographic signature, revocation status, per-account canonical role, and active user status. |
| Separation of Duties & Tenant Scope | Domain policy guards in `contracts`, `assets`, and `inspections` | Enforces `ownerCustomerId == caller`, non-author `MANAGER` report review (`authorId != reviewerId`), and partner-only fleet access. |
| Media Ticket Isolation | Short-lived HMAC token (`5 min` TTL) in `/evidence/{id}/stream` | Scopes byte-range `206 Partial Content` streaming to a single `evidenceId` and variant while keeping JWTs out of URLs. |

### 1.6 Asynchronous Event Outbox, Transcoding & RAG Pipeline

Non-blocking background pipelines decouple heavy media transformation, external email dispatch, periodic timeout and expiry scans, and `384`-dimensional embedding generation from interactive API transactions using Spring Modulith's persistent `event_publication` outbox.

![Asynchronous Outbox, Transcoding and RAG Pipeline](assets/diagrams/arch-async-pipeline.png)

*Figure 4.7 Asynchronous Outbox, Transcoding and RAG Pipeline*

| Pipeline Stage | Trigger / Schedule | Retry & Failure Handling |
| :--- | :--- | :--- |
| Resumable MP4 Transcoding | Multipart upload completion + claim lock (`processing_locked_at`) | Converts raw uploads via FFmpeg into fast-start playable MP4; retains raw object for explicit `/retry-processing`. |
| Post-Publication RAG Indexing | Published report domain event (`@ApplicationModuleListener`) | Computes `384`-dim embeddings for confirmed findings into `historical_finding_cases`; failures retry safely via outbox. |
| Lifecycle & Reminder Monitors | Fixed cron/interval schedules (`PaymentDueExpiry`, `AssignmentTimeout`, licence expiry) | Deduplicates generated notification rows per entity + milestone; mail outages log warnings without rolling back database state. |
### 1.7 Spring Modulith Domain Event Catalog

Inter-module state changes publish strongly typed domain event records through Spring's `ApplicationEventPublisher` backed by the `event_publication` outbox table. Notification listeners and knowledge indexers subscribe via `@ApplicationModuleListener` to guarantee eventual consistency across module boundaries.

| Domain Event | Publisher Module | Downstream Subscribers | Lifecycle & Notification Action |
| :--- | :--- | :--- | :--- |
| `CustomerRegistrationEvent` | `users` | `notifications`, `audit` | Sends bilingual verification & welcome alerts after Customer email signup. |
| `InspectorApplicationSubmittedEvent`, `InspectorOnboardingReviewedEvent`, `InspectorOnboardingUpdatedEvent` | `users` | `notifications`, `audit` | Notifies Managers of new applications; notifies applicants on approval/rejection or profile updates. |
| `PilotLicenseUpdatedEvent`, `UserSecurityAlertEvent` | `users` | `notifications`, `audit` | Dispatches 30/7/1/0-day licence expiry alerts and account security change notices (best-effort SMTP). |
| `DroneApplicationSubmittedEvent`, `DroneApplicationReviewedEvent` | `assets` | `notifications` | Alerts Managers of pending aircraft applications and notifies Inspectors of approval/rejection decisions. |
| `ServiceRequestCreatedEvent`, `ServiceRequestManagerChangedEvent`, `ServiceRequestCancelledEvent` | `contracts` | `notifications`, `audit` | Notifies active Managers on open requests, informs Customer/Manager on reassignment or cancellation. |
| `ServiceQuoteSavedEvent`, `ServiceQuoteAcceptedEvent`, `SignedContractUploadedEvent` | `contracts` | `notifications` | Alerts Customer when quote revisions arrive; notifies Manager on Customer acceptance and contract scan upload. |
| `ContractDepositSettledEvent`, `PartnerHelpRequestedEvent` | `contracts` | `notifications` | Unlocks Step 4 crew dispatch and alerts stakeholders when 30% contract deposit settles or Inspector requests Manager help. |
| `InspectionAssignedEvent`, `InspectionAcceptedEvent`, `InspectionDeclinedEvent` | `inspections` / `contracts` | `notifications`, `audit` | Sends partner assignment offers; notifies Manager on crew confirmation or pre-field withdrawal. |
| `InspectionAssignmentTimedOutEvent`, `InspectionAssignmentRevokedEvent`, `InspectionRescheduledEvent`, `InspectionCancelledEvent` | `inspections` | `notifications`, `audit` | Releases overdue partner offers (`uq_reliability_no_show`), invalidates permits when drift occurs, and updates queues. |
| `InspectionOverdueEvent`, `FlightPermitSubmittedEvent`, `FieldSessionCompletedEvent`, `FieldSessionAbortedEvent`, `FieldSessionForceAbortedEvent`, `FieldSessionHungEvent` | `inspections` | `notifications`, `contracts` | Surfaces permit self-attestation, sortie completion, abort recovery escalation, and hung-session flags. |
| `VideoProcessingFinishedEvent`, `ReportSubmittedEvent`, `ReportWithdrawnEvent`, `ReportReturnedEvent`, `ReportPublishedEvent` | `inspections` | `notifications`, `DroneKnowledgeAI` | Unlocks playback tickets on video completion; triggers HNSW vector finding indexing when `ReportPublishedEvent` fires. |
| `CustomerReportAcceptedEvent`, `ReportClarificationRequestedEvent`, `InspectorRatedEvent` | `contracts` / `inspections` | `notifications`, `audit` | Stamps invoice due deadline on acceptance, routes pre-acceptance clarification notices, and alerts Inspectors of new ratings. |
| `PaymentSettledEvent`, `PaymentOverdueEvent`, `InspectorPayoutSettledEvent`, `OccurrenceRefundEvent`, `InspectorReceivableRecoveryEvent` | `contracts` | `notifications`, `audit` | Transitions payout eligibility after verified `PaymentSettledEvent`, sends single overdue reminder, and logs disbursements/recoveries. |
