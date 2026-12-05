---
title: "Report 3 - User Requirements"
document_type: report3-srs-section
weight: 25
source: "report3-software-requirement-specification.docx"
---

## 2. User Requirements

This section defines the actors of the building-inspection service and the business goals they pursue. The scope is limited to building structures as described in §1, and the use cases below are grouped across the four main flows `MF1`–`MF4` that §3 details as twenty-four atomic features (`FE-01`–`FE-24`). Partner Inspector admission is a public self-service application reviewed by platform staff; an Inspector account is created only after that review succeeds. Recurring service requests are supported, and accepting a quotation materializes their planned occurrences. Occurrence materialization is acceptance-triggered, not time-based generation.

### 2.1 Actors

| # | Actor | Description |
| --- | --- | --- |
| 1 | `ADMIN` | Platform administrator. Manages platform accounts and the building asset category catalogue; views partner Inspector applications and drone registrations in read-only oversight mode; maintains pilot-licence classes, required drone document configuration, finance settings, and AI inference settings; and reviews platform activity records. |
| 2 | `MANAGER` | Platform manager. Coordinates Inspector and drone records, reviews and approves partner Inspector applications and drone registrations, responds to customer service requests, negotiates and issues VND quotations, records signed service agreements, assigns Inspectors and drones to inspection occurrences, manages dispatch changes, independently reviews and publishes inspection reports, and manages partner payouts and refunds. |
| 3 | `CUSTOMER` | Direct Customer account holder (building owner or facility operator). Registers a Customer account and initial building subject to airspace screening; manages buildings and building documents; requests one-time or recurring inspections; negotiates and accepts quotations; follows inspection progress; accepts published reports; rates Inspectors; and pays service fees. |
| 4 | `INSPECTOR` | Partner drone inspector. Submits a public self-service application with pilot credentials and partner information; after platform approval an account is created. The Inspector then registers owned drones with registration, ownership, and technical inspection documents, conducts assigned field work, provides inspection evidence, reviews proposed findings, and prepares and submits inspection reports. Drone ownership is not a condition of partner admission. |
| 5 | Automated System and AI Actors | Four automated actors act without a login: `SYSTEM` performs airspace screening, schedule-conflict checks, lifecycle notices, assignment timeouts, and other scheduled jobs; the **AI Defect Detection Service** analyses building imagery for candidate defects with an optional secondary vision fallback; the **Advisory Narrative Service** drafts advisory finding notes and report executive summaries; and `DroneKnowledgeAI` retrieves customer-isolated historical defect cases and engineering standards. Automated output is advisory; official findings and decisions require human review. |
| 6 | External Payment and Identity Services | Google Sign-In identity service, Sepay VietQR, and VNPay service-payment processing. These services do not replace the platform's authorization, review, or recordkeeping responsibilities. |
| 7 | SmartDroneHub | An optional ground-station integration that supplies read-only flight telemetry, flight traces, and mission video for a permitted field session. It does not receive flight commands from the platform. |

The `CUSTOMER` role is also served by a native mobile application that mirrors the web experience for verdict expiry, the payment-notice and payment-receipt PDF, Inspector–Customer chat, and the compact knowledge-references strip. Other roles use the web portals.

### 2.2 Use Cases

#### 2.2.1 Diagram(s)

The system use cases are organized into five role- and capability-focused UML views (`UC-1` through `UC-5`), covering public access and authentication, asset and drone onboarding, commercial contracting and field execution, AI inspection and settlement, and platform administration.

![UC-1 Authentication and Public Access Use Case Diagram](assets/diagrams/uc-1-auth-public.png)

*Figure 2.1 — Use Case Diagram (`UC-1`: Authentication & Public Access).*

![UC-2 Assets, Drones and Partner Onboarding Use Case Diagram](assets/diagrams/uc-2-assets-drones-onboarding.png)

*Figure 2.2 — Use Case Diagram (`UC-2`: Assets, Drones & Partner Onboarding).*

![UC-3 Contracting, Dispatch and Field Execution Use Case Diagram](assets/diagrams/uc-3-contracting-field.png)

*Figure 2.3 — Use Case Diagram (`UC-3`: Contracting, Dispatch & Field Execution).*

