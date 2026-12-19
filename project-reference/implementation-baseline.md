---
title: "Implementation Baseline"
weight: 20
---

# Implementation Baseline

Use the checked-out applications and their tests to verify product behaviour. The [SRS](../reports/report-3-software-requirement-specification/03-functional-requirements.md) records user-visible actions. The [design document](../reports/report-4-software-design-document/02-database-design.md) describes their persistence rules. Dated test runs below describe only the indicated snapshots.

## 1. Product scope

| Fact | Value |
|---|---|
| Product | SmartDroneInspection — AI-powered Infrastructure Inspection Management Platform |
| Project code | `GFA26SE139` |
| Group | `FA26SE112` |
| Login roles | **4**: `ADMIN` (Platform Admin), `MANAGER` (Platform Manager), `CUSTOMER` (Customer account holder), `INSPECTOR` (Partner Drone Inspector) |
| Features | 24 features grouped by the [requirements traceability matrix](../reports/report-3-software-requirement-specification/05-requirement-appendix.md) |
| Main flows | MF1 covers access, onboarding and buildings (FE-01 through FE-04, FE-06 and FE-07). MF2 covers quotations, contracts, dispatch and communication (FE-08 through FE-12). MF3 covers permits, field work and findings (FE-13 through FE-17). MF4 covers the ledger, reports, settlement and re-inspection (FE-05 and FE-18 through FE-24). |
| Re-inspection | FE-24 links a follow-up request to an inspection with a published report. The Inspector verifies each source defect against fresh evidence. |
| Automated actors | System, AI Vision and language models |

Each account has a scalar `users.role`. The access token carries a `roles` claim. Services enforce ownership, assignment, qualification and separation of duties in addition to endpoint role checks.

## 2. Backend architecture

| Fact | Value |
|---|---|
| Stack | Java 21, Spring Boot **4.1.0**, Spring Modulith **2.1.1** |
| Modules | 8: `users`, `assets`, `contracts`, `inspections`, `notifications`, `dashboard`, `infrastructure`, `shared` |
| Boundary enforcement | `ModulithArchitectureTest` verifies module dependencies. |
| API base path | `/api/v1` |
| Background work | The backend processes video, checks expiry and distributes notifications. |

Module dependency rules live in each module's `package-info.java` (`@ApplicationModule`), and the
`shared` module exposes named interfaces `api`, `auth`, `config`, `exception`, `storage`.

---

## 3. Database

| Fact | Value |
|---|---|
| Engine | PostgreSQL 17 with the `pgvector` image (`pgvector/pgvector:pg17`) |
| Migrations | 58 SQL files from V1 through V4 and V60 through V113. |
| Migration assertion | `FullDatabaseSchemaMigrationTest` checks the version sequence, table set and selected constraints. |
| Tables | 59 application tables, `event_publication` and `flyway_schema_history` give 61 tables in the public schema. |
| Vector search | Knowledge chunks and historical findings store 384-dimensional vectors for similarity search. |

### Table inventory

The [physical schema](../diagrams/smartdrone-physical-erd.dbml) defines the following application tables and event registry. Flyway maintains its own history table.

