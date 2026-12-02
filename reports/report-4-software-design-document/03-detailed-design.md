---
title: "Report 4 - Detailed Design"
document_type: report4-sdd-section
weight: 35
source: "report4-software-design-document.docx"
---

## 3. Detailed Design

### 3.1 FE-01 Account Access and Verification

The backend verifies credentials, creates a session, and checks the user's role and access to the requested record. The web portal opens the workspace for that role. The mobile app accepts Customer accounts.

#### 3.1.1 Class Diagram

![Account Access Class Diagram](assets/diagrams/cls-fe-01-auth-access.png)

*Figure 4.15 Account Access Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | Browser and mobile auth controllers | Handle registration, sign-in, verification, password reset, and session renewal. |
| 02 | OAuth2Controller | Handles Google sign-in and returns users to the calling client. |
| 03 | UserProfileController and PlatformUserController | Let users edit their own profile and let Admins manage platform accounts. |
| 04 | AuthService | Checks credentials, limits repeated attempts, and issues and renews sessions. |
| 05 | User, OtpChallenge, and AuthSession | Represent a user account, a time-limited verification challenge, and an authenticated session. |

#### 3.1.2 Customer Registration Sequence

![Customer Registration Sequence](assets/diagrams/seq-fe-01a-customer-registration.png)

*Figure 4.16 Customer Registration Sequence*

#### 3.1.3 Sign-In and Verification Sequence

![Sign-In and Verification Sequence](assets/diagrams/seq-fe-01b-signin-otp-oauth.png)

*Figure 4.17 Sign-In and Verification Sequence*

#### 3.1.4 Expired Sign-In Challenge

![Expired Sign-In Challenge](assets/diagrams/seq-fe-01-alternate.png)

*Figure 4.18 Expired Sign-In Challenge*

#### 3.1.5 Customer Enrollment and Building Eligibility

![Customer Enrollment and Building Eligibility](assets/diagrams/act-mf1a-customer-onboarding.png)

*Figure 4.19 Customer Enrollment and Building Eligibility*

| Step | Record Used | Rule |
| --- | --- | --- |
| Registration and OTP | Identity service and verification challenge | The Customer supplies the code issued for the account. Expired or invalid codes leave verification incomplete. |
| Building location | Building service and published airspace zones | A no-fly zone blocks building registration. A restricted zone shows a warning and requires a permit for flight. |
| Building visibility | Asset ownership and role policy | Customers can open their own buildings. Staff access depends on their role and the record. |
| Handoff | Building identifier and category | The resulting building can be selected in a service request. Its category supplies checkpoint defaults for Manager preparation. |

#### 3.1.6 Refresh Token Reuse Detection Sequence

![Refresh Token Reuse Detection Sequence](assets/diagrams/seq-fe-01-refresh-reuse.png)

*Figure 4.20 Refresh Token Reuse Detection Sequence*

#### 3.1.7 Design Rules and Test References

Only a valid challenge can trigger session creation.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-01-01 | Register a Customer and their first building in clear airspace. | Create the Customer account and building after verifying the registration code. |
| TC-01-02 | Manage platform accounts with Admin and Manager accounts. | An Admin can manage platform accounts. A Manager's changes are refused. |
| TC-01-03 | Enforce sign-in rate limits, lockout, OTP password reset, mobile Google sign-in, and refresh token rotation. | Apply the configured rate and failure limits, verify OTP password reset, and reject reuse of a rotated refresh token. |
| TC-01-04 | Open a page or request a record outside the user's allowed scope, or click a notification deep link. | Display the access-denied page for restricted routes, refuse restricted API calls, and sanitize or reject invalid or external deep links. |
| TC-01-05 | Edit the signed-in user's profile. | Save valid values for that user. Reject invalid values and unauthenticated requests. |
| TC-01-06 | Switch between English and Vietnamese and toggle Dark or Light theme across Web and Mobile. | Translate system labels and messages while preserving user text and persisted theme preferences. |

**Architectural Trade-Off & Rationale:** Stateless short-lived JWT access tokens minimize session database reads on high-frequency workspace API calls while keeping immediate family-wide revocation capability whenever rotated refresh tokens in `auth_sessions` are replayed.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Single Canonical Role & Session Rotation | `BrowserAuthController`, `MobileAuthController`, `AuthService` | JWT bearer tokens carry a single role; refresh rotation updates `auth_sessions` and detects reuse. |
| OTP Challenge Throttling | `OtpChallenge`, `ix_otp_challenges_client_ip_created` | Short-lived expiring OTP codes track client IP and per-destination attempts before locking out retries. |

### 3.2 FE-02 Inspector Application and Qualification

A prospective Inspector submits front and back citizen ID (CCCD) images, a pilot licence, and supporting documents. The Manager reviews the application and provisions the account after approval, copying the verified citizen ID references onto the active Inspector profile (and purging application scans upon rejection). Administrators retain read-only oversight. Dispatch checks that qualifications are current for the planned flight.

#### 3.2.1 Class Diagram

![Inspector Qualification Class Diagram](assets/diagrams/cls-fe-02-inspector-onboarding.png)

*Figure 4.21 Inspector Qualification Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | InspectorApplicationService | Accepts partner applications, records Manager decisions, and creates approved accounts. |
| 02 | InspectorProfileService | Maintains pilot credentials, licence renewals, and flight records. |
| 03 | PilotLicenseClassService and expiry checks | Maintain the licence classes and notify users when a licence approaches expiry. |

#### 3.2.2 Inspector Application Review Sequence

![Inspector Application Review Sequence](assets/diagrams/seq-fe-02-inspector-onboarding.png)

*Figure 4.22 Inspector Application Review Sequence*

#### 3.2.3 Application Rejected at Review

![Application Rejected at Review](assets/diagrams/seq-fe-02-alternate.png)

*Figure 4.23 Application Rejected at Review*

#### 3.2.4 Signed Partner Contract and Licence Expiry Sweep Sequence

![Signed Partner Contract and Licence Expiry Sweep Sequence](assets/diagrams/seq-fe-02-partner-contract-expiry.png)

*Figure 4.24 Signed Partner Contract and Licence Expiry Sweep Sequence*

#### 3.2.5 Design Rules and Test References

The application and approved account are separate records.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-02-01 | Submit Partner Inspector onboarding with front and back CCCD scans, email OTP, and Manager approval or rejection cleanup. | Require valid front and back CCCD scans and email OTP, provision an Inspector account upon Manager approval, and delete rejected scans cleanly. |
| TC-02-02 | Prevent self-granted access and email enumeration during Inspector onboarding. | Applications never grant elevated roles prematurely, and duplicate email responses disclose no existing account details. |
| TC-02-03 | Enforce Class A and B pilot licences against Admin UAV Licence Classes rules. | Require a recognized active licence class (`Class A` or `Class B`), scan, and future expiry on the planned date. |
| TC-02-04 | Activate an Inspector with partner contract, flight hours, and reliability history prior to owned-drone registration. | Provision the partner account, store private contract scans, and track flight logs cleanly before owned-drone registration. |

**Architectural Trade-Off & Rationale:** Decoupling `inspector_applications` from `users` and `inspector_profiles` ensures rejected applicants hold zero login surface, private CCCD and licence images purge cleanly on rejection, and partner contract signing cleanly tracks post-approval readiness.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Mandatory CCCD Identity Pairs & Scrubbing | `InspectorApplicationController`, `InspectorApplicationService` | Front/back CCCD image uploads (`<= 10 MB`) copy to `inspector_profiles` on approval and purge on rejection. |
| Active Licence Class Qualification | `PilotLicenseClassController`, `UserProfileController` | Requires active recognized licence (`Class A`/`B`) with future expiry; lapsed dates alert via scheduled sweeps. |

### 3.3 FE-03 Drone Registration and Fleet

An Inspector submits a drone with its photos and configured documents. The Manager approves or rejects the registration. Dispatch requires an active drone owned by the selected Inspector with registration valid for the planned flight.

#### 3.3.1 Class Diagram

![Drone Fleet Class Diagram](assets/diagrams/cls-fe-03-drone-fleet.png)

*Figure 4.25 Drone Fleet Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | Drone document and feature controllers | Let Admins configure document requirements and the drone capabilities used for dispatch. |
| 02 | DroneRegistrationApplicationController | Accepts registration evidence and records the Manager's decision. |
| 03 | DroneService | Maintains the Inspector's fleet, including renewals and availability. |

#### 3.3.2 Drone Registration Sequence

![Drone Registration Sequence](assets/diagrams/seq-fe-03-drone-registration.png)

*Figure 4.26 Drone Registration Sequence*

#### 3.3.3 Drone Unavailable at Dispatch

![Drone Unavailable at Dispatch](assets/diagrams/seq-fe-03-alternate.png)

*Figure 4.27 Drone Unavailable at Dispatch*

#### 3.3.4 Partner and Drone Readiness

![Partner and Drone Readiness](assets/diagrams/act-mf1b-partner-drone.png)

*Figure 4.28 Partner and Drone Readiness*

| Step | Record Used | Rule |
| --- | --- | --- |
| Application review | Assigned Manager and partner application | The Manager records the decision and reason. Admins can view applications. |
| Aircraft record | Inspector, drone and registration documents | The Inspector supplies the configured documents. Dispatch requires an approved, active drone. |
| Occurrence qualification | Partner eligibility and dispatch scheduling | Expired qualifications or incompatible aircraft make that candidate ineligible for the requested flight window. |
| Handoff | Approved Inspector and eligible aircraft | The Manager selects the Inspector and drone. The system checks their availability again when saving. |

#### 3.3.5 Drone Serviceability and Renewal Sequence

![Drone Serviceability and Renewal Sequence](assets/diagrams/seq-fe-03-renewal-reactivation.png)

*Figure 4.29 Drone Serviceability and Renewal Sequence*

#### 3.3.6 Design Rules and Test References

Approval alone does not make an aircraft eligible for every occurrence.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-03-01 | Register or renew an Inspector-owned drone. | A Manager approves the application. Dispatch still requires current registration, complete documentation, and known weight. |
| TC-03-02 | Register a drone with missing required files or a serial number owned by someone else. | Refuse an incomplete registration or conflicting serial number. Allow the owner to renew their own registration. |
| TC-03-03 | Change drone serviceability and try to assign the drone. | Allow valid status changes. Refuse assignment while the drone is under maintenance or retired. |