![UC-4 AI Inspection, Reporting and Financial Settlement Use Case Diagram](assets/diagrams/uc-4-ai-reporting-settlement.png)

*Figure 2.4 — Use Case Diagram (`UC-4`: AI Inspection, Reporting & Financial Settlement).*

![UC-5 Platform Administration and Analytics Use Case Diagram](assets/diagrams/uc-5-platform-admin.png)

*Figure 2.5 — Use Case Diagram (`UC-5`: Platform Administration & Analytics).*

#### 2.2.2 Descriptions

| ID | Use Case | Actors | Use Case Description |
| --- | --- | --- | --- |
| UC-01 | Sign In and Manage Account | All Roles | Users securely sign in by password, one-time code, or Google, manage their personal account information, and end their own active sessions. |
| UC-02 | Govern Platform Accounts, Building Categories, and Finance | `ADMIN`, `MANAGER` | Authorized platform staff manage platform accounts and the building asset category catalogue; `ADMIN` maintains pilot-licence classes, required drone-document configuration, Inspector rating criteria, finance settings, and AI inference settings. |
| UC-03 | Register Customer Account and Initial Building | `CUSTOMER`, public | A prospective Customer registers a Customer account with an initial building. The service screens the location: prohibited airspace prevents registration, restricted airspace attaches an amber flight-permit advisory warning while activating the account and initial building immediately, and clear locations proceed normally. Screening does not grant governmental clearance. |
| UC-04 | Manage Buildings and Reference Documents | `CUSTOMER` | Customers register and maintain their buildings and reference documents, and may retire buildings permanently from future scheduling while preserving historical records. Building locations are screened for prohibited airspace. |
| UC-05 | Submit and Review Partner Inspector Application | Public, `INSPECTOR`, `MANAGER`, `ADMIN` (read-only) | A prospective partner Inspector submits a public application with identity, pilot-licence details, and a licence scan. `MANAGER` reviews it, approves it or rejects it with reasons, and records the signed partner contract (`ADMIN` has read-only oversight). An account is created only after approval; approval does not require drone ownership. |
| UC-06 | Register and Review Inspector-Owned Drones | `INSPECTOR`, `MANAGER`, `ADMIN` (configuration &amp; read-only) | An Inspector registers an owned drone with photographs, outdoor flight capabilities, safety checklist items, and the registration, ownership, and technical-inspection documents configured by `ADMIN`. `MANAGER` reviews and approves or rejects the application before the drone becomes eligible for assignment. |
| UC-07 | Request Inspection, Negotiate, and Accept a Quotation | `CUSTOMER`, `MANAGER` | A Customer submits a one-time or recurring service request for a building, exchanges messages with the assigned `MANAGER`, reviews a VND quotation, and accepts the current active quotation. Changes to commercial terms require a revised quotation. |
| UC-08 | Record Signed Service Agreement and Arrange Occurrences | `MANAGER`, `CUSTOMER` | After the parties sign an offline service agreement, `MANAGER` records the signed document. For a recurring request, the agreement covers the occurrences within its agreed term. Each occurrence is separately prepared for assignment and delivery. |
| UC-09 | Assign, Reschedule, Reassign, or Cancel an Inspection | `MANAGER`, `INSPECTOR`, Automated System | `MANAGER` assigns a qualified Inspector and an eligible owned drone to an occurrence, accounting for availability across all customers. After an aborted field session, `MANAGER` may reschedule, reassign, or cancel the dispatch. |
| UC-10 | Provide Mission Flight Permit (Inspector Self-Attestation) | `INSPECTOR` (uploader and accountable self-attestor), `MANAGER` and `ADMIN` (read-only view and audit trail) | The assigned Inspector uploads the mission flight permit with structured metadata and is responsible for it; the permit becomes effective immediately once validation passes, with no Manager or Administrator verification or approval step. A drone change or an out-of-window reschedule invalidates the permit and requires an Inspector re-upload. The service's document check is not government authorization. |
| UC-11 | Record Field Session | `INSPECTOR` | The assigned Inspector records the start, multi-flight sorties, normal completion, or abort of an on-site session, including the required pre-flight safety checklist and an outcome or abort reason. An abort prompts dispatch follow-up by `MANAGER`. |
| UC-12 | Capture Flight Evidence | `INSPECTOR`, SmartDroneHub | The Inspector provides read-only flight telemetry, imports an exported flight log, submits an accountable manual flight declaration, or receives mission video, and the persisted flight trace can be reviewed afterwards. |
| UC-13 | Review Airspace Information | All Roles | Users may review airspace information relevant to building and mission locations. Information shown is advisory and does not constitute permission to fly. |
| UC-14 | Provide Inspection Evidence | `INSPECTOR`, `MANAGER`, `CUSTOMER` | Inspectors upload building photographs and video, associate them with structural locations, and identify unusable captures. Authorized users review evidence according to their responsibilities. |
| UC-15 | Review Candidate Findings and Confirm Findings | `INSPECTOR`, Automated System | The service suggests candidate building defects from inspection images. The assigned Inspector reviews, edits, rejects, or supplements each suggestion, and confirms the findings baseline. Only human-confirmed findings become official inspection findings. |
| UC-16 | Prepare and Submit Inspection Report | `INSPECTOR`, Automated System | After confirming findings, the report author prepares and submits the inspection report for independent review. The service may supply an AI-drafted summary as advisory material. Submission is an explicit action, not the act of opening a screen. |
| UC-17 | Independently Review and Publish Inspection Report | `MANAGER`, `ADMIN` (read-only) | A `MANAGER` who is not the report author independently reviews a submitted report, approves it for publication or returns it with reasons, and publishes the approved official report (`ADMIN` retains read-only visibility only). Published reports are preserved; corrections are issued as a new version. |
| UC-18 | Follow Inspection, Accept Report, Rate Inspector, and Pay Service Fee | `CUSTOMER`, `MANAGER`, Payment Service | Customers follow inspection progress, review the published report, record acceptance, optionally rate the assigned Inspector against configured criteria, and settle the applicable service fee through Sepay VietQR or VNPay. Official deliverables are available from publication onward, and verified final payment unlocks Partner Inspector payout eligibility. |
| UC-19 | Manage Partner Settlement, Payouts, and Refunds | `MANAGER` | `MANAGER` records Inspector payouts against verified customer payment, initiates and completes refunds with evidence-backed allocations, and records recovery of Inspector receivables. |
| UC-20 | View Role-Appropriate Dashboard, Calendar, and Notifications | All Roles | Users review operational information, inspection schedules, progress, and available notices within their authorized responsibilities. |
| UC-21 | Review Activity History | Authorized Roles | Authorized users review attributable records of important onboarding, commercial, inspection, payment, and acceptance decisions within their access scope. |

