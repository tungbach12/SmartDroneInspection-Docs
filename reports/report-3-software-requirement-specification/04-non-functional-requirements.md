---
title: "Report 3 - Non-Functional Requirements"
document_type: report3-srs-section
weight: 45
source: "report3-software-requirement-specification.docx"
---

## 4. Non-Functional Requirements

### 4.1 External Interfaces

This section defines the external boundary interfaces through which human actors, drone telemetry sources, and third-party services interact with SmartDroneInspection. External responses inform platform workflows but never bypass internal authorization, validation, or human confirmation rules.

#### 4.1.1 User Interfaces

- **Responsive Web Portals (`ADMIN`, `MANAGER`, `CUSTOMER`, `INSPECTOR`).** The service operates through four role-dedicated web portals supporting desktop (`1600×1000` reference layout) and mobile browser viewports across current Chromium, Firefox, Safari, and Edge releases.
- **Role-Isolated Navigation & Bilingual Presentation.** Navigation routes are filtered strictly by the authenticated user's single role; unauthorized routes are absent rather than merely visually hidden. All user-facing labels, validation hints, toast messages (`MSG01`–`MSG50`), and notifications support English (`en`) and Vietnamese (`vi`) without altering authorization or route identifiers.
- **Customer Native Mobile Interface (`CUSTOMER` only).** A mobile application on Android and iOS provides Customer self-registration, sign-in, OTP, and Google sign-in, building registration with airspace screening, service request creation and quotation acceptance, Order and Inspection chat, inspection tracking, published report viewing, Inspector rating, VietQR and VNPay checkout (including contract deposits and deposit receipt viewing), downloadable payment-notice and receipt PDFs, and collapsible `DroneKnowledgeAI` references. Field-session control, evidence upload, and staff workflows execute on the dedicated Web portals.
- **Advisory vs. Official Visual Separation.** AI-generated defect bounding boxes, drafted finding notes, report executive summaries, and airspace screening banners are visually badged as advisory, separating them from human-confirmed findings, published reports, and statutory aviation permits.

| Portal / Client Interface | Authorized Roles | Supported Media & Layout Constraints | Localization & Theme Controls |
| --- | --- | --- | --- |
| **Customer Web Portal** | `CUSTOMER` | Responsive desktop & tablet workspace, interactive airspace map pin and footprint overlay, 3-step inspection stepper, inline PDF preview | Dynamic English & Vietnamese switcher; Light & Dark theme persistence |
| **Operations Web Portal** | `INSPECTOR` | 7-step mission workspace, resumable drag-and-drop media intake, AI bounding-box canvas toggle, VietQR bank account profile editor | Dynamic English & Vietnamese switcher; Light & Dark theme persistence |
| **Management Web Portal** | `MANAGER` | Partner & drone review queues, 4-step request, contract, and dispatch board, Partner eligibility filters, revenue ledger & refund console | Dynamic English & Vietnamese switcher; Light & Dark theme persistence |
| **Governance Web Portal** | `ADMIN` | Platform overview telemetry, asset category & flight configuration catalogs, commission, deposit, lead-time, AI, and rating settings, audit log viewer | Dynamic English & Vietnamese switcher; Light & Dark theme persistence |
| **Customer Mobile Application** | `CUSTOMER` | Portrait navigation across Home, Assets, Requests, Inspections, and Account tabs, VietQR QR presentation, VNPay deep-link return | Dynamic English & Vietnamese switcher; Light & Dark theme persistence |

#### 4.1.2 Hardware and Telemetry Interfaces

- **Aircraft Photographic & Video Sensors (Indirect File Intake).** The service avoids proprietary drone hardware lock-in and accepts standard `JPEG`, `PNG`, and `WEBP` building photographs (`<= 10 MB`) and MP4 mission video (`<= 2 GiB`). Available EXIF capture timestamps, camera orientation, and GPS coordinates are preserved when present and disclosed explicitly as unavailable when absent.
- **Offline Flight Log Formats.** When live ground-station streaming is unavailable, the platform ingests exported `SRT`, `CSV`, `KML`, and `GPX` flight logs (`<= 15 MB`), normalizing available latitude, longitude, altitude, speed, heading, battery, and timestamp series while keeping unavailable sensor fields unpopulated.
- **SmartDroneHub Ground-Station Integration.** During an active field session, an optional ground-station hub supplies read-only flight status, flight mode, GPS coordinates, altitude, speed, heading, battery level, waypoint progress, gimbal state, and mission MP4 video. The interface is strictly unidirectional: SmartDroneInspection never transmits flight actuation, takeoff, landing, or waypoint commands to aircraft.