**Architectural Trade-Off & Rationale:** Separating `DroneDocumentConfig` and `DroneFeatureConfig` metadata from `drones` allows Administrators to adapt Decree 288 equipment rules and document mandates without altering deployed fleet schemas or bypassing weight-class checks.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Decree 288 Weight-to-Licence Matching | `DroneService`, `PartnerRegistryService` | Class A pilots operate airframes `< 2.0 kg`; airframes `>= 2.0 kg` require Class B (`drone_feature_configs`). |
| Global Serial Uniqueness & Serviceability Lock | `uq_drones_serial_number_global`, `DroneController` | Retired airframes require reactivation before renewal (`RETIRED` excluded from dispatch & renewal). |

### 3.4 FE-04 Building Location and Airspace Screening

The airspace service checks the building coordinates chosen on the map. A no-fly zone blocks registration of that building. A restricted zone shows an advisory and the applicable altitude ceiling.

#### 3.4.1 Class Diagram

![Airspace Screening and Advisories Class Diagram](assets/diagrams/cls-fe-04-coverage.png)

*Figure 4.30 Airspace Screening and Advisories Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | AirspaceController | Provides published airspace zones and evaluates selected coordinates. |
| 02 | AirspaceAdvisoryService | Classifies a location using active no-fly and restricted zones. |
| 03 | CustomerAirspacePolicyAdapter | Shares the classification, warning, and altitude limit with registration and inspection workflows. |
| 04 | Location picker and airspace advisory | Show the result on web and mobile. The web map also flags a building footprint that overlaps a no-fly zone. |

#### 3.4.2 Airspace Screening Sequence

![Airspace Screening Sequence](assets/diagrams/seq-fe-04-airspace-screening.png)

*Figure 4.31 Airspace Screening Sequence*

#### 3.4.3 Building Pin Inside No-Fly Zone

![Building Pin Inside No-Fly Zone](assets/diagrams/seq-fe-04-alternate.png)

*Figure 4.32 Building Pin Inside No-Fly Zone*

#### 3.4.4 Building Footprint Overlap Screening Sequence

![Building Footprint Overlap Screening Sequence](assets/diagrams/seq-fe-04-footprint-overlap.png)

*Figure 4.33 Building Footprint Overlap Screening Sequence*

#### 3.4.5 Design Rules and Test References

The backend checks submitted coordinates independently of the map display.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-04-01 | Pick coordinates and search addresses across Web and Mobile interactive airspace maps. | Render polygon overlays and zone badges (`Clear Zone`, `Restricted Zone`, `No-Fly Zone`) accurately across Web and Mobile. |
| TC-04-02 | Screen coordinates into No-Fly Zone, Restricted Zone, or Clear Zone with `MSG28` advisories. | Return accurate Haversine classification (`NO_FLY_ZONE`, `RESTRICTED_ZONE`, `CLEAR_ZONE`), block prohibited submissions, and surface `MSG28` warnings with `cambay.mod.gov.vn` references. |
| TC-04-03 | Submit coordinates outside valid geographic bounds. | Reject the location before performing the airspace check. |

**Architectural Trade-Off & Rationale:** Executing authoritative Haversine and polygon intersection checks on the Spring Boot backend guarantees prohibited aviation zones remain enforced even when clients submit direct HTTP requests or custom polygon coordinates.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Server-Authoritative Airspace Gate | `AirspaceController`, `AirspaceAdvisoryService` | Validates `[-90, 90]` / `[-180, 180]` coordinates server-side independently of client map polygon overlays. |
| Non-Bypassable No-Fly Blocking | `AssetController`, `CustomerAirspacePolicyAdapter` | Coordinates or building footprints intersecting prohibited zones fail closed before creating `assets` rows. |

### 3.5 FE-05 Financial History

The ledger links each scheduled inspection to its settlement records. Customers see their own payments and receipts. Inspectors see their assigned work and payouts. Managers see separate revenue and payout views.

#### 3.5.1 Class Diagram

![Financial History Class Diagram](assets/diagrams/cls-fe-05-coverage.png)

*Figure 4.34 Financial History Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | ContractWorkflowController | Provides ledger entries filtered by the caller's role and access to each visit. |
| 02 | Financial response models | Return the payment and payout fields that each role is allowed to see. |
| 03 | Finance history and inspection overview | Show the ledger and the settlement details for a visit. |

#### 3.5.2 Financial History Sequence

![Financial History Sequence](assets/diagrams/seq-fe-05-financial-ledger.png)

*Figure 4.35 Financial History Sequence*

#### 3.5.3 Financial Ledger Outside Owner Scope

![Financial Ledger Outside Owner Scope](assets/diagrams/seq-fe-05-alternate.png)

*Figure 4.36 Financial Ledger Outside Owner Scope*

#### 3.5.4 Manager Revenue Filter and Customer Masking Sequence

![Manager Revenue Filter and Customer Masking Sequence](assets/diagrams/seq-fe-05-revenue-filter-mask.png)

*Figure 4.37 Manager Revenue Filter and Customer Masking Sequence*

#### 3.5.5 Design Rules and Test References

Role permissions and access to the individual record are checked separately.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-05-01 | Open financial history as a Customer, Inspector, and Manager. | Show a Customer's own invoices and payments, an Inspector's own payouts and receivables, and the Manager's authorized ledger. |
| TC-05-02 | Verify financial role masking hides internal commission and payouts from Customers. | Return full revenue, commission, and payout fields to the Manager, mask payout-unrelated fields for the Inspector, and expose only billed order fee and deposit credits to the owning Customer. |

**Architectural Trade-Off & Rationale:** Role-projected DTOs (`FinanceHistoryController` / `ContractWorkflowController`) prevent sensitive internal platform margin (`commissionRate`), payout bank accounts, and receivable adjustments from ever entering Customer API payloads.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Strict Role Column Masking | `ContractWorkflowController`, `/finance-history/{role}` | Customer responses omit internal commission (`commissionRate`) and payout/receivable rows; Manager ledger supports `Type` filters. |
| Deposit & Settlement Ledger Unity | `service_requests`, `service_payments` | Customer `Payment history` and Manager `Revenue & payments` expose confirmed 30% upfront deposits alongside 70% remaining settlements. |

### 3.6 FE-06 Buildings and Reference Documents

Customers manage their own buildings across the six building-only categories with structural specifications, plain-text ownership details, and reference documents. Category checkpoint templates, building default checkpoint seeding and locking, and per-request checkpoints are governed in `FE-08`.

#### 3.6.1 Class Diagram

![Buildings and Documents Class Diagram](assets/diagrams/cls-fe-06-coverage.png)

*Figure 4.38 Buildings and Documents Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | AssetService | Records buildings, screens their location, and locks checkpoint edits once inspections use them. |
| 02 | AssetCatalogService | Maintains building categories and the default checkpoints for new buildings. |
| 03 | AssetDocumentService | Checks uploaded documents, prevents duplicates, and serves files to authorized users. |

#### 3.6.2 Building and Document Registration Sequence

![Building and Document Registration Sequence](assets/diagrams/seq-fe-06-building-asset-docs.png)

*Figure 4.39 Building and Document Registration Sequence*

#### 3.6.3 Checkpoint Changes After Inspection Use

![Checkpoint Changes After Inspection Use](assets/diagrams/seq-fe-06-alternate.png)

*Figure 4.40 Checkpoint Changes After Inspection Use*

#### 3.6.4 Document Checksum Deduplication and Download Sequence

![Document Checksum Deduplication and Download Sequence](assets/diagrams/seq-fe-06-doc-dedup-stream.png)

*Figure 4.41 Document Checksum Deduplication and Download Sequence*

#### 3.6.5 Design Rules and Test References

Building-level defaults are distinct from the checkpoint snapshot kept by a visit.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-06-01 | Admin manages six building categories and Customer creates or edits a building with plain-text ownership notes. | Persist buildings with structural metadata and plain-text ownership notes (`<= 1,000` chars) while restricting categories to buildings only. |
| TC-06-02 | Submit a prohibited building location, duplicate code, or duplicate/unauthorized reference document. | Reject invalid coordinates, duplicate codes within the owner's buildings, duplicate checksums or empty files, and unauthorized downloads. |
| TC-06-03 | Retire a building that has previous inspection records. | Keep the inspection and report history. Refuse edits and new inspection requests for the retired building. |

**Architectural Trade-Off & Rationale:** SHA-256 content hashing inside `AssetDocumentService` eliminates duplicate storage uploads under S3 or MinIO while locking building default checkpoints once an inspection executes ensures historical defect audits keep stable targets.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| SHA-256 Reference Deduplication | `AssetDocumentController`, `AssetDocumentService` | Rejects duplicate checksums under an `assetId` (`409` Conflict) and persists files strictly inside private MinIO prefixes. |
| First-Inspection Checkpoint Immutability | `AssetController`, `Assets` inspection-items lock | Category defaults seed onto new buildings safely and lock permanently once any inspection references the asset. |

### 3.7 FE-07 Restricted Airspace Advisory

A restricted location can proceed after the Customer verifies their account. The system records the warning on the building. The assigned Inspector must obtain and record the required permit before flight.

#### 3.7.1 Class Diagram

![Restricted Airspace Advisory Class Diagram](assets/diagrams/cls-fe-07-coverage.png)

*Figure 4.42 Restricted Airspace Advisory Class Diagram*

The shared policy model (`AirspaceAdvisoryService` and `CustomerAirspacePolicyAdapter`) surfaces restricted-zone warnings and ceiling limits into registration and mission workflows.

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | CustomerAirspacePolicyAdapter | Passes the restricted-zone warning and altitude limit to registration and asset workflows. |
| 02 | AuthService and AssetService | Permit immediate registration and asset creation in restricted zones while storing advisory metadata. |
| 03 | AirspaceAdvisoryService | Evaluates Haversine/polygon distance against active airspace zones and formats bilingual `MSG28` warnings. |
| 04 | Restricted airspace notices | Surface the governing zone authority, altitude ceiling, and statutory permit requirement across Web and Mobile. |

#### 3.7.2 Restricted Airspace Advisory Sequence

![Restricted Airspace Advisory Sequence](assets/diagrams/seq-fe-07-restricted-clearance.png)

*Figure 4.43 Restricted Airspace Advisory Sequence*

#### 3.7.3 Restricted Location With a Ceiling

![Restricted Location With a Ceiling](assets/diagrams/seq-fe-07-alternate.png)

*Figure 4.44 Restricted Location With a Ceiling*

#### 3.7.4 Restricted Zone Ceiling Propagation Sequence

![Restricted Zone Ceiling Propagation Sequence](assets/diagrams/seq-fe-07-restricted-altitude-handoff.png)