#### 2.2.3 Detailed Use Case Specifications

The specifications below detail preconditions, main flows, alternative and exception paths, and postconditions for the ten core end-to-end use cases governing onboarding, commercial contracting, flight readiness, evidence and AI review, independent report publication, and financial settlement.

**UC-03 — Register Customer Account and Initial Building**

| Use Case Element | Specification |
| --- | --- |
| **Use Case ID & Name** | `UC-03` — Register Customer Account and Initial Building |
| **Actors** | Prospective `CUSTOMER` (primary); `SYSTEM` (OTP verification & airspace screening) |
| **Trigger** | Prospective Customer selects **Sign up as Customer** on the public portal or Customer Mobile app. |
| **Preconditions** | Applicant email is not already registered; coordinates lie within valid `[-90, 90]` latitude and `[-180, 180]` longitude bounds. |
| **Main Success Flow** | 1. Applicant enters full name, email, password (meeting security policy), and phone number.<br>2. Applicant selects one of the six building categories, enters building code, name, and specifications plus optional plain-text ownership notes (`<= 1,000` chars), and pins coordinates on the interactive map.<br>3. `SYSTEM` screens coordinates against configured airspace polygons.<br>4. Applicant verifies the one-time code sent to their email.<br>5. `SYSTEM` activates the `CUSTOMER` account and initial building immediately, seeding category checkpoints. |
| **Alternative & Exception Flows** | - **Restricted airspace:** `SYSTEM` attaches amber `MSG28` advisory warning (zone name, authority, altitude ceiling, `cambay.mod.gov.vn`) and still activates the account and initial building immediately.<br>- **No-Fly Zone:** `SYSTEM` blocks submission and refuses account or building creation.<br>- **Invalid OTP or duplicate email:** Registration fails with validation message (`MSG04`, `MSG11`) and creates no active account. |
| **Postconditions** | Active `CUSTOMER` account and initial `Building Asset` are saved and ready for service requests. |
| **Related Rules & Messages** | `BR-01`, `BR-06`, `BR-07`; `MSG02`, `MSG03`, `MSG04`, `MSG11`, `MSG23`, `MSG28`. |