| Hardware / Telemetry Feed | Transport / Format | Capacity & Freshness Limits | Provenance & Fallback Rules |
| --- | --- | --- | --- |
| **Site Inspection Photographs** | `JPEG`, `PNG`, `WEBP` upload | Max `10 MB` per file | Preserves EXIF timestamp and GPS metadata when embedded |
| **Flight Inspection Video** | `MP4` resumable chunk upload | Max `2 GiB` per file (`10 MiB` chunks) | Background streamable transcoding; retains source for explicit retry |
| **Offline Flight Logs** | `SRT`, `CSV`, `KML`, `GPX` import | Max `15 MB` per file | Tagged with file provenance; missing telemetry series shown as unavailable |
| **Accountable Manual Declaration** | Inspector Web form submission | Explicit reason, altitude, and duration | Clearly badged as Inspector-declared when telemetry logs are absent |

#### 4.1.3 Software and External Service Interfaces

| External Interface | Role in Lifecycle | Contract & Degraded-Mode Behaviour |
| --- | --- | --- |
| **Primary AI Defect Detection Service** | Candidate defect inference | Accepts inspection imagery and returns bounding boxes, labels across the five building defect classes (`crack`, `leakage`, `abscission`, `corrosion`, `bulge`), and confidence scores. Failures degrade gracefully to secondary fallback or manual finding entry. |
| **OpenAI-Compatible Vision & Narrative LLM** | Secondary detection fallback & advisory drafting | Invoked for secondary detection only when the primary detector returns empty or unavailable and the acting user enables AI assistance in Account Settings; drafts bilingual finding notes and single-shot report summaries strictly marked advisory. |
| **Semantic Vector Retrieval (`DroneKnowledgeAI`)** | Historical case & engineering standard retrieval | Indexes confirmed findings at report publication and performs customer-isolated similarity lookup over prior cases and seeded standards; automatically falls back to keyword matching when vector search is unavailable. |
| **Sepay VietQR & VNPay Gateways** | Online Customer settlement & Inspector VietQR payout | Configuration-gated online gateways. Generates VietQR or hosted checkout payloads, verifies cryptographic signatures or authenticated transfer notifications before marking `Paid`, records redundant or late callbacks idempotently, and supports authorized manual settlement when disabled. |
| **Google OAuth2 Identity Service** | Federated sign-in | Authenticates verified active accounts for Web and Customer Mobile while enforcing platform role assignment, account status checks, and session-rotation controls. |
| **Private Object Storage & SMTP Mail** | Document and media persistence & email notices | Private bucket storage isolates permits, contracts, evidence, and PDFs behind server authorization and signed media tickets; SMTP email alerts run best-effort asynchronously so business transactions remain atomic even if mail delivery fails. |

#### 4.1.4 Communications and Data Exchange Interfaces

- **Transport & API Boundary.** Client-to-server traffic runs over HTTPS with TLS using typed JSON payloads and standardized, localized validation and problem messages (`MSG01`–`MSG50`).
- **Webhook & Callback Integrity.** Payment gateway notifications (`Sepay` and `VNPay`) are accepted only after cryptographic signature or credential verification, receiving-account validation, exact whole-VND amount verification, and idempotent order-reference matching (`BR-45`, `BR-47`).
- **Large-Media Transfer & Streaming.** Video uploads up to `2 GiB` use resumable `10 MiB` chunked transfers that resume from confirmed offsets after network interruption; playback uses HTTP byte-range streaming authorized by `5-minute` evidence-scoped signed tickets (`NFR-06`).
- **Asynchronous Processing Decoupling.** Video transcoding, semantic knowledge indexing, scheduled expiry and timeout sweeps, and transactional notification fan-out execute asynchronously outside interactive request threads so heavy background jobs remain non-blocking.

#### 4.1.5 Document Storage and Upload Envelopes