*Figure 4.45 Restricted Zone Ceiling Propagation Sequence*

#### 3.7.5 Design Rules and Test References

A location advisory and the permit decision are distinct checks.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-07-01 | Register a Customer at a restricted location. | Activate the account and building after verification. Return the restricted-zone advisory. Prohibited locations remain blocked. |
| TC-07-02 | Evaluate perimeter intrusion against adjacent No-Fly Zones and surface restricted altitude ceilings. | Flag perimeter overlaps cleanly and carry consistent Restricted Zone ceiling metadata into buildings, requests, and permit validation. |

**Architectural Trade-Off & Rationale:** Persisting normalized advisory zone names, controlling agencies, and altitude limits (`MSG28`) at building registration preserves consistent warning banners across commercial quoting and dispatch without granting false flight authority.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Advisory Separation Notice (`MSG28`) | `CustomerAirspacePolicyAdapter`, `assets` | Restricted-zone assets record zone authority and ceiling metadata (`<= X m AGL`) while disclosing non-statutory status. |
| Immediate Customer Activation Path | `BrowserAuthController`, `prospective_customer_registrations` | Customer email verification activates restricted-zone buildings directly, deferring statutory permits to mission dispatch. |

### 3.8 FE-08 Service Requests, Inspection Checkpoints and Quotations

Admin maintains category-standard inspection checkpoints, new buildings seed default checkpoints (locked once inspected), and Customers request one visit or a recurring schedule. The assigned Manager configures per-request checkpoints, schedule, and VND pricing, and quote revisions require a new Customer decision.

#### 3.8.1 Class Diagram

![Service Requests and Checkpoints Class Diagram](assets/diagrams/cls-fe-08-coverage.png)

*Figure 4.46 Service Requests and Checkpoints Class Diagram*

The contract request aggregate separates category-seeded asset checkpoints (`AssetCategory`, `AssetInspectionItem`) from per-request negotiated checkpoints (`ServiceRequest`) and versioned quotes (`ServiceRequestQuote`).

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | ContractWorkflowService | Validates minimum lead time, locks Manager claims atomically, manages request checkpoints, and issues versioned quotes. |
| 02 | ServiceRequest and ServiceRequestQuote | Record requested schedules, selected checkpoints, VND pricing, and immutable acceptance snapshots. |
| 03 | AssetCatalogService | Maintains the six canonical building categories and standard default checkpoint templates (`inspection_items`). |
| 04 | Request list and quotation workspace | Let Customers submit requests with a `08:00–17:00` default window and Managers configure checkpoints and quotes. |

#### 3.8.2 Request and Quotation Sequence

![Request and Quotation Sequence](assets/diagrams/seq-fe-08-service-request-quote.png)

*Figure 4.47 Request and Quotation Sequence*

#### 3.8.3 Quotation Changes Before Acceptance

![Quotation Changes Before Acceptance](assets/diagrams/seq-fe-08-alternate.png)

*Figure 4.48 Quotation Changes Before Acceptance*

#### 3.8.4 Service Request

![Service Request State Model](assets/diagrams/state-service-request.png)

*Figure 4.49 Service Request State Model*

A Customer request moves from preparation and quotation to accepted terms. Uploading the signed agreement enables dispatch. Cancelling a request before acceptance and cancelling a contracted visit operate on different records.

Related design sections are FE-08 and FE-09.

#### 3.8.5 Per-Request Checkpoints and Quotation Lock Sequence

![Per-Request Checkpoints and Quotation Lock Sequence](assets/diagrams/seq-fe-08-checkpoints-quote.png)

*Figure 4.50 Per-Request Checkpoints and Quotation Lock Sequence*

#### 3.8.6 Design Rules and Test References

Only the accepted terms can create the agreed occurrence schedule.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-08-01 | Create recurring visits from accepted terms. | Create the agreed dates without choosing an Inspector in the quotation. At dispatch, check licences and drone registration for each visit. |
| TC-08-02 | Monthly recurring `ServiceRequest` occurrences stay anchored to the Customer-requested first date without drift across short months. | Occurrences remain anchored at `2027-01-31`, `2027-02-28`, `2027-03-31`, and `2027-04-30` (`09:00:00Z`), with February clamped and no permanent drift. The same month-arithmetic helper supports 1, 3, 6, 9, 12 and custom month intervals up to 120. |
| TC-08-03 | Enforce Admin-configurable lead time, occurrence bounds, and later quoted start-date revisions. | Enforce minimum lead days (`0–365`, default `20`), `2–100` recurring occurrences, end-date bounds, and explicit Customer re-acceptance whenever dates shift later. |
| TC-08-04 | Render Manager persistent asset overview across steps and role-scoped fixed Summary cards with `Asset` & `Checkpoints` modals. | Keep role-scoped non-collapsible Summary cards cleanly separated (`Manager` sees Customer/Inspector/Asset/Checkpoints modals; `Customer` sees Asset specs and Checkpoints modals with internal staff contacts hidden). |
| TC-08-05 | Configure category-standard checkpoints (`ADMIN`), auto-seed building defaults on creation, and lock edits after first inspection. | Seed category defaults onto new buildings cleanly, hide checkpoint editing on Customer asset screens, lock once an inspection exists, and avoid mutating older buildings. |
| TC-08-06 | Set per-request checkpoints (`MANAGER`), propagate snapshot to dispatched inspections and PDFs, and lock once dispatch starts. | Save the cleaned checkpoint list on the request, transfer it to inspections and PDFs on dispatch, and reject changes once dispatched or from unauthorized users. |

**Architectural Trade-Off & Rationale:** Separating category checkpoint templates from immutable per-request checkpoints (`service_requests`) lets Managers tailor mission scopes safely prior to dispatch while preserving older buildings' baseline items.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Configurable Lead Time & Occurrence Bounds | `PlatformOperationsSettingsService`, `ContractWorkflowService` | Enforces Admin-configured minimum lead days (`0–365`, default `20`) in `Asia/Ho_Chi_Minh` and `2–100` recurring occurrences. |
| Atomic Manager Claim & Checkpoint Snapshot | `ContractWorkflowController`, `/{requestId}/claim` | Concurrent claim attempts serialize cleanly (`MSG31`); per-request checkpoints snapshot onto dispatched inspections. |

### 3.9 FE-09 Signed Contracts and Dispatch

The accepted quotation sets the schedule and snapshots the configured non-refundable contract deposit percentage. A Manager uploads the signed paper agreement and online deposit settlement completes (`Sepay VietQR`, `VNPay`, or `0%` waived) before assigning an Inspector and a drone. Dispatch checks qualification and schedule conflicts for each visit.

#### 3.9.1 Class Diagram

![Contracts and Dispatch Class Diagram](assets/diagrams/cls-fe-09-contract-dispatch.png)

*Figure 4.51 Contracts and Dispatch Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | ContractWorkflowService | Freezes accepted terms and deposit rate, creates visits, stores the signed agreement, handles online contract deposit settlement, renders official PDF deposit receipts, and records assignment or cancellation. |
| 02 | PartnerRegistryService and assignment adapter | Check the Inspector and drone for valid qualifications, equipment, and availability on the scheduled date. |
| 03 | Occurrence dispatch workspace | Lets the Manager review candidates, assign a team, or reschedule, reassign, or cancel a visit. |

#### 3.9.2 Contract Signing and Dispatch Sequence

![Contract Signing and Dispatch Sequence](assets/diagrams/seq-fe-09-quote-accept-dispatch.png)

*Figure 4.52 Contract Signing and Dispatch Sequence*

#### 3.9.3 Cancel a Visit After Inspector Withdrawal

![Cancel a Visit After Inspector Withdrawal](assets/diagrams/seq-fe-09-alternate.png)

*Figure 4.53 Cancel a Visit After Inspector Withdrawal*

#### 3.9.4 Quotation and Dispatch

![Quotation and Dispatch](assets/diagrams/act-mf2-commercial-dispatch.png)

*Figure 4.54 Quotation and Dispatch*

| Step | Record Used | Rule |
| --- | --- | --- |
| Quote preparation | Request assignment and quotation version | The assigned Manager records the price and scope. Changing the active quote returns it to an explicit Customer decision. |
| Agreement and schedule | Accepted quotation, signed agreement, and settled deposit | The accepted version defines the initial and recurring dates. Both signed contract upload and settled online contract deposit enable assignment actions and PDF deposit receipt access. |
| Occurrence assignment | Selected Inspector and drone | Assignment checks qualification and scheduling conflicts. The Inspector receives an offer for that occurrence. |
| Cancellation | Open or quoted request, or contracted occurrence | The Manager can cancel an open request before acceptance or cancel an eligible scheduled visit after signing. The system records the reason. |

#### 3.9.5 Scheduled Occurrence

![Scheduled Occurrence State Model](assets/diagrams/state-occurrence.png)

*Figure 4.55 Scheduled Occurrence State Model*

Each occurrence keeps its own assignment status and planned window. A Manager can reschedule, reassign, or cancel an eligible occurrence from `SCHEDULED` or pre-submission `FIELD_COMPLETED` (preserving prior completed flight history after a later abort) while retaining the accepted terms and other visits.

Related design sections are FE-09 and FE-11.

#### 3.9.6 Contract Deposit Settlement and PDF Receipt Sequence

![Contract Deposit Settlement and PDF Receipt Sequence](assets/diagrams/seq-fe-09-deposit-checkout.png)

*Figure 4.56 Contract Deposit Settlement and PDF Receipt Sequence*

#### 3.9.7 Design Rules and Test References

A scheduled visit can close independently of other visits under the accepted contract.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-09-01 | Upload or replace offline signed contract and block dispatch before agreement or deposit settlement. | Refuse dispatch prior to acceptance, signed agreement scan, or online deposit payment; replacement updates cleanly before dispatch. |
| TC-09-02 | Enforce Admin-configurable online contract deposit (`Sepay VietQR` / `VNPay`) with PDF receipt proof and non-refundable allocation. | Block dispatch until deposit settlement (or `0%` waiver), allocate deposit shares across occurrences, serve `View receipt` / `Download` PDFs, and retain deposits on cancellation. |
| TC-09-03 | Dispatch eligible Inspector and drone individually or in batch while blocking schedule conflicts and unauthorized roles. | Verify Class A/B licence, serviceable owned drone, and zero cross-customer schedule overlap; support `Apply this team to the remaining` with 4-role RBAC enforcement. |
| TC-09-04 | Open an inspection review from the Manager dispatch screen. | Navigate directly to reviewer Step 1 (Field Audit) rather than skipping to Step 2, including when field audit is incomplete. |
| TC-09-05 | Recover aborted sessions (`Reschedule`, `Reassign`, `Cancel`) and cancel occurrences after Inspector decline or backend withdrawal. | Require rescheduling when aborted windows expired; preserve both decline or withdrawal reasons and cancellation reasons cleanly and transition parent requests when all remaining occurrences cancel. |