**UC-05 — Submit and Review Partner Inspector Application**

| Use Case Element | Specification |
| --- | --- |
| **Use Case ID & Name** | `UC-05` — Submit and Review Partner Inspector Application |
| **Actors** | Public Applicant (primary); `MANAGER` (reviewer and decider); `ADMIN` (read-only oversight); `SYSTEM` |
| **Trigger** | Prospective drone pilot submits the public partner Inspector application form. |
| **Preconditions** | Applicant email is unique across accounts and pending applications; pilot licence has a recognized class and future expiry date. |
| **Main Success Flow** | 1. Applicant provides identity details, mandatory front and back citizen ID (CCCD) photos, Email OTP verification, pilot-licence number, recognized licence class, future expiry date, and a valid licence scan.<br>2. `SYSTEM` stores the application as pending without creating any login account.<br>3. An active `MANAGER` inspects the citizen ID photos and licence scan in Onboarding Reviews and approves the application.<br>4. `SYSTEM` provisions the active `INSPECTOR` account and qualification profile and sends a bilingual approval notification and email.<br>5. `MANAGER` records the offline signed partner contract scan against the approved application. |
| **Alternative & Exception Flows** | - **Rejection:** For a pending application, the Manager selects **Reject**, enters the required reason, and selects **Confirm rejection**. The system records the outcome and notifies the applicant (`MSG15`).<br>- **Non-Manager decision:** Attempts by `ADMIN`, `CUSTOMER`, or `INSPECTOR` to approve, reject, or upload the partner contract are refused.<br>- **Expired or invalid credential:** Corrupt file (`MSG16`), past expiry date, or unrecognized licence class fails validation (`MSG24`). |
| **Postconditions** | Approved `INSPECTOR` can sign in and register owned drones (`UC-06`); `ADMIN` retains read-only audit visibility. |
| **Related Rules & Messages** | `BR-08`, `BR-09`, `BR-10`; `MSG15`, `MSG16`, `MSG24`, `MSG25`, `MSG27`. |

**UC-06 — Register and Review Inspector-Owned Drones**

| Use Case Element | Specification |
| --- | --- |
| **Use Case ID & Name** | `UC-06` — Register and Review Inspector-Owned Drones |
| **Actors** | `INSPECTOR` (primary); `MANAGER` (reviewer and decider); `ADMIN` (document and checklist config, read-only view); `SYSTEM` |
| **Trigger** | Approved `INSPECTOR` submits a new owned drone or renewal dossier in `My drones`. |
| **Preconditions** | Actor holds an active `INSPECTOR` account; `ADMIN` has configured required drone compliance documents and capability checklists. |
| **Main Success Flow** | 1. `INSPECTOR` enters model, manufacturer, serial number, weight class (`Decree 288/2025/ND-CP` Article 4), outdoor capabilities, and safety checklist items.<br>2. `INSPECTOR` uploads at least one real aircraft photograph plus all `ADMIN`-required documents (registration, ownership, and configured technical inspection).<br>3. `MANAGER` reviews the photos and compliance files and approves the drone.<br>4. `SYSTEM` marks the drone active and eligible for dispatch when matched with an appropriately licensed Inspector. |
| **Alternative & Exception Flows** | - **Weight vs. licence mismatch:** Airframes `>= 2.0 kg` paired with a Class A pilot are blocked at eligibility checks.<br>- **Serviceability changes:** `INSPECTOR` may toggle owned non-suspended drones between `Active`, `In Maintenance`, and `Retired` (renewals blocked while `Retired`).<br>- **Duplicate serial or missing file:** Rejected (`MSG26`). Non-`MANAGER` approval attempts are refused. |
| **Postconditions** | Approved, active, non-expired drone becomes selectable during occurrence dispatch (`UC-09`). |
| **Related Rules & Messages** | `BR-11`, `BR-12`, `BR-13`; `MSG15`, `MSG16`, `MSG26`, `MSG27`, `MSG36`. |