| Artifact Category | Allowed Formats | Maximum Size | Retention & Access Policy |
| --- | --- | --- | --- |
| **Citizen ID (CCCD) & Pilot Licence Scans** | `PNG`, `JPEG`, `WEBP` (`CCCD`); PDF or image (licence) | `10 MB` per file | Private storage restricted to owning `INSPECTOR`, `MANAGER`, and `ADMIN`; purged automatically upon applicant rejection |
| **Signed Paper Contracts & Replacement Scans** | `PDF`, `DOCX`, `JPEG`, `PNG` | `25 MB` per document | Restricted to owning `CUSTOMER`, assigned `MANAGER`, and `ADMIN`; replacement before dispatch purges prior scan best-effort |
| **Self-Attested Mission Flight Permits** | `PDF`, `PNG`, `JPEG`, `WEBP` | `25 MB` per file | Restricted to mission stakeholders; resets permit readiness and requires Inspector re-upload if aircraft changes or window extends outside validity |
| **Official Inspection & Financial PDFs** | Generated A4 `PDF` | Generated dynamically | Report PDFs cached immutably on publication; non-tax Payment Notice & Receipt PDFs respect role and acceptance gates |

### 4.2 Quality Attributes

#### 4.2.1 Usability

- **Understandable workflow.** Each inspection stage communicates its purpose, current status, responsible role, required next action, and any decision or evidence still needed.
- **Efficient field and office work.** Users can review assigned work, provide required evidence, and complete frequent verification and reporting tasks without unnecessary repetition. Any suggested or prepared content remains subject to user review before submission or approval.
- **Clear advisory labels.** Candidate findings and the report summary are visibly identified as advisory, and a manual finding is distinguishable from a model-detected one.
- **Bilingual support.** Users can work in English or Vietnamese. Generated reports follow the language selected for the engagement.

#### 4.2.2 Reliability

- **Service availability.** The service targets availability of at least `99.5%` during standard operating hours (`06:00–22:00 ICT`). This is an acceptance target, not a measured claim.
- **Recovery and backup.** Service records and documents are backed up daily. The recovery-time target is thirty minutes or less. This is an acceptance target, not evidence that recovery has been tested.
- **Degraded external services.** Unavailability of detection, narrative drafting, or a payment gateway must not cause the service to record an unconfirmed finding or an unconfirmed payment as confirmed. Detection may fall back to the secondary provider or to manual finding entry; narrative drafting may be skipped; payment may fall back to an authorised recorded confirmation.
- **Upload resilience.** A large video upload may be resumed after interruption without re-sending bytes already accepted, and a failed transcode retains its source for an explicit retry.
- **Financial and record integrity.** VND prices, applicable taxes, and platform fees are calculated and recorded consistently with their stated currency and agreed rules. Signed documents and published reports are protected from unauthorised alteration; changes to issued records are attributable and preserve prior versions.
- **Idempotency.** A retried event does not create a duplicate occurrence, evidence record, payment, or lifecycle notice.

#### 4.2.3 Performance

- **User response time.** Under normal operating conditions, at least 95% of standard user actions, searches, and paged list views complete within 2.0 seconds with 50 active users. This is a performance acceptance target, not a measured result.
- **Detection latency.** A single-image defect suggestion completes within 5.0 seconds under normal operating conditions for supported inputs. Report submission must not block on drafting; the narrative is advisory and may be retried.
- **Report compilation.** Compiling an inspection report must complete without reading video objects into memory, so report generation cost does not scale with the size of the stored evidence.
- **Media access.** Supported inspection video and images are reviewable without making the rest of the experience unusable during transfer, through range-based streaming and thumbnails.
- **Background processing.** Video transcoding runs in a bounded worker pool so that concurrent large uploads cannot starve interactive requests.

#### 4.2.4 Security and Data Protection

- **Ownership and assignment privacy.** Users access only information permitted by their role, Customer ownership, partner relationship, and explicit work assignment. A direct link, a notice, or knowledge of a record identifier must not grant additional access.
- **Route-level denial.** A navigation section a role may not use has no route for that role, so the denial is enforced at the routing boundary as well as at the service layer.
- **Role permissions and independent decisions.** The service enforces the role responsibilities in this specification. A report author cannot review or publish their own report, and mission flight permits follow assigned-Inspector self-attestation with read-only audit visibility for Managers and Administrators.
- **Account and session protection.** Credentials and active access are protected against unauthorised use. Repeated failed sign-in attempts are restricted, refresh tokens rotate, and a security-sensitive account change ends affected sessions. Passwords are stored with a memory-hard hash and must satisfy the configured policy.
- **Media access control.** Stored evidence is served only through short-lived, evidence-scoped signed tickets. A ticket does not itself grant access to any other record.
- **Attributable activity history.** Important onboarding, commercial, assignment, inspection, publication, payment, and acceptance decisions are recorded with the responsible actor and time. Historical records are not silently rewritten.
- **Secret handling.** Credentials for gateways, storage, mail, and the language model are supplied as configuration and never committed to the repositories.

#### 4.2.5 Maintainability and Portability