**Architectural Trade-Off & Rationale:** Snapshotting `depositRate` (`0.00%–100.00%`), contract total, and schedule anchors at quotation acceptance prevents subsequent Admin settings updates from retroactively mutating existing contracts or recurring occurrence counts.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Immutable Quote & Deposit Snapshot | `service_requests`, `ContractWorkflowService` | Acceptance freezes `depositRate` (`0%–100%`, default `30%`); month-end clamping preserves recurring calendar anchors. |
| Deposit Gate & Pre-Dispatch Scan Swap | `/{requestId}/signed-contract`, `/deposit/**` | Disbursement and dispatch require `Contract Signed` + settled online deposit; contract scan replacement locks once any visit dispatches. |

### 3.10 FE-10 Three-Channel Messaging (Order, Partner, and Inspection Chat)

Order chat connects the Customer and assigned Manager. Partner chat connects the Manager and Inspector for the request. Inspection chat connects the owning Customer and assigned Inspector. Attachments use the same access rules as their conversation.

#### 3.10.1 Class Diagram

![Scoped Conversations Class Diagram](assets/diagrams/cls-fe-10-coverage.png)

*Figure 4.57 Scoped Conversations Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | ContractWorkflowController | Handles Order Chat messages, attachments, and read-only Manager contact metadata between the Customer and assigned Manager while refusing Inspectors (`403`) and withholding commercial messages from Admin (`messages: []`). |
| 02 | InspectionChatService | Limits inspection messages and attachments to the owning Customer and assigned Inspector. |
| 03 | ServiceRequestPartnerChatService | Limits partner messages and attachments to the Manager and Inspector for the request. |
| 04 | ChatAttachmentValidator | Checks file type, name, and size before storing an attachment. |
| 05 | Web and mobile inboxes | Keep each conversation separate and show its messages, unread count, and attachments. |

#### 3.10.2 Order, Partner, and Inspection Chat Sequence

![Order, Partner, and Inspection Chat Sequence](assets/diagrams/seq-fe-10-dual-channel-messaging.png)

*Figure 4.58 Order, Partner, and Inspection Chat Sequence*

#### 3.10.3 Attachment Request Outside Conversation Scope

![Attachment Request Outside Conversation Scope](assets/diagrams/seq-fe-10-alternate.png)

*Figure 4.59 Attachment Request Outside Conversation Scope*

#### 3.10.4 Private Partner Chat and Attachment Sequence

![Private Partner Chat and Attachment Sequence](assets/diagrams/seq-fe-10-partner-chat.png)

*Figure 4.60 Private Partner Chat and Attachment Sequence*

#### 3.10.5 Design Rules and Test References

Attachment rights follow the conversation, not possession of a file identifier.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-10-01 | Keep Order Chat and Inspection Chat isolated with validated attachments. | Only the owning Customer and assigned Manager can read request Order Chat messages (`403` to Inspectors, commercial messages redacted for `ADMIN`), Customer sees read-only Manager contact details, and Inspection Chat isolates field threads. |
| TC-10-02 | Share a message and attachment in private per-request Manager–Inspector Partner Chat. | Store messages and attachments privately, update read state, and block `CUSTOMER`, `ADMIN`, and uninvolved accounts. |
| TC-10-03 | Enforce cross-order access denial and payload size or file-type limits across all three chat channels. | Block unauthorized cross-order readers (`403` Forbidden or `404` Not Found) and reject disallowed file types, >5 files, >10 MiB/file, or >20 MiB/message payloads. |

**Architectural Trade-Off & Rationale:** Physically partitioning Order Chat (`service_request_messages`), Partner Chat (`service_request_partner_messages`), and Inspection Chat (`inspection_messages`) into separate tables and controllers eliminates cross-role message leakage by construction.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Tri-Channel Conversation Isolation | `ContractWorkflowController`, `ServiceRequestPartnerChatController`, `InspectionChatController` | Customer<->Manager (`Order Chat`), Manager<->Inspector (`Partner Chat`), and Customer<->Inspector (`Inspection Chat`) never cross-leak; `ADMIN` excluded. |
| Attachment Envelope & Access Re-Check | `ChatAttachmentValidator`, `/attachments` | Caps attachments at `5` files/message, `<= 10 MiB`/file, `<= 20 MiB`/msg; downloads re-validate thread membership. |

### 3.11 FE-11 Assignment Expiry

An unanswered assignment expires after the configured window. The system releases the reservation and notifies the Manager so the visit can be assigned again.

#### 3.11.1 Class Diagram

![Assignment Eligibility and Permits Class Diagram](assets/diagrams/cls-fe-11-coverage.png)

*Figure 4.61 Assignment Eligibility and Permits Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | PlatformOperationsSettingsService | Lets an Admin configure how long an Inspector has to accept an offer. |
| 02 | InspectionAssignmentTimeoutMonitor | Clears expired offers and returns the affected visit to the assignment queue. |
| 03 | Settings and expiry notification | Show the configured timeout, link the Manager to reassignment actions, and provide header **Need help?** Manager Partner Chat escalation in accepted Inspector Stage 1 workspaces. |

#### 3.11.2 Assignment Expiry Sequence

![Assignment Expiry Sequence](assets/diagrams/seq-fe-11-assignment-timeout.png)

*Figure 4.62 Assignment Expiry Sequence*

#### 3.11.3 Withdraw an Accepted Assignment Before Field Work

![Withdraw an Accepted Assignment Before Field Work](assets/diagrams/seq-fe-11-alternate.png)

*Figure 4.63 Withdraw an Accepted Assignment Before Field Work*

#### 3.11.4 Inspection

![Inspection State Model](assets/diagrams/state-inspection.png)

*Figure 4.64 Inspection State Model*

A scheduled inspection can start field work only after its access, assignment, and permit checks succeed. Pending missions offer `Accept mission` and `Decline mission` with a written reason; once accepted, Stage 1 coordinates crew or schedule changes through header **Need help?** Partner Chat escalation while the backend `decline` endpoint allows pre-field cancellation (`DECLINED`) before a session starts and rejects calls once field work starts (`409` Conflict).

Related design sections are FE-11, FE-13 and FE-14.

#### 3.11.5 Pre-Field Withdrawal and Crew Reassignment Sequence

![Pre-Field Withdrawal and Crew Reassignment Sequence](assets/diagrams/seq-fe-11-decline-reassign.png)

*Figure 4.65 Pre-Field Withdrawal and Crew Reassignment Sequence*

#### 3.11.6 Design Rules and Test References

Pending `Decline mission` and backend pre-field `decline` set the assignment to `DECLINED` while the inspection stays `SCHEDULED` (or `FIELD_COMPLETED` after reassignment prior to field resumption), keeping the reassignment flag active until the Manager recovers or cancels the visit. Once accepted in Web UI, Stage 1 directs schedule or crew changes through header **Need help?** Partner Chat escalation to the Manager.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-11-01 | Let a pending assignment expire before the Inspector accepts it. | Make the visit available for reassignment and notify the responsible Manager. |
| TC-11-02 | Accept or decline pending missions, escalate post-accept issues via **Need help?**, and block backend pre-field decline after field start. | Pending `Decline mission` frees the visit for Manager reassignment; after acceptance Stage 1 directs crew or schedule requests through header **Need help?** Partner Chat while backend `decline` permits pre-field cancellation and returns `409` Conflict once a session has started or aborted. |

**Architectural Trade-Off & Rationale:** Tracking assignment responses separately from the parent `InspectionOccurrence` allows unanswered offers to expire and declined pre-field missions to recycle cleanly (`SCHEDULED` retained) without invalidating upstream commercial terms.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Configurable Acceptance Window & No-Show Flag | `PlatformOperationsSettingsController`, `InspectionAssignmentTimeoutMonitor` | Default acceptance window expires unanswered offers back to `PENDING_ASSIGNMENT` while logging `uq_reliability_no_show`. |
| Post-Acceptance Escalation & Backend Decline Boundary | `NeedHelpManagerDialog`, `InspectionController`, `/decline` | Accepted Stage 1 UI escalates crew changes via **Need help?** Partner Chat; backend `/decline` stays permitted before field start (`409` Conflict after field start). |

### 3.12 FE-12 Notifications

Workflow events create alerts for the people involved. Opening a notification still requires access to the related record. The same event can be retried without creating a duplicate alert.

#### 3.12.1 Class Diagram

![Lifecycle Notifications Class Diagram](assets/diagrams/cls-fe-12-coverage.png)

*Figure 4.66 Lifecycle Notifications Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | Notification listeners | Convert request, inspection, application, and payment events into alerts. |
| 02 | NotificationService and email service | Store alerts once, track read status, and send emails for important events. |
| 03 | Notification bell and inbox | Show unread alerts and open the related record through an approved portal link. |

#### 3.12.2 Notification Delivery Sequence

![Notification Delivery Sequence](assets/diagrams/seq-fe-12-notifications.png)

*Figure 4.67 Notification Delivery Sequence*

#### 3.12.3 Notification Event Delivered Again

![Notification Event Delivered Again](assets/diagrams/seq-fe-12-alternate.png)

*Figure 4.68 Notification Event Delivered Again*

#### 3.12.4 Notification Deep-Link Scope Verification Sequence

![Notification Deep-Link Scope Verification Sequence](assets/diagrams/seq-fe-12-deeplink-auth.png)

*Figure 4.69 Notification Deep-Link Scope Verification Sequence*

#### 3.12.5 Design Rules and Test References

The target record still requires its ordinary access check.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-12-01 | Create a service request and replay its notification event. | Send one notice with a link to the request to each active Manager. |
| TC-12-02 | Deliver the same domain event twice and mark the resulting notice as read. | Keep one notice for the recipient. Preserve its read state and reject updates by other users. |
| TC-12-03 | Retry bilingual notifications and mark alerts as read. | Persist one alert per recipient and event. Deliver critical email where configured. Reading alerts updates only the authenticated recipient and keeps authorized links usable. |