**UC-07 — Request Inspection, Negotiate, and Accept a Quotation**

| Use Case Element | Specification |
| --- | --- |
| **Use Case ID & Name** | `UC-07` — Request Inspection, Negotiate, and Accept a Quotation |
| **Actors** | `CUSTOMER` (primary); `MANAGER` (claimer and quoter); `ADMIN` (Manager assignment oversight only); `SYSTEM` |
| **Trigger** | `CUSTOMER` submits a one-time or monthly recurring service request for an active building. |
| **Preconditions** | Selected building is active; first requested inspection date meets the `ADMIN`-configured lead time (default `>= 20` calendar days ahead in `Asia/Ho_Chi_Minh`). |
| **Main Success Flow** | 1. `CUSTOMER` chooses one-time or recurring (`1–120` months, `2–100` occurrences) and submits the request (`Open`).<br>2. An active `MANAGER` claims the request atomically (or `ADMIN` assigns Manager ownership) and reviews building checkpoints.<br>3. `CUSTOMER` and claiming `MANAGER` exchange commercial clarification messages in Order Chat.<br>4. `MANAGER` configures per-request checkpoints and saves a VND quotation with explicit start and end schedule (`Quoted`).<br>5. `CUSTOMER` reviews and accepts the active quotation (`Accepted`), locking commercial terms into an immutable snapshot. |
| **Alternative & Exception Flows** | - **Concurrent claim:** Second Manager claim fails with `MSG31`.<br>- **Out-of-bounds schedule:** Lead time below the configured minimum (default `20` days), quote earlier than Customer-requested first date, or recurring count outside `2–100` is rejected.<br>- **Version drift:** Accepting an outdated quote fails (`MSG13`). Unaccepted requests in `Open` or `Quoted` status may be cancelled by the assigned Manager. |
| **Postconditions** | Request moves to `Accepted`; planned occurrences materialize with month-end anchoring. |
| **Related Rules & Messages** | `BR-14`, `BR-16`, `BR-17`, `BR-18`, `BR-19`, `BR-03`, `BR-05`; `MSG13`, `MSG14`, `MSG29`, `MSG31`. |

**UC-08 — Record Signed Service Agreement and Arrange Occurrences**

| Use Case Element | Specification |
| --- | --- |
| **Use Case ID & Name** | `UC-08` — Record Signed Service Agreement and Arrange Occurrences |
| **Actors** | `MANAGER` (primary); `CUSTOMER` (agreement counterparty); `SYSTEM` |
| **Trigger** | `MANAGER` uploads the executed offline paper service agreement for an `Accepted` request. |
| **Preconditions** | Request is `Accepted` with an immutable quotation snapshot; planned occurrences are materialized (`Pending Assignment`). |
| **Main Success Flow** | 1. Both parties sign the offline paper service contract covering the one-time or recurring term.<br>2. `MANAGER` uploads the signed contract scan (`PDF`, `DOCX`, `JPEG`, or `PNG`) to private storage, moving the request to `Contract Signed`.<br>3. `CUSTOMER` (or `MANAGER`) completes the non-refundable online contract deposit via `Sepay VietQR` or `VNPay` (or automatic `0%` waiver), and both parties can view or download the official PDF deposit receipt.<br>4. `SYSTEM` allocates the deposit across active occurrences and unlocks Step 4 crew dispatch. |
| **Alternative & Exception Flows** | - **Dispatch before contract upload:** Attempting to assign an Inspector or drone before `Contract Signed` is rejected.<br>- **Individual occurrence cancellation:** After signing, `MANAGER` may cancel individual occurrences subject to inspection and settlement state; cancelling all contracted occurrences frees the building for a new request.<br>- **Invalid file or unauthorized role:** Unsupported file types (`MSG16`) or non-owning callers fail closed. |
| **Postconditions** | Signed agreement is preserved in private storage; each materialized occurrence is ready for independent assignment (`UC-09`). |
| **Related Rules & Messages** | `BR-15`, `BR-16`, `BR-20`, `BR-51`; `MSG16`, `MSG35`. |

**UC-09 — Assign, Reschedule, Reassign, or Cancel an Inspection**