- **Module boundaries.** The application service is organised into modules with enforced boundaries; a change that introduces a cross-module dependency outside the declared interface fails verification.
- **Schema discipline.** Database evolution is forward-only, and automated migration checks verify the applied schema sequence so accidental changes fail before release.
- **Deployment portability.** The service runs from container images orchestrated by a compose stack, with the database, object storage, detection service, and application as separate services.
- **Bilingual content separation.** Display labels are separated from route identifiers and access rules, so copy changes and locale changes do not alter authorization.

**Summary of Quantified Non-Functional Requirements (`NFR-01` to `NFR-08`)**

The thresholds below are requirements and acceptance targets. They are not evidence that the current service meets them. Verification is recorded separately in Report 5.

| NFR ID | Category | Requirement Statement | Metric | Target Threshold | Verification Method |
| :---: | --- | --- | --- | --- | --- |
| `NFR-01` | Performance | Standard user actions, searches, and paged list views respond promptly under concurrent use. | 95th percentile response time and server error rate. | `p95 <= 2.0 s` and `0%` server errors under `50` concurrent users. | Concurrent user-journey and list-view assessment. |
| `NFR-02` | Performance | Supported image analysis remains within interactive response limits. | Processing time per supported image. | `<= 5.0 s` per request. | Timed assessment of supported workflows. |
| `NFR-03` | Security | Users are prevented from accessing records or actions outside their role, Customer ownership, partner relationship, or assignment. | Unauthorised and cross-scope access attempts blocked. | `100%` blocked; `0` unauthorised disclosures. | Role, ownership, and assignment access assessment across all four portals. |
| `NFR-04` | Security | Sign-in resists repeated guessing and revoked access cannot continue to be used. | Failed-attempt lockout and sign-in request rate. | Restriction for `15 minutes` after `5` failures; more than `10` sign-in requests per minute per address blocked. | Sign-in and access-revocation assessment. |
| `NFR-05` | Reliability | Signed documents, building documents, and published reports remain intact; published records cannot be silently altered. | File integrity and prevention of in-place changes. | `100%` integrity for retained records; `100%` of unauthorised in-place changes prevented. | Retention, access, and version-history assessment. |
| `NFR-06` | Reliability | Large video evidence survives an interrupted upload and a failed transcode. | Resume success and retry availability. | `100%` of interrupted uploads resumable; `100%` of failed transcodes retained for retry. | Upload interruption and transcode-failure assessment. |
| `NFR-07` | Maintainability | Core business rules and all twenty-four atomic product features (`FE-01`–`FE-24`) have repeatable verification, and module boundaries hold. | Business-rule and feature verification coverage; boundary violations. | All twenty-four features have applicable verification cases; `0` module boundary violations. | Review of test evidence and architecture-boundary test. |
| `NFR-08` | Portability | The service can be rebuilt and started reliably from its stated container dependencies. | Clean-environment startup and schema readiness. | Starts cleanly from the container stack with all required application database migrations applied automatically and verified against the release schema baseline. | Clean-environment deployment assessment and schema verification tests. |

### 4.3 Design and Operational Constraints

The following operational constraints and system-level assumptions govern how requirements in §3 and §4 are delivered and verified:

- **Single Canonical Role & Direct Customer Ownership.** Every human account holds exactly one of the four login roles (`ADMIN`, `MANAGER`, `CUSTOMER`, `INSPECTOR`), and building ownership attaches directly to a `CUSTOMER` account without intermediate organizational hierarchies.
- **Single-Currency VND Accounting.** All commercial quotations, invoices, contract deposits, platform commissions, payouts, refunds, and receivable recoveries are denominated and rounded in Vietnamese Dong (`VND`).
- **Vietnam Time-Zone Business Anchoring.** Commercial lead times (`ADMIN`-configurable `0–365` calendar days, default `20`), recurring month-end clamping, permit validity windows, and daily expiry and overdue scans evaluate business dates in `Asia/Ho_Chi_Minh` (`UTC+07:00`).
- **Client Token Storage Boundaries.** Web clients keep short-lived access tokens strictly in memory and rely on HTTP-only cookies for refresh rotation; the Customer Mobile client stores session credentials exclusively in platform-encrypted secure storage (`NFR-04`).
- **Regulatory & Professional Non-Substitution.** Platform onboarding approvals, airspace classifications, self-attested permit records, AI defect suggestions, and published inspection reports constitute internal operational records only and never substitute for statutory civil-aviation permits or licensed structural-engineering certification (`BR-26`, `BR-40`).