**Architectural Trade-Off & Rationale:** Deduplicating notifications inside transactional domain listeners prevents event-replay multiplication, while running SMTP delivery best-effort decouples transient mail server latency from core state persistence.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Idempotent Event Fan-Out & Best-Effort SMTP | `NotificationService`, `ix_notifications_recipient_status` | Replayed domain events deduplicate per recipient; mail delivery failures log warnings outside database TX rollback. |
| Sanitized Deep-Link Navigation | `NotificationController`, Web/Mobile link routers | Rejects external URLs and enforces role + record access checks before opening linked targets. |

### 3.13 FE-13 Flight Permits

The assigned Inspector uploads and attests the permit. It becomes effective after the system validates it. A change of drone or a reschedule outside the permit window requires another upload.

#### 3.13.1 Class Diagram

![Flight Permits and Attestation Class Diagram](assets/diagrams/cls-fe-13-coverage.png)

*Figure 4.70 Flight Permits and Attestation Class Diagram*

The permit subsystem pairs `InspectionFlightPermit` persistence with `FlightPermitPolicy` schedule and airframe matching rules.

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | InspectionController | Accepts multipart permit uploads and PDF previews from authorized inspection participants. |
| 02 | FlightPermitPolicy | Validates file integrity, aircraft assignment match, scheduled window coverage, and restricted-zone rules. |
| 03 | InspectionFlightPermit | Stores issuing authority, permit number, validity dates, altitude ceiling, and `APPROVED` / `PENDING_REVIEW` status. |
| 04 | Permit panel and preview | Show self-attestation validation status and provide header **Need help?** Partner Chat escalation when permit or schedule issues arise. |

#### 3.13.2 Flight Permit Validation Sequence

![Flight Permit Validation Sequence](assets/diagrams/seq-fe-13-flight-permit-gate.png)

*Figure 4.71 Flight Permit Validation Sequence*

#### 3.13.3 Drone Change Invalidates the Permit

![Drone Change Invalidates the Permit](assets/diagrams/seq-fe-13-alternate.png)

*Figure 4.72 Drone Change Invalidates the Permit*

#### 3.13.4 Schedule or Drone Change Permit Reset Sequence

![Schedule or Drone Change Permit Reset Sequence](assets/diagrams/seq-fe-13-reschedule-reset.png)

*Figure 4.73 Schedule or Drone Change Permit Reset Sequence*

#### 3.13.5 Design Rules and Test References

The permit is tied to both the aircraft and the scheduled window.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-13-01 | Submit a valid self-attested permit as the assigned Inspector. | Approve the uploaded permit immediately upon self-attestation with validity and aircraft checks to unlock Stage 2. |
| TC-13-02 | Open an uploaded permit as a Manager or Admin. | Provide a strictly read-only permit view with document preview, download, validity metadata, and audit history. |
| TC-13-03 | Replace the drone or move the visit outside the permit dates, then start field work. | Require valid replacement permit upload before field session start and lock permit edits once field work starts. |

**Architectural Trade-Off & Rationale:** Validating flight permits automatically at inspector self-attestation avoids manual Manager bottlenecks for compliant missions while deterministic invalidation (`PENDING_REVIEW`) enforces fresh permits after drone swaps or schedule expansion.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Self-Attested Permit Auto-Approval | `InspectionController`, `FlightPermitPolicy` | Valid inspector-uploaded permits covering the assigned aircraft and planned dates immediately transition to `APPROVED`. |
| Automatic Invalidations on Drift | `PUT /schedule`, `PUT /assignment`, `ix_inspections_permit_pending_review` | Changing aircraft or extending schedule outside permit validity resets permit status to `PENDING_REVIEW` and blocks session start. |

### 3.14 FE-14 Field Sessions and Flight Data

The Inspector completes safety checks and records each flight within a field session. SmartDroneHub supplies read-only telemetry and video. When the Inspector records an abort, the Manager can reschedule, reassign, or cancel the visit. The Customer receives flight summaries and traces after report publication.

#### 3.14.1 Class Diagram

![Field Session and Flight Data Class Diagram](assets/diagrams/cls-fe-14-field-session-hub.png)

*Figure 4.74 Field Session and Flight Data Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| --- | --- | --- |
| 01 | InspectionFieldSessionService | Starts, completes, and aborts a session for the assigned Inspector. |
| 02 | InspectionDroneHubService | Reads permitted flight data and links a synchronized video to evidence. |
| 03 | FieldSessionFlight | Tracks individual flights separately from the parent session. |

#### 3.14.2 Field Session and Flight Data Sequence

![Field Session and Flight Data Sequence](assets/diagrams/seq-fe-14a-field-session-hub.png)

*Figure 4.75 Field Session and Flight Data Sequence*

#### 3.14.3 Abort and Recovery Sequence

![Abort and Recovery Sequence](assets/diagrams/seq-fe-14b-session-abort-recovery.png)

*Figure 4.76 Abort and Recovery Sequence*

#### 3.14.4 Reject Withdrawal After Field Abort

![Reject Withdrawal After Field Abort](assets/diagrams/seq-fe-14-alternate.png)

*Figure 4.77 Reject Withdrawal After Field Abort*

#### 3.14.5 Field Work and Evidence

![Field Work and Evidence](assets/diagrams/act-mf3-permit-field-ai.png)

*Figure 4.78 Field Work and Evidence*

| Step | Record Used | Rule |
| --- | --- | --- |
| Permit and planned window | Assigned Inspector, aircraft and permit | The permit must match the dates and drone. A restricted zone with a ceiling also requires an approved maximum altitude. |
| Flight record | Session, sortie and telemetry provenance | Record the session outcome and identify whether the flight data was imported or entered manually. |
| Evidence and findings | Evidence object and finding baseline | Link ready evidence to its findings. The Inspector confirms the set of findings used for the report. |
| Customer read scope | Ownership and publication check | The Customer can see inspection progress. Flight summaries and traces become visible after publication. |

#### 3.14.6 Field Session

![Field Session State Model](assets/diagrams/state-field-session.png)

*Figure 4.79 Field Session State Model*

The assigned Inspector completes or aborts a started session. A recorded abort preserves the reason and triggers the Manager recovery flow. It does not restore backend pre-field withdrawal eligibility (`409`) for the same assignment.

Related design sections are FE-13 and FE-14.

#### 3.14.7 Offline Flight Log Import and Manual Declaration Sequence

![Offline Flight Log Import and Manual Declaration Sequence](assets/diagrams/seq-fe-14-telemetry-fallback.png)

*Figure 4.80 Offline Flight Log Import and Manual Declaration Sequence*

#### 3.14.8 Design Rules and Test References

Field abort recovery and backend pre-field decline follow distinct eligibility guards, while accepted Stage 1 Web workspaces direct Inspector crew or schedule requests to the Manager via header **Need help?**.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-14-01 | Start a field session with a permit, sync telemetry, escalate via `Need help?`, complete or abort, edit post-flight data, and verify Customer scope. | Enforce permit and credentials at start, route `Need help?` to Partner Chat, allow post-flight edits/multi-day sorties cleanly, and limit Customer telemetry visibility until report publication. |
| TC-14-02 | Start field work without a valid permit, expired credentials, blank safety note, or concurrent active session. | Reject invalid states cleanly without creating duplicate or orphaned sessions. |
| TC-14-03 | Open 4-role Dashboards and Inspector Schedule Calendar views. | Count only confirmed findings on Dashboards; render `Month`, `Week`, and `Agenda` calendar views cleanly with abort banners and workspace navigation. |
| TC-14-04 | Import flight data (`SRT`, `CSV`, `KML`, `GPX`) or record a manual declaration, then check `Flight operations` charts and map. | Label telemetry sources accurately without fabricating GPS tracks, exclude idle `0 m/s` samples from average speed, and render trajectory maps cleanly. |

**Architectural Trade-Off & Rationale:** Separating `FieldSession` lifecycles from child `FieldSessionFlight` sorties and stamping explicit provenance (`LIVE_HUB`, `IMPORTED_LOG`, `MANUAL_DECLARATION`) keeps multi-sortie field execution resilient without fabricating missing telemetry series.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Multi-Sortie Lifecycle & Abort Preservation | `InspectionFieldSessionService`, `field_session_flights` | Additional sorties remain allowed before baseline lock; session aborts preserve prior completed sorties in `FIELD_COMPLETED`. |
| Telemetry Provenance Integrity | `InspectionFlightController`, `field_session_telemetry` | Distinguishes live telemetry, imported logs (`SRT`/`CSV`/`KML`/`GPX`), and manual declarations without fabricating missing sensors. |

### 3.15 FE-15 Photo and Video Evidence

The system links each upload to its inspection and field session. Video uploads can resume after interruption. Processed media becomes available to authorized users once the playable file is ready.

#### 3.15.1 Class Diagram

![Evidence Intake and Streaming Class Diagram](assets/diagrams/cls-fe-15-coverage.png)

*Figure 4.81 Evidence Intake and Streaming Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | EvidenceService and ImageNormalizer | Read capture details from photos, prepare thumbnails, and link the images to the inspection. |
| 02 | EvidenceUploadSessionService | Tracks the parts of resumable video uploads and records completion or failure. |
| 03 | VideoProcessingWorker and MediaTicketService | Prepare playable video and issue short-lived access tickets for authorized viewing. |
| 04 | Evidence workspace | Lets Inspectors upload files, review locations, and select video frames as evidence. |

#### 3.15.2 Evidence Upload and Processing Sequence

![Evidence Upload and Processing Sequence](assets/diagrams/seq-fe-15-evidence-chunked-video.png)

*Figure 4.82 Evidence Upload and Processing Sequence*

#### 3.15.3 Resume an Interrupted Video Upload

![Resume an Interrupted Video Upload](assets/diagrams/seq-fe-15-alternate.png)

*Figure 4.83 Resume an Interrupted Video Upload*

#### 3.15.4 Failed Video Transcode Retry Sequence

![Failed Video Transcode Retry Sequence](assets/diagrams/seq-fe-15-retry-processing.png)

*Figure 4.84 Failed Video Transcode Retry Sequence*

#### 3.15.5 Design Rules and Test References

An upload session and the playable evidence item have different lifecycles.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-15-01 | Upload evidence and handle repeated filenames. | Preserve capture metadata, assign distinct filenames, and reject corrupt or unauthorized uploads. |
| TC-15-02 | Normalize an image and create its preview. | Preserve capture time, GPS and orientation. Store a thumbnail and retain the original size alongside the processed size. |
| TC-15-03 | Resume or cancel a multipart video upload. | Retrying a part or completion is safe. Cancellation aborts unfinished parts. Reject expired sessions and unauthorized requests. |
| TC-15-04 | Process a video in the background. | Keep raw data until the processed video and preview are verified and ready. A failed job retains enough data to retry. |
| TC-15-05 | Stream evidence with a scoped access ticket. | Authorize the specific evidence and variant. Support byte ranges without exposing sign-in tokens in playback links. |