| Use Case Element | Specification |
| --- | --- |
| **Use Case ID & Name** | `UC-09` — Assign, Reschedule, Reassign, or Cancel an Inspection |
| **Actors** | `MANAGER` (primary); `INSPECTOR` (accept, decline, or escalate via `Need help?`); `SYSTEM` (conflict and timeout checks) |
| **Trigger** | `MANAGER` uploads the executed offline paper contract (`Contract Signed`), settles deposit, and dispatches an Inspector and owned drone to an occurrence. |
| **Preconditions** | Request is `Contract Signed` with deposit paid or waived; selected Inspector holds active status and valid pilot licence matching the selected drone's Decree 288 weight class at occurrence start. |
| **Main Success Flow** | 1. `MANAGER` selects an eligible Inspector and owned active drone (or runs bulk assignment across remaining occurrences).<br>2. `SYSTEM` verifies zero cross-customer time conflicts and moves the occurrence to `Assigned` and the inspection to `Scheduled` (`Pending Acceptance`).<br>3. `INSPECTOR` accepts the assignment within the administrator-configured timeout (`1–720` hours, default `24` hours). |
| **Alternative & Exception Flows** | - **Acceptance timeout:** If unaccepted past the deadline, `SYSTEM` cancels the unaccepted inspection, releases crew schedules, reverts the occurrence to `Pending Assignment`, and alerts `MANAGER` and `INSPECTOR`.<br>- **Pre-field decline and escalation:** While `Pending Acceptance`, `INSPECTOR` may decline directly with a written reason; after acceptance and before field work starts, `INSPECTOR` requests crew changes through `Need help?` Partner Chat escalation while the backend `decline` endpoint enforces pre-field eligibility with a mandatory reason.<br>- **Post-abort recovery:** After an aborted field session (whether reopened to `Scheduled` or kept `Field Completed` after an earlier completed sortie), `MANAGER` reschedules, reassigns, or cancels with a written reason. |
| **Postconditions** | Confirmed crew and schedule are locked onto the inspection occurrence for Stage 1 permit readiness. |
| **Related Rules & Messages** | `BR-15`, `BR-19`, `BR-20`, `BR-21`, `BR-22`, `BR-27`; `MSG12`, `MSG15`, `MSG35`, `MSG36`. |

**UC-10 — Provide Mission Flight Permit (Inspector Self-Attestation)**

| Use Case Element | Specification |
| --- | --- |
| **Use Case ID & Name** | `UC-10` — Provide Mission Flight Permit (Inspector Self-Attestation) |
| **Actors** | Assigned `INSPECTOR` (uploader and self-attestor); `MANAGER` and `ADMIN` (read-only audit view); `SYSTEM` |
| **Trigger** | Assigned `INSPECTOR` opens Workspace Stage 1 (`Flight Permit`) on a `Scheduled` inspection and uploads a permit file. |
| **Preconditions** | Inspection is `Scheduled` and assigned to the acting `INSPECTOR`; pilot licence and assigned drone registration are active. |
| **Main Success Flow** | 1. `INSPECTOR` uploads a permit file (`<= 25 MB`, `PDF`, `PNG`, `JPG`, or `WEBP`) and submits permit number, issuing authority, validity window, drone serial, and optional maximum altitude (`1–2,000 m`).<br>2. `SYSTEM` validates file signature, checksum, drone serial match, active credentials, and schedule coverage.<br>3. `SYSTEM` marks the permit effective immediately as Inspector self-attestation, unlocks Stage 2 Pre-flight, and notifies Managers FYI. |
| **Alternative & Exception Flows** | - **Invalid altitude range:** Supplying a maximum altitude outside `1–2,000 m` fails validation; valid optional altitudes are accepted in Clear and Restricted Zones alike.<br>- **Invalidation on change:** Reassigning a different drone or rescheduling outside the permit window resets permit readiness and requires an Inspector re-upload (`MSG42`).<br>- **No Manager or Admin approval action:** Permit review and approval controls do not exist; `MANAGER` and `ADMIN` retain read-only visibility and audit history only. |
| **Postconditions** | Effective flight permit is recorded and attributable to the assigned `INSPECTOR`, enabling field session start. |
| **Related Rules & Messages** | `BR-23`, `BR-24`, `BR-25`, `BR-26`, `BR-51`; `MSG16`, `MSG27`, `MSG37`, `MSG40`, `MSG41`, `MSG42`. |

