---
title: "Report 4 - System Design"
document_type: report4-sdd-section
weight: 15
source: "report4-software-design-document.docx"
---

# II. Software Design Document

## 1. System Design

### 1.1 System Architecture

![SmartDroneInspection system architecture](assets/diagrams/arch-system-architecture.png)

*Figure 4.1 System Architecture*

**Component responsibilities**

| Component | Technology | Primary Responsibility |
| :--- | :--- | :--- |
| Web Portal | React 19 and TypeScript | Provides web workspaces for Customer, Manager, Inspector, and Admin roles. |
| Customer Mobile App | Flutter | Gives Customers mobile access to buildings, requests, payments, reports, and alerts. |
| Proxy and Web Container | Nginx | Terminates client HTTPS and WebSocket traffic, serves static web assets, and proxies API calls. |
| API Backend | Java 21 and Spring Boot | Executes inspection workflows, access control, WebSocket updates, and scheduled checks. |
| Relational Database | PostgreSQL 17 with pgvector | Stores transactional data and vector embeddings for historical cases and engineering standards. |
| Object Storage | MinIO | Stores private documents, field captures, transcoded videos, and published PDF reports. |
| AI Inference | FastAPI, YOLO11, and FastEmbed | Runs defect detection and generates text embeddings for similarity search. |
| Identity Provider | Google OAuth 2.0 | Authenticates Customer sign-in via Google accounts. |
| Payment Services | Sepay and VNPay | Collects Customer deposits and fees via VietQR webhooks and checkout gateways, and settles Inspector payouts. |
| External AI Service | OpenAI (LLM & Vision) | Provides optional vision fallback detection and drafts report narratives. |
| SMTP Email | SMTP over TLS | Delivers verification codes and operational alert emails. |
| Weather API | Open-Meteo | Supplies site weather forecasts queried by the API Backend for flight planning. |
| Maps and Geocode | Google Maps tiles and OpenStreetMap | Renders building maps and resolves street addresses directly in the Web Portal. |

#### 1.1.1 Client Applications

- **Web Portal (`React 19`, `TypeScript`)**: Serves Customer, Manager, Inspector, and Admin workspaces for asset onboarding, quotations, dispatch, field evidence review, reporting, settlement, and platform governance.
- **Customer Mobile App (`Flutter`)**: Supports Customer registration, email OTP and Google sign-in, building management, service requests, online payments, report clarification or acceptance, and Inspector ratings.

#### 1.1.2 Spring Boot Backend

- **Modular Monolith (`Java 21`, `Spring Boot 4.1`)**: Exposes role-guarded REST endpoints with JWT authentication and enforces business invariants across `users`, `assets`, `contracts`, `inspections`, `notifications`, and `dashboard`.
- **Real-Time & Background Jobs**: Pushes live inspection and notification events over native WebSockets and runs background media transcoding plus scheduled expiry and overdue checks.

#### 1.1.3 Data and Self-Hosted Services

- **Oracle Cloud VPS Runtime**: Nginx reverse-proxies incoming client HTTPS and WSS traffic to the static Web Container and API Backend while keeping PostgreSQL (`pgvector`), MinIO, and AI Inference on the private container network.
- **Persistence & Inference**: PostgreSQL stores relational records and 384-dimensional RAG embeddings; MinIO stores signed media and PDFs; FastAPI serves `YOLO11` detection and `FastEmbed` embeddings over internal HTTP.

#### 1.1.4 External Services

- **Auth, Payments & Messaging**: Integrates with Google OAuth 2.0 for mobile login, Sepay VietQR and VNPay for deposits, settlements, webhooks, and payouts, and SMTP over TLS for OTP and alert delivery.
- **AI, Weather & Mapping**: Uses OpenAI for backup vision analysis and narrative drafting, Open-Meteo for backend weather checks, and Google Maps tiles plus OpenStreetMap Nominatim directly from the Web Portal.

#### 1.1.5 Runtime Communication Flow

Clients communicate with Nginx Proxy over HTTPS and WSS, which forwards internal HTTP and WebSocket traffic to the Web Container and API Backend. The API Backend persists state via JDBC, manages binary files via S3 API, calls internal AI Inference over HTTP, and integrates with external providers over HTTPS, OAuth 2.0, SMTP over TLS, and signed payment webhooks, while Web Portal fetches map tiles and geocoding directly over HTTPS.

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

#### 1.2.2 Frontend Package Diagram

![Web portal package diagram](assets/diagrams/pkg-web-portal.png)

*Figure 4.3 Frontend Package Diagram*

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
| 11 | `shared` | Provides common API access, maps, translations, and interface components. |

#### 1.2.3 Mobile Package Diagram

![Customer mobile app package diagram](assets/diagrams/pkg-mobile-app.png)

*Figure 4.4 Mobile Package Diagram*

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

### 1.3 Activity Diagram

#### 1.3.1 Customer Enrollment and Building Eligibility Activity Diagram

![Customer Enrollment and Building Eligibility](assets/diagrams/act-mf1a-customer-onboarding.png)

*Figure 4.5 Customer Enrollment and Building Eligibility*

**Account and site decisions**

| Step | Input | Decision |
| :--- | :--- | :--- |
| Enrollment | Account and organization details | The registration service validates the email and password and applies the OTP policy. |
| Building entry | Owner, position and footprint | The asset service evaluates the location when the Customer registers a building. |
| Screening | Airspace classification | A prohibited location blocks the building entry. A restricted location carries an advisory into planning. |

#### 1.3.2 Partner and Drone Readiness Activity Diagram

![Partner and Drone Readiness](assets/diagrams/act-mf1b-partner-drone.png)

*Figure 4.6 Partner and Drone Readiness*

The Manager checks the application and the drone registration separately. An approved partner can submit a drone for review. Dispatch also checks availability and Inspector qualifications for the proposed visit.

#### 1.3.3 Quotation and Dispatch Activity Diagram

![Quotation and Dispatch](assets/diagrams/act-mf2-commercial-dispatch.png)

*Figure 4.7 Quotation and Dispatch*

The accepted quotation fixes the scope for each building. The Manager records the signed agreement and the Customer pays the deposit. An expired or declined assignment returns the visit to the Manager for another offer.

#### 1.3.4 Field Work and Evidence Activity Diagram

![Field Work and Evidence](assets/diagrams/act-mf3-permit-field-ai.png)

*Figure 4.8 Field Work and Evidence*

The Inspector attests to the permit. The application checks the document and dates. A different drone or a visit outside the declared window requires another review. The Inspector controls the aircraft and confirms the findings that form the report baseline.

#### 1.3.5 Official Publication and Settlement Activity Diagram

![Official Publication and Settlement](assets/diagrams/act-mf4-report-finance.png)

*Figure 4.9 Official Publication and Settlement*

The Manager can return a submission with a reason or approve it for immediate publication. The Customer can request clarification up to twice per inspection. Acceptance starts the payment window. Settlement and refund checks determine when the Inspector can receive a payout.