**Architectural Trade-Off & Rationale:** Splitting video upload orchestration (`evidence_upload_sessions`), asynchronous FFmpeg transcoding (`processing_locked_at`), and `5-min` HMAC playback tickets isolates heavy binary streaming from interactive servlet threads.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Resumable `10 MiB` Chunked Upload Protocol | `EvidenceUploadSessionService`, `evidence_upload_sessions` | Supports part retries and resumption up to `2 GiB` (`video/mp4`) alongside `<= 10 MB` normalized inspection photographs. |
| Non-Buffering Byte-Range Media Tickets | `MediaTicketService`, `VideoProcessingWorker` | Binds `5-min` HMAC playback tickets to `(evidenceId, variant)` for HTTP `206` streaming without keeping tokens in DOM URLs. |

### 3.16 FE-16 Defect Detection and Findings

YOLO11 proposes defects from photos and video frames. An optional vision service can help when YOLO11 produces no detections or is unavailable. Platform settings determine whether high-confidence results can be confirmed automatically. The Inspector reviews findings and locks the set used by the report.

#### 3.16.1 Class Diagram

![Defect Detection Class Diagram](assets/diagrams/cls-fe-16-ai-defect-detection.png)

*Figure 4.85 Defect Detection Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| --- | --- | --- |
| 01 | FindingService | Collects detection results and manages Inspector finding decisions. |
| 02 | PrimaryWithFallbackInference | Routes image analysis through the available, permitted provider. |
| 03 | Finding | Links the proposed or confirmed defect to the supporting evidence. |

#### 3.16.2 Defect Detection and Review Sequence

![Defect Detection and Review Sequence](assets/diagrams/seq-fe-16-yolo11-detection.png)

*Figure 4.86 Defect Detection and Review Sequence*

#### 3.16.3 Primary Detection Unavailable

![Primary Detection Unavailable](assets/diagrams/seq-fe-16-alternate.png)

*Figure 4.87 Primary Detection Unavailable*

#### 3.16.4 Auto-Confirm Threshold and Baseline Lock Sequence

![Auto-Confirm Threshold and Baseline Lock Sequence](assets/diagrams/seq-fe-16-ai-autoconfirm.png)

*Figure 4.88 Auto-Confirm Threshold and Baseline Lock Sequence*

#### 3.16.5 Design Rules and Test References

Detection suggestions do not replace the Inspector's confirmation of the finding baseline.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-16-01 | Run YOLO11 detection on photos/keyframes, filter by status, edit manual bounding boxes, and confirm baseline. | Apply `70%` default auto-confirm threshold, retain linked bounding coordinates, and lock confirmed findings cleanly. |
| TC-16-02 | Re-run detection (`?replace=true`) and try confirming baseline with unconfirmed items remaining. | Replace unconfirmed suggestions while preserving confirmed/manual findings, and block confirmation (`MSG21`) while unconfirmed items exist. |
| TC-16-03 | Meet single-image latency target (`<= 5,000 ms`) with automatic Vision fallback and Profile opt-out. | Fallback gracefully when YOLO11 returns empty detections or is offline, unless globally disabled or opted out by the Inspector. |
| TC-16-04 | Restrict AI detection, finding edits, and baseline confirmation strictly to the assigned Inspector. | Deny unassigned Inspectors, Managers, Customers, and Admins while keeping authorized read access intact. |
| TC-16-05 | Enforce evidence and findings locking across the 5-state report lifecycle (`SUBMITTED`, `APPROVED`, `RETURNED`, `PUBLISHED`, `SUPERSEDED`). | Lock inputs during `SUBMITTED`/`APPROVED`, unlock & reset confirmation upon `RETURNED`, and freeze immutably on `PUBLISHED` and `SUPERSEDED`. |

**Architectural Trade-Off & Rationale:** Keeping AI detections reversible (`PENDING_REVIEW`) below Admin thresholds while preserving manually verified findings across `?replace=true` re-runs protects human engineering judgement before locking the report baseline.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Configurable Auto-Confirm & Preserve-Confirmed Re-Run | `FindingService`, `PlatformAiSettingsController` | `?replace=true` retains `CONFIRMED` and manual findings while refreshing unconfirmed detections against threshold (`0.70` default). |
| Five-Class Defect Taxonomy & Publish Lock | `findings`, `ix_findings_inspection_status` | Constrains AI labels to `crack`, `leakage`, `abscission`, `corrosion`, `bulge`; `PUBLISHED`/`SUPERSEDED` freezes findings immutably. |

### 3.17 FE-17 Finding Notes and Knowledge References

DroneKnowledgeAI searches engineering standards, the Customer's past cases, and anonymized examples. It can search by text when embeddings are unavailable. Related cases help draft suggested finding notes. The report summary uses confirmed inspection data and lists source references separately.

#### 3.17.1 Class Diagram

![Finding Notes and References Class Diagram](assets/diagrams/cls-fe-17-knowledge-rag.png)

*Figure 4.89 Finding Notes and References Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| --- | --- | --- |
| 01 | HistoricalCaseService | Retrieves authorized references and prepares context for suggestions. |
| 02 | HistoricalCaseAdvisorPort | Allows retrieval and draft assistance through provider adapters. |
| 03 | DroneKnowledgeClient | Calls the configured embeddings and note drafting providers. |

#### 3.17.2 Finding Notes and References Sequence

![Finding Notes and References Sequence](assets/diagrams/seq-fe-17-pgvector-rag-summary.png)

*Figure 4.90 Finding Notes and References Sequence*

#### 3.17.3 Embeddings Endpoint Unavailable

![Embeddings Endpoint Unavailable](assets/diagrams/seq-fe-17-alternate.png)

*Figure 4.91 Embeddings Endpoint Unavailable*

#### 3.17.4 Hybrid Vector and Keyword Retrieval Sequence

![Hybrid Vector and Keyword Retrieval Sequence](assets/diagrams/seq-fe-17-hybrid-rag-draft.png)

*Figure 4.92 Hybrid Vector and Keyword Retrieval Sequence*

#### 3.17.5 Design Rules and Test References

The fallback preserves the same record scope as vector retrieval.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-17-01 | Request related cases or a suggested finding note. | Limit retrieval to authorized cases and anonymized examples. Present references and editable text without saving or confirming the finding automatically. |
| TC-17-02 | Show case and standards references with a report summary. | Display the references separately. The Inspector remains responsible for the submitted report and the Manager for its review. |
| TC-17-03 | Fall back to keyword retrieval on embedding errors and preserve manual Vietnamese notes. | Switch to PostgreSQL keyword matching when embeddings fail without blocking Stage 6, and generate Vietnamese advisory notes while preserving the Inspector's existing manual text. |

**Architectural Trade-Off & Rationale:** Combining `384`-dimensional `pgvector` HNSW cosine lookup with automatic PostgreSQL `tsvector` keyword fallback guarantees domain knowledge recommendations stay available across tenant-isolated histories even when embedding endpoints degrade.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Customer-Isolated HNSW + Keyword Fallback | `HistoricalCaseService`, `ix_historical_finding_cases_hnsw` | Restricts retrieval to `ownerCustomerId` history, anonymized benchmarks, and seeded engineering standards across `pgvector` and `tsvector`. |
| Non-Destructive Advisory Drafting | `DroneKnowledgeClient`, `/findings/{id}/draft-note` | Returns editable advisory notes and separated references without auto-saving or altering finding confirmation state. |

### 3.18 FE-18 Report Review and Publication

The Inspector submits a report version based on confirmed findings. A non-author Manager reviews it against evidence and either returns it with reasons or approves and publishes the official deliverable directly (`PUBLISHED`). The published PDF is the official Customer deliverable.

#### 3.18.1 Class Diagram

![Report Review Class Diagram](assets/diagrams/cls-fe-18-report-publication.png)

*Figure 4.93 Report Review Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| --- | --- | --- |
| 01 | ReportService | Manages versions, enforces non-author separation of duties, and executes direct publication upon approval. |
| 02 | ReportDraftClient | Drafts an advisory executive summary from confirmed inspection context. |
| 03 | PdfReportRenderer | Renders immutable A4 official PDFs into private MinIO storage without buffering mission video streams. |

#### 3.18.2 Report Review and Publication Sequence

![Report Review and Publication Sequence](assets/diagrams/seq-fe-18-report-review-pdf.png)

*Figure 4.94 Report Review and Publication Sequence*

#### 3.18.3 Report Returned for Correction

![Report Returned for Correction](assets/diagrams/seq-fe-18-alternate.png)

*Figure 4.95 Report Returned for Correction*

#### 3.18.4 Official Publication and Settlement

![Official Publication and Settlement](assets/diagrams/act-mf4-report-finance.png)

*Figure 4.96 Official Publication and Settlement*

| Step | Record Used | Rule |
| --- | --- | --- |
| Review and publish | Report version and reviewer scope | Return a submitted report for correction or approve and publish it directly as an immutable official record. |
| Official report | Published version and ownership | The owning Customer gains access to the official report immediately after publication. |
| Customer settlement | Accepted version, invoice and payment order | Acceptance opens balance settlement. The backend verifies gateway notifications and matches exact whole-VND amounts. |
| Follow-up | Receipt, refund ledger or re-inspection | Keep original inspection and payment history intact. Re-inspection links new findings and evidence to the source inspection. |

#### 3.18.5 Report Version

![Report Version State Model](assets/diagrams/state-inspection-report.png)

*Figure 4.97 Report Version State Model*

An independent non-author Manager either returns a submitted report for revision (`RETURNED`) or approves and publishes it directly (`APPROVED -> PUBLISHED`). Prior published versions transition to `SUPERSEDED` while staying preserved in history, and published report access remains completely decoupled from Inspector payout disbursement.

Related design sections are FE-18, FE-19, and FE-22.

#### 3.18.6 Published Report Version Superseding Sequence

![Published Report Version Superseding Sequence](assets/diagrams/seq-fe-18-supersede-version.png)

*Figure 4.98 Published Report Version Superseding Sequence*

#### 3.18.7 Design Rules and Test References

