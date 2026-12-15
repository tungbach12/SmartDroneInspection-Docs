---
title: "Report 3 - Functional Requirements"
document_type: report3-srs-section
weight: 35
source: "report3-software-requirement-specification.docx"
---

## 3. Functional Requirements

### 3.1 System Functional Overview

The system supports 24 features. The four web portals share a sign-in page. Customers can also use the mobile app. Access depends on the user’s role and, for individual records, ownership or assignment.

#### 3.1.1 Screens Flow

Each web diagram traces navigation from landing and authentication into role-specific screens and grouped action panels or tabs. The mobile diagram traces app launch and session routing into the five bottom-navigation workspaces and their detail views.

![Admin web portal screen flow](assets/diagrams/screen-admin.png)

*Figure 3.1 — Screen flow for the Admin web portal.*

![Manager web portal screen flow](assets/diagrams/screen-manager.png)

*Figure 3.2 — Screen flow for the Manager web portal.*

![Customer web portal screen flow](assets/diagrams/screen-customer.png)

*Figure 3.3 — Screen flow for the Customer web portal.*

![Inspector web portal screen flow](assets/diagrams/screen-inspector.png)

*Figure 3.4 — Screen flow for the Inspector web portal.*

![Customer mobile app screen flow](assets/diagrams/screen-customer-mobile.png)

*Figure 3.5 — Screen flow for the Customer mobile app.*

#### 3.1.2 Screen Descriptions

The following tables identify the web and mobile screens for each feature.

| # | Feature | Screen | Description |
| --- | --- | --- | --- |
| 1 | FE-01 | Public landing page | Introduces the service and its workflows. The Partner Inspector section below About us includes a link to the public sign-up screen. |
| 2 | FE-01 | Customer account registration | The Customer supplies account details and confirms the email address with a one-time code. |
| 3 | FE-02 | Partner Inspector application | Public form collecting Inspector identity, mandatory front and back citizen ID (CCCD) photos (with automatic field pre-fill assistance and private document storage), pilot-licence details, and a licence scan for platform review. Accounts are created only after approval. |
| 4 | FE-01 | Sign-in | Credential sign-in with an email one-time-code path (Google sign-in button omitted from Web authentication forms); routes the user to the portal for their role. |
| 5 | FE-01 | Password reset | Sends a one-time code and sets a new password. |
| 6 | FE-01 | Admin dashboard | Platform-wide counts and recent activity. Applications awaiting review identifies partner inspector and drone registration applications by type. |
| 7 | FE-02, FE-03 | Onboarding reviews | Queue of partner Inspector applications and drone registration applications (Manager decides approve or reject; Admin read-only oversight view). |
| 8 | FE-01 | Platform accounts | Administrator-managed account list with activation, deactivation, and forced-password-change actions. |
| 9 | FE-06, FE-08 | Building asset catalogue | Maintains building categories (`FE-06`) and default inspection checkpoints per category (`FE-08`). |
| 10 | FE-02 | UAV licence classes | Maintains the pilot-licence classes used for assignment qualification. |
| 11 | FE-03 | Required drone documents | Maintains the set of registration, ownership, and technical-inspection documents an Inspector must supply. |
| 12 | FE-20, FE-21 | Finance settings | Maintains the contract deposit rate, platform commission rate, and payment-due window settings used in settlement. |
| 13 | FE-08 | Admin service requests | Read-only assignment registry letting Admin assign, reassign, or unassign Manager request ownership. |
| 14 | FE-06 | Admin buildings | Platform-wide building list across all Customer accounts. |
| 15 | FE-16 | AI settings | Maintains the system-wide AI configuration: automatic defect-confirmation threshold (`70%` default) and secondary vision fallback preference. |
| 16 | FE-14 | Manager dashboard | Workload summary for the Manager's claimed requests, inspections, and reports awaiting review. |
| 17 | FE-08, FE-09 | Manager service requests | The queue shows the request and asset, Customer, schedule, stage and available action. Claiming a request opens its commercial details. |
| 18 | FE-10 | Manager messages | Dedicated inbox carrying the order-chat negotiation for assigned requests, with attachments. |
| 19 | FE-06 | Manager buildings | Building records across the Customer accounts the Manager serves. |
| 20 | FE-09, FE-13, FE-14 | Manager inspections | Every inspection occurrence with its assignment, acceptance timeout state, inspector-uploaded permit status (read-only), and delivery state. |
| 21 | FE-18 | Manager inspection review | The Manager opens an inspection to review its report and supporting evidence. |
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
| 38 | FE-18, FE-19, FE-20, FE-21 | Customer report and settlement | Published reports in an inspection are available for review, acceptance or clarification, notice and receipt PDF download, and Sepay or VNPay payment. |
| 39 | FE-01, FE-14 | Inspector dashboard | The Inspector's assigned workload, upcoming occurrences, and credential-expiry warnings. |
| 40 | FE-11, FE-14 | Inspector inspections | Assigned occurrences with acceptance or decline timeout status, readiness state, and entry into the inspection workspace. |
| 41 | FE-03 | My drones | Drone registration applications with photographs, capabilities, checklist items, and uploaded documents. |
| 42 | FE-12 | Notifications | In-app notices with read state, deduplicated per event. |
| 43 | FE-01 | Settings | Profile, security, and notification preferences for the signed-in user. |
| 44 | FE-05 | Financial history | Admin and Manager review platform transactions. Customers see their own payments. Inspectors see their own earnings. |
| 45 | FE-09 | Contract templates and history | Admin manages Word template versions and reviews contract records. |
| 46 | FE-09 | Contract draft | The assigned Manager prepares a draft for the selected request. |
| 47 | FE-14 | Flight logs | Admin reviews recorded flights and opens individual flight details. |
| 48 | FE-15, FE-19 | Media & Compression and Inspector Ratings | Admin sets media limits and the criteria for evaluating Inspectors. |
| 49 | FE-03, FE-14 | Flight Checklists and Drone Features & Safety | Admin defines flight checks and available aircraft features. |
| 50 | FE-08 | Master price catalog | Admin maintains reference prices for quotation preparation. |
| 51 | FE-02, FE-14 | Pilot Profile & Contract and Flight Telemetry Bridge | Inspectors review their qualifications, contract and connection settings. |
| 52 | FE-05 | Order reconciliation | Managers review payments by order under Finance & payouts. |

**Customer Mobile Application Screens (Customer role only)**

The native mobile client mirrors the Customer portal across ten focused screens without exposing staff operations or field-capture functions:

| # | Feature | Mobile Screen | Description |
| --- | --- | --- | --- |
| M1 | FE-01 | Mobile sign-in & password reset | Credential sign-in, OTP verification, Google Sign-In, and password reset using encrypted device secure storage. |
| M2 | FE-01 | Mobile Customer registration | The Customer enters account details and verifies the email address. |
| M3 | FE-01, FE-14 | Mobile home dashboard | Summary cards for active buildings, pending requests, upcoming inspections, and payment alerts. |
| M4 | FE-04, FE-06 | Mobile buildings & detail | Building location, airspace advisory, reference documents and Inspection Checkpoints. |
| M5 | FE-08, FE-09, FE-10 | Mobile service requests & Order Chat | Create requests, review quotations, accept terms, pay a contract deposit and exchange text messages with the assigned Manager. |
| M6 | FE-10, FE-14, FE-24 | Mobile inspection tracking | Progress, chat with the Inspector and re-inspection results. |
| M7 | FE-17, FE-18 | Mobile official report viewer | Read the published report, expand available knowledge references and download the PDF. |
| M8 | FE-19, FE-20, FE-21 | Mobile settlement & Inspector rating | Accept Report or Request Clarification, pay with Sepay VietQR or VNPay, download payment documents and rate the Inspector. |
| M9 | FE-12 | Mobile notifications | Bilingual in-app notification feed with unread badges, mark-all-as-read sync, and deep links to in-scope screens. |
| M10 | FE-01 | Mobile profile & language settings | Account summary, English and Vietnamese language switch, dark and light theme preference, and sign-out. |
| M11 | FE-05 | Mobile financial history | The Customer reviews payments for their own orders. |

#### 3.1.3 Screen Authorization

The matrix below states which roles may use each screen. A visible screen is not by itself permission to act: Customer ownership, work assignment, qualification, and separation of duties are enforced in addition to role. A section a role may not use is not routed for that role at all. The last two rows record the data-scope rule that applies across every screen.

| Screen | `ADMIN` | `MANAGER` | `CUSTOMER` | `INSPECTOR` |
| --- | :---: | :---: | :---: | :---: |
| Public landing, registration, Inspector application | X | X | X | X |
| Sign-in, password reset, account settings | X | X | X | X |
| Dashboard | X | X | X | X |
| Onboarding reviews | X | X |  |  |
| Platform accounts | X |  |  |  |
| Partner inspectors roster |  | X |  |  |
| Building asset catalogue | X |  |  |  |
| UAV licence classes | X |  |  |  |
| Required drone documents | X |  |  |  |
| Finance, operations, AI, media and Inspector rating settings | X |  |  |  |
| Service requests | X | X | X |  |
| Messages (Order chat, Partner chat & Inspection chat) |  | X | X | X |
| Buildings | X | X | X |  |
| Inspections | X | X | X | X |
| Reports directory | X |  |  |  |
| Inspection report within an inspection | X | X | X | X |
| Activity log and flight logs | X |  |  |  |
| Contract templates and contract history | X |  |  |  |
| Drone registration review | X | X |  |  |
| Inspector payouts and order reconciliation |  | X |  |  |
| Assignment decisions and inspection schedule |  |  |  | X |
| Contract draft preparation |  | X |  |  |
| Pilot Profile & Contract and Flight Telemetry Bridge |  |  |  | X |
| Financial history ledger | X | X | X | X |
| My drones |  |  |  | X |
| Notifications | X | X | X | X |
| All Records | X | X |  |  |
| Own Records |  |  | X | X |

`All Records` means the role may list records across the whole platform or across every Customer account it serves. `Own Records` means the list is restricted to the acting user's own Customer account or own work assignment. Admin and Manager are additionally subject to the ownership and assignment rules in §5.1; a Manager can review open requests and manage requests they claim, and an Inspector sees only occurrences assigned to them.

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
| 20 | FE-20 | Payment verification | Confirms the source, order and amount of each Sepay or VNPay payment before recording settlement. |
| 21 | FE-21 | Invoice & overdue reminder scan | Captures commercial rate snapshots when a report is accepted, sets the payment due date, and sends a single overdue reminder while preserving report access. |
| 22 | FE-22, FE-23 | Payout hold & allocation reconciliation | Enforces refund holds on unpaid payouts, requires balanced refund allocations after external transfer, and tracks separate Inspector receivables for post-payout refunds. |