**UC-14 — Provide Inspection Evidence & Record Field Session**

| Use Case Element | Specification |
| --- | --- |
| **Use Case ID & Name** | `UC-14` — Provide Inspection Evidence & Record Field Session |
| **Actors** | Assigned `INSPECTOR` (primary); `SmartDroneHub` (optional read-only telemetry); `MANAGER`, `CUSTOMER`, `ADMIN` (scoped viewers); `SYSTEM` |
| **Trigger** | Assigned `INSPECTOR` completes the 8-item pre-flight safety checklist and starts an on-site field session. |
| **Preconditions** | Effective self-attested flight permit covers the flight window; pilot and drone credentials are current; no other field session is open. |
| **Main Success Flow** | 1. `INSPECTOR` records the pre-flight checklist and safety note and starts the session, moving the inspection from `Scheduled` (or `Field Completed` for an additional sortie) to `In Progress`.<br>2. `INSPECTOR` captures one or more flight sorties with read-only `SmartDroneHub` telemetry, imported flight log (`SRT`, `CSV`, `KML`, or `GPX`), or manual declaration.<br>3. `INSPECTOR` uploads building photos (`<= 10 MB`) and resumable chunked MP4 videos (`<= 2 GiB`, `10 MiB` chunks), promoting keyframes as needed.<br>4. `INSPECTOR` completes the 4-item post-flight checklist and target checkpoints, moving the inspection to `Field Completed`. |
| **Alternative & Exception Flows** | - **Session abort:** `INSPECTOR` (or `MANAGER` force-aborting a hung session) records a written reason, preserving `Field Completed` when an earlier sortie finished or reopening to `Scheduled`, and enabling Manager recovery.<br>- **Multi-day sortie:** While `Field Completed` and prior to findings confirmation, `INSPECTOR` may open additional field days and sorties.<br>- **Duplicate filename or transcode failure:** Duplicate evidence filenames receive sequential suffixes (`MSG17`); failed video transcodes retain the raw file for retry. |
| **Postconditions** | Normalized photographs, `480 px` thumbnails, `1080p` transcoded video, and flight traces are stored privately behind `5-minute` signed playback tickets. |
| **Related Rules & Messages** | `BR-23`, `BR-27`, `BR-28`, `BR-30`, `BR-31`, `BR-32`, `BR-33`, `NFR-06`; `MSG16`, `MSG17`, `MSG18`, `MSG32`, `MSG43`, `MSG44`, `MSG45`. |

**UC-15 — Review Candidate Findings and Confirm Findings**

| Use Case Element | Specification |
| --- | --- |
| **Use Case ID & Name** | `UC-15` — Review Candidate Findings and Confirm Findings |
| **Actors** | Assigned `INSPECTOR` (primary); Automated Defect Detection Service, Vision Fallback, `DroneKnowledgeAI` (advisory) |
| **Trigger** | `INSPECTOR` triggers batch, single-image, or video-frame AI defect detection or adds manual findings in Stage 6. |
| **Preconditions** | Inspection is `Field Completed`; evidence items are uploaded; report is not yet submitted or published. |
| **Main Success Flow** | 1. Primary detector analyses building evidence across the five defect classes (`crack`, `leakage`, `abscission`, `corrosion`, `bulge`), invoking secondary Vision fallback only if enabled for the user.<br>2. `INSPECTOR` filters `Unconfirmed` candidates, adjusts bounding boxes and severities, inspects up to `3` `DroneKnowledgeAI` matched cases or standards, and optionally uses `Draft note with AI` or batch `Draft all notes`.<br>3. `INSPECTOR` accepts, edits, rejects, or adds manual findings.<br>4. With zero unreviewed pending items remaining, `INSPECTOR` explicitly confirms the official findings baseline (`MSG38`). |
| **Alternative & Exception Flows** | - **Unreviewed candidates remain:** Confirmation fails with `MSG21`.<br>- **AI unavailable or opt-out:** Manual finding entry and keyword retrieval fallback proceed without blocking (`MSG19`).<br>- **Re-inspection verdicts:** For re-inspections, `INSPECTOR` assigns `Resolved`, `Unresolved`, or `Inconclusive` per prior defect; `Resolved` requires fresh in-session evidence and records a `90`-day validity expiry. |
| **Postconditions** | Confirmed findings baseline is locked for deterministic report compilation (`UC-17`). |
| **Related Rules & Messages** | `BR-34`, `BR-35`, `BR-36`, `BR-54`, `BR-55`; `MSG19`, `MSG21`, `MSG33`, `MSG38`. |

