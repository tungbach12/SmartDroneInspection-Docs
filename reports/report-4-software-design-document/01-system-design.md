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

All web and Customer mobile clients access backend modules behind Nginx over `/api/v1` JSON endpoints using role, ownership, and assignment guards (with pre-authenticated webhook routes verified cryptographically).

| Endpoint Prefix | Owning Module | Short Description |
| :--- | :--- | :--- |
| `/api/v1/auth`, `/api/v1/auth/oauth2` | `users` | Browser sign-in, OTP verification, password reset, token refresh, and Google OAuth2 callback. |
| `/api/v1/mobile/auth` | `users` | Customer-only mobile sign-in, registration, OTP verification, Google Sign-In, and session refresh. |
| `/api/v1/users/me`, `/api/v1/platform/users`, `/api/v1/admin/audit-logs` | `users` | Self-service profile updates, Admin account management, and read-only audit log queries. |
| `/api/v1/inspector-applications`, `/api/v1/platform/inspectors`, `/api/v1/pilot-license-classes` | `users` | Partner Inspector onboarding with citizen ID scans, qualification and agreement management, and licence class catalogue. |
| `/api/v1/assets`, `/api/v1/assets/{assetId}/documents`, `/api/v1/asset-categories`, `/api/v1/airspace` | `assets` | Building registry, reference documents, category checkpoint templates, and Vietnam airspace screening. |
| `/api/v1/drones`, `/api/v1/drone-registration-applications`, `/api/v1/drone-document-configs`, `/api/v1/drone-feature-configs` | `assets` | Inspector drone applications, specification extraction, fleet serviceability, and Admin compliance rules. |
| `/api/v1/contracts/requests` | `contracts` | Service requests, VND quotations, signed contracts, online deposits, crew dispatch, settlements, payouts, and refunds. |
| `/api/v1/contracts/partners`, `/api/v1/contracts/partner-messages` | `contracts` | Partner dispatch candidate matching and private Manager–Inspector coordination chat. |
| `/api/v1/contracts/admin/finance-settings`, `/api/v1/platform/operations-settings` | `contracts` | Admin configuration of commission, tax, deposit rate, payment due window, and assignment timeout. |
| `/api/v1/webhooks/sepay`, `/api/v1/webhooks/vnpay` | `contracts` | Verified payment-gateway webhooks and Return or IPN callbacks for Customer settlement and Sepay payouts. |
| `/api/v1/inspections`, `/api/v1/inspections/{inspectionId}` | `inspections` | Inspection queues, re-inspections, flight permits, evidence uploads, AI findings confirmation, and report lifecycle. |
| `/api/v1/inspections/{inspectionId}/field-sessions`, `/api/v1/inspections/{inspectionId}/flights` | `inspections` | Pre- and post-flight checklists, field session lifecycle, live telemetry, and flight log imports. |
| `/api/v1/inspections/{inspectionId}/messages`, `/api/v1/inspections/messages/threads` | `inspections` | Per-inspection Customer–Inspector coordination chat and attachment retrieval. |
| `/api/v1/inspections/{inspectionId}/inspector-rating`, `/api/v1/ratings/criteria`, `/api/v1/admin/rating-criteria` | `inspections` | Customer and Manager post-completion Inspector ratings and Admin rating-criteria configuration. |
| `/api/v1/inspections/ai-settings` | `inspections` | Admin settings for AI defect auto-confirm thresholds and secondary Vision fallback controls. |
| `/api/v1/notifications` | `notifications` | Role-scoped in-app alerts, unread counters, mark-read updates, and mark-all-read synchronization. |
| `/api/v1/dashboard` | `dashboard` | Role-scoped operational KPIs, pending action queues, and dashboard metrics for all four portals. |