#### 3.1.5 Entity Relationship Diagram

A Customer can include several buildings in a request. Each Request Building links one building to that request. Accepting the quotation creates the planned visits (Service Occurrences). Each visit links the commercial terms to an inspection and its invoice.

![Business entities for the inspection service](assets/diagrams/erd-business.png)

*Figure 3.6 — Entity Relationship Diagram for the inspection service.*

A circle marks optional participation, a bar marks single participation, and a crow's foot marks multiple records. Every relationship—including operational configuration rules, catalog references, and gateway callback reconciliation—uses standard cardinality notation.

An Inspection Occurrence represents the work performed for a building. One inspection can have several report versions. The invoice belongs to the scheduled visit, so revising a report does not create a second charge.

##### 3.1.5.1 Entities Description

The table describes all 59 entities in the diagram. Each chat attachment belongs to one message and follows the access rules of its conversation.

| # | Entity | Description |
| --- | --- | --- |
| 1 | User Account | An account with one role, a sign-in lock status and a preference for a second AI review of images. |
| 2 | Authentication Session | A record of a sign-in and whether the user can still use that session. |
| 3 | One-Time Verification Code | Short-lived verification code issued for registration, sign-in, or password reset with attempt limits and expiry. |
| 4 | Audit Event | Attributable record of an important governance, commercial, operational, or financial decision with actor, action, target, and timestamp. |
| 5 | Pilot Licence Class | Catalogue of recognized pilot-licence classes qualifying an Inspector for an aircraft weight category. |
| 6 | Building Category | Catalogue of active building categories available to Customers. |
| 7 | Building Asset | A Customer’s building with location, ownership details, structural specifications and current status. The service checks the location against airspace restrictions. |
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
| 19 | Flight Airspace Violation | A recorded airspace event linked to a flight and the applicable zone. |
| 20 | Inspection Evidence | Field photograph or video capture with processing status, capture metadata, and derived video keyframe lineage. |
| 21 | Video Upload Session | Resumable chunked upload tracking record for large inspection videos. |
| 22 | Defect Finding | Candidate or Inspector-confirmed building defect with category, bounding region, notes, and advisory confidence score where model-produced. |
| 23 | Inspection Report | Versioned inspection deliverable with lifecycle status, review feedback, advisory summary, and published PDF archive reference. |
| 24 | Inspector Reliability Event | Assignment timeout or aborted-session reliability record attributed to an Inspector. |
| 25 | Re-inspection Verification | Post-remediation verification outcome (`Resolved`, `Unresolved`, or `Inconclusive`) linking an original defect to fresh follow-up evidence and validity expiry. |
| 26 | Service Request | One-time, recurring, or re-inspection request that a Customer submits for one or more of their buildings. A Manager claims the request. |
| 27 | Service Quotation | Current VND quotation stating inspection scope, schedule window, required drone capabilities, and per-occurrence fee. |
| 28 | Service Occurrence | A planned visit created when the Customer accepts a quotation. It links the agreed work and fee to the inspection and invoice. |
| 29 | Order Chat Message | Commercial negotiation message and optional file attachments exchanged between Customer and assigned Manager. |
| 30 | Partner Chat Message | Private pre-dispatch coordination message and optional attachments exchanged between assigned Manager and assigned Inspector. |
| 31 | Inspection Chat Message | Site-access coordination message and optional attachments exchanged between Customer and assigned Inspector for an inspection. |
| 32 | Service Invoice | Financial obligation record generated per occurrence from accepted commercial terms and configured platform commission rate. |
| 33 | Service Payment | Customer payment attempt and settlement record tracking gateway order reference, due date, overdue notice state, and refund totals. |
| 34 | Payment Callback Audit Record | Deduplicated log of inbound payment-gateway notifications for reconciliation and prevention of duplicate settlement. |
| 35 | Service Refund | Refund record tracking pending payout hold, external bank-transfer reference, and three-bucket commission-only accounting allocation (`Inspector payout reduction`, `Platform commission adjustment`, `Platform absorbed amount`). |
| 36 | Inspector Payout | Partner disbursement record tracking eligibility, refund holds, confirmed transfers, and recorded advances for overdue invoices. |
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
| 48 | Inspector Rating | Post-completion evaluation of an assigned Inspector submitted by the Customer or Manager. The editing window lasts seven days from the first submission. |
| 49 | Airspace Zone | Geographic boundary and restrictions for the selected location. |
| 50 | Media Settings | Image and video processing limits set by Admin. |
| 51 | Contract Deposit | Amount due, payment status and confirmation for the request. |
| 52 | Request Building | A building included in the requested inspection scope. |
| 53 | Quotation Item | Scope and price associated with a building in a quotation. |
| 54 | Contract Template Version | A specific edition of a standard contract maintained by Admin. |
| 55 | Contract Draft | A working agreement prepared for a service request using a selected template. |
| 56 | Rating Criterion | An evaluation criterion that the Administrator sets for Customer or Manager ratings. |
| 57 | Order Chat Attachment | A file shared by the Customer or assigned Manager in a conversation about the service request. |
| 58 | Partner Chat Attachment | A file the assigned Manager and Inspector share while coordinating the request. |
| 59 | Inspection Chat Attachment | A file the Customer and assigned Inspector share in the conversation for a specific inspection. |

### 3.2 `FE-01` — Account Authentication, OTP & 4-Role Access Control

#### 3.2.1 Register and manage account access

![Public landing page](assets/screens/public-landing.png)

*Figure 3.7 — Public landing page.*

![Customer account registration](assets/screens/public-register-customer.png)

*Figure 3.8 — Customer registration with account details.*

![Admin dashboard](assets/screens/admin-dashboard.png)

*Figure 3.9 — Administrator dashboard.*

![Administrator account directory](assets/screens/adm-platform-accounts.png)

*Figure 3.10 — Administrator account directory.*

![Administrator audit log](assets/screens/adm-audit-logs.png)

*Figure 3.11 — Administrator audit log.*

![Mobile Customer home](assets/screens/mob-home.png)

*Figure 3.12 — Mobile Customer home.*

- **Function trigger**: A Customer creates an account, a user signs in or manages their profile, or Admin manages access.
- **Actors**: All Roles (Admin, Manager, Customer, Inspector); prospective Customer; automated identity service.
- **Function description**: Authenticate users securely across web and mobile portals, maintain active session controls and lockout protection, and enforce strict four-role access and scope separation across every role workspace and service action.
- **Screen layout**: Public landing, customer registration, credential and email OTP sign-in, password reset, Admin platform accounts console, and Account settings (`Profile`, `Security`, and `Notification` tabs).

**Function Details**

- **Create an account** in the landing page's Partner Inspector section opens the same Customer sign-up screen as the main landing page's **Sign up** link.
- Recognized human login roles are Admin, Manager, Customer, and Inspector. Every user holds exactly one role.
- Password sign-in locks an account for fifteen minutes after five consecutive failed attempts; one-time-code requests are limited to five per 60 seconds.
- Consolidated OTP challenges (registration, sign-in, password reset) expire after their window, enforce attempt caps, and reject reuse after consumption; Web registration delivers OTP via email only.
- Customer mobile retains Google sign-in support, whereas Web sign-in and registration forms present standard email, password, and Email OTP flows only.
- Authenticated users may update their own full name and phone number in Account Settings; email and role remain read-only. Security-sensitive changes (password change, deactivation, role update) revoke active sessions while retaining attributable history.
- Customer access is restricted to its own buildings and records, Inspector to its own assigned occurrences and owned drones, Manager to claimed requests and operational oversight, and Admin to platform governance (without bypassing separation of duties or issuing quotes or reports). Denied sections present no routes or actions in web or mobile interfaces.
- **Normal cases**: Authorized users sign in with password and OTP, land on their single role portal, manage profile, password, and active sessions cleanly, and cannot reach unauthorized portal paths.
- **Abnormal cases**: Repeated invalid credentials trigger temporary lockout; excessive request bursts are throttled; replayed sessions or consumed OTP codes are refused; cross-role or cross-customer access attempts are blocked.

---

### 3.3 `FE-02` — Partner Inspector Application & Qualification Management

#### 3.3.1 Review a partner application

![Partner Inspector application](assets/screens/public-register-inspector.png)

*Figure 3.13 — Public partner Inspector application.*

![Manager onboarding reviews](assets/screens/admin-onboarding-reviews.png)

*Figure 3.14 — Administrator view of Inspector applications.*

![Partner inspectors roster](assets/screens/manager-partner-inspectors.png)

*Figure 3.15 — Manager partner Inspector roster.*

- **Function trigger**: A prospective partner Inspector submits a public application, or Manager reviews it, records the signed partner contract, or updates qualification records (Admin retains read-only visibility).
- **Actors**: Public applicant, Manager, Inspector, Admin (read-only view).
- **Function description**: Admit qualified partner drone pilots through a platform-reviewed self-service application (requiring identity verification and pilot licence credentials prior to account approval) and maintain pilot licence classes, expiry dates, scans, signed partner contracts, and flight logs.
- **Screen layout**: Multi-step public Inspector application form, Onboarding Reviews queue (`Inspector Applications` tab), Partner Inspectors roster, Admin UAV Licence Classes screen, and Inspector profile security and qualification panel. The application keeps the illustration visible as the form scrolls on desktop and presents the form in a single column on mobile.

**Function Details**

- The Inspector can review licence information and the partner agreement under **Pilot Profile & Contract**.