| # | Table | Purpose |
|---|---|---|
| 1 | `users` | Single-role account and authentication state |
| 2 | `auth_sessions` | Refresh sessions with rotation (`token_hash`, `previous_token_hash`), per-client |
| 3 | `otp_challenges` | One-time codes for login, registration, password reset |
| 4 | `inspector_applications` | Partner Inspector applications and review |
| 5 | `inspector_profiles` | Inspector profile, licences, partner status |
| 6 | `pilot_license_classes` | UAV licence class catalog used for assignment qualification |
| 7 | `inspector_flight_logs` | Flight log intake (including non-MAVLink) |
| 8 | `inspector_reliability_events` | Assignment/field reliability signals |
| 9 | `asset_categories` | Asset classification catalog |
| 10 | `inspection_items` | Per-asset inspection checkpoints |
| 11 | `airspace_zones` | Geographic boundaries for prohibited and restricted airspace |
| 12 | `assets` | Customer-owned building, location, structural profile and inspection items |
| 13 | `asset_documents` | Uploaded asset documents with SHA-256 checksum and object key |
| 14 | `drones` | Drone records; CHECK enforces exactly one owner scope |
| 15 | `drone_registration_applications` | Inspector drone registration with document and review state |
| 16 | `drone_document_configs` | Admin-configurable required registration documents |
| 17 | `drone_feature_configs` | Admin-configurable drone feature catalog |
| 18 | `contract_template_versions` | Versioned contract templates and availability |
| 19 | `service_request_contract_drafts` | Draft agreements associated with requests and template versions |
| 20 | `service_requests` | Commercial request, Manager assignment and agreement references |
| 21 | `service_request_deposits` | Deposit terms and settlement details per request |
| 22 | `service_request_assets` | Buildings covered by a service request |
| 23 | `service_request_messages` | Order-chat negotiation messages |
| 24 | `service_request_message_attachments` | Chat attachments |
| 25 | `service_request_partner_messages` | Conversation between Manager and Inspector for a service request |
| 26 | `service_request_partner_message_attachments` | Files attached to partner conversations |
| 27 | `service_request_quotes` | Versioned VND quotations |
| 28 | `service_request_quote_items` | Quoted amounts per building and inspection item |
| 29 | `service_request_occurrences` | Scheduled occurrences under a request |
| 30 | `inspections` | Scheduled work, crew, inspection items and lifecycle status |
| 31 | `inspection_flight_permits` | Flight permit and Inspector attestation for an inspection |
| 32 | `field_sessions` | Field work sessions, checklist results and completion state |
| 33 | `field_session_flights` | Individual flight records and telemetry linked to a field session |
| 34 | `flight_airspace_violations` | Airspace events identified during a recorded flight |
| 35 | `evidence` | Photo/video evidence, processing state, object keys, source-video lineage |
| 36 | `evidence_upload_sessions` | Resumable chunked upload state |
| 37 | `findings` | Defect findings, bounding box, model name/confidence, technical notes |
| 38 | `reinspection_defect_verifications` | Re-inspection defect verdicts |
| 39 | `inspection_reports` | Versioned report, status, return reason, AI summary |
| 40 | `inspector_ratings` | Customer feedback for an Inspector |
| 41 | `inspection_messages` | Inspector–Customer per-inspection chat thread |
| 42 | `inspection_message_attachments` | Private MinIO chat attachments |
| 43 | `inspection_knowledge_chunks` | Seeded engineering standards/guidelines with `vector(384)` HNSW |
| 44 | `historical_finding_cases` | Published/benchmark historical defect cases with `vector(384)` HNSW |
| 45 | `service_invoices` | Service invoices |
| 46 | `service_payments` | Payments incl. refunded amount and refund status |
| 47 | `gateway_inbound_transactions` | Idempotent inbound payment webhook audit log |
| 48 | `service_refunds` | Refund allocations; CHECK requires the allocation components to sum to the amount |
| 49 | `inspector_payouts` | Partner payouts |
| 50 | `inspector_receivables` | Amounts owed by Inspectors |
| 51 | `inspector_receivable_recoveries` | Recovery of receivables |
| 52 | `checklist_templates` | Pre-flight / post-flight checklist template rows |
| 53 | `rating_criterion_configs` | Rating criteria and display order |
| 54 | `inspection_finance_settings` | Commission and deposit rates |
| 55 | `platform_ai_settings` | Detection confirmation threshold and activation flag |
| 56 | `platform_operations_settings` | Dispatch acceptance time and scheduling settings |
| 57 | `platform_media_settings` | Image and video processing settings |
| 58 | `notifications` | In-app/email notification with dedupe and read state |
| 59 | `audit_events` | Actor, action, aggregate, before/after status, trace id |
| 60 | `event_publication` | Spring Modulith event publication registry |

## 4. AI

| Fact | Value |
|---|---|
| Primary detector | YOLO11s, self-hosted FastAPI service in `ai-inference/` |
| Model version | `yolo11s`, `mbdd2025-v1` |
| Training data | MBDD2025 UAV building-defect dataset, CC BY 4.0 |
| Classes (fixed order) | `crack`, `leakage`, `abscission`, `corrosion`, `bulge` |
| Inference settings | confidence 0.20, image size 1024 |
| Held-out metrics | 1,448 test images — precision 0.8571, recall 0.7955, mAP50 0.8580, mAP50-95 0.4876 |
| Fallback | OpenAI-compatible vision model when YOLO cannot process an image |
| Routing | `PrimaryWithFallbackInference` as the `@Primary AiInferencePort`, enabled by `AnyAiInferenceProviderEnabledCondition` |
| Per-user opt-out | `users.vision_fallback_enabled`, `PUT /users/me/ai-fallback-preference` |
| Narrative drafting | DroneKnowledgeAI uses up to one historical finding and two guideline references to support a draft. The Inspector reviews the text. |
| PDF rendering | Deterministic HTML template (`ReportHtmlTemplate`, 7 numbered sections) → openhtmltopdf/PdfBox. Not AI-generated. |
| Governance | Admin-only `GET|PUT /inspections/ai-settings`, singleton settings, `rejected_pending_count` analytics |