Only an independently reviewed version can move to `PUBLISHED`.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-18-01 | Prepare the executive summary and submit the inspection report. | Move the version into review and retain the submitted summary and findings. |
| TC-18-02 | Independently review and publish the inspection report. | Reject self-review and Admin mutations. Approval publishes the official deliverable directly; Customer acceptance opens balance settlement through Sepay or VNPay. |
| TC-18-03 | Read progress and report queues with scoped access. | The Inspector reads assigned inspections and the Customer reads their own. Staff reads follow the server scope. The official report is visible to the owning Customer after publication. |
| TC-18-04 | Download the report PDF and publish a newer report version. | Generate the PDF when requested. Keep the earlier version and its PDF in the version history. |

**Architectural Trade-Off & Rationale:** Enforcing non-author report review (`authorId != reviewerId`) directly in `ReportService`, generating cached immutable A4 PDFs, and decoupling `PUBLISHED` availability from payout timing keeps technical delivery transparent and auditable.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Non-Author Peer Review Segregation | `ReportService`, `inspection_reports` | Rejects self-review (`authorId != reviewerId`) and non-`MANAGER` decisions (`ADMIN` strictly read-only); publishes directly on approval. |
| On-Demand Cached A4 PDF Generation | `PdfReportRenderer`, `GET .../report/versions/{id}/document` | Compiles normalized photos and confirmed findings into immutable private PDFs without loading mission video objects into memory. |

### 3.19 FE-19 Report Acceptance and Clarification

The owning Customer can request clarification before acceptance. Acceptance applies to the published version the Customer reviewed and opens payment for that visit.

#### 3.19.1 Class Diagram

![Report Acceptance and Invoicing Class Diagram](assets/diagrams/cls-fe-19-coverage.png)

*Figure 4.99 Report Acceptance and Invoicing Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | ContractWorkflowService | Records acceptance for the published report version and opens payment. |
| 02 | ReportService | Accepts clarification requests from the owning Customer before acceptance. |
| 03 | Customer report and settlement views | Show the published PDF and offer separate actions for clarification and acceptance. |

#### 3.19.2 Customer Report Acceptance Sequence

![Customer Report Acceptance Sequence](assets/diagrams/seq-fe-19-report-acceptance.png)

*Figure 4.100 Customer Report Acceptance Sequence*

#### 3.19.3 Clarification Before Acceptance

![Clarification Before Acceptance](assets/diagrams/seq-fe-19-alternate.png)

*Figure 4.101 Clarification Before Acceptance*

#### 3.19.4 Role-Scoped Inspector Rating Sequence

![Role-Scoped Inspector Rating Sequence](assets/diagrams/seq-fe-19-rating-criteria.png)

*Figure 4.102 Role-Scoped Inspector Rating Sequence*

#### 3.19.5 Design Rules and Test References

Clarification and acceptance are separate Customer decisions.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-19-01 | Accept a report, pay through Sepay or VNPay, and open the receipt. | Open payment on acceptance. Make the receipt available after verified settlement. |
| TC-19-02 | Enforce pre-acceptance payment locks, clarification ownership, and unpublished draft isolation. | Block Customer payment link creation before report acceptance, restrict clarification requests to the owning Customer, and keep unpublished drafts hidden. |

**Architectural Trade-Off & Rationale:** Recording Customer acceptance strictly against the viewed `versionId`, gating payment initiation until explicit sign-off, and keeping role-specific Inspector ratings editable for 7 days establish clear commercial sign-off accountability.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Exact-Version Customer Acceptance & Clarifications | `ContractWorkflowController`, `POST .../accept-report` | Binds acceptance strictly to published `versionId`, rejects pre-acceptance clarifiers by non-owners, and transitions invoice to `PAYMENT_DUE`. |
| Editable 7-Day Multi-Criterion Inspector Rating | `InspectorRatingController`, `RatingCriteriaConfigController` | Supports role-scoped `1–5` ratings per `rating_criterion_configs` row for both Customer and Manager once `COMPLETED`. |

### 3.20 FE-20 Online Payment

After accepting a report, the Customer can pay in VND through Sepay VietQR or VNPay. The backend checks the gateway message and matches the order and amount before recording payment. Returning from the gateway shows the stored result.

#### 3.20.1 Class Diagram

![Online Settlement Class Diagram](assets/diagrams/cls-fe-20-coverage.png)

*Figure 4.103 Online Settlement Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | SepayPaymentGateway | Creates VietQR transfer details and verifies notifications from Sepay. |
| 02 | GatewayInboundTransactionService | Records gateway events, protects against repeat processing, and preserves the result for audit. |
| 03 | VnPayPaymentGateway | Signs checkout requests, verifies payment notifications, and returns the Customer to the settlement screen. |
| 04 | ContractWorkflowService | Keeps one active unresolved order and releases it when the gateway confirms cancellation or expiry. |

#### 3.20.2 Online Payment Sequence

![Online Payment Sequence](assets/diagrams/seq-fe-20-sepay-vnpay-payment.png)

*Figure 4.104 Online Payment Sequence*

#### 3.20.3 Gateway Amount Does Not Match

![Gateway Amount Does Not Match](assets/diagrams/seq-fe-20-alternate.png)

*Figure 4.105 Gateway Amount Does Not Match*

#### 3.20.4 Customer Payment

![Customer Payment State Model](assets/diagrams/state-service-payment.png)

*Figure 4.106 Customer Payment State Model*

Customer acceptance opens payment for the visit. Gateway verification checks the active order and exact amount before recording payment. Payment and refund history remain traceable.

Related design sections are FE-19, FE-20 and FE-21.

#### 3.20.5 Gateway Switching and Superseded Order Sequence

![Gateway Switching and Superseded Order Sequence](assets/diagrams/seq-fe-20-gateway-switch.png)

*Figure 4.107 Gateway Switching and Superseded Order Sequence*

#### 3.20.6 Design Rules and Test References

An authenticated callback must still match the amount and reference.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-20-01 | Initiate `VNPay` v2.1.0 hosted checkout, verify Return and IPN HMAC signatures, and enforce exact remaining balance after deposit. | Do not settle on browser redirects; reset unpaid orders cleanly; reject the gross total after a confirmed deposit; unlock payout eligibility only after verified settlement. |
| TC-20-02 | Settle an accepted invoice remaining balance via `Sepay VietQR` on Web and Mobile with role masking. | Follow `PUBLISHED -> ACCEPTED -> Payment (remaining balance) -> Payout ELIGIBLE -> PAID`; display exact remaining balance without disturbing contract total and deposit and mask internal finance fields. |
| TC-20-03 | Enforce Sepay incoming webhook API-key verification, idempotency, and amount and account checks. | Reject unauthorized callbacks, reject gross totals once a deposit is confirmed, ignore duplicate replays safely, and reject mismatched amounts or bank accounts. |

**Architectural Trade-Off & Rationale:** Maintaining one active online payment order at a time while automatically superseding stale VietQR or VNPay tokens on gateway switch prevents duplicate settlements and surfaces clear recovery states when manual wire approvals remain open.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Whole-VND Remaining Balance Validation | `SepayWebhookController`, `VnPayWebhookController` | Validates exact remaining balance (`contractTotal - allocatedDeposit`) against gateway callbacks using `ux_gateway_inbound_gateway_external`. |
| Seamless Gateway Switch & Order Cleanup | `POST /report/cancel-unpaid-order`, `ContractWorkflowService` | Switching between unpaid Sepay and VNPay supersedes prior online order codes while guarding pending manual wire confirmations (`MSG49`). |

### 3.21 FE-21 Invoices and Payment Deadlines

Acceptance starts the configurable payment window, which defaults to 15 days. Each invoice captures the agreed fee, allocated contract deposit, and configured commission rate snapshot at issuance. The Customer can download an internal Payment Notice while payment is due and a Payment Receipt once settled.

#### 3.21.1 Class Diagram

![Invoices and Payment Documents Class Diagram](assets/diagrams/cls-fe-21-coverage.png)

*Figure 4.108 Invoices and Payment Documents Class Diagram*

`ServiceInvoice`, `ServicePayment`, `PaymentDueExpiryService`, and `PaymentDocumentService` separate invoice rate snapshots, due-window monitoring, and non-tax A4 PDF generation.

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | InspectionFinanceCalculator and ServiceInvoice | Apply the configured platform commission rate (`commissionRate`) and allocated deposit share, persisting immutable invoice snapshots. |
| 02 | PaymentDueExpiryService | Stamps the payment due deadline upon report acceptance and triggers at most one deduplicated overdue alert. |
| 03 | PaymentDocumentService | Serves non-tax A4 Payment Notices while `PAYMENT_DUE` and Payment Receipts once `PAID` (including paid deposit breakdown). |
| 04 | Customer & Manager Finance Cards | Display contract total, confirmed deposit deduction, localized remaining `Amount to pay` / `Amount due`, and overdue badges. |

#### 3.21.2 Payment Deadline and Document Sequence

![Payment Deadline and Document Sequence](assets/diagrams/seq-fe-21-payment-deadlines.png)

*Figure 4.109 Payment Deadline and Document Sequence*

#### 3.21.3 Issue One Alert After Payment Deadline

![Issue One Alert After Payment Deadline](assets/diagrams/seq-fe-21-alternate.png)

*Figure 4.110 Issue One Alert After Payment Deadline*

#### 3.21.4 Non-Tax Payment Notice vs Paid Receipt PDF Sequence

![Non-Tax Payment Notice vs Paid Receipt PDF Sequence](assets/diagrams/seq-fe-21-notice-vs-receipt.png)

*Figure 4.111 Non-Tax Payment Notice vs Paid Receipt PDF Sequence*

#### 3.21.5 Design Rules and Test References

The due date is fixed when the published report is accepted.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-21-01 | Stamp a 15-day payment deadline on acceptance, issue one overdue reminder, and clear overdue state upon payment. | Set the due date once, emit one deduplicated overdue notice while preserving report access, and clear overdue flags on verified payment. |
| TC-21-02 | Download Payment Notice or Receipt PDFs and verify deposit-adjusted balance totals across Web and Mobile. | Block pre-acceptance and cross-tenant downloads; show Notice (remaining due) and Receipt (contract total, confirmed deposit, final payment) preserving Vietnamese text and localized Web and Mobile balances. |