- Public application collects identity, contact details, mandatory front and back citizen ID (CCCD) images (`PNG`, `JPEG`, or `WEBP` up to `10 MB` with automatic field pre-fill assistance stored in private document storage), Email OTP verification, pilot-licence number, recognized licence class, future expiry date, and a verified licence scan stored in private document storage.
- The web application requires a licence expiry date after today before sending the email OTP. Submission requires a future expiry even when the application is sent directly.
- Each uploaded identity photo displays its saved status. Scanning can fill the citizen ID number and an empty full name field. The applicant enters the residential address or operating area manually. If scanning yields no details to fill, the form prompts the applicant to enter them manually.
- Submission creates no login account immediately. Only an attributable approval decision by Manager provisions an active Inspector account and qualification profile together while carrying both citizen ID images onto the approved Inspector profile; rejection requires a written reason, notifies the applicant, and deletes the rejected licence and citizen ID scans, while Admin has read-only oversight visibility (Manager, Admin, and the owning Inspector may view the active Inspector's stored ID scans).
- The review dialog offers approval and rejection to the Manager while an application is pending review. Selecting **Reject** opens the required **Rejection reason** field. The Manager can cancel or enter a reason and select **Confirm rejection**. The dialog shows the approval status for approved applications.
- Applicant emails must be unique across existing accounts and open pending applications.
- The Manager must record the signed partner contract before approving an application. Applicants may qualify before registering a drone. The Inspector or Manager may renew licence details.
- A scheduled licence-expiry sweep checks active Inspector licences and flags lapsed credentials, sending duplicate-free alerts and blocking dispatch readiness until renewed.
- **Normal cases**: The Manager checks both identity images and the licence, records the signed contract and approves the application. The Inspector can then sign in.
- **Abnormal cases**: Missing front or back CCCD photo, non-image CCCD upload (`PDF` rejected as unsupported file type), duplicate email, missing or corrupt licence scan, expired licence at application time, unrecognized licence class, rejection without reason, or non-Manager approval or contract-upload attempt (including Admin) is rejected.

---

### 3.4 `FE-03` — Inspector-Owned Drone Registration & Fleet Management

#### 3.4.1 Qualify an Inspector’s drone

![Administrator flight-document configuration](assets/screens/adm-flight-config-documents.png)

*Figure 3.16 — Administrator flight-document configuration.*

![Flight checklists](assets/screens/adm-checklists.png)

*Figure 3.17 — Flight checklists.*

![Drone features and safety options](assets/screens/adm-features.png)

*Figure 3.18 — Drone features and safety options.*

![Inspector drone inventory](assets/screens/ins-my-drones.png)

*Figure 3.19 — Inspector drone inventory.*

![Aircraft specifications and supporting documents for drone registration](assets/screens/ins-drone-application.png)

*Figure 3.20 — Aircraft specifications and supporting documents for drone registration.*

![Drone applications and their review status](assets/screens/mgr-drone-applications.png)

*Figure 3.21 — Drone applications and their review status.*

- **Function trigger**: An approved Inspector submits, renews, maintains, or retires an owned drone, or Admin configures required drone documents and capability checklists, or Manager reviews a pending drone application (Admin retains read-only queue visibility).
- **Actors**: Inspector, Manager, Admin (configuration and read-only view).
- **Function description**: Maintain administrator-configurable drone compliance rules and allow partner Inspectors to register owned drones with photographs, outdoor capabilities, and required documents for Manager review prior to mission dispatch.
- **Screen layout**: Inspector `My drones` fleet inventory and registration modal, Onboarding Reviews `Drone Registrations` tab, and Admin Flight & Drone Configuration (`Required Documents` and feature checklist tabs).

**Function Details**

- Admin defines the available checks under **Flight Checklists** and the capability options under **Drone Features & Safety**.

- Admin maintains required and optional drone compliance documents (registration and ownership documents active and required by default; technical inspection document configurable) and configurable drone capability and safety checklist items.
- Inspector submissions require identifying serial, model, and manufacturer data, at least one real aircraft photograph, outdoor flight capabilities (wind resistance, optical zoom, thermal or RTK), selected safety checklist items, and all required supporting documents.
- The Inspector can use **Upload PDF / DOCX / Image** to extract details from a document and check them before submission. The web registration form requires a registration expiry date after today for new and resubmitted applications. The rule applies to manually entered and automatically extracted dates.
- Aircraft weight categories follow Decree 288/2025/ND-CP Article 4; airframes at `>= 2.0 kg` require the assigned Inspector to hold a recognized Class B pilot licence (Article 27), whereas Class A covers known airframes `< 2.0 kg`. Unknown weight or unknown licence class fails eligibility.
- Duplicate serial numbers belonging to another owner or submitting a second pending update while one is already pending review are rejected.
- Inspectors may renew active drone registrations or switch owned drone serviceability between Active, In Maintenance, and Retired (reactivating a retired aircraft cleanly when returning it to service, while Admin-suspended drones remain locked and retired drones must be reactivated before submitting a renewal application). Only active, approved, non-expired drones owned by the assigned Inspector are selectable at dispatch.
- **Normal cases**: Admin configures required documents; Inspector registers a supported aircraft with real photos and required files; Manager approves the drone, enabling assignment.
- **Abnormal cases**: Missing photo or required document, duplicate external serial, Class A pilot paired with heavy drone, expired registration, retired or suspended serviceability, or non-Manager approval or rejection attempt (including Admin) blocks progression.

---

### 3.5 `FE-04` — Interactive Location Map & No-Fly Zone Airspace Screening

#### 3.5.1 Check a building location

![Map picker with a location inside a no-fly zone](assets/screens/cus-airspace-map.png)

*Figure 3.22 — Map picker with a location inside a no-fly zone.*

- **Function trigger**: A Customer adds a building or changes its location.
- **Actors**: Customer, Manager, Inspector and Admin.
- **Function description**: Screen building and mission coordinates against platform-configured prohibited (`No-Fly Zone`), restricted (`Restricted Zone`), and clear (`Clear Zone`) airspace regions using interactive maps on Web and Mobile alongside platform distance checks.
- **Screen layout**: Building location picker and airspace summary.

**Function Details**

- Airspace evaluation validates latitude (`[-90, 90]`) and longitude (`[-180, 180]`), measures proximity against active airspace polygons, and classifies locations into Clear Zone, Restricted Zone, or No-Fly Zone.
- The system blocks building creation and location updates within prohibited airspace.
- Coordinates in a Restricted Zone attach advisory warning `MSG28` (naming the zone, authority, altitude ceiling, and `cambay.mod.gov.vn`) while permitting building creation or update.
- Every UI surface explicitly states that airspace screening is an internal advisory check and does not grant statutory or military aviation clearance (`MSG27`, `MSG28`).
- **Normal cases**: User selects coordinates on the interactive map, inspects live zone classification and buffers, and proceeds when outside prohibited airspace.
- **Abnormal cases**: Out-of-bounds coordinates fail validation; prohibited zone coordinates fail closed and block building creation.

---

### 3.6 `FE-05` — Financial History & Revenue and Payment Ledger

#### 3.6.1 Review payment history

![Manager financial history](assets/screens/mgr-finance-history.png)

*Figure 3.23 — Manager financial history.*

![Manager revenue ledger with payment type filter](assets/screens/mgr-revenue-type-open.png)

*Figure 3.24 — Manager Revenue & cashflow ledger with payment-type filter open.*

![Customer payment history ledger](assets/screens/cus-finance-history.png)

*Figure 3.25 — Customer Billing & Payments showing upfront contract deposits and flight settlements.*

- **Function trigger**: An authenticated Customer, Inspector, or Manager opens their role-scoped financial history view or inspects per-occurrence invoice, payment, and payout summaries.
- **Actors**: Customer, Inspector, Manager.
- **Function description**: Provide each non-admin operational role with a dedicated, permission-scoped financial ledger tracking Customer deposits, settlements, and downloadable receipts, Inspector mission earnings and net payouts, and Platform Manager revenue, earned commissions, payouts, and refund adjustments.
- **Screen layout**: Dedicated role-scoped Financial History ledger pages and occurrence financial detail panels across Customer, Inspector, and Manager portals.

**Function Details**

- The Customer can switch between **By Order** and **Transactions** in **Billing & Payments**. A Manager reviews **Order reconciliation** under **Finance & payouts**.

- Customer **Billing & Payments** lists only occurrences belonging to the signed-in Customer account, displaying agreed VND totals, confirmed upfront contract deposits (`Sepay VietQR`, `VNPay`, or waived `0%`) in `Contract deposits (upfront)` alongside `Flight settlements`, payment due dates and statuses, gateway transaction references, and inline PDF deposit and settlement receipt preview and download actions, while hiding internal partner payout and receivable figures.
- Inspector **Payment history** lists only occurrences assigned to the signed-in Inspector, displaying receiving VietQR bank account details, mission gross fee, platform commission, hold status, net disbursed payout amount, and transfer reference.
- Manager **Revenue & cashflow** aggregates platform collected cash, earned commission revenue, and total net payout, with search, **Type** filter across `All types`, `Contract deposits (30%)`, and `Remaining settlements`, status filter, method filter, and sort controls across managed occurrences.
- The Manager dashboard's **Monthly revenue** card and the Admin dashboard's **Platform volume** card show full amounts in Vietnamese đồng using the selected language's number separators.
- Unauthenticated users or callers attempting to read another Customer's or unassigned occurrence's financial record are refused.
- **Normal cases**: Customer audits deposits, flight settlements, and PDF receipts, Inspector verifies net earnings and payout status, and Manager filters transactions by payment type and reconciles collected cash and commission totals.
- **Abnormal cases**: Cross-role or cross-customer ledger queries (such as a Customer opening Manager revenue totals or an Inspector inspecting a colleague's occurrence) are rejected.

---

### 3.7 `FE-06` — Building Asset Registry & Reference Documents

#### 3.7.1 Maintain a building record

![Administrator building category catalog](assets/screens/adm-asset-catalog.png)

*Figure 3.26 — Administrator building category catalog.*

![Customer buildings](assets/screens/client-assets.png)

*Figure 3.27 — Customer building inventory.*

![Customer building detail](assets/screens/cus-asset-detail.png)

*Figure 3.28 — Customer building detail.*

![Building registration and location selection](assets/screens/cus-new-asset.png)

*Figure 3.29 — Building registration and location selection.*

- **Function trigger**: Admin maintains building categories. Customer creates, updates, uploads reference documents for, or retires a building. Manager or Admin views authorized building records.
- **Actors**: Customer, Admin, Manager.
- **Function description**: Maintain the building-only asset inventory, structural specifications, plain-text ownership metadata, and duplicate-free engineering reference documents under the airspace gate.
- **Screen layout**: Customer `Assets` register and detail view, New or Edit Building modal, Admin `Asset Catalog` and category dialog, and Admin and Manager building directories.

**Function Details**

- Supported asset categories are restricted exclusively to the six platform-managed **building categories**. Non-building infrastructure categories cannot be registered (`MSG23`). Updating a category does not mutate existing building records retroactively.
- Building ownership details are stored as dedicated plain text (up to `1,000` characters) alongside structural specifications so users can enter readable ownership notes directly without special formatting.
- Asset creation validates a unique building code for the owning Customer and enforces the No-Fly Zone gate. Category checkpoint templates, read-only building default seeding, and per-request checkpoints are governed separately under service requests (`FE-08`).
- Reference documents compute cryptographic file checksums, reject empty or duplicate-checksum files for the same building, store files in private storage, and allow download exclusively after ownership and role authorization checks.
- Retiring an active building preserves all historical inspections while blocking new service requests.
- **Normal cases**: Customer creates an active building with plain-text ownership details, uploads unique PDF or PNG CAD blueprints, views category and building details in Web and Mobile, and later retires the building.
- **Abnormal cases**: Duplicate building code, duplicate file checksum, empty file, prohibited coordinates, another Customer's document read, or service request on a retired building is rejected.

---

### 3.8 `FE-07` — Restricted Airspace Advisory Warning & Immediate Onboarding

#### 3.8.1 Review a restricted location

![Restricted Zone advisory on a Customer request during scheduling](assets/screens/cus-restricted.png)

*Figure 3.30 — Restricted Zone advisory on a Customer request during scheduling.*

- **Function trigger**: A Customer chooses a building location inside restricted airspace.
- **Actors**: Prospective Customer, Customer, Manager, Inspector, System.
- **Function description**: Explain which flight restrictions affect the selected building and when a permit is required.
- **Screen layout**: The location picker presents the advisory. The building and request views retain the warning.

**Function Details**

- The Customer can save a location in restricted airspace. The request displays **Restricted Zone** during scheduling so the Customer and Manager can see the restriction. The Inspector must still document a permit for the mission.
- A prohibited location blocks saving the building.
- Airspace screening serves uniformly as an immediate warning-only advisory check on Restricted Zones and a hard block on No-Fly Zones across all portals and mobile.
- **Normal cases**: The Customer sees the warning, saves the building and reviews the restriction again when requesting an inspection.
- **Abnormal cases**: A prohibited location blocks building registration. Coordinates outside the permitted range prompt the Customer to correct the pin.

---

### 3.9 `FE-08` — Service Requests, Inspection Checkpoints & VND Quotations

#### 3.9.1 Prepare a request and quotation

![Master price catalog](assets/screens/adm-prices.png)

*Figure 3.31 — Master price catalog.*

![Customer service requests](assets/screens/cus-service-requests.png)

*Figure 3.32 — Customer service requests.*

![Mobile Customer service requests](assets/screens/mob-requests.png)

*Figure 3.33 — Mobile Customer service requests.*

![Manager service requests](assets/screens/manager-service-requests.png)

*Figure 3.34 — Manager service request queue.*

![Customer selection of buildings and inspection dates](assets/screens/cus-new-request.png)

*Figure 3.35 — Customer selection of buildings and inspection dates.*

![Quotation scope and inspection items by building](assets/screens/mgr-prepare-quote.png)

*Figure 3.36 — Quotation scope and inspection items by building.*

- **Function trigger**: Admin configures default inspection checkpoints for building categories. Customer creates a one-time or recurring request for an active building; an active Manager claims it (or Admin assigns or reassigns Manager ownership); and the Manager configures per-request checkpoints and issues or updates a VND quotation.
- **Actors**: Customer, Manager, Admin (category checkpoint catalog and assignment oversight only).
- **Function description**: Govern category-seeded and per-request inspection checkpoints alongside one-time and recurring inspection demand with deterministic scheduling bounds, single-Manager request ownership, and active VND quotation negotiation.
- **Screen layout**: Admin `Asset Catalog` category-checkpoint editor, five-column Manager request list (`Request & Asset`, `Customer`, `Schedule`, `Stage`, `Action`) with service-type chip, compact time range (`08:00 – 17:00`), occurrence count summary, role-scoped non-collapsible Request Summary card with clickable `Asset`, `Checkpoints`, `Customer`, and `Inspector` read-only modals, immediate detail opening after Manager claim, quote summary card, and streamlined Manager `Request review` and quote workspace embedding a compact single-row **Inspection Checkpoints** summary and popup configurator.

**Function Details**

- The **Master price catalog** supplies reference prices. A Manager uses **Configure items** and **Pick from catalog** to define the scope before quoting.

- Admin configures standard inspection checkpoint templates per building category in the Asset Catalog; updating a category template applies to future buildings without retroactively mutating existing buildings' seeded checkpoints.
- The building category supplies default inspection checkpoints. Customers can review Inspection Checkpoints on Mobile. Staff configure the required items and minimum evidence for the request.
- The Customer requests an inspection within the 08:00–17:00 operating window. Web supports intervals of 1 to 120 months with a fixed count or an end date. Mobile offers 1, 3, 6, 9 or 12 months with a fixed count. The system also recognizes daily and weekly schedules.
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

#### 3.10.1 Record the agreement and dispatch inspections

![Contract templates](assets/screens/adm-contract-templates.png)

*Figure 3.37 — Contract templates.*

![Contract history](assets/screens/adm-contract-history.png)

*Figure 3.38 — Contract history.*

![Legal basis and terms in Record contract](assets/screens/mgr-terms.png)

*Figure 3.39 — Manager reviews Legal basis & terms in Record contract.*

![Manager signed contract and 30% deposit summary](assets/screens/mgr-request-record-contract.png)

*Figure 3.40 — Manager signed contract scan management and 30% deposit settlement summary.*

![Manager occurrence schedule and dispatch controls](assets/screens/mgr-request-quote-dispatch.png)

*Figure 3.41 — Manager occurrence schedule and dispatch controls.*

![Administrator operations and dispatch rules](assets/screens/adm-platform-settings-ops.png)

*Figure 3.42 — Administrator operations and dispatch scheduling rules.*

![Quotation total and deposit terms before acceptance](assets/screens/cus-review-quote.png)

*Figure 3.43 — Quotation total and deposit terms before acceptance.*

![Eligible Inspectors and aircraft for an occurrence](assets/screens/mgr-eligible-pairs.png)

*Figure 3.44 — Eligible Inspectors and aircraft for an occurrence.*

- **Function trigger**: A Customer accepts the active VND quotation, Manager uploads the executed offline paper contract scan, and Manager dispatches eligible Inspector and drone pairs to materialized occurrences (or recovers an aborted field session).
- **Actors**: Customer, Manager, Inspector, Automated System.
- **Function description**: Lock accepted commercial terms into an immutable snapshot, materialize recurring inspection occurrences, record offline signed paper contracts, collect non-refundable online contract deposits via Sepay VietQR or VNPay with downloadable official PDF deposit receipt proof, and dispatch qualified Inspectors and owned drones without cross-customer double-booking.
- **Screen layout**: Quote acceptance action with configured contract deposit preview, four-stage Contract Lifecycle Stepper, Signed Paper Contract card, Contract Deposit card (`View receipt` and `Download` PDF actions, Sepay VietQR or VNPay checkout, pending order cancellation, and transaction summary), Step 4 Customer crew-dispatch tracking guidance with direct `Messages` action, Partner Candidate selection panel (search by Inspector name, drone model, or serial number; `Filters` for `Eligibility`, `Altitude` covering `Any altitude`, `Meets structure height`, or `Minimum ceiling` in metres, `Capability`, `Rating`, and `Sort by` for `Default order` or `Highest rated first`; unavailable-pair disclosure; and detail modal covering `Eligibility checks`, `Capability fit`, `Declines`, and `Aborts`), `Apply to remaining (N)` bulk modal, `Assign another team` decline-recovery action, and Manager abort recovery dialog (`Reschedule`, `Reassign`, `Cancel`).

**Function Details**

- Admin maintains versioned Word agreements under **Contract templates** and reviews **Contract history**. The assigned Manager prepares a draft for the request, checks the parties and terms, and obtains signatures. After the deposit requirement is met, **Assign inspector** opens the staffing step and **Assign occurrence** confirms an individual assignment.

- Before acceptance, the Customer web quote review displays a deposit preview based on the current Admin setting. At 0%, it explains that the deposit is waived. If the setting cannot be displayed, the screen states that the rate will be confirmed on acceptance.
- Quotation acceptance verifies the latest quote version, stores an immutable snapshot of agreed terms plus the currently active Admin-configured contract deposit rate (`0.00%–100.00%`, default `30.00%`), computes the single contract deposit on the contracted total (full quote total for one-time or per-occurrence price multiplied by total occurrences for recurring), and creates each inspection occurrence from the accepted first date using month-end date clamping (`Jan 31` to `Feb 28` or `29`, then `Mar 31`). A revised first date is only effective after the Customer accepts the updated quote. Partner Inspector and drone eligibility is evaluated at dispatch, not frozen into the quote.
- The assigned Manager selects **Upload signed scan** and **Confirm upload**. The Web picker accepts PDF, JPG and PNG files up to 10 MB. A signed scan can be replaced until the first dispatch. Dispatch requires confirmation of the deposit or a waiver.
- Contract deposits settle strictly online (`Sepay VietQR` or `VNPay`, or automatically `Paid` as waived when set to `0%`), initiated by the owning Customer or assigned Manager and confirmed automatically upon gateway verification, unlocking Step 4 immediately once settled. Settling the deposit allocates its share cleanly across all active occurrences (with any rounding remainder absorbed by the final flight). All deposits are non-refundable, including if an occurrence or contracted request is later cancelled. For every settled deposit, owning Customer, assigned Manager, and read-only Admin can preview an official PDF deposit receipt inline (`View receipt`) or download it from Step 3, Customer and Manager Financial History, and Mobile, displaying the contract total, deposit percentage and amount, payment method, gateway reference, order code, and confirmed timestamp; meanwhile Customer Step 4 (`Preparing schedule` and `Assigned`) shows contextual crew-scheduling guidance with a direct `Messages` action.
- Before dispatching any occurrence, the system verifies active Inspector status, valid pilot licence matching the drone's Decree 288 weight class, active owned approved drone with current registration, and zero cross-customer schedule conflicts. Dispatch propagates the request-configured inspection checkpoints onto the created inspection occurrence for flight documentation and report compilation, falling back to the building's default checkpoints only when the request has no custom selection.
- For a recurring request, **Apply to remaining** displays the number of unassigned occurrences. The system checks each occurrence separately and reports any scheduling conflicts.
- The assigned Manager may cancel an individual occurrence after contract signing, subject to the inspection and settlement states. Cancelling all remaining occurrences transitions the contracted request to `Cancelled` (making the building eligible for a new request); cancelling every remaining unassigned occurrence while at least one assigned occurrence remains promotes the request from `Contract Signed` to `Assigned`.
- When the Inspector declines during `Pending Acceptance`, escalates via `Need help?`, or withdraws before field work, the inspection remains `Scheduled` (or `Field Completed` after reassignment prior to resuming field work) with the assignment marked declined and flagged as requiring Manager reassignment. The assigned Manager can reassign the crew or cancel the occurrence with a reason. Cancellation cancels the occurrence, clears the reassignment flag, and preserves both the Inspector's withdrawal reason and the Manager's cancellation reason.
- Reassignment of an accepted occurrence returns it to pending Inspector acceptance. When an inspection is in `Field Completed` (for example after completing Flight 1 and aborting Flight 2), Manager may still reschedule, reassign, or cancel (preserving completed flight history) provided no field session is open, no report is `Submitted` or `Published`, and the occurrence is neither accepted nor paid; newly reassigned Inspectors confirm `Accept mission` or `Decline mission` from `Field Completed` before resuming field work. Once a report is submitted or published, dispatch recovery and cancellation are blocked.
- **Normal cases**: Customer accepts quote, occurrences materialize, Manager uploads signed paper contract and dispatches eligible crew (single or bulk) cleanly, and occurrences enter `Scheduled` (`Pending Acceptance`).
- **Abnormal cases**: Dispatch before signed contract upload, conflicting Inspector or drone schedule for another Customer, expired credentials at occurrence start, unowned drone, or attempting dispatch recovery while a session is open or after report submission or settlement is rejected.

---

### 3.11 `FE-10` — Messaging (Order Chat, Partner Chat & Inspection Chat)

#### 3.11.1 Exchange messages with a participant

![Manager request conversations](assets/screens/mgr-messages.png)

*Figure 3.45 — Manager request conversations.*

![Customer conversations about an inspection request](assets/screens/cus-messages.png)

*Figure 3.46 — Customer conversations about an inspection request.*

- **Function trigger**: Customer and assigned Manager exchange pre-contract commercial messages on a request; Customer and assigned Inspector exchange per-inspection site-access messages on a dispatched occurrence; or the assigned Manager and an assigned or active Partner Inspector coordinate execution details in a private per-request **Partner Chat**.
- **Actors**: Customer, Manager, Inspector.
- **Function description**: Provide strictly isolated contextual chat channels — commercial **Order Chat** (Customer ↔ assigned Manager), operational **Inspection Chat** (Customer ↔ assigned Inspector), and partner coordination **Partner Chat** (assigned Manager ↔ assigned Inspector per service request) — with verified attachment validation and read receipts.
- **Screen layout**: Unified Customer `Messages` inbox switching between `Service requests` (Order Chat) and `Inspector` (Inspection Chat) tabs; Manager `Messages` inbox switching between `Customers` (Order Chat) and `Inspectors` (Partner Chat) tabs plus a Step 4 Dispatch `Messages` entry; Inspector `Messages` inbox switching between `Customers` (Inspection Chat) and `Managers` (Partner Chat) tabs; and Customer Mobile chat screens.

**Function Details**

- On Mobile, the Customer sends text messages in Order Chat. Web supports attachments.

- **Order Chat** exclusively connects the owning Customer and the single assigned Manager on that service request.
- **Inspection Chat** exclusively connects the owning Customer and the assigned Inspector on that inspection occurrence, remaining completely isolated from commercial pricing and explicitly inaccessible to Admin and Manager.
- **Partner Chat** exclusively connects the request's assigned Manager and an Inspector linked to an occurrence on that service request (or currently dispatched to that Customer), remaining completely inaccessible to Customer, Admin, uninvolved Managers, and uninvolved Inspectors.
- All three channels enforce a message body limit (`<= 4,000` characters, optional only when attachments exist) and up to `5` verified attachments (`PNG`, `JPG`, `WEBP`, `PDF`, or `DOCX`, `10 MiB` per file and `20 MiB` total per message) stored privately with integrity checksums and file-type validation (`MSG34`).
- Admin and uninvolved Managers, Inspectors, or other Customers are refused read, write, and attachment download access. Chat messages never alter quotation terms.
- **Normal cases**: Customer negotiates quote terms with Manager in Order Chat; Manager coordinates dispatch logistics with the assigned Inspector in Partner Chat; Inspector coordinates rooftop access with Customer in Inspection Chat on Web or Mobile.
- **Abnormal cases**: Oversized or disallowed attachment types (`MSG34`), blank text with zero files (`MSG02`), Customer or Admin attempting to read or post in Partner Chat, Manager attempting to read Inspection Chat, or another Customer's download request fails closed.

---

### 3.12 `FE-11` — Assignment Acceptance Timeout & Escalation Handling

#### 3.12.1 Respond to an assignment

![Manager inspection queue](assets/screens/mgr-inspections.png)

*Figure 3.47 — Manager inspection queue.*

![Inspector inspection queue](assets/screens/ins-inspections.png)

*Figure 3.48 — Inspector inspection queue.*

![Pending assignment with acceptance and decline actions](assets/screens/ins-assignment.png)

*Figure 3.49 — Pending assignment with acceptance and decline actions.*

![Inspector calendar and scheduled inspections](assets/screens/ins-calendar.png)

*Figure 3.50 — Inspector calendar and scheduled inspections.*

![Inspection schedule and crew availability](assets/screens/mgr-reschedule.png)

*Figure 3.51 — Inspection schedule and crew availability.*

![Eligible replacement crews for the proposed window](assets/screens/mgr-change-crew.png)

*Figure 3.52 — Eligible replacement crews for the proposed window.*

- **Function trigger**: A dispatched inspection remains awaiting partner acceptance longer than the administrator-configured acceptance window without an Inspector response, or Admin updates the timeout setting.
- **Actors**: Admin, Manager, Inspector, System.
- **Function description**: Enforce a bounded response deadline for partner inspection assignments so unaccepted missions automatically release crew schedules and escalate back to the owning Manager.
- **Screen layout**: Admin Operations Settings (`1–720` hours, default `24`h), Inspector assignment accept and decline actions, workspace `Need help?` Manager escalation, Manager contracts and inspections warning badges, and escalation deep-link notifications.

**Function Details**

- Admin configures the assignment acceptance deadline (`1–720` hours, default `24` hours) in Operations Settings. Non-administrators cannot change this setting.
- When a `Scheduled` dispatch in `Pending Acceptance` exceeds the configured timeout window from its assignment timestamp, the scheduled timeout monitor atomically cancels the unaccepted inspection, clears the crew reservation, returns the occurrence to `Pending Assignment` (reopening an assigned parent request so a new crew can be chosen), and records which Inspector timed out and when. (`Field Completed` inspections preserve Flight 1 history and wait for explicit Manager action rather than auto-cancelling.)
- Duplicate-free timeout escalation notifications alert both the owning Manager (linking straight to the request detail for reassignment) and the timed-out Inspector, plus an audit entry.
- While an inspection awaits confirmation (`Pending Acceptance`), the assigned Inspector selects **Accept mission** or **Decline mission** with a non-blank reason. After acceptance, Stage 1 manages flight-permit upload and routes crew or schedule requests to the owning Manager through workspace header **Need help?** Partner Chat escalation (while pre-field cancellation remains available when `Scheduled` or `Field Completed` after reassignment before new field work starts and is blocked once a field session has started).
- A successful **Decline mission** releases reservations for the Inspector and drone immediately. A Manager can book either resource for another request in the same time window if it meets the usual eligibility and schedule checks. The original occurrence retains the decline reason and remains available for Manager reassignment or cancellation.
- **Normal cases**: Admin sets timeout policy; if an Inspector fails to respond within the window on a scheduled mission, the monitor cleanly unassigns the occurrence, notifies Manager and Inspector, and enables immediate crew re-dispatch; an accepted Inspector needing schedule help escalates via `Need help?` in Partner Chat.
- **Abnormal cases**: The system rejects timeouts below `1` or above `720` hours, refuses acceptance after timeout cancellation, refuses pre-field cancellation while a field session is open, and blocks cancellation once field work has started for the current assignment even after an abort.

---

### 3.13 `FE-12` — System Notifications & Alert Center

#### 3.13.1 Review operational alerts

![Customer notification centre](assets/screens/cus-notifications.png)

*Figure 3.53 — Customer notification centre.*

- **Function trigger**: Operational lifecycle events occur across contracts and finance (request created, Manager assigned, reassigned, or unassigned, quote issued, updated, or accepted, signed contract uploaded with upfront deposit reminder, online contract deposit settled notifying Customer, assigned Manager, and active Admins, report accepted, payout settled, refund or receivable updated), inspections and reports (assignment issued notifying both assigned Inspector and owning Customer, assignment accepted, declined, cancelled, timed out, rescheduled, or overdue, flight permit uploaded, field session completed or aborted, video processing ready or failed, report submitted, returned, withdrawn or published, clarification requested, Inspector rated), fleet and onboarding (drone submitted, approved, or rejected, 30-, 7- and 0-day drone registration and pilot-licence expiry reminders, partner application updated, approved, or rejected), or account security (account status or role change, password change or reset, bulk session revocation), or a user opens Notifications or chat inboxes.
- **Actors**: All Login Roles (Admin, Manager, Customer, Inspector), System.
- **Function description**: Deliver reliable, deduplicated, role- and scope-isolated in-app notifications, bulk mark-all-as-read synchronization, localized unread counters across all three chat channels and in-app alerts, and critical email notices for onboarding, expiry, and security events.
- **Screen layout**: Top-bar Notification Bell unread badge and popover, localized Notifications inbox on Web and Customer Mobile, category badges, **Mark all as read** action (covering in-app alerts and all three chat channels), and role-appropriate deep links to the linked record.

**Function Details**

- Lifecycle transitions emit transactional notifications asynchronously and deduplicate per intended recipient and event key so retried background jobs never generate duplicate alerts.
- Critical bilingual (Vietnamese and English) in-app alerts cover all five operational pillars: contracts and finance, inspections, video, and reporting, drone and licence compliance, partner onboarding, and account security.
- For critical milestones (partner application decisions, 30-, 7- and 0-day drone registration and licence expiry reminders, and account security changes), the platform also dispatches best-effort bilingual email notifications when mail delivery is configured, without failing or rolling back core business transactions if mail delivery is unavailable.
- Web and Mobile views render notification titles and bodies cleanly in the user's active locale (`vi` or `en`); marking all notifications as read updates unread state and timestamps consistently across devices.
- The Notification Bell and Notifications view show unread counts and previews for the signed-in user's conversations in the active workspace. Customers see Order Chat and Inspection Chat. Managers see Order Chat and Partner Chat. Inspectors see Inspection Chat and Partner Chat. Administrators receive system alerts.
- Selecting a chat notification opens the exact conversation and its tab, including when Messages is already open. Chat access follows role, Customer ownership, and assignment authorization.
- **Normal cases**: Domain transitions produce one bilingual notice per authorized recipient even on retry; critical milestones also send best-effort email alerts; Web and Mobile display the user's locale cleanly; selecting **Mark all as read** clears unread badges and deep links navigate directly within authorized scope.
- **Abnormal cases**: Repeated checks send one reminder for each expiry milestone. If email delivery fails, the in-app alert remains available. Users cannot read or mark another user’s alerts.

---

### 3.14 `FE-13` — Flight Permit Upload & Inspector Self-Attestation Gate

#### 3.14.1 Document a flight permit

![Inspector flight permit stage](assets/screens/ins-ws-permit.png)

*Figure 3.54 — Inspector flight permit stage.*

- **Function trigger**: An assigned Inspector uploads or replaces the aviation flight permit in Workspace Stage 1; a drone change or an out-of-window reschedule invalidates the current permit and requires an inspector re-upload.
- **Actors**: Inspector (uploader and accountable self-attestor), Manager, Admin (read-only view and audit trail), System.
- **Function description**: Enforce documented mission flight-permit submission (`<= 25 MB`, verified file signature and integrity checksum, structured permit metadata). The assigned Inspector uploads the permit and is responsible for it; the upload becomes effective immediately once validation passes, with no Manager or Admin approval. A valid, effective permit gates the start of any on-site field session, and Manager and Admin access is limited to read-only viewing and the audit trail.
- **Screen layout**: Inspector Workspace Stage 1 has the permit upload and validation card (**Save flight permit**, **View permit document**, and **Replace permit**) plus workspace header **Need help?** escalation to the assigned Manager. Manager and Admin can read the permit and audit trail.

**Function Details**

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

#### 3.15.1 Record field work

![Flight telemetry connection](assets/screens/ins-bridge.png)

*Figure 3.55 — Flight telemetry connection.*

![Inspector pre-flight checklist](assets/screens/ins-ws-preflight.png)

*Figure 3.56 — Inspector pre-flight checklist.*

![Inspector field session](assets/screens/ins-ws-flightsession.png)

*Figure 3.57 — Inspector field session.*

![Inspector post-flight checks](assets/screens/ins-ws-postflight.png)

*Figure 3.58 — Inspector post-flight checks.*

![Manager field audit](assets/screens/mgr-ws-audit.png)

*Figure 3.59 — Manager field audit.*

![Flight logs](assets/screens/adm-flight-logs.png)

*Figure 3.60 — Flight logs.*

![Customer inspection progress](assets/screens/cus-inspection-tracking.png)

*Figure 3.61 — Customer inspection progress before Manager publication.*

![Mobile Customer inspection progress](assets/screens/mob-inspection-detail.png)

*Figure 3.62 — Mobile Customer inspection progress.*

- **Function trigger**: Assigned Inspector completes pre-flight checklist and starts, completes, or aborts a field session, connects read-only `SmartDroneHub` flight telemetry, imports an offline log, submits a manual flight declaration, or users open Dashboards and Calendar.
- **Actors**: Inspector, Manager, Customer, Admin, `SmartDroneHub`.
- **Function description**: Execute accountable on-site field sessions gated by valid inspector-uploaded permits and safety checklists, capture read-only flight telemetry, traces, and mission MP4 video (or log and manual fallbacks without fabrication), handle aborts, and surface operational schedule and dashboard views.
- **Screen layout**: Pre-flight safety checklist tab, Flight Operation console (with live `SmartDroneHub` telemetry and gimbal status), Post-flight target building checkpoint verification, four-role Dashboards, and the Inspector Schedule Calendar.

**Function Details**

- The Inspector checks the weather assessment against local conditions and the selected drone’s wind resistance. If weather data is unavailable, the Inspector verifies conditions on site. **Flight Telemetry Bridge** shows connection settings. Admin can review individual flight logs.

- Session start verifies that the inspection is `Scheduled` or `Field Completed` (with no report submitted or published), a valid inspector-uploaded permit is in effect and covers the actual flight time, the assigned drone serial matches, pilot and drone credentials remain current, the required pre-flight checklist items and a safety note are completed, and no other session is already active.
- Active sessions support recording multiple flights or sorties with telemetry linked per sortie, and while an inspection remains `Field Completed` prior to findings baseline confirmation, the assigned Inspector may open additional field sessions or days and inspect aggregated multi-day totals.
- Active sessions may optionally connect to `SmartDroneHub` in strictly read-only telemetry mode (flight status, mode, GPS coordinates, altitude, speed, heading, battery, waypoint, and gimbal status; never sending flight actuation commands), saving the flight trace and synchronizing mission MP4 video.
- Only the assigned Inspector may read live telemetry during an active session. The owning Customer can follow inspection progress and may read flight summaries and traces once the inspection report is published.
- When live tracking is unavailable, **Unable to connect? Import a flight log** lets the Inspector import an SRT, CSV, KML or GPX file up to 15 MB. Missing readings appear as unavailable. With **Declare flight manually**, the Inspector enters the **Reason for no live tracking**, estimated duration and a field note. The flight record identifies manually entered estimates.
- Completion records the configured post-flight checklist and building checkpoints and moves the mission to `Field Completed`. Aborting requires a written reason, records a reliability event against the Inspector, preserves `Field Completed` when an earlier sortie finished (or reopens to `Scheduled`), and notifies Managers to reschedule, reassign, or cancel. Role-scoped Dashboards count only confirmed findings, and the Inspector Schedule Calendar shows `Month`, `Week`, `Day` and `Year` views with abort alerts.
- **Normal cases**: Inspector completes pre-flight checks, connects live telemetry via SmartDroneHub, flies mission, and completes post-flight items to reach `Field Completed`.
- **Abnormal cases**: Starting without a valid inspector-uploaded permit (`MSG37`, `MSG40`), expired permit or credentials, corrupt or position-less log import (`MSG45`), or missing safety or abort notes is rejected.

---

### 3.16 `FE-15` — Field Evidence Intake & Chunked Video Processing Pipeline

#### 3.16.1 Organize field evidence

![Media and compression settings](assets/screens/adm-media.png)

*Figure 3.63 — Media and compression settings.*

![Inspector evidence workspace](assets/screens/ins-ws-evidence.png)

*Figure 3.64 — Inspector evidence workspace.*

- **Function trigger**: Assigned Inspector selects an upload category, uploads photographs or large MP4 videos, reassigns a capture category, promotes video keyframes, or authorized users view thumbnails or stream playback via scoped tickets.
- **Actors**: Inspector, Manager, Customer, Admin, System.
- **Function description**: Handle reliable field photograph and large MP4 video intake organized by inspection category (`Upload category` or `Others (Uncategorized)`), with capture-metadata preservation, image normalization, resumable chunked uploads, background playback transcoding, duplicate filename auto-numbering, and secure time-limited media streaming.
- **Screen layout**: Inspector Workspace Stage 5 (`Field Evidence`) with `Upload category` selector (`Others (Uncategorized)` option), `Choose files` and `Upload` controls, underline category scope tabs, capture search and filters (`File type`, `Evidence status`), single active capture preview bar (`View on map`, `Move to category`, `Delete evidence`), and video player with keyframe capture dialog.

**Function Details**

- Admin configures image and video processing limits under **Media & Compression**. The Inspector reviews the saved evidence before confirming findings.

- Photographs (`<= 10 MB`) preserve available capture metadata (GPS, timestamp, orientation) before upright resizing to the configured target edge (`1,920 px` default, Admin-configurable) and generating a `480 px` thumbnail. Missing camera metadata is disclosed rather than fabricated.
- Inspectors can choose an inspection category or `Others (Uncategorized)` during direct photo upload or resumable chunked upload, filter the evidence register by category scope tab, and reassign an active capture via `Move to category` while keeping linked findings intact.
- Videos (`<= 2 GiB`) upload through resumable `10 MiB` chunks, retaining the raw upload safely until background conversion produces a web-playable `1080p` MP4 rendition and a `480 px` poster image (failed conversions remain retryable).
- Duplicate filenames within the inspection auto-number cleanly (`name (1).ext`, `name (2).ext`) and notify the uploader (`MSG17`).
- The Inspector can save a video frame as linked evidence. Image scaling preserves the source size up to the configured limit, which defaults to 1,920 pixels on the long edge.
- **Normal cases**: Inspector selects a category, uploads crisp building photos and large MP4 inspection footage (resuming cleanly if network drops), adjusts capture categories cleanly, extracts keyframes, and authorized reviewers stream 1080p video smoothly.
- **Abnormal cases**: Oversized or corrupt image, unsupported file type, requesting playback before video processing finishes (`MSG43`), expired or tampered playback token, or cross-customer stream attempt fails closed.

---

### 3.17 `FE-16` — AI Defect Detection & Findings Confirmation

#### 3.17.1 Confirm inspection findings

![Inspector inspection workspace — findings](assets/screens/inspector-ws-findings.png)

*Figure 3.65 — Inspection workspace findings review.*

![Evidence awaiting image analysis](assets/screens/ins-detection.png)

*Figure 3.66 — Evidence awaiting image analysis.*

- **Function trigger**: Assigned Inspector triggers batch, single-image, or video-frame detection, filters candidates, edits, accepts, rejects, or adds manual findings, or confirms the findings baseline; or Admin configures AI threshold.
- **Actors**: Inspector, Admin, Automated Defect Detection Service, Optional Secondary Vision Fallback.
- **Function description**: Run automated building-defect detection across five structural defect classes (`crack`, `leakage`, `abscission`, `corrosion`, `bulge`) with optional secondary Vision fallback and require explicit Inspector human confirmation before findings become official.
- **Screen layout**: Stage 6 (`Defect Findings`) underline category scope tabs, unified `Search captures & findings` field, segmented status filter bar (`All active`, `Unconfirmed`, `Confirmed`, `Removed`), `Draft all notes` and `Analyze all images` actions, compact capture-grouped cards (`Move to category`, progressive `+ Location`, `Show detected regions`, finding rows), Admin `AI Settings` (`70%` default threshold), and Profile vision-fallback opt-out toggle.

**Function Details**

- The Inspector can save a manual finding with **Save finding**. A watermarked image identifies the selected finding when available.

- Automated detection runs the primary building-defect model; if the primary detector is unavailable or returns no detections and the acting user allows secondary fallback, a secondary external Vision model runs automatically. Users who opt out in Account Settings never invoke external Vision fallback.
- Candidate findings start as unconfirmed advisory proposals unless the administrator-configured auto-confirm threshold (`70%` default) applies. Re-analyzing replaces only unreviewed pending suggestions while preserving already-confirmed findings.
- Inspectors can add manual findings (with no invented AI confidence score) and draw or adjust normalized defect bounding boxes on imagery.
- Inspectors can filter captures and findings across underline category tabs, `Search captures and findings`, segmented confirmation chips (`All active`, `Unconfirmed`, `Confirmed`, `Removed`), and optional advanced filters, expand per-capture location fields (`+ Location`) cleanly when needed, and move captures between inspection categories via `Move to category`.
- Confirming the findings baseline requires zero unreviewed pending findings (or explicit zero-defect acknowledgement). Any subsequent edit to findings or evidence clears the confirmation lock until re-confirmed, and findings become read-only once a report is submitted or published.
- **Normal cases**: Inspector runs batch AI detection, filters `Unconfirmed` proposals, inspects boxes, adds any missed defect manually, and confirms the official findings baseline.
- **Abnormal cases**: Unauthorized caller running detection, confirming while unreviewed proposals remain (`MSG21`), editing findings while a report is under review, or complete detector outage still allows full manual finding entry.

---

### 3.18 `FE-17` — AI Case & Standard Retrieval, Note Drafting & Report Summary

#### 3.18.1 Draft notes from relevant sources

![Expanded AI Executive Summary and recommended actions in a published report](assets/screens/cus-ai-summary.png)

*Figure 3.67 — Expanded AI Executive Summary and recommended actions in a published report.*

- **Function trigger**: Inspector views finding references or clicks `Draft note with AI` or batch `Draft all notes`, or generates an inspection report's AI Executive Summary, or Customer opens Mobile inspection detail, or a report publishes.
- **Actors**: Inspector, Customer, Manager, Admin, Automated System (`DroneKnowledgeAI`, Advisory Narrative Service).
- **Function description**: Ground Inspector finding notes and report summaries in customer-isolated historical defect cases and seeded engineering standards (`TCVN 9343:2012`, `TCVN 9361:2012`, `EN 1504-9`, `ISO 12944-5`, `ASTM C1583`) using multilingual semantic similarity with automatic keyword-matching fallback.
- **Screen layout**: Finding-card `Draft note with AI` button and collapsed `References` disclosure, toolbar `Draft all notes (N)`, report `AI Executive Summary` with `Matched Cases & Standards` footer, and Customer Mobile collapsible matched-references strip.

**Function Details**

- **Recommendations & Note Drafting**: Each finding displays up to one historical case and two guidelines and lets the Inspector generate a localized bilingual draft note individually (`Draft note with AI`) or in batch (`Draft all notes`), indicating whether semantic similarity or keyword fallback was used. Drafted notes populate only the editable input field and never auto-save or auto-confirm findings.
- **Customer Isolation**: Historical case matching restricts results strictly to the current Customer account plus anonymized benchmark cases (`6` benchmark cases with zero customer personal data), and always excludes the current inspection from matching itself.
- **Indexing & Fallback**: Semantic similarity search indexes newly confirmed findings automatically when a report is published (including re-inspection resolution outcomes). If the semantic search service is unavailable, retrieval degrades cleanly to keyword-based matching without blocking workflows.
- Report summaries can draw on one relevant inspection case and up to two engineering guidelines. The mobile report displays references when matches exist.
- **Normal cases**: Inspector drafts bilingual standard-grounded technical notes individually or in batch, reviews references, and generates an executive summary linked to matched cases and standards; Customer sees matched standards read-only on published deliverables.
- **Abnormal cases**: Cross-customer case exposure, self-matching within the current inspection, or temporary retrieval service unavailability (handled by automatic keyword fallback or `MSG19`) never blocks findings or reporting workflows.

---

### 3.19 `FE-18` — Inspection Report Compilation, Independent Review & Official Publication

#### 3.19.1 Submit and publish a report

![Manager report review](assets/screens/manager-ws-review.png)

*Figure 3.68 — Manager report decision and publication readiness.*

![Inspector review of a submitted report and withdrawal action](assets/screens/ins-ws-report.png)

*Figure 3.69 — Inspector review of a submitted report and withdrawal action.*

- **Function trigger**: Assigned Inspector opens Report tab, prepares and submits a report version after findings confirmation, or an independent Manager approves, publishes, or returns a submitted version (Admin retains read-only visibility), or an authorized reader downloads the rendered PDF.
- **Actors**: Inspector, Manager, Customer, Admin (read-only view).
- **Function description**: Consistently compile versioned inspection reports from confirmed findings and field telemetry, enforce independent non-author Manager review (`Submitted`, `Returned`, `Published`, `Superseded`), publish immutable official versions, and generate A4 PDFs on demand without buffering video bytes.
- **Screen layout**: Stage 7 (`Report` authoring panel with single-shot advisory narrative draft and PDF preview), Manager `Reports` review queue, Manager Workspace `Review` screen (Approve, Return-with-Reason, and Publish; Admin sees read-only inspection without decision actions), and Customer `Reports` archive.

**Function Details**

- **Compilation & Submission**: Report sections compile consistently from a fixed numbered structure using only confirmed findings, evidence metadata, and field session data once the findings baseline is confirmed; the Inspector reviews the prepared content before submission. Authors may request a single advisory narrative draft clearly marked advisory before explicitly submitting the report for review.
- **Independent Review & Publication**: Only a Manager who is not the report author independently approves and publishes the report directly or returns it with a mandatory written reason (reverting the inspection for revision); Admin holds read-only view access only and cannot review or publish. Prior published versions remain preserved in history as `Superseded`.
- **Web Report Revision**: When returning a report, the Manager selects Review & Submit, Defect Findings, or Field Evidence and explains the requested change. The Inspector can read the reason and navigate to that step. Re-inspection findings or evidence revisions lead to Defect Verification. The Inspector must submit the corrected report for review before publication. The Manager can publish only after reviewing the resubmission.
- Customers see published versions and can download the report PDF. The author can withdraw a submitted version before a reviewer acts.
- **Normal cases**: Inspector prepares report `v1`, edits optional advisory summary, and submits; another Manager reviews side-by-side evidence and confirmed findings, selects **Approve report** to publish `v1`. The Customer can download the official PDF before making the final payment.
- **Abnormal cases**: Submitting before findings confirmation (`MSG33`), author attempting self-review or self-publication, Admin or non-Manager attempting review or publication, returning without reason (`MSG15`), or Customer requesting an unpublished draft fails closed.

---

### 3.20 `FE-19` — Customer Report Acceptance & Clarification Workflow

#### 3.20.1 Accept a report or request clarification

![Customer view of the published report](assets/screens/cus-inspection-report.png)

*Figure 3.70 — Customer view of the published report.*

![Mobile Customer published report](assets/screens/mob-inspection-report.png)

*Figure 3.71 — Mobile Customer published report.*

![Rating criteria](assets/screens/adm-ratings.png)

*Figure 3.72 — Rating criteria.*

![Performance criteria and optional Customer comments](assets/screens/cus-rating.png)

*Figure 3.73 — Performance criteria and optional Customer comments.*

- **Function trigger**: An owning Customer inspects a published inspection report version on Web or Mobile and chooses to accept the official deliverable or request clarification or revision before acceptance.
- **Actors**: Customer, Manager, Inspector.
- **Function description**: Record explicit Customer acceptance of a specific published report version to unlock billing settlement, and restrict pre-acceptance clarification requests strictly to the owning Customer account.
- **Screen layout**: Customer Web official report deliverable viewer and settlement card, Manager and Inspector acceptance badge, and Customer Mobile `Report` and `Settlement` tabs (`#1: Accept official report`).

**Function Details**

- Admin manages the criteria under **Inspector Ratings**. On Mobile the Customer reads the official report and opens **Settlement** to choose **Accept Report** or **Request Clarification**.

- Accepting a report verifies that the referenced version is `Published`, records acceptance against that exact version, stamps the acceptance timestamp on the invoice, and transitions payment status to `Payment Due`.
- Before acceptance, only the owning Customer may submit up to two clarification requests (Manager, Admin, Inspector, or another Customer cannot invoke clarification or acceptance). Acceptance cannot occur on unpublished versions or twice on an already-accepted occurrence.
- Once an inspection reaches `Completed` with an assigned Inspector, the owning Customer (on Web or Customer Mobile) and Manager may each submit at most one Inspector rating scored `1–5` overall and across Admin-configured role criteria, editable within `7` days of creation. Aggregate rating summaries appear on Partner Candidate selection and Inspection detail while Customer views hide other Customers' comments, and submitting a rating notifies stakeholders.
- **Normal cases**: Owning Customer reviews published `v1` on Web or Mobile, optionally sends pre-acceptance clarification, clicks **Accept report** to move cleanly into settlement, and rates the Inspector after completion.
- **Abnormal cases**: Non-owning Customer, Manager, Admin, or Inspector invoking acceptance or clarification, accepting an unpublished or superseded version, or submitting clarification or rating edits outside the permitted window is rejected.

---

### 3.21 `FE-20` — Online Service Fee Payment (`Sepay` VietQR & `VNPay`)

#### 3.21.1 Pay the remaining inspection fee

![Customer settlement](assets/screens/cus-inspection-settlement.png)

*Figure 3.74 — Customer settlement.*

![Mobile Customer settlement screen](assets/screens/mob-inspection-settlement.png)

*Figure 3.75 — Mobile Customer inspection settlement with confirmed deposit deduction, report PDF, rating, and re-inspection trigger.*

![Balance due after deposit and available payment methods](assets/screens/cus-payment-options.png)

*Figure 3.76 — Balance due after deposit and available payment methods.*

- **Function trigger**: After report acceptance (`Payment Due`), Customer initiates `Sepay` VietQR or `VNPay` checkout, a gateway confirms payment, or Manager confirms manual payment or clears an unpaid gateway order.
- **Actors**: Customer, Manager, `Sepay`, `VNPay`.
- **Function description**: Settle the outstanding VND balance through an enabled payment service or an authorized Manager’s confirmation of a bank transfer.
- **Screen layout**: Step 2 of Customer Settlement card on Web and Customer Inspection detail on Mobile (Sepay VietQR dialog with copyable transfer code or VNPay launch, displaying the calculated localized `Amount due`), Customer or Manager unpaid-order reset action, Manager manual wire confirmation, and Finance Settings gateway switches.

**Function Details**

- Initiating online checkout is allowed only after report acceptance (`Payment Due`) and validates whole-VND payable totals. Online checkout supports Sepay VietQR and VNPay across Web and Customer Mobile: Sepay generates a VietQR payment code carrying the occurrence transfer code and authenticates incoming bank-transfer notifications, checking the receiving account number, rejecting mismatched transfer amounts, and persisting every processed notification without duplicate settlement; Web and Mobile clients display the QR and bank details, refresh status automatically, and close cleanly once `Paid`. VNPay verifies its callback cryptographic signature and redirects Web or Customer Mobile back to the settlement screen, confirming settlement only after verified gateway confirmation (`Paid`), and receipt PDFs render the recorded settlement confirmation timestamp.
- Web and Mobile show the agreed fee less the confirmed deposit allocated to the inspection. For example, a 30% deposit leaves 70% due. A waived deposit leaves the full fee due. The Customer cannot edit the amount at checkout. Every confirmation must match the amount due.
- Switching gateways, retrying checkout, cancelling or timing out releases the unpaid online order. The Customer or assigned Manager may also clear an unpaid order. A pending manual transfer must be resolved before a new checkout can begin (`MSG49`). Late confirmations are recorded for reconciliation.
- Both gateways may be disabled by configuration; when enabled in `Payment Due` after report acceptance, an authorized Manager may also record an attributable manual wire confirmation. Verified Customer settlement makes the Partner Inspector payout eligible, but does not send it.
- **Normal cases**: Customer pays via Sepay VietQR or VNPay, the payment service confirms the transfer, the balance is marked `Paid`, and stakeholders are notified (`MSG47`).
- **Abnormal cases**: Payment attempt before report acceptance, switching gateway while a manual wire order is still pending (`MSG49`), or a mismatched amount prevents payment. Repeated confirmation of a transfer never settles it twice.

---

### 3.22 `FE-21` — Payment Deadlines, Invoices & Payment Document Management

#### 3.22.1 Download a payment notice or receipt

![Administrator finance and commission settings](assets/screens/admin-finance-settings.png)

*Figure 3.77 — Administrator commission, contract deposit, and payment gateway configuration.*

- **Function trigger**: Customer report acceptance creates and stamps an invoice and due deadline; a daily background check monitors unpaid due windows; or an authorized Customer, Manager, or assigned Inspector downloads the payment notice or receipt PDF.
- **Actors**: Customer, Manager, Inspector, Admin, System.
- **Function description**: Snapshot commission and commercial terms onto per-occurrence invoices, enforce configurable payment-due deadlines with a single overdue reminder while preserving report access, and generate role-scoped non-tax-invoice payment notice and receipt PDFs. The published report PDF is an inspection record available to in-scope actors from publication onward.
- **Screen layout**: Payment-due countdown badge in Customer and Manager views, the Web settlement card for Managers and Admins showing the agreed order total, earned platform commission, and net Inspector share, the Customer Web card showing the contract total, confirmed deposit deduction, and **Amount to pay** balance, and actions to download a payment notice or receipt as a PDF across Web and Mobile.

**Function Details**

- Every service invoice captures the agreed VND price and configured platform commission percentage at creation time.
- The Admin can set the payment term to a whole number from 1 to 365 calendar days. The default is 7 days. The system sets the due date when the Customer accepts the report and preserves that date when the Admin changes the term.
- When an unpaid invoice passes its due date, the system sends at most one overdue reminder to the owning Customer and active Managers. The Customer retains access to the published report. Confirmed payment makes the receipt available and makes any unsettled Inspector payout eligible.
- Requesting the payment document PDF is refused before report acceptance (`MSG48`), renders an internal A4 Payment Notice while payment is due (showing the due date and exact amount due), and renders a Payment Receipt once paid (showing the full amount paid, recorded method, available gateway order reference, and recorded confirmation timestamp). Both PDFs present the stored commission-only contract total along with the paid deposit and installment breakdown when a deposit is confirmed, carry an internal non-tax-invoice notice, keep payment state read-only, and restrict access to the owning Customer, assigned Inspector, Manager, and Admin. A paid receipt remains available regardless of live gateway availability.
- **Normal cases**: The Customer reads the published report and accepts it. The system sets the due date using the active payment term. The Customer downloads the notice, pays the balance, and downloads the receipt on Web or Mobile.
- **Abnormal cases**: Requesting payment document before report acceptance (`MSG48`), another Customer or unassigned Inspector requesting the document, or repeated daily checks firing duplicate overdue alerts is prevented cleanly.

---

### 3.23 `FE-22` — Partner Inspector Payout Reconciliation

#### 3.23.1 Reconcile Inspector earnings

![Manager inspector payout queue](assets/screens/mgr-payouts-clean.png)

*Figure 3.78 — Manager Inspector payouts reconciliation queue.*

- **Function trigger**: The Customer's final payment is confirmed, or an accepted report has an overdue unpaid invoice and the Manager needs to record a platform-funded advance.
- **Actors**: Manager, Inspector, Customer.
- **Function description**: Settle the Inspector's net earnings separately from report publication and Customer collection. Require complete Inspector bank details, reconcile verified outgoing Sepay transfers or Manager-recorded manual transfers, and respect refund holds and role-based access.
- **Screen layout**: Manager `Inspector Payout` and `Inspector payouts` views show the eligible net amount, the Inspector's receiving account, and Sepay VietQR or manual settlement actions. Inspectors configure their receiving account in their profile.

**Function Details**

- Confirmed Customer payment makes an unsettled payout eligible. A verified Sepay transfer for the correct amount or a recorded manual transfer settles the ordinary payout.
- For an overdue unpaid invoice, the Manager can record a platform-funded advance for the full net amount owed to the Inspector. The Manager records the transfer reference and reason after the platform has made the transfer. The system marks the Inspector payout as paid and leaves the Customer invoice due. When the Customer pays, the system records recovery of the advance and prevents a second Inspector disbursement.
- Inspectors configure their complete receiving bank details (standardized VietQR bank name, account number, account holder, and optional branch) before any payout link or disbursement can be created, using the Inspector's registered account rather than a platform merchant account. Manager, Admin, and Inspector views display those bank details cleanly while Customer views mask them.
- Final payable amount is capped after verified refund reductions, and any active pending refund or unreconciled historical refund holds payout disbursement until resolved or released.
- Finance views hide internal platform commission, payout references, bank account details, and receivable and recovery ledgers from Customer users while showing Manager and Inspector permitted fields cleanly.
- **Normal cases**: The Manager publishes the report. The Customer accepts it and settles the balance. The Manager pays the now-eligible Inspector using Sepay VietQR or records a manual transfer. The payout is marked `Paid` after confirmation.
- **Abnormal cases**: The system blocks an ordinary payout while Customer payment is outstanding. It rejects an advance before the deadline, a partial advance, and a repeat payout. Incomplete bank details or an active refund hold block disbursement. An outgoing transfer with a mismatched amount or account does not settle payout. Customers cannot perform payout actions or view Inspector bank details.

---

### 3.24 `FE-23` — Evidence-Backed Refunds & Receivable Recovery

#### 3.24.1 Allocate a refund

![Manager refunds and adjustments dialog](assets/screens/mgr-ws-refund-3bucket-modal.png)

*Figure 3.79 — Manager refunds and adjustments workflow with contract-backed allocation.*

- **Function trigger**: A Manager initiates a refund against a captured payment, completes it after offline external bank transfer with exact accounting allocation, cancels an untransferred pending refund, reconciles an older refund record individually, or records collection against a post-payout Inspector receivable.
- **Actors**: Manager, Inspector.
- **Function description**: Track multi-stage offline-transferred refunds with exact three-bucket commission-only financial allocations, handle untransferred cancellations and historical row reconciliations, and record attributable post-payout Inspector receivables while keeping paid payouts immutable and recording recoveries explicitly.
- **Screen layout**: Manager Settlement Console separate sections for Refund Initiation, Refund Completion or Cancellation, Historical Allocation Reconciliation (by refund), and Inspector Receivable Recovery ledger.

**Function Details**

- **Initiation**: Initiating a refund verifies remaining refundable balance and request uniqueness, creates an `Initiated` refund record, reserves the amount, and immediately places a hold on any unpaid payout.
- **Completion & Allocation**: After offline external bank transfer, completing the refund requires a globally unique external reference and an exact three-bucket allocation (`Inspector payout reduction + Platform commission adjustment + Platform absorbed amount == Refund amount`). Cancelling an untransferred refund requires a written reason and is forbidden once completed (`MSG15`).
- **Historical Reconciliation**: Historical completed refunds lacking breakdown allocations are reconciled individually with a transfer evidence reference and note.
- **Receivables & Recovery**: A refund against an already-disbursed payout leaves the paid payout immutable and creates an attributable Inspector receivable. Recoveries are recorded separately against the receivable balance under concurrency protection through explicit manual recovery records. Assigned Inspector views expose a masked refund summary showing only payout reduction and receivable impact while hiding platform absorption, commission adjustments, and internal notes.
- **Normal cases**: Manager initiates refund, executes external bank transfer, and completes it with exact 3-bucket allocation; if post-payout, tracks the receivable and logs a manual recovery reference.
- **Abnormal cases**: Refund exceeding captured payment (`MSG50`), allocation sum mismatch, duplicate external reference, cancelling a completed refund, over-recovering a receivable, or Customer or Inspector invoking refund actions is refused.

---

### 3.25 `FE-24` — Post-Remediation Re-inspection & Defect Verification

#### 3.25.1 Verify a finding on re-inspection

![Follow-up request for a completed inspection](assets/screens/cus-reinspection.png)

*Figure 3.80 — Follow-up request for a completed inspection.*

- **Function trigger**: A Customer or Manager opens a follow-up re-inspection against a completed inspection with a `Published` report; assigned Inspector verifies each prior finding three ways; Web and Mobile surface `Resolved` verdict expiry warnings.
- **Actors**: Customer, Manager, Inspector, Admin.
- **Function description**: Reuse `MF2`–`MF4` flows to verify physical remediation outcomes (`Resolved`, `Unresolved`, `Inconclusive`) on each originally confirmed defect, enforcing fresh in-session evidence and verdict validity windows.
- **Screen layout**: Customer Inspections Re-inspection creation action, Before-vs-After defect verification cards, verification results for each original defect.

**Function Details**

- Creating a re-inspection linked to a prior inspection is permitted only for the owning Customer or Manager against a completed inspection with a published report (Inspector and Admin creation blocked), initializing one verification record per originally confirmed finding.
- Each source inspection can have one active follow-up. A pending MF2 re-inspection request reserves the follow-up before dispatch, and any competing follow-up request or quick re-inspection attempt (including concurrent submissions) is rejected as a duplicate active follow-up. A quick re-inspection releases the follow-up when completed or cancelled. A dispatched MF2 follow-up remains active until its remaining occurrences are cancelled or their reports are accepted.
- Editing verification verdicts is restricted to the assigned Inspector, refused while the re-inspection is still scheduled or in flight (must be `Field Completed`), and locked once a report version is submitted or published.
- Marking any defect `Resolved` requires fresh evidence captured inside a **completed** field session **of that re-inspection**, taken during that session's start-to-end flight window and never reused from the original inspection.
- A Resolved verdict remains valid for 90 days after verification. Expiry blocks report preparation, submission and publication until the Inspector verifies the finding again.
- **Normal cases**: Customer schedules a post-remediation re-inspection from **Service Payment** on the original paid report, submits the linked follow-up service request through quotation, contract, and dispatch, and the Inspector completes a new field session with fresh evidence, records fresh evidence for each resolved defect and submits the report. The Manager reviews and publishes it while the verification remains valid.
- **Abnormal cases**: Creating a second active follow-up for the same source, creating a re-inspection from an incomplete inspection or as an Inspector, submitting `Resolved` without fresh in-session capture, editing after report submission, or attempting publication after verdict expiry fails closed.

---