Per-class metrics are also recorded in `ai-inference/models/training/test_metrics.json`.

---

## 5. Payments

| Gateway | Version / mechanism | Webhook | Default |
|---|---|---|---|
| Sepay (VietQR) | `Authorization: Apikey` header (`MessageDigest.isEqual` SHA-256) | `POST /api/v1/webhooks/sepay` | disabled (`SEPAY_ENABLED=false`) |
| VNPay | API 2.1.0, HMAC-SHA512 | `GET /webhooks/vnpay/ipn`, `/return` | disabled (`VNPAY_ENABLED=false`) |

Both run behind a `Disabled*Gateway` fallback so the application boots with payments off. Payment is
configuration-gated. A Customer who owns the inspection can download the official PDF when the
report is published. Report acceptance starts the payment window; a confirmed settlement enables
receipt access and can make the Inspector payout eligible. The official report PDF and the payment
notice or receipt are separate documents.

---

## 6. Storage and media

- MinIO object storage, bucket `inspection-evidence`, enabled by `app.storage.minio.enabled`.
- Resumable chunked upload sessions; the session state machine is
  `OPEN → COMPLETING → PROCESSING → READY | FAILED | CANCELLED | EXPIRED`.
- FFmpeg normalisation to ≤1920×1080 plus 480px thumbnails; promoted frames preserve source resolution up to 1920 pixels;
  `max-concurrent-jobs: 2`.
- Media access uses HMAC-SHA256 signed tickets (5-minute TTL) so `GET /evidence/{id}/stream` can be
  `permitAll()` while still being protected — required for HTTP Range video playback.

---

## 7. Authentication

- JWT with a `roles` claim; authorities prefixed `ROLE_`.
- Two security filter chains: `browserAuthChain` (`/api/v1/auth/**`, cookie CSRF) and `apiChain`
  (stateless JWT resource server, CSRF disabled).
- Refresh-token rotation recorded in `auth_sessions.previous_token_hash`.
- Rate limiting per IP for OTP and login (`AuthRateLimitFilter`).
- Password policy, Argon2id hashing, forced password change flag.
- Google OAuth2 web and mobile callbacks (`smartdrone://auth/callback`).
- Customer web Sign in offers **Sign in with Google** when the backend has a Google OAuth Web client configured. A verified Gmail address must match an active Customer account. **Sign up with Google** on Create an account creates an active Customer account from a verified, unused Gmail address after the user accepts the Terms & Conditions. Customers can also register through email and OTP verification.
- Customer registration requires an unused email address. The email check ignores letter case and surrounding whitespace. The form flags an existing address before sending OTP or if another registration claims it during verification.
- OTP delivery by email (SMTP) and SMS (Twilio).
- Bootstrap administrator disabled by default (`AUTH_BOOTSTRAP_ENABLED=false`).

#### Customer web Google Sign-In configuration

Set `GOOGLE_CLIENT_ID` on the backend to the OAuth client ID of a **Web application** in Google Cloud. Add each customer web origin to **Authorized JavaScript origins**, including `http://localhost:3000` for local testing and the customer site's HTTPS origin for deployment. Google Identity Services uses the public client ID for this browser flow.

`GET /api/v1/auth/google` returns the public client ID. The browser submits the Google credential to `POST /api/v1/auth/google` with the standard browser CSRF token. The backend verifies the credential using Google's public keys and checks its issuer, audience, validity period, and verified Gmail address before issuing a standard browser session.

`POST /api/v1/auth/google/register` accepts the verified Google credential and explicit terms acceptance with the standard browser CSRF token. It creates one Customer account and issues a browser session. An existing email returns `409 EMAIL_ALREADY_EXISTS`.