**Architectural Trade-Off & Rationale:** Freezing whole-VND commission-only snapshots on `service_invoices`, driving single-shot overdue alerts from partial index scans, and gating Notice vs Receipt PDF rendering on `PAYMENT_DUE` / `PAID` states guarantee clean accounting statements.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Commission-Only Invoice Snapshot & Due Scan | `InspectionFinanceCalculator`, `PaymentDueExpiryService` | Captures `platformCommissionRate` (`15%` default) at creation and stamps `payment_due_at = accepted + dueDays` with single overdue alert. |
| Non-Tax A4 Document Role & Gate Check | `PaymentDocumentService`, `GET .../payment-document` | Refuses pre-acceptance (`MSG48`); serves internal Payment Notice while due and Payment Receipt once `PAID` showing deposit deduction. |

### 3.22 FE-22 Inspector Payout

Confirmed final Customer settlement transitions the Inspector payout to `ELIGIBLE`. An assigned Manager records a manual wire transfer or reconciles an outgoing Sepay VietQR payout transfer, decoupled cleanly from report publication.

#### 3.22.1 Class Diagram

![Payouts and Refund Recovery Class Diagram](assets/diagrams/cls-fe-22-coverage.png)

*Figure 4.112 Payouts and Refund Recovery Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | ContractWorkflowService and InspectorPayout | Transition payout to `ELIGIBLE` strictly after verified Customer settlement and block disbursement while Customer payment is pending or a refund hold is active. |
| 02 | OccurrenceFinanceResponse | Surfaces commission-only payout net amounts, refund holds, masked Inspector bank details (hidden from Customers), and receivable balances. |
| 03 | Inspector Payout Workspace | Lets Managers initiate Sepay outgoing VietQR or record manual payout transfers once bank details are complete and eligible. |

#### 3.22.2 Inspector Payout Sequence

![Inspector Payout Sequence](assets/diagrams/seq-fe-22-inspector-payout.png)

*Figure 4.113 Inspector Payout Sequence*

#### 3.22.3 Payout Blocked Until Customer Settlement

![Payout Blocked Until Customer Settlement](assets/diagrams/seq-fe-22-alternate.png)

*Figure 4.114 Payout Blocked Until Customer Settlement*

#### 3.22.4 Inspector Payout

![Inspector Payout State Model](assets/diagrams/state-inspector-payout.png)

*Figure 4.115 Inspector Payout State Model*

Confirmed Customer final settlement establishes payout eligibility (`CUSTOMER_PAYMENT_REQUIRED` blocks disbursement beforehand). Active refund holds govern disbursement safety, while settled payouts remain immutable even if a later refund creates a separate Inspector receivable.

Related design sections are FE-22 and FE-23.

#### 3.22.5 Outgoing Sepay Payout and Bank Gate Sequence

![Outgoing Sepay Payout and Bank Gate Sequence](assets/diagrams/seq-fe-22-sepay-payout.png)

*Figure 4.116 Outgoing Sepay Payout and Bank Gate Sequence*

#### 3.22.6 Design Rules and Test References

Customer checkout and Inspector payout have separate settlement records.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-22-01 | Reconcile an eligible Inspector payout, verify bank details gate, replay the transfer reference, and test a held payout. | Require complete Inspector bank details, record the transfer idempotently with Manager and timestamp, and block duplicate references or held payouts. |
| TC-22-02 | Block payout while Customer payment is outstanding and validate outgoing Sepay payout webhook fields. | Refuse premature payout creation before confirmed Customer payment and reject outgoing payout webhooks with wrong amounts or destination accounts. |

**Architectural Trade-Off & Rationale:** Separating Customer collection (`service_payments`) from Inspector disbursement (`inspector_payouts`) guarantees platform payouts become `ELIGIBLE` strictly after Customer funds settle while enforcing verified receiving VietQR bank profiles.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Strict Customer-Settlement-Before-Payout Gate | `ContractWorkflowService`, `inspector_payouts` | Blocks outgoing Sepay links and manual payout confirmation (`CUSTOMER_PAYMENT_REQUIRED`) until Customer payment verifies `PAID`. |
| Verified Inspector VietQR Destination Check | `UserProfileController`, `uq_inspector_payouts_order_code` | Requires populated Inspector receiving bank details and verifies outgoing transfer amounts against net commission-deducted earnings. |

### 3.23 FE-23 Refunds and Inspector Receivables

A Manager can initiate an offline-transferred refund against a captured payment, reserving the amount and placing a hold on any unpaid payout. Completing the refund requires an external bank reference and a balanced three-bucket commission-only allocation (`Inspector payout reduction + Platform commission adjustment + Platform absorbed amount == Refund amount`). When a refund completes after an Inspector payout is already `PAID`, the payout record stays immutable and a positive `InspectorReceivable` tracks explicit manual recovery.

#### 3.23.1 Class Diagram

![Refunds and Inspector Receivables Class Diagram](assets/diagrams/cls-fe-23-coverage.png)

*Figure 4.117 Refunds and Inspector Receivables Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | ContractWorkflowController and ServiceRefund | Verify remaining refundable balance, initiate payout holds, enforce 3-bucket completion allocation, cancel untransferred refunds, and reconcile legacy rows. |
| 02 | InspectorReceivable and InspectorReceivableRecovery | Record attributable recovery balances created after already-settled payouts under row locking and track manual collection references. |
| 03 | Refunds & Adjustments Dialog | Surfaces contract-backed initiation, 3-bucket completion, and receivable recovery actions to Managers with masked payout summaries to assigned Inspectors. |

#### 3.23.2 Refund and Receivable Sequence

![Refund and Receivable Sequence](assets/diagrams/seq-fe-23-refunds-receivables.png)

*Figure 4.118 Refund and Receivable Sequence*

#### 3.23.3 Refund After Payout Settlement

![Refund After Payout Settlement](assets/diagrams/seq-fe-23-alternate.png)

*Figure 4.119 Refund After Payout Settlement*

#### 3.23.4 Post-Payout Receivable Recovery Sequence

![Post-Payout Receivable Recovery Sequence](assets/diagrams/seq-fe-23-receivable-recovery.png)

*Figure 4.120 Post-Payout Receivable Recovery Sequence*

#### 3.23.5 Design Rules and Test References

The refund and collection trail remains attributable to the original occurrence.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-23-01 | Protect checkout and preserve refund accounting. | Keep an unresolved order from being overwritten. Hold an unpaid payout during refund handling. Preserve an already settled payout and record its recoverable share separately. |
| TC-23-02 | Enforce refund allocation bounds, terminal completed state, and receivable recovery caps. | Reject negative allocations or missing bank references, keep completed refunds terminal, and block receivable recoveries above the outstanding balance. |

**Architectural Trade-Off & Rationale:** Modeling refunds via explicit three-bucket whole-VND allocations (`inspector_payout_reduction + platform_commission_adjustment + platform_absorbed_amount == refund_amount`) preserves immutable paid payout records while tracking post-payout clawbacks via `inspector_receivables`.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Three-Bucket Commission-Only Refund Invariant | `ServiceRefund`, `POST .../refunds/{id}/complete` | Requires globally unique reference (`uq_service_refunds_reference_ci`) and exact whole-VND sum (`payoutReduction + commissionAdj + absorbed == refund`). |
| Immutable Paid Payouts & Concurrent Receivable Lock | `InspectorReceivable`, `InspectorReceivableRecovery` | Completed refunds after `PAID` payout preserve payout immutability, creating positive receivables settled via explicit row-locked recoveries. |

### 3.24 FE-24 Re-inspection and Defect Verification

A follow-up visit refers to the original published report. The assigned Inspector compares each original finding with fresh evidence from the follow-up session. The verdict can be resolved, unresolved, or inconclusive. An expired resolved verdict needs fresh evidence before publication.

#### 3.24.1 Class Diagram

![Re-inspection Class Diagram](assets/diagrams/cls-fe-24-reinspection-verdict.png)

*Figure 4.121 Re-inspection Class Diagram*

**Class Specifications**

| No | Class or Component | Responsibility |
| :---: | :--- | :--- |
| 01 | ReinspectionVerificationService | Checks access and ties each verdict to evidence captured during the assigned follow-up visit. |
| 02 | Web and mobile re-inspection views | Show the original and new evidence together and flag resolved findings that have expired or are near expiry. |

#### 3.24.2 Re-inspection Verification Sequence

![Re-inspection Verification Sequence](assets/diagrams/seq-fe-24-reinspection.png)

*Figure 4.122 Re-inspection Verification Sequence*

#### 3.24.3 Reject Expired Resolved Verdict

![Reject Expired Resolved Verdict](assets/diagrams/seq-fe-24-alternate.png)

*Figure 4.123 Reject Expired Resolved Verdict*

#### 3.24.4 Resolved Verdict Expiry Warning and Linked Follow-Up Sequence

![Resolved Verdict Expiry Warning and Linked Follow-Up Sequence](assets/diagrams/seq-fe-24-expiry-banner-reinspection.png)

*Figure 4.124 Resolved Verdict Expiry Warning and Linked Follow-Up Sequence*

#### 3.24.5 Design Rules and Test References

The comparison remains linked to the original published finding.

These scenarios describe expected behavior. See Report 5 for the execution result and supporting evidence.

| Case | Scenario | Expected behavior |
| --- | --- | --- |
| TC-24-01 | Verify a resolved verdict using current evidence. | Accept fresh evidence from the completed follow-up session. Reject reused source evidence and prevent duplicate open follow-up inspections. |
| TC-24-02 | Check Customer mobile parity for related records. | Show verdict expiry warnings, payment documents, assigned-inspection chat and knowledge references where that Customer is authorized. |
| TC-24-03 | Stamp validity windows only on dated `Resolved` verdicts. | Persist exact expiry timestamps and raise overdue flags upon expiration for dated `Resolved` verdicts while leaving `Unresolved` or durationless verdicts without expiry. |

**Architectural Trade-Off & Rationale:** Linking follow-up inspections back to published defects (`reinspection_defect_verifications`) and validating newly captured evidence prevents stale photo reuse while driving timely 14-day Customer/Inspector/Manager expiry reminders across Web and Mobile.

**Design Invariants & Interface Contracts**

| Design Invariant | Enforcing Component | Persistence & Guard Rule |
| :--- | :--- | :--- |
| Single Active Follow-Up & Fresh Evidence Gate | `ReinspectionVerificationService`, `reinspection_defect_verifications` | Prevents duplicate open re-inspections per source inspection and rejects reused source photos when marking defects `Resolved`. |
| 90-Day Resolved Verdict Expiry Tracking | `ix_reinspection_verif_valid_until`, Web/Mobile parity | Surfaces 14-day pre-expiry notices across Inspector, Manager, and Customer Web/Mobile views and enforces fresh proof upon expiration. |