**UC-17 — Independently Review and Publish Inspection Report**

| Use Case Element | Specification |
| --- | --- |
| **Use Case ID & Name** | `UC-17` — Independently Review and Publish Inspection Report |
| **Actors** | Non-author `MANAGER` (independent reviewer and publisher); `INSPECTOR` (report author); `ADMIN` (read-only oversight); `SYSTEM` |
| **Trigger** | Assigned `INSPECTOR` explicitly submits a compiled report version (`Submitted`), and another `MANAGER` opens Workspace Review. |
| **Preconditions** | Findings baseline is confirmed; report version is `Submitted`; reviewing `MANAGER` is not the report author. |
| **Main Success Flow** | 1. The independent Manager reviews confirmed findings, evidence, and the report.<br>2. The Manager approves and publishes the official report directly upon approval, completing the inspection.<br>3. The Customer can open the published report and download its PDF. |
| **Alternative & Exception Flows** | - **Self-review or Admin decision attempt:** Author self-approval or any `ADMIN` review or publication attempt is refused.<br>- **Return for revision:** `MANAGER` returns the report with mandatory written reasons (`Returned`, `MSG15`, `MSG30`), reverting the occurrence to `Field Completed`.<br>- **Superseding version:** Publishing a revised report marks the prior published version `Superseded` while preserving it. |
| **Postconditions** | Immutable `Published` report and cached A4 PDF become visible to the owning `CUSTOMER` from publication onward. |
| **Related Rules & Messages** | `BR-37`, `BR-38`, `BR-39`, `BR-40`, `BR-42`, `BR-43`, `BR-46`, `BR-55`; `MSG15`, `MSG20`, `MSG22`, `MSG30`. |

**UC-18 & UC-19 — Independent Report Publication, Customer Acceptance, Payment, Payout & Refund**

| Use Case Element | Specification |
| --- | --- |
| **Use Case ID & Name** | `UC-18` & `UC-19` — Independent Report Publication, Customer Acceptance, Payment, Payout & Refund |
| **Actors** | `MANAGER` (independent reviewer and payout or refund operator); `CUSTOMER` (acceptor and payer); `INSPECTOR` (report author and payout recipient); `Sepay` and `VNPay`; `SYSTEM` |
| **Trigger** | Assigned `INSPECTOR` submits a compiled inspection report (`Submitted`). |
| **Preconditions** | Findings baseline is confirmed; any `Resolved` re-inspection verdicts remain within their `90`-day validity window. |
| **Main Success Flow** | 1. An independent Manager approves and publishes the report.<br>2. The Customer reviews the published report and selects **Accept report**, starting the payment deadline.<br>3. The Customer pays the outstanding balance via Sepay VietQR or VNPay, or the Manager confirms a manual transfer. The Customer can download the receipt and the Inspector payout becomes eligible.<br>4. The Manager settles the net Inspector payout and verifies that its status is `Paid`. |
| **Alternative & Exception Flows** | - **Returned report:** Reviewer returns the report with mandatory reasons (`Returned`, `MSG15`, `MSG30`), reverting the inspection for Inspector revision.<br>- **Payout gate and hold:** Inspector payout cannot be made before confirmed Customer payment; active pending refunds place a hold on unpaid payouts.<br>- **Evidence-backed refund:** `MANAGER` initiates a refund (`Initiated`), completes external transfer, and records an exact three-bucket commission-only allocation (`Completed`), creating a separate Inspector receivable if payout was already `Paid`. |
| **Postconditions** | Official versioned deliverable, verified payment ledger, payout and receivable records, and `DroneKnowledgeAI` indexed findings are preserved. |
| **Related Rules & Messages** | `BR-37`–`BR-51`; `MSG07`, `MSG15`, `MSG20`, `MSG22`, `MSG30`, `MSG46`–`MSG50`. |