For acceptance testing on a configured site, sign up with an unused Gmail address and confirm that the Customer workspace opens. Verify that repeating registration prompts the user to sign in. On the sign-in page, confirm that a registered Customer Gmail address opens the workspace and that unregistered, inactive, and non-Customer accounts remain signed out.

---

## 8. Frontend

| Fact | Value |
|---|---|
| Stack | React 19, strict TypeScript, Vite 8, Material UI 9, React Router 7, TanStack Query 5, react-hook-form 7 + Zod 4, Zustand 5, axios, MapLibre GL |
| Portals | 4 — `admin` (`/admin`), `manager` (`/manager`), `client` (`/client`), `operations` (`/operations`) |
| Sections | The portal policy in `src/app/permissions/accessPolicy.ts` defines section access. The router maps sections to each role’s page. |
| Inspection workspace | Nested routes: `tracking`, `evidence`, `findings`, `report`, `audit`, `review`, `payout`, `settlement`, `permit`, `pre-flight`, `field-session`, `post-flight` |
| Bilingual | English and Vietnamese via `LocaleProvider` |
| Partner Inspector landing section | The public landing page shows **Become a Partner Inspector** below **About us**. **Create an account** opens the Customer sign-up form at `/register`. Prospective Inspectors can open the reviewed application at `/inspector/register` via **Register as Inspector** on the Inspector sign-in screen. |
| Registration expiry validation | Web Inspector applications and drone registrations accept expiry dates after the browser's current calendar date. The Inspector submission API requires a future `pilotLicenseExpiresAt` instant and rejects missing or expired values before OTP verification. Drone registration APIs validate the registration expiry instant on submission and resubmission. |

### Navigation and access

See the [screen matrix](../reports/report-3-software-requirement-specification/03-functional-requirements.md) for all four roles. Admin manages platform accounts and reviews contract versions, flight logs and finance history. The Manager opens the partner roster through Partner network and handles reconciliation and payouts in Finance & payouts. Customer and Inspector views use account ownership and inspection assignment respectively. The Reports directory is an Admin view. Other users open a report through its inspection.

## 9. Mobile

| Fact | Value |
|---|---|
| Scope | **Customer-only portal.** `session_provider.dart` enforces `isCustomer` and bounces every other role to `/login`. |
| Stack | Flutter, Riverpod 3, GoRouter 18, Dio 5, flutter_secure_storage |
| Workspaces | Sign-in and registration, buildings, service requests, order chat, inspections, finance history, account and notifications |
| Bottom navigation | 5 branches — Dashboard, Assets, Requests, Inspections, Account |
| Inspection detail tabs | Tracking, Official Report, Settlement |
| Bilingual | English and Vietnamese |

The Customer app supports text messages in order chat. Customers can pay the contract deposit through Sepay VietQR or VNPay.

## 10. Deployment

| Component | Detail |
|---|---|
| Backend compose | 5 services — `postgres` (`pgvector/pgvector:pg17`, 5432), `minio` (9000/9001), `ai-inference` (8000), `smartdronehub` (8090 + 14551/udp), `backend` (8080) |
| Frontend compose | `web` — nginx serving the built SPA, `WEB_PORT` (80 default, 18080 on the deployment host) |
| Shared network | `backend_smartdroneinspection-network` (external to the frontend stack) |
| Backend image | Multi-stage Maven build → Temurin 21 JRE Alpine, `ffmpeg` installed, non-root user |
| Frontend → backend | Vite dev proxy `/api → localhost:8080`; nginx `/api/ → backend:8080` with buffering off for uploads |
| Profiles | `application.yml` (dev defaults) and `application-prod.yml` (secure cookies, Swagger off) |

---

## 11. Test evidence from 20 November 2026

| Suite | Measure | Result |
|---|---|---|
| Backend | Classes with `@Test` | 119 |
| Backend | `@Test` methods | 610 |
| Backend | Tests executed | **971, 0 failures, 0 errors, 0 skipped** (`.\mvnw.cmd verify`, 2026-11-20; Spotless, Modulith & JaCoCo gates met) |
| Backend | Stack | JUnit 6, AssertJ, Mockito, Testcontainers (PostgreSQL + MinIO) |
| Frontend | Test files / cases | 97 files (`93` passed, `4` skipped) / `724` tests (`720` passed, `4` skipped, `0` failed) (Vitest, 2026-11-20) |
| Mobile | Test files / cases | 56 tests passed, 0 failures (`flutter test`, 2026-11-20) |
