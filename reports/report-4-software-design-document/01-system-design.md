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

Nginx serves the public portal and routes API requests to the backend. PostgreSQL and MinIO sit behind the backend, which checks role and record scope before returning data or private files. The playback sequence in FE-15 shows how these checks apply to signed URLs.

Domain events drive workflow notifications in FE-12. Video processing runs after the evidence transaction commits, and published findings support the reference retrieval in FE-17.

### 1.2 Package and Runtime Views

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

#### 1.2.4 Deployment and Service Boundaries

![Deployment and Service Boundaries](assets/diagrams/arch-deployment-containers.png)

*Figure 4.5 Deployment and Service Boundaries*

The web and Customer mobile clients reach the application through Nginx. The backend coordinates the inspection lifecycle and calls private storage, the database, and provider adapters. SmartDroneHub supplies flight telemetry and media to the field workflow. Application services own the inspection and payment decisions, while adapters translate each provider's protocol.

#### 1.2.5 Record Access and Private Media

![Record Access and Private Media](assets/diagrams/arch-access-and-media.png)

*Figure 4.6 Record Access and Private Media*

The API validates the caller and checks access to the target record. Customer ownership, Inspector assignment, and the Manager's scope have separate checks. The media ticket binds the viewer, evidence item, and variant. The stream endpoint checks the ticket and the viewer's current scope before serving the requested byte range.

#### 1.2.6 Background Events and Processing

![Background Events and Processing](assets/diagrams/arch-background-processing.png)

*Figure 4.7 Background Events and Processing*

Committed workflow changes can trigger notification delivery and related background work. Video upload records the evidence before the worker transcodes it. The worker records success or failure so the source can support a retry. Notification listeners use the recipient and event identity to deduplicate delivery. Published findings support the retrieval view in FE-17.

#### 1.2.7 Platform Governance and Analytics

| Workspace | Backend responsibility | Design rule |
| :--- | :--- | :--- |
| Platform Users | Manages accounts, roles, account status, and password resets. | Account operations enforce the caller's role and target account scope. |
| Audit Logs | Lists and searches recorded audit events. | The Admin interface reads events for traceability. |
| Operations Settings | Stores assignment acceptance time, request lead time, and API timeout settings. | Request and assignment flows use the relevant operations policy. |
| Finance and Commission | Stores platform finance policy and available payment gateways. | Accepted terms retain the rates that apply to the visit. |
| AI and Model Performance | Stores the detection confirmation threshold and exposes model analytics. | The findings service applies the saved policy when it processes candidates. |
| Role Dashboards | Queries and summarizes data for the signed-in role. | Each dashboard query applies the caller's record scope before aggregating metrics. |
