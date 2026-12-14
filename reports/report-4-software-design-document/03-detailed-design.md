---
title: "Report 4 - Detailed Design"
document_type: report4-sdd-section
weight: 35
source: "report4-software-design-document.docx"
---

## 3. Detailed Design

The Report 5 Test Report workbook indexes verification by the same feature IDs used in this chapter.

### 3.1 FE-01 Account Access and Verification

#### 3.1.1 Register Accounts and Verify Access

##### 3.1.1.1 Class Diagram

![Account Access Class Diagram](assets/diagrams/cls-fe-01-auth-access.png)

*Figure 4.11 Account Access Class Diagram*

##### 3.1.1.2 Sequence Diagrams

###### 3.1.1.2.1 Customer Registration Sequence

![Customer Registration Sequence](assets/diagrams/seq-fe-01a-customer-registration.png)

*Figure 4.12 Customer Registration Sequence*

###### 3.1.1.2.2 Password and OTP Sign-In Sequence

![Password and OTP Sign-In Sequence](assets/diagrams/seq-fe-01b-signin-otp-oauth.png)

*Figure 4.13 Password and OTP Sign-In Sequence*

###### 3.1.1.2.3 Google OAuth Sign-In Sequence

![Google OAuth Sign-In Sequence](assets/diagrams/seq-fe-01-google-oauth.png)

*Figure 4.14 Google OAuth Sign-In Sequence*

The OAuth state associates the callback with its client type. The browser callback receives an access token and the server sets a refresh cookie. The Customer mobile app receives its session credentials through the app callback and sends its refresh token in the body of a mobile refresh request.

###### 3.1.1.2.4 Password Reset Sequence

![Password Reset Sequence](assets/diagrams/seq-fe-01-password-reset.png)

*Figure 4.15 Password Reset Sequence*

Reset confirmation updates the account's authentication version and revokes active sessions, which requires users to sign in again with the new password.

###### 3.1.1.2.5 Expired Sign-In Challenge Sequence

![Expired Sign-In Challenge](assets/diagrams/seq-fe-01-alternate.png)

*Figure 4.16 Expired Sign-In Challenge Sequence*

###### 3.1.1.2.6 Refresh Token Reuse Detection Sequence

![Refresh Token Reuse Detection Sequence](assets/diagrams/seq-fe-01-refresh-reuse.png)

*Figure 4.17 Refresh Token Reuse Detection Sequence*

###### 3.1.1.2.7 Admin Account Changes and Audit Sequence

![Admin Account Changes and Audit Sequence](assets/diagrams/seq-fe-01-admin-account-audit.png)

*Figure 4.18 Admin Account Changes and Audit Sequence*

Role and status changes revoke the target account’s sessions and record the Admin and action in the audit log. An Admin cannot change their own access or remove the last active Admin’s access. The Audit Logs workspace queries the stored events separately.

##### 3.1.1.3 Class Specifications

BrowserAuthController delegates Customer enrollment to OrganizationRegistrationService. The service normalizes the email and organization code, checks password policy and verifies the registration challenge when the OTP provider is ready. The Web and Mobile forms supply account details. Building registration is a separate action in the owner’s workspace.

AuthService handles sign-in and session renewal. An OtpChallenge proves control of a destination for a particular operation. An AuthSession records the refresh session so token reuse can invalidate access. PlatformUserController routes staff account changes to AdminUserService.

###### 3.1.1.3.a BrowserAuthController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `sendRegistrationOtp(SendRegistrationOtpRequest body, HttpServletRequest request)` | Send a registration challenge to the proposed account contact. |
| 2 | `register(OrganizationRegistrationRequest body, HttpServletRequest request)` | Submit the verified Customer and organization details for enrollment. |
| 3 | `confirmPasswordReset(ConfirmPasswordResetRequest body, HttpServletRequest request)` | Apply the new password after verification of the reset challenge. |
| 4 | `refresh(String refreshToken, HttpServletRequest request)` | Renew browser access with the refresh cookie. |

###### 3.1.1.3.b OAuth2Controller

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `authorizeGoogle(String clientTypeParam, HttpServletResponse response)` | Start Google sign-in and bind the request to its client type. |
| 2 | `callbackGoogle(String code, String state, String error, HttpServletRequest request, HttpServletResponse response)` | Process the provider response and route the result to the initiating client. |

###### 3.1.1.3.c AuthService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `login(String email, String password, ClientType clientType, String ipAddress, String userAgent, String correlationId)` | Check credentials and determine whether the account needs an OTP. |
| 2 | `verifyLoginOtp(String challengeToken, String code, ClientType clientType, String ipAddress, String userAgent, String correlationId)` | Validate the challenge and issue the session credentials. |

###### 3.1.1.3.d PlatformUserController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `updateRoles(Jwt jwt, UUID userId, UpdateRolesRequest body, HttpServletRequest request)` | Submit the Admin’s role selection for the target account. |

### 3.2 FE-02 Inspector Application and Qualification

#### 3.2.1 Review Inspector Applications and Credentials

##### 3.2.1.1 Class Diagram

![Inspector Qualification Class Diagram](assets/diagrams/cls-fe-02-inspector-onboarding.png)

*Figure 4.19 Inspector Qualification Class Diagram*

##### 3.2.1.2 Sequence Diagrams

###### 3.2.1.2.1 Inspector Documents and Approval Sequence

![Inspector Documents and Approval Sequence](assets/diagrams/seq-fe-02-inspector-onboarding.png)

*Figure 4.20 Inspector Documents and Approval Sequence*

The application references a pilot licence scan and both citizen ID scans. The signed partner contract is required before the Manager can approve the application and provision the Inspector account.

###### 3.2.1.2.2 Application Rejected at Review Sequence

![Application Rejected at Review](assets/diagrams/seq-fe-02-alternate.png)

*Figure 4.21 Application Rejected at Review Sequence*

###### 3.2.1.2.3 Partner Contract Record and Licence Expiry Sweep Sequence

![Partner Contract Record and Licence Expiry Sweep Sequence](assets/diagrams/seq-fe-02-partner-contract-expiry.png)

*Figure 4.22 Partner Contract Record and Licence Expiry Sweep Sequence*

Dispatch evaluates the Inspector's qualification for the visit date. The expiry monitor alerts the parties responsible for keeping the credential current.

##### 3.2.1.3 Class Specifications

InspectorApplicationController accepts a partner application and its document references. InspectorApplicationService associates the licence and identity scans with the pending application. Reviewers retrieve these files through the application, which keeps access tied to the review decision.

The Manager attaches the signed contract before approval. Provisioning links the resulting account to an InspectorProfile. PilotLicenseClassController maintains licence classes, while PilotLicenseExpiryCheckService evaluates dated credentials independently of the original approval decision.

###### 3.2.1.3.a InspectorApplicationController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `uploadLicenseScan(MultipartFile file)` | Store a licence scan for inclusion in the partner application. |
| 2 | `submit(InspectorApplicationSubmissionRequest request, HttpServletRequest servletRequest)` | Submit the application with its supporting document references. |
| 3 | `uploadSignedContract(Jwt jwt, UUID id, MultipartFile file)` | Attach the signed partner agreement to the application. |

###### 3.2.1.3.b InspectorApplicationService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `approve(UUID id, UUID managerId, String ip, String userAgent, String correlationId)` | Record the reviewer’s approval and establish the Inspector’s profile. |
| 2 | `reject(UUID id, UUID managerId, String reason, String ip, String userAgent, String correlationId)` | Record why the reviewer declined the application. |

### 3.3 FE-03 Drone Registration and Fleet

#### 3.3.1 Register Aircraft and Check Serviceability

##### 3.3.1.1 Class Diagram

![Drone Fleet Class Diagram](assets/diagrams/cls-fe-03-drone-fleet.png)

*Figure 4.23 Drone Fleet Class Diagram*

##### 3.3.1.2 Sequence Diagrams

###### 3.3.1.2.1 Drone Registration Sequence

![Drone Registration Sequence](assets/diagrams/seq-fe-03-drone-registration.png)

*Figure 4.24 Drone Registration Sequence*

###### 3.3.1.2.2 Drone Registration Document Extraction Sequence

![Drone Registration Document Extraction Sequence](assets/diagrams/seq-fe-03-drone-spec-extraction.png)

*Figure 4.25 Drone Registration Document Extraction Sequence*

The registration form can suggest values extracted from a document. The Inspector reviews and can edit the suggestions before submitting the separate registration application. Eligibility follows the approved application and fleet rules.

###### 3.3.1.2.3 Drone Unavailable at Dispatch Sequence

![Drone Unavailable at Dispatch](assets/diagrams/seq-fe-03-alternate.png)

*Figure 4.26 Drone Unavailable at Dispatch Sequence*

###### 3.3.1.2.4 Drone Serviceability and Renewal Sequence

![Drone Serviceability and Renewal Sequence](assets/diagrams/seq-fe-03-renewal-reactivation.png)

*Figure 4.27 Drone Serviceability and Renewal Sequence*

Dispatch checks drone registration, Inspector ownership, serviceability, and availability for the scheduled visit.

##### 3.3.1.3 Class Specifications

DroneEvidenceUploadService returns a storage key for each uploaded document. DroneRegistrationApplicationController passes these keys to DroneRegistrationApplicationService with the aircraft details. Approval creates the drone record. The owning Inspector can then update its serviceability through the registration controller. Each dispatch uses the resulting drone record and its relationship to the proposed Inspector.

DroneDocumentConfigController defines the requested document types. DroneSpecExtractionService supplies suggested specifications from uploaded material. The Inspector confirms those values, while the review decision and the aircraft’s serviceability remain separate inputs to eligibility.

###### 3.3.1.3.a DroneRegistrationApplicationController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `uploadEvidence(Jwt jwt, String type, MultipartFile file)` | Store a supporting file and return its registration evidence reference. |
| 2 | `submit(Jwt jwt, SubmitDroneRegistrationApplicationRequest body, HttpServletRequest request)` | Submit aircraft details and document references for review. |
| 3 | `approve(Jwt jwt, UUID applicationId, HttpServletRequest request)` | Request approval of the selected registration. |
| 4 | `reject(Jwt jwt, UUID applicationId, ReviewDroneRegistrationApplicationRequest body, HttpServletRequest request)` | Send the reviewer’s rejection reason for the application. |

###### 3.3.1.3.b DroneController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `updateRegistration(Jwt jwt, UUID droneId, UpdateDroneRegistrationRequest request)` | Record current registration details for an existing aircraft. |
| 2 | `updateServiceability(Jwt jwt, UUID droneId, UpdateDroneServiceabilityRequest request)` | Record whether the aircraft is available for field work. |

###### 3.3.1.3.c Drone

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `isEligibleForAssignment(Instant at)` | Check aircraft eligibility for the planned assignment. |

### 3.4 FE-04 Building Location and Airspace Screening

#### 3.4.1 Screen Building Locations and Footprints

##### 3.4.1.1 Class Diagram

![Airspace Screening and Advisories Class Diagram](assets/diagrams/cls-fe-04-coverage.png)

*Figure 4.28 Airspace Screening and Advisories Class Diagram*

##### 3.4.1.2 Sequence Diagrams

###### 3.4.1.2.1 Airspace Screening Sequence

![Airspace Screening Sequence](assets/diagrams/seq-fe-04-airspace-screening.png)

*Figure 4.29 Airspace Screening Sequence*

###### 3.4.1.2.2 Building Footprint Overlap Screening Sequence

![Building Footprint Overlap Screening Sequence](assets/diagrams/seq-fe-04-footprint-overlap.png)

*Figure 4.30 Building Footprint Overlap Screening Sequence*

##### 3.4.1.3 Class Specifications

AirspaceController receives a location for screening. AirspaceAdvisoryService evaluates that point against the applicable zones. CustomerAirspacePolicyAdapter makes the classification available across module boundaries so callers can apply their own operation-specific rules.

AssetService handles the building record and footprint. A building location and a proposed footprint answer different questions. The point determines the advisory, while the footprint check identifies spatial conflicts with existing buildings.

###### 3.4.1.3.a AirspaceController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `listZones()` | Supply the zone data for the map. |
| 2 | `evaluate(EvaluateAirspaceRequest request)` | Submit a proposed location for airspace screening. |

###### 3.4.1.3.b AirspaceAdvisoryService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `evaluate(BigDecimal latitude, BigDecimal longitude)` | Classify the location against the applicable airspace zones. |
| 2 | `estimateFootprintRadiusMeters(BigDecimal footprintAreaSquareMeters)` | Estimate the screening radius from the building footprint. |
| 3 | `findFootprintNoFlyOverlap(BigDecimal latitude, BigDecimal longitude, BigDecimal footprintAreaSquareMeters)` | Identify any no-fly zone that overlaps the building footprint. |

### 3.5 FE-05 Financial History

#### 3.5.1 Retrieve Financial History by Role

##### 3.5.1.1 Class Diagram

![Financial History Class Diagram](assets/diagrams/cls-fe-05-coverage.png)

*Figure 4.31 Financial History Class Diagram*

##### 3.5.1.2 Sequence Diagrams

###### 3.5.1.2.1 Financial History Sequence

![Financial History Sequence](assets/diagrams/seq-fe-05-financial-ledger.png)

*Figure 4.32 Financial History Sequence*

###### 3.5.1.2.2 Financial Ledger Outside Owner Scope Sequence

![Financial Ledger Outside Owner Scope](assets/diagrams/seq-fe-05-alternate.png)

*Figure 4.33 Financial Ledger Outside Owner Scope Sequence*

###### 3.5.1.2.3 Manager Revenue Filter and Customer Masking Sequence

![Manager Revenue Filter and Customer Masking Sequence](assets/diagrams/seq-fe-05-revenue-filter-mask.png)

*Figure 4.34 Manager Revenue Filter and Customer Masking Sequence*

Ledger amounts use the deposit agreed on the contract and the resulting balance. The Customer view limits records to the owning account and masks internal commission and payout values.

##### 3.5.1.3 Class Specifications

ContractWorkflowController exposes financial history through ContractWorkflowService. The service combines visit-level payment and payout information in OccurrenceFinanceResponse. This keeps commercial history aligned with the scheduled occurrence even when a request spans several dates.

ServicePayment tracks the Customer’s obligation and InspectorPayout tracks the partner’s entitlement. Separating these records lets the Manager reconcile the two sides and keeps internal rates outside the Customer projection.

###### 3.5.1.3.a ContractWorkflowController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `customerFinanceHistory(Jwt jwt, int page, int size, String status, String kind, String method, String search, LocalDate from, LocalDate to)` | Request the signed-in Customer’s payment history. |
| 2 | `inspectorFinanceHistory(Jwt jwt, int page, int size, String status, String kind, String method, String search, LocalDate from, LocalDate to)` | Request the signed-in Inspector’s settlement history. |
| 3 | `managerFinanceHistory(Jwt jwt, int page, int size, String scope, String status, String kind, String method, String search, LocalDate from, LocalDate to)` | Apply the Manager’s filters to the financial history request. |

###### 3.5.1.3.b ContractWorkflowService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `customerFinanceHistory(UUID actorId, int page, int size, String status, String kind, String method, String search, LocalDate from, LocalDate to)` | Select the Customer’s own financial records. |
| 2 | `inspectorFinanceHistory(UUID actorId, int page, int size, String status, String kind, String method, String search, LocalDate from, LocalDate to)` | Retrieve earnings for the Inspector’s assigned visits. |
| 3 | `managerFinanceHistory(UUID actorId, int page, int size, String scope, String statusFilter, String kindFilter, String methodFilter, String searchFilter, LocalDate from, LocalDate to)` | Assemble the authorized revenue and settlement entries. |
| 4 | `getOccurrenceFinance(UUID actorId, UUID requestId, UUID occurrenceId)` | Retrieve the financial breakdown for one visit after checking access. |

### 3.6 FE-06 Buildings and Reference Documents

#### 3.6.1 Maintain Buildings, Checkpoints and Documents

##### 3.6.1.1 Class Diagram

![Buildings and Documents Class Diagram](assets/diagrams/cls-fe-06-coverage.png)

*Figure 4.35 Buildings and Documents Class Diagram*

##### 3.6.1.2 Sequence Diagrams

###### 3.6.1.2.1 Building and Document Registration Sequence

![Building and Document Registration Sequence](assets/diagrams/seq-fe-06-building-asset-docs.png)

*Figure 4.36 Building and Document Registration Sequence*

Building checkpoints seed new requests. Dispatched inspections retain their own checkpoint snapshot.

###### 3.6.1.2.2 Checkpoint Changes After Inspection Use Sequence

![Checkpoint Changes After Inspection Use](assets/diagrams/seq-fe-06-alternate.png)

*Figure 4.37 Checkpoint Changes After Inspection Use Sequence*

###### 3.6.1.2.3 Document Checksum Deduplication and Download Sequence

![Document Checksum Deduplication and Download Sequence](assets/diagrams/seq-fe-06-doc-dedup-stream.png)

*Figure 4.38 Document Checksum Deduplication and Download Sequence*

###### 3.6.1.2.4 Building Retirement Sequence

![Building Retirement Sequence](assets/diagrams/seq-fe-06-building-retirement.png)

*Figure 4.39 Building Retirement Sequence*

The Customer can retire an owned building from the web or mobile app. The record retains its inspection history, and FE-08 accepts only buildings that are eligible for new requests.

##### 3.6.1.3 Class Specifications

AssetController delegates building changes to AssetService. Each Asset carries an owner and a category. AssetCatalogService defines the selectable checkpoints, suggested rates and default media requirements. A quotation records the terms agreed for the selected buildings.

AssetDocumentService handles uploaded references independently of the building description. A checksum can identify repeated content, while the owning building determines whether a caller may open the associated document.

###### 3.6.1.3.a AssetController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `create(Jwt jwt, CreateAssetRequest request)` | Submit a building for registration under the Customer’s account. |
| 2 | `updateInspectionItems(Jwt jwt, UUID assetId, UpdateAssetInspectionItemsRequest request)` | Submit the checkpoint selection for a building. |
| 3 | `retire(Jwt jwt, UUID assetId)` | Request retirement of the selected building. |

###### 3.6.1.3.b AssetService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `create(UUID actorId, CreateAssetRequest request)` | Validate building details and location before saving the owner’s record. |
| 2 | `updateInspectionItems(UUID actorId, UUID assetId, List<String> requestedItems)` | Apply the rules for changing checkpoints already referenced by inspections. |
| 3 | `retire(UUID actorId, UUID assetId)` | Check the building’s commitments before marking it retired. |

###### 3.6.1.3.c AssetDocumentService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `upload(UUID actorId, UUID assetId, MultipartFile file, String documentType, LocalDate documentDate, boolean primaryImage)` | Check file content for duplication and store the document reference. |
| 2 | `open(UUID actorId, UUID assetId, UUID documentId)` | Check access and open the requested building document for download. |

### 3.7 FE-07 Restricted Airspace Advisory

#### 3.7.1 Evaluate Restricted Zones for a Building

##### 3.7.1.1 Class Diagram

![Restricted Airspace Advisory Class Diagram](assets/diagrams/cls-fe-07-coverage.png)

*Figure 4.40 Restricted Airspace Advisory Class Diagram*

##### 3.7.1.2 Sequence Diagrams

###### 3.7.1.2.1 Restricted Airspace Advisory Sequence

![Restricted Airspace Advisory Sequence](assets/diagrams/seq-fe-07-restricted-advisory.png)

*Figure 4.41 Restricted Airspace Advisory Sequence*

###### 3.7.1.2.2 Restricted Zone Advisory Handoff Sequence

![Restricted Zone Advisory Handoff Sequence](assets/diagrams/seq-fe-07-restricted-altitude-handoff.png)

*Figure 4.42 Restricted Zone Advisory Handoff Sequence*

The inspection workspace carries forward the building airspace advisory. The permit workflow in FE-13 checks the assigned drone, validity window, and submitted document.

##### 3.7.1.3 Class Specifications

AirspaceAdvisoryService supplies the zone classification and available altitude information. CustomerAirspacePolicyAdapter provides that evaluation to callers that need a decision about a proposed building. Restricted locations carry an advisory into planning.

The classification describes the site. FlightPermitPolicy evaluates the evidence for a specific inspection and aircraft. Keeping these decisions separate prevents a map selection from granting permission for a scheduled visit.

###### 3.7.1.3.a CustomerAirspacePolicyAdapter

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `evaluateCustomerOnboarding(BigDecimal latitude, BigDecimal longitude)` | Translate the screening result into a building registration decision. |
| 2 | `evaluateZone(BigDecimal latitude, BigDecimal longitude)` | Provide the zone assessment to the calling module. |

###### 3.7.1.3.b AirspaceAdvisoryService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `evaluate(BigDecimal latitude, BigDecimal longitude)` | Return the classification and available altitude guidance for the location. |
| 2 | `findFootprintNoFlyOverlap(BigDecimal latitude, BigDecimal longitude, BigDecimal footprintAreaSquareMeters)` | Check the surrounding footprint as well as the chosen map point. |

### 3.8 FE-08 Service Requests, Inspection Checkpoints and Quotations

#### 3.8.1 Prepare and Accept an Inspection Quotation

##### 3.8.1.1 Class Diagram

![Service Requests and Checkpoints Class Diagram](assets/diagrams/cls-fe-08-coverage.png)

*Figure 4.43 Service Requests and Checkpoints Class Diagram*

##### 3.8.1.2 Sequence Diagrams

###### 3.8.1.2.1 Request and Quotation Sequence

![Request and Quotation Sequence](assets/diagrams/seq-fe-08-service-request-quote.png)

*Figure 4.44 Request and Quotation Sequence*

###### 3.8.1.2.2 Quotation Changes Before Acceptance Sequence

![Quotation Changes Before Acceptance](assets/diagrams/seq-fe-08-alternate.png)

*Figure 4.45 Quotation Changes Before Acceptance Sequence*

###### 3.8.1.2.3 Per-Request Checkpoints and Quotation Lock Sequence

![Per-Request Checkpoints and Quotation Lock Sequence](assets/diagrams/seq-fe-08-checkpoints-quote.png)

*Figure 4.46 Per-Request Checkpoints and Quotation Lock Sequence*

The backend serializes Manager claims. The accepted quotation freezes the commercial terms. Dispatch copies the request's checkpoints into the inspection.

###### 3.8.1.2.4 Admin Assignment of Request Manager Sequence

![Admin Assignment of Request Manager Sequence](assets/diagrams/seq-fe-08-admin-manager-assignment.png)

*Figure 4.47 Admin Assignment of Request Manager Sequence*

The Manager claim path assigns an available request under a lock. The Admin assignment path changes or clears ownership and records the assignment decision. The current Manager owns the subsequent quotation and contract actions.

##### 3.8.1.3 Class Specifications

ContractWorkflowService manages the ServiceRequest and its current ServiceRequestQuote. The Manager prepares separate lines for each building and checkpoint. Each line records its price and minimum photo and video counts. The accepted quote references the same request through a composite foreign key.

The Manager can revise the quotation until acceptance fixes the commercial snapshot. ServiceRequestOccurrence identifies each scheduled visit. The resulting Inspection receives its own media requirements, preserving the agreed counts when catalog defaults change.

###### 3.8.1.3.a ContractWorkflowController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `create(Jwt jwt, CreateServiceRequest request)` | Submit the Customer’s buildings and requested inspection scope. |
| 2 | `claimRequest(Jwt jwt, UUID requestId)` | Request responsibility for an unclaimed service request. |
| 3 | `issueQuote(Jwt jwt, UUID requestId, IssueServiceQuoteRequest request)` | Send the Manager’s priced checkpoint lines for quotation. |
| 4 | `acceptQuote(Jwt jwt, UUID requestId, AcceptServiceQuoteRequest request)` | Submit the Customer’s acceptance of the selected quotation. |

###### 3.8.1.3.b ContractWorkflowService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `claimRequest(UUID actorId, UUID requestId)` | Check that the request can be claimed and record its Manager. |
| 2 | `reassignRequest(UUID actorId, UUID requestId, UUID newManagerId)` | Transfer responsibility for the request to the designated Manager. |
| 3 | `acceptQuote(UUID actorId, UUID requestId, AcceptServiceQuoteRequest input)` | Validate the current quotation and fix the agreed inspection scope. |

### 3.9 FE-09 Signed Contracts and Dispatch

#### 3.9.1 Sign the Contract and Assign Scheduled Visits

##### 3.9.1.1 Class Diagram

![Contracts and Dispatch Class Diagram](assets/diagrams/cls-fe-09-contract-dispatch.png)

*Figure 4.48 Contracts and Dispatch Class Diagram*

##### 3.9.1.2 Sequence Diagrams

###### 3.9.1.2.1 Contract Signing and Dispatch Sequence

![Contract Signing and Dispatch Sequence](assets/diagrams/seq-fe-09-quote-accept-dispatch.png)

*Figure 4.49 Contract Signing and Dispatch Sequence*

The signed agreement and confirmed deposit gate assignment. When the Manager dispatches remaining visits together, the web portal calls the per-visit assignment operation and reports how many visits were assigned or failed.

###### 3.9.1.2.2 Cancel a Visit After Inspector Withdrawal Sequence

![Cancel a Visit After Inspector Withdrawal](assets/diagrams/seq-fe-09-alternate.png)

*Figure 4.50 Cancel a Visit After Inspector Withdrawal Sequence*

###### 3.9.1.2.3 Contract Deposit Settlement and PDF Receipt Sequence

![Contract Deposit Settlement and PDF Receipt Sequence](assets/diagrams/seq-fe-09-deposit-checkout.png)

*Figure 4.51 Contract Deposit Settlement and PDF Receipt Sequence*

###### 3.9.1.2.4 Signed Contract Replacement Sequence

![Signed Contract Replacement Sequence](assets/diagrams/seq-fe-09-contract-replacement.png)

*Figure 4.52 Signed Contract Replacement Sequence*

An assigned Manager can replace the stored agreement after quote acceptance while dispatch remains unopened. A linked or assigned occurrence locks replacement. Contract deposit settlement continues to gate dispatch.

###### 3.9.1.2.5 Contract Draft Generation Sequence

![Contract Draft Generation Sequence](assets/diagrams/seq-fe-09-contract-draft.png)

*Figure 4.53 Contract Draft Generation Sequence*

The request must be accepted or signed. An assigned occurrence or a linked inspection locks editing. The expected draft ID detects a competing edit. The Manager must reload a stale draft before saving. If the database transaction rolls back, the service schedules cleanup of the new object.

##### 3.9.1.3 Class Specifications

ContractDocumentController delegates template and draft operations to ContractTemplateService. The Admin activates a template version for a contract type. Generating or uploading a draft records a request-specific version together with its source template, creator and private object reference.

ContractWorkflowService checks the signed document and deposit before assignment. Mf2InspectionAssignmentAdapter connects a commercial occurrence to the inspection module. The link gives the Manager a specific visit to recover if one assignment fails within a multi-visit order.

###### 3.9.1.3.a ContractWorkflowController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `uploadSignedContract(Jwt jwt, UUID requestId, MultipartFile file)` | Receive the signed contract file for a request. |
| 2 | `evaluatePartnerCandidates(Jwt jwt, UUID requestId, EvaluatePartnerCandidatesRequest request)` | Request a suitability assessment for prospective Inspectors. |
| 3 | `assignOccurrence(Jwt jwt, UUID requestId, UUID occurrenceId, AssignOccurrenceRequest request)` | Submit a partner assignment for a scheduled visit. |

###### 3.9.1.3.b ContractWorkflowService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `uploadSignedContract(UUID actorId, UUID requestId, MultipartFile file)` | Check the request stage and record the signed document reference. |
| 2 | `assignOccurrence(UUID actorId, UUID requestId, UUID occurrenceId, AssignOccurrenceRequest input)` | Check assignment eligibility and link the scheduled visit to its inspection. |

###### 3.9.1.3.c InspectionController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `reschedule(Jwt jwt, UUID inspectionId, RescheduleInspectionRequest request)` | Request a revised time window for the inspection. |
| 2 | `reassign(Jwt jwt, UUID inspectionId, ReassignInspectionRequest request)` | Submit the replacement Inspector for an existing assignment. |
| 3 | `cancel(Jwt jwt, UUID inspectionId, CancelInspectionRequest request)` | Request cancellation of the inspection with its reason. |

### 3.10 FE-10 Three-Channel Messaging (Order, Partner, and Inspection Chat)

#### 3.10.1 Exchange Messages and Retrieve Attachments

##### 3.10.1.1 Class Diagram

![Scoped Conversations Class Diagram](assets/diagrams/cls-fe-10-coverage.png)

*Figure 4.54 Scoped Conversations Class Diagram*

##### 3.10.1.2 Sequence Diagrams

###### 3.10.1.2.1 Messaging Channels and Scope Sequence

![Messaging Channels and Scope Sequence](assets/diagrams/seq-fe-10-dual-channel-messaging.png)

*Figure 4.55 Messaging Channels and Scope Sequence*

###### 3.10.1.2.2 Attachment Request Outside Conversation Scope Sequence

![Attachment Request Outside Conversation Scope](assets/diagrams/seq-fe-10-alternate.png)

*Figure 4.56 Attachment Request Outside Conversation Scope Sequence*

###### 3.10.1.2.3 Private Partner Chat and Attachment Sequence

![Private Partner Chat and Attachment Sequence](assets/diagrams/seq-fe-10-partner-chat.png)

*Figure 4.57 Private Partner Chat and Attachment Sequence*

Order Chat, Partner Chat, and inspection conversations each apply their own participant scope to messages and attachments.

##### 3.10.1.3 Class Specifications

ContractWorkflowService handles the Customer and Manager order conversation. ServiceRequestPartnerChatService scopes the partner thread to a request and Inspector. InspectionChatService handles the conversation attached to field execution.

ChatAttachmentValidator checks file submissions. Opening a message attachment requires access to its conversation, so knowing the file reference alone does not grant access to another participant’s files.

###### 3.10.1.3.a ContractWorkflowController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `postMessage(Jwt jwt, UUID requestId, String body, List<MultipartFile> files)` | Submit a message in the Customer and Manager conversation. |
| 2 | `downloadMessageAttachment(Jwt jwt, UUID requestId, UUID messageId, UUID attachmentId)` | Request a file from the order conversation. |

###### 3.10.1.3.b ContractWorkflowService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `postMessage(UUID actorId, UUID requestId, String body, List<MultipartFile> files)` | Check participation and save the message against the service request. |
| 2 | `openMessageAttachment(UUID actorId, UUID requestId, UUID messageId, UUID attachmentId)` | Check the requester’s access to the order and attached file. |

###### 3.10.1.3.c ServiceRequestPartnerChatController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `postMessage(Jwt jwt, UUID requestId, UUID inspectorId, String body, List<MultipartFile> files)` | Send a message to the selected private partner thread. |

###### 3.10.1.3.d ServiceRequestPartnerChatService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `openMessageAttachment(UUID actorId, UUID requestId, UUID inspectorId, UUID messageId, UUID attachmentId)` | Restrict attachment access to participants in that partner thread. |

###### 3.10.1.3.e InspectionChatController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `postMessage(Jwt jwt, UUID inspectionId, String body, List<MultipartFile> files)` | Submit a message in the assigned inspection conversation. |

###### 3.10.1.3.f InspectionChatService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `openMessageAttachment(UUID actorId, UUID inspectionId, UUID messageId, UUID attachmentId)` | Verify access to the inspection thread before opening its attachment. |

### 3.11 FE-11 Assignment Expiry

#### 3.11.1 Respond to an Inspection Assignment

##### 3.11.1.1 Class Diagram

![Assignment Eligibility and Permits Class Diagram](assets/diagrams/cls-fe-11-coverage.png)

*Figure 4.58 Assignment Eligibility and Permits Class Diagram*

##### 3.11.1.2 Sequence Diagrams

###### 3.11.1.2.1 Assignment Expiry Sequence

![Assignment Expiry Sequence](assets/diagrams/seq-fe-11-assignment-timeout.png)

*Figure 4.59 Assignment Expiry Sequence*

###### 3.11.1.2.2 Pre-Field Withdrawal and Crew Reassignment Sequence

![Pre-Field Withdrawal and Crew Reassignment Sequence](assets/diagrams/seq-fe-11-decline-reassign.png)

*Figure 4.60 Pre-Field Withdrawal and Crew Reassignment Sequence*

An Inspector can withdraw an accepted assignment before field work starts. The Manager can then reassign or cancel the visit.

###### 3.11.1.2.3 Inspector Escalation Through Partner Chat Sequence

![Inspector Escalation Through Partner Chat Sequence](assets/diagrams/seq-fe-11-need-help.png)

*Figure 4.61 Inspector Escalation Through Partner Chat Sequence*

The Inspector can send a structured Need help? message from the inspection workspace. The message reaches the Manager through the scoped Partner Chat thread. Crew changes still go through the Manager dispatch workflow. The assignment response deadline comes from Operations Settings.

###### 3.11.1.2.4 Site Weather Assessment Sequence

![Site Weather Assessment Sequence](assets/diagrams/seq-fe-11-weather.png)

*Figure 4.62 Site Weather Assessment Sequence*

The illustrated caller is the assigned Inspector. The owning Customer and authorized staff can also request the assessment. Missing coordinates and unavailable live observations produce an unavailable result. The service considers wind, gusts, precipitation, visibility and temperature when observations are available.

##### 3.11.1.3 Class Specifications

InspectionCreationService creates the assigned inspection and tracks the Inspector’s response. PlatformOperationsSettingsService supplies the response window. InspectionAssignmentTimeoutMonitor identifies expired offers, allowing the Manager to recover the visit.

InspectionWeatherController requests an assessment from WeatherSuitabilityService. OpenMeteoWeatherAdapter retrieves forecast data. The assessment helps plan a visit. Assignment eligibility and the field-session start checks remain independent decisions.

###### 3.11.1.3.a InspectionController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `accept(Jwt jwt, UUID inspectionId)` | Submit the assigned Inspector’s acceptance. |
| 2 | `decline(Jwt jwt, UUID inspectionId, DeclineInspectionRequest request)` | Submit the Inspector’s decision to decline or withdraw. |

###### 3.11.1.3.b InspectionCreationService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `acceptAssignment(UUID actorId, UUID inspectionId)` | Check assignment ownership and the response window before acceptance. |
| 2 | `decline(UUID actorId, UUID inspectionId, String reason)` | Check the inspection stage and record the Inspector’s reason. |

###### 3.11.1.3.c PlatformOperationsSettingsService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `getAssignmentAcceptanceTimeoutHours()` | Supply the configured number of hours allowed for an assignment response. |

### 3.12 FE-12 Notifications

#### 3.12.1 Deliver and Acknowledge Notifications

##### 3.12.1.1 Class Diagram

![Lifecycle Notifications Class Diagram](assets/diagrams/cls-fe-12-coverage.png)

*Figure 4.63 Lifecycle Notifications Class Diagram*

##### 3.12.1.2 Sequence Diagrams

###### 3.12.1.2.1 Notification Delivery Sequence

![Notification Delivery Sequence](assets/diagrams/seq-fe-12-notifications.png)

*Figure 4.64 Notification Delivery Sequence*

PaymentOverdueNotificationListener builds a separate key for each occurrence and recipient. NotificationRepository flushes the alert so the unique constraint on the deduplication key can reject a repeated delivery. The existing alert retains its read state. Opening the link still requires access to the target inspection.

###### 3.12.1.2.2 Notification Event Delivered Again Sequence

![Notification Event Delivered Again](assets/diagrams/seq-fe-12-alternate.png)

*Figure 4.65 Notification Event Delivered Again Sequence*

###### 3.12.1.2.3 Notification Deep-Link Scope Verification Sequence

![Notification Deep-Link Scope Verification Sequence](assets/diagrams/seq-fe-12-deeplink-auth.png)

*Figure 4.66 Notification Deep-Link Scope Verification Sequence*

###### 3.12.1.2.4 Inspection WebSocket Update Sequence

![Inspection WebSocket Update Sequence](assets/diagrams/seq-fe-12-inspection-realtime.png)

*Figure 4.67 Inspection WebSocket Update Sequence*

The web workspace uses a short-lived, single-use WebSocket ticket. The backend checks the caller before accepting an inspection subscription or Manager feed subscription. Incoming events cause the web client to reload affected inspection, request, finance, and notification data through the usual endpoints. The notification list uses its own API.

##### 3.12.1.3 Class Specifications

InspectionNotificationListener handles inspection events and delegates recipient selection to InspectionNotificationService. NotificationService stores each recipient’s notification. A stable event identity allows a listener to handle a repeated delivery safely.

RealtimeController supports live updates. A subscription identifies the authorized feed, while record retrieval applies the latest access decision. A notification link can therefore remain in a user’s history after their assignment ends.

###### 3.12.1.3.a NotificationController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `list(Jwt jwt, int page, int pageSize, boolean unreadOnly, String category)` | Request notifications for the current recipient. |
| 2 | `unreadCount(Jwt jwt)` | Request the recipient’s unread total. |
| 3 | `markRead(Jwt jwt, UUID id)` | Acknowledge a single notification. |
| 4 | `markAllRead(Jwt jwt)` | Acknowledge the current recipient’s unread notifications. |

###### 3.12.1.3.b InspectionNotificationListener

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `onInspectionAssigned(InspectionAssignedEvent event)` | Handle the event that assigns an Inspector to a visit. |
| 2 | `onReportPublished(ReportPublishedEvent event)` | Handle publication of an inspection report. |

###### 3.12.1.3.c NotificationService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `list(UUID userId, int page, int pageSize, boolean unreadOnly, String categoryFilter)` | Retrieve the recipient’s notification history. |
| 2 | `markRead(UUID userId, UUID notificationId)` | Check ownership before recording the read state. |

### 3.13 FE-13 Flight Permits

#### 3.13.1 Submit and Validate a Flight Permit

##### 3.13.1.1 Class Diagram

![Flight Permits and Attestation Class Diagram](assets/diagrams/cls-fe-13-coverage.png)

*Figure 4.68 Flight Permits and Attestation Class Diagram*

##### 3.13.1.2 Sequence Diagrams

###### 3.13.1.2.1 Self-Attested Flight Permit Sequence

![Self-Attested Flight Permit Sequence](assets/diagrams/seq-fe-13-flight-permit-gate.png)

*Figure 4.69 Self-Attested Flight Permit Sequence*

###### 3.13.1.2.2 Schedule or Drone Change Permit Reset Sequence

![Schedule or Drone Change Permit Reset Sequence](assets/diagrams/seq-fe-13-reschedule-reset.png)

*Figure 4.70 Schedule or Drone Change Permit Reset Sequence*

A self-attested permit applies to the assigned drone and its validity window. The backend validates the permit file, the dates, and the serial number. If maximum altitude is supplied, it must be between 1 and 2,000 metres. A drone change or reschedule outside the covered window requires a replacement before field work.

##### 3.13.1.3 Class Specifications

InspectionFlightPermit binds a submitted document to an aircraft and validity period. FlightPermitPolicy checks the submitted information against the planned visit. InspectionCreationService coordinates changes to the inspection and its permit record.

FlightPermitExtractionService supplies suggested values for review. The Inspector attests to the document. The backend evaluates whether the current aircraft and visit window still match the recorded evidence before field execution.

###### 3.13.1.3.a InspectionController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `uploadFlightPermit(Jwt jwt, UUID inspectionId, MultipartFile file, String permitNumber, String issuingAuthority, Instant validFrom, Instant validTo, String droneSerial, Integer maxAltitudeM)` | Receive the Inspector’s document, dates and aircraft identifiers. |
| 2 | `flightPermitContent(Jwt jwt, UUID inspectionId)` | Request the stored permit document for an authorized viewer. |

###### 3.13.1.3.b InspectionCreationService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `uploadFlightPermit(UUID actorId, UUID inspectionId, String fileKey, String fileName, byte[] content, String contentType, String permitNumber, String issuingAuthority, Instant validFrom, Instant validTo, String droneSerial, Integer maxAltitudeM)` | Associate the Inspector’s declaration with the planned flight. |
| 2 | `openFlightPermit(UUID actorId, UUID inspectionId)` | Check inspection access and open the attached permit file. |

###### 3.13.1.3.c FlightPermitPolicy

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `validateFile(byte[] content, String rawContentType, String fileName)` | Check the uploaded document against the permitted file constraints. |
| 2 | `validateDroneSerialMatch(String permitDroneSerial, Drone assignedDrone)` | Compare the declared serial number with the selected aircraft. |
| 3 | `requireApprovedForFlight(Inspection inspection, Drone assignedDrone, Instant now)` | Check the recorded permit status and validity for the field session. |

### 3.14 FE-14 Field Sessions and Flight Data

#### 3.14.1 Record a Field Session and Its Flights

##### 3.14.1.1 Class Diagram

![Field Session and Flight Data Class Diagram](assets/diagrams/cls-fe-14-field-session-hub.png)

*Figure 4.71 Field Session and Flight Data Class Diagram*

##### 3.14.1.2 Sequence Diagrams

###### 3.14.1.2.1 Field Session Lifecycle Sequence

![Field Session Lifecycle Sequence](assets/diagrams/seq-fe-14a-field-session-hub.png)

*Figure 4.72 Field Session Lifecycle Sequence*

###### 3.14.1.2.2 SmartDroneHub Flight Recording Sequence

![SmartDroneHub Flight Recording Sequence](assets/diagrams/seq-fe-14-smartdronehub-live.png)

*Figure 4.73 SmartDroneHub Flight Recording Sequence*

Each recorded flight belongs to a field session. A live SmartDroneHub flight yields telemetry and a flight report. Frame capture and video synchronization store media as evidence linked to the flight.

###### 3.14.1.2.3 Abort and Recovery Sequence

![Abort and Recovery Sequence](assets/diagrams/seq-fe-14b-session-abort-recovery.png)

*Figure 4.74 Abort and Recovery Sequence*

An Inspector abort or a Manager force-abort closes the open session with a reason. The inspection returns to Scheduled when no earlier session completed. With a completed session, it retains Field Completed and the completed flight history. Manager recovery checks for an open session, a submitted or final report, and a linked occurrence that is already accepted or paid.

###### 3.14.1.2.4 Reject Withdrawal After Field Abort Sequence

![Reject Withdrawal After Field Abort](assets/diagrams/seq-fe-14-alternate.png)

*Figure 4.75 Reject Withdrawal After Field Abort Sequence*

###### 3.14.1.2.5 Offline Flight Log Import and Manual Declaration Sequence

![Offline Flight Log Import and Manual Declaration Sequence](assets/diagrams/seq-fe-14-telemetry-fallback.png)

*Figure 4.76 Offline Flight Log Import and Manual Declaration Sequence*

Each flight records its telemetry provenance, whether the data comes from SmartDroneHub, a log import, or an Inspector declaration.

###### 3.14.1.2.6 Completed Post-Flight Checklist Edit Sequence

![Completed Post-Flight Checklist Edit Sequence](assets/diagrams/seq-fe-14-post-flight-edit.png)

*Figure 4.77 Completed Post-Flight Checklist Edit Sequence*

The assigned Inspector can revise the completed checklist while the inspection is in Field Completed and the selected session is complete. The edit preserves the field session outcome.

###### 3.14.1.2.7 Administrative Flight Log Search Sequence

![Administrative Flight Log Search Sequence](assets/diagrams/seq-fe-14-admin-logs.png)

*Figure 4.78 Administrative Flight Log Search Sequence*

The controller restricts the cross-inspection log to Admin accounts. The query can narrow the results by Inspector, inspection, status, telemetry source, date range and search text. Each result identifies the flight and the parent session, which lets a reviewer distinguish multiple flights during a single visit.

##### 3.14.1.3 Class Specifications

InspectionFieldSessionController delegates session transitions to InspectionFieldSessionService. A FieldSession groups checklist responses, start and end times, and the closing outcome. Each FieldSessionFlight represents an individual flight within that session.

InspectionDroneHubService issues bridge tickets and associates received flight data with the session. FlightLogParser supports imported tracks. A manual declaration records the Inspector’s reason when tracking data is unavailable. AdminFlightLogController exposes flight logs for administrative review.

###### 3.14.1.3.a InspectionFieldSessionController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `start(Jwt jwt, UUID inspectionId, StartFieldSessionRequest request)` | Open a field session with the submitted pre-flight information. |
| 2 | `startDroneHubMission(Jwt jwt, UUID inspectionId, UUID sessionId, String telemetrySource, UUID flightId)` | Request a SmartDroneHub mission record for the session. |
| 3 | `importFlightLog(Jwt jwt, UUID inspectionId, UUID sessionId, UUID flightId, LocalDate flightDate, String flightLabel, MultipartFile file)` | Submit a recorded flight log for import. |

###### 3.14.1.3.b InspectionFieldSessionService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `start(UUID inspectorId, UUID inspectionId, String preFlightChecklistNote, boolean startNow, LocalDate sessionDate, List<ChecklistItemSnapshot> preFlightChecklistSnapshot, PreFlightConditions preFlightConditions)` | Check field prerequisites and record the session start. |
| 2 | `complete(UUID inspectorId, UUID inspectionId, UUID sessionId, String outcomeNotes, List<ChecklistItemSnapshot> postFlightChecklistSnapshot)` | Validate closing information and record completion of field work. |
| 3 | `abort(UUID inspectorId, UUID inspectionId, UUID sessionId, String reason)` | Close the session with an abort reason. |

###### 3.14.1.3.c InspectionDroneHubService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `start(UUID actorId, UUID inspectionId, UUID sessionId, String telemetrySource, UUID flightId)` | Associate a SmartDroneHub mission with the inspection session. |
| 2 | `completeFlight(UUID actorId, UUID inspectionId, UUID sessionId, UUID flightId)` | Record the end of the tracked flight. |
| 3 | `syncFlightVideo(UUID actorId, UUID inspectionId, UUID sessionId, UUID flightId, String inspectionItem)` | Associate the recorded flight video with the inspection. |

### 3.15 FE-15 Photo and Video Evidence

#### 3.15.1 Upload, Process and Access Inspection Evidence

##### 3.15.1.1 Class Diagram

![Evidence Intake and Streaming Class Diagram](assets/diagrams/cls-fe-15-coverage.png)

*Figure 4.79 Evidence Intake and Streaming Class Diagram*

##### 3.15.1.2 Sequence Diagrams

###### 3.15.1.2.1 Evidence Upload and Processing Sequence

![Evidence Upload and Processing Sequence](assets/diagrams/seq-fe-15-evidence-chunked-video.png)

*Figure 4.80 Evidence Upload and Processing Sequence*

###### 3.15.1.2.2 Video Processing Retry Sequence

![Video Processing Retry Sequence](assets/diagrams/seq-fe-15-retry-processing.png)

*Figure 4.81 Video Processing Retry Sequence*

The upload transaction commits before video processing. A failed job retains its source for retry, and the workspace polls for the processing result. Each evidence item and upload session accepts an optional building inspection category (`inspection_item`), and assigned Inspectors can reassign a capture's category through InspectionController and EvidenceService while preserving linked findings.

###### 3.15.1.2.3 Signed Media Playback Sequence

![Signed Media Playback Sequence](assets/diagrams/seq-fe-15-media-ticket-stream.png)

*Figure 4.82 Signed Media Playback Sequence*

A short-lived ticket binds the viewer, inspection, evidence item, and media variant. The streaming endpoint rechecks scope before opening the requested range.

###### 3.15.1.2.4 Evidence Retirement Sequence

![Evidence Retirement Sequence](assets/diagrams/seq-fe-15-evidence-retirement.png)

*Figure 4.83 Evidence Retirement Sequence*

The Inspector can remove eligible evidence from the active collection. The service checks the inspection and evidence scope, editing state, and linked findings. Findings must be removed or linked to another item before their evidence can be retired.

###### 3.15.1.2.5 Media Compression Policy Update Sequence

![Media Compression Policy Update Sequence](assets/diagrams/seq-fe-15-media-policy.png)

*Figure 4.84 Media Compression Policy Update Sequence*

The service resolves the latest settings for evidence processing and supplies defaults when no record exists. The audit event identifies the settings and records the image size and quality parameters together with video dimensions and compression quality.

##### 3.15.1.3 Class Specifications

EvidenceUploadSessionService manages video parts until completion. EvidenceService links the assembled media to the inspection and checkpoint. VideoProcessingWorker prepares playback media after commit, keeping transcoding outside the upload request.

PlatformMediaSettingsService provides media policy. ImageCompressionSupport prepares image content and MediaTicketService issues short-lived playback access. Processing state identifies which files can be opened and which need a retry.

###### 3.15.1.3.a InspectionController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `uploadEvidence(Jwt jwt, UUID inspectionId, MultipartFile file, UUID fieldSessionId, Instant captureTime, BigDecimal latitude, BigDecimal longitude, UUID sourceVideoEvidenceId, Double sourceTimestampSeconds, String locationDescription, String inspectionItem)` | Receive a file for the selected inspection and checkpoint. |
| 2 | `beginEvidenceUpload(Jwt jwt, UUID inspectionId, BeginEvidenceUploadRequest request)` | Request a multipart upload session for a video. |
| 3 | `createMediaTicket(Jwt jwt, UUID inspectionId, UUID evidenceId, String variant)` | Request temporary access to an evidence file. |

###### 3.15.1.3.b EvidenceUploadSessionService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `beginUpload(UUID actorId, UUID inspectionId, BeginEvidenceUploadRequest request)` | Register the expected file and part information. |
| 2 | `uploadPart(UUID actorId, UUID inspectionId, UUID sessionId, int partNumber, MultipartFile chunk)` | Store a numbered part for the active upload. |
| 3 | `completeUpload(UUID actorId, UUID inspectionId, UUID sessionId)` | Check the parts and assemble the video for evidence processing. |
| 4 | `cancelUpload(UUID actorId, UUID inspectionId, UUID sessionId)` | Close an unfinished upload and release temporary parts. |

###### 3.15.1.3.c MediaTicketService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `issueTicket(UUID actorId, UUID inspectionId, UUID evidenceId, String rawVariant)` | Generate a time-limited ticket for the selected media. |
| 2 | `verifyTicket(String token, UUID expectedInspectionId, UUID expectedEvidenceId)` | Validate the signed ticket before media access. |

###### 3.15.1.3.d EvidenceService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `retryProcessing(UUID actorId, UUID inspectionId, UUID evidenceId)` | Request another processing attempt for eligible evidence. |
| 2 | `bulkUpdateInspectionItem(UUID actorId, UUID inspectionId, List<UUID> evidenceIds, String inspectionItem)` | Assign the selected evidence files to an inspection checkpoint. |

### 3.16 FE-16 Defect Detection and Findings

#### 3.16.1 Detect and Confirm Findings

##### 3.16.1.1 Class Diagram

![Defect Detection Class Diagram](assets/diagrams/cls-fe-16-ai-defect-detection.png)

*Figure 4.85 Defect Detection Class Diagram*

##### 3.16.1.2 Sequence Diagrams

###### 3.16.1.2.1 Defect Detection and Review Sequence

![Defect Detection and Review Sequence](assets/diagrams/seq-fe-16-yolo11-detection.png)

*Figure 4.86 Defect Detection and Review Sequence*

###### 3.16.1.2.2 Primary Detection Unavailable Sequence

![Primary Detection Unavailable](assets/diagrams/seq-fe-16-alternate.png)

*Figure 4.87 Primary Detection Unavailable Sequence*

###### 3.16.1.2.3 Auto-Confirm Threshold and Baseline Lock Sequence

![Auto-Confirm Threshold and Baseline Lock Sequence](assets/diagrams/seq-fe-16-ai-autoconfirm.png)

*Figure 4.88 Auto-Confirm Threshold and Baseline Lock Sequence*

The analysis request targets one image through InspectionController. Automatic confirmation uses the configured threshold. The Inspector resolves pending AI suggestions before confirming the baseline used to author the report.

###### 3.16.1.2.4 Removed Finding Restoration Sequence

![Removed Finding Restoration Sequence](assets/diagrams/seq-fe-16-finding-restore.png)

*Figure 4.89 Removed Finding Restoration Sequence*

The Inspector can restore a removed finding within the assigned inspection. The service applies the report editing guard, so a submitted or published report protects its findings from changes.

###### 3.16.1.2.5 Manual Finding Authoring Sequence

![Manual Finding Authoring Sequence](assets/diagrams/seq-fe-16-manual-finding-authoring.png)

*Figure 4.90 Manual Finding Authoring Sequence*

An assigned Inspector records or edits a finding against evidence in the inspection. Submitted and published reports lock finding edits. During field-completed review, editing a confirmed set reopens it for confirmation before report submission.

###### 3.16.1.2.6 Stamped Finding Image Sequence

![Stamped Finding Image Sequence](assets/diagrams/seq-fe-16-stamped-image.png)

*Figure 4.91 Stamped Finding Image Sequence*

Both lookups include the inspection ID. A missing evidence link or a video source prevents image rendering. The service decodes the source image and uses the finding coordinates for the overlay when a valid rectangle is available. The response carries the rendered image separately from the stored source.

##### 3.16.1.3 Class Specifications

PrimaryWithFallbackInference coordinates primary detection and the configured fallback. FindingService records candidates against their source evidence. A manual finding uses the same inspection context, allowing the Inspector to review the complete set together.

The confirmed baseline identifies the findings available for report preparation. FindingWatermarkController delegates rendering to DetectedImageWatermarkService so the annotated representation remains distinguishable from the source evidence.

###### 3.16.1.3.a InspectionController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `analyzeEvidence(Jwt jwt, UUID inspectionId, UUID evidenceId, boolean replace)` | Request detection on a photograph. |
| 2 | `analyzeVideoEvidence(Jwt jwt, UUID inspectionId, UUID evidenceId, AnalyzeVideoRequest request)` | Request analysis of the selected video evidence. |
| 3 | `createManualFinding(Jwt jwt, UUID inspectionId, ManualFindingRequest request)` | Submit the Inspector’s own observation against the evidence. |
| 4 | `confirmFindings(Jwt jwt, UUID inspectionId, ConfirmFindingsRequest request)` | Submit the reviewed set of findings. |

###### 3.16.1.3.b FindingService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `analyze(UUID actorId, UUID inspectionId, UUID evidenceId, boolean replace)` | Run image inference and record the resulting candidates. |
| 2 | `analyzeVideo(UUID actorId, UUID inspectionId, UUID videoEvidenceId, AnalyzeVideoRequest request)` | Analyze video evidence and associate detections with the source. |
| 3 | `confirmFinding(UUID actorId, UUID inspectionId, UUID findingId, ReviewFindingRequest request)` | Record the Inspector’s decision for one finding. |
| 4 | `confirmFindings(UUID actorId, UUID inspectionId, boolean noFindingsAcknowledged)` | Apply confirmation rules to the reviewed findings. |

### 3.17 FE-17 Finding Notes and Knowledge References

#### 3.17.1 Retrieve References and Draft Finding Notes

##### 3.17.1.1 Class Diagram

![Finding Notes and References Class Diagram](assets/diagrams/cls-fe-17-knowledge-rag.png)

*Figure 4.92 Finding Notes and References Class Diagram*

##### 3.17.1.2 Sequence Diagrams

###### 3.17.1.2.1 Finding Notes and References Sequence

![Finding Notes and References Sequence](assets/diagrams/seq-fe-17-pgvector-rag-summary.png)

*Figure 4.93 Finding Notes and References Sequence*

###### 3.17.1.2.2 Hybrid Vector and Keyword Retrieval Sequence

![Hybrid Vector and Keyword Retrieval Sequence](assets/diagrams/seq-fe-17-hybrid-rag-draft.png)

*Figure 4.94 Hybrid Vector and Keyword Retrieval Sequence*

Retrieval filters historical findings by owner scope and uses engineering standards and benchmark examples as reference sources. Drafted notes remain editable by the Inspector.

##### 3.17.1.3 Class Specifications

HistoricalCaseService searches published cases and knowledge references for the selected finding. DroneKnowledgeClient supplies embeddings and drafts finding notes. The service limits the context to one related case and up to two guidelines.

KnowledgeRecommendationResponse carries reference information separately from the proposed note. This lets the Inspector inspect the basis for a recommendation and decide which observations belong in the report.

###### 3.17.1.3.a InspectionController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `recommendForFinding(Jwt jwt, UUID inspectionId, UUID findingId, int limit)` | Request comparable cases and references for a finding. |
| 2 | `draftFindingNote(Jwt jwt, UUID inspectionId, UUID findingId, DraftFindingNoteRequest request)` | Request suggested wording for the selected finding. |

###### 3.17.1.3.b HistoricalCaseService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `recommendForFinding(UUID actorId, UUID inspectionId, UUID findingId, int limit)` | Retrieve and rank relevant published cases and guidance. |
| 2 | `draftFindingNote(UUID actorId, UUID inspectionId, UUID findingId, String rawLocale, String existingNote)` | Build a note from the finding and the selected reference context. |
| 3 | `indexPublishedFindings(UUID inspectionId)` | Add eligible published findings to the searchable case history. |

### 3.18 FE-18 Report Review and Publication

#### 3.18.1 Prepare, Review and Publish a Report

##### 3.18.1.1 Class Diagram

![Report Review Class Diagram](assets/diagrams/cls-fe-18-report-publication.png)

*Figure 4.95 Report Review Class Diagram*

##### 3.18.1.2 Sequence Diagrams

###### 3.18.1.2.1 Report Draft and AI Summary Sequence

![Report Draft and AI Summary Sequence](assets/diagrams/seq-fe-18-report-authoring.png)

*Figure 4.96 Report Draft and AI Summary Sequence*

Generating a summary supplies advisory text and source references for the draft. Generating the report creates a version from the inspection inputs. Submitting that version initiates Manager review and locks the inputs used by the submitted version.

###### 3.18.1.2.2 Submit, Review, and Publish a Report Sequence

![Submit, Review, and Publish a Report Sequence](assets/diagrams/seq-fe-18-report-review-pdf.png)

*Figure 4.97 Submit, Review, and Publish a Report Sequence*

A qualified, non-author Manager approves and publishes the official deliverable. The server renders its PDF on demand and keeps superseded versions in history.

###### 3.18.1.2.3 Report Withdrawal and Resubmission Sequence

![Report Withdrawal and Resubmission Sequence](assets/diagrams/seq-fe-18-withdraw-resubmit.png)

*Figure 4.98 Report Withdrawal and Resubmission Sequence*

An author withdraws a submitted version before review. Resubmission of a returned version requires the current evidence and findings snapshots and a confirmed baseline.

###### 3.18.1.2.4 Published Report Version Superseding Sequence

![Published Report Version Superseding Sequence](assets/diagrams/seq-fe-18-supersede-version.png)

*Figure 4.99 Published Report Version Superseding Sequence*

##### 3.18.1.3 Class Specifications

ReportService builds an InspectionReport version from the selected findings. ReportDraftClient supplies suggested text and PdfReportRenderer prepares the report document. The version identifies the author and the specific content under review.

The author can withdraw a submitted version for revision. A Manager with review authority may return a submitted version or approve and publish it. A returned version requires resubmission before approval. Publication supersedes the earlier official version while preserving the history of the inspection.

###### 3.18.1.3.a InspectionController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `generateDraft(Jwt jwt, UUID inspectionId, Map<String, String> body, HttpServletRequest request)` | Request a draft for the selected inspection. |
| 2 | `submitVersion(Jwt jwt, UUID inspectionId, UUID versionId)` | Send a report version for review. |
| 3 | `reviewVersion(Jwt jwt, UUID inspectionId, UUID versionId, Boolean approve, String reason, HttpServletRequest request)` | Submit the reviewer’s decision and comments. |
| 4 | `withdrawVersion(Jwt jwt, UUID inspectionId, UUID versionId, WithdrawVersionRequest request)` | Request withdrawal of a version pending review. |

###### 3.18.1.3.b ReportService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `generateDraft(UUID actorId, UUID inspectionId, Locale locale, String providedSummary)` | Assemble findings and suggested sections into a report draft. |
| 2 | `submitVersion(UUID actorId, UUID inspectionId, UUID versionId)` | Check readiness and place the selected version under review. |
| 3 | `reviewVersion(UUID actorId, UUID inspectionId, UUID versionId, Boolean approve, String reason, Locale locale)` | Record the review outcome and publish the version on approval. |
| 4 | `downloadArtefact(UUID actorId, UUID inspectionId, UUID versionId)` | Check access and retrieve the selected report document. |

### 3.19 FE-19 Report Acceptance and Clarification

#### 3.19.1 Request Clarification or Accept a Report

##### 3.19.1.1 Class Diagram

![Report Acceptance and Invoicing Class Diagram](assets/diagrams/cls-fe-19-coverage.png)

*Figure 4.100 Report Acceptance and Invoicing Class Diagram*

##### 3.19.1.2 Sequence Diagrams

###### 3.19.1.2.1 Customer Report Acceptance Sequence

![Customer Report Acceptance Sequence](assets/diagrams/seq-fe-19-report-acceptance.png)

*Figure 4.101 Customer Report Acceptance Sequence*

The owning Customer accepts a specific published version. That acceptance opens the balance payment for the visit.

###### 3.19.1.2.2 Role-Scoped Inspector Rating Sequence

![Role-Scoped Inspector Rating Sequence](assets/diagrams/seq-fe-19-rating-criteria.png)

*Figure 4.102 Role-Scoped Inspector Rating Sequence*

##### 3.19.1.3 Class Specifications

ReportService receives a clarification request against the published version. A Customer may request clarification twice for an inspection before acceptance. Acceptance identifies the deliverable that closes review and initiates settlement.

InspectionFinanceCalculator applies the recorded commercial terms. ServiceInvoice identifies the resulting charge and PaymentDocumentService renders the document. RatingCriteriaConfigService supplies the criteria for assessment of the completed work.

###### 3.19.1.3.a ReportService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `requestCustomerClarification(UUID actorId, UUID inspectionId, UUID versionId, String reason)` | Check the Customer’s access and clarification allowance for the published report. |

###### 3.19.1.3.b ContractWorkflowService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `customerAcceptReport(UUID actorId, UUID requestId, UUID occurrenceId, UUID versionId)` | Record Customer acceptance for the visit and apply its settlement terms. |
| 2 | `getOccurrenceFinance(UUID actorId, UUID requestId, UUID occurrenceId)` | Retrieve the financial snapshot associated with the accepted work. |

### 3.20 FE-20 Online Payment

#### 3.20.1 Create a Payment Order and Process Gateway Results

##### 3.20.1.1 Class Diagram

![Online Settlement Class Diagram](assets/diagrams/cls-fe-20-coverage.png)

*Figure 4.103 Online Settlement Class Diagram*

##### 3.20.1.2 Sequence Diagrams

###### 3.20.1.2.1 Online Payment Sequence

![Online Payment Sequence](assets/diagrams/seq-fe-20-sepay-vnpay-payment.png)

*Figure 4.104 Online Payment Sequence*

###### 3.20.1.2.2 Sepay Settlement Callback Sequence

![Sepay Settlement Callback Sequence](assets/diagrams/seq-fe-20-sepay-callback.png)

*Figure 4.105 Sepay Settlement Callback Sequence*

Verified settlement requires the active order and the exact remaining VND balance. A recorded final callback outcome prevents repeat processing, and mismatches stay available for reconciliation.

###### 3.20.1.2.3 Gateway Switching and Superseded Order Sequence

![Gateway Switching and Superseded Order Sequence](assets/diagrams/seq-fe-20-gateway-switch.png)

*Figure 4.106 Gateway Switching and Superseded Order Sequence*

A late callback tied to an unmatched reference is recorded. FE-21 covers manual settlement and unpaid order cancellation.

###### 3.20.1.2.4 VNPay IPN and Client Return Sequence

![VNPay IPN and Client Return Sequence](assets/diagrams/seq-fe-20-vnpay-return.png)

*Figure 4.107 VNPay IPN and Client Return Sequence*

The IPN and signed Return URL each lead to the settlement operation for the matching order. A repeated confirmation returns the recorded outcome for the already confirmed order. The Return URL routes the Customer back to the relevant visit or deposit view.

##### 3.20.1.3 Class Specifications

SepayWebhookController and VnPayWebhookController receive provider notifications. GatewayInboundTransactionService records the external transaction identity. ContractWorkflowService matches the payment to the expected order and amount before recording settlement.

A retry with the same provider reference must not apply a second credit. Separating the inbound event from the payment allows reconciliation of repeated callbacks and mismatches against the order.

###### 3.20.1.3.a SepayWebhookController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `handleWebhook(String authorization, SepayWebhookPayload payload)` | Receive a Sepay notification and check its authorization. |

###### 3.20.1.3.b VnPayWebhookController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `handleIpn(Map<String, String> params)` | Process the signed server notification from VNPay. |
| 2 | `handleReturn(Map<String, String> params)` | Route the payment result to the browser. |
| 3 | `handleMobileReturn(Map<String, String> params)` | Route the payment result to the mobile client. |

###### 3.20.1.3.c GatewayInboundTransactionService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `isAlreadyHandled(String gateway, String externalId)` | Check whether the provider transaction has already been processed. |
| 2 | `record(String gateway, String externalId, Long orderCode, Long amount, String accountNumber, String payload, Status status, String detail)` | Store the provider transaction identity and processing outcome. |

###### 3.20.1.3.d ContractWorkflowService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `createSepayPaymentLink(UUID actorId, UUID inspectionId)` | Prepare VietQR payment details for the outstanding amount. |
| 2 | `createVnPayPaymentLink(UUID actorId, UUID inspectionId, String clientIp, boolean mobileClient)` | Prepare a VNPay checkout URL for the payment order. |
| 3 | `applySepayWebhookPayment(long orderCode, long amount, String reference)` | Match the transfer to the expected order and apply the payment. |
| 4 | `applyVnPayPayment(long orderCode, long amountVnd, String transactionNo)` | Check the order and amount before applying the VNPay result. |

### 3.21 FE-21 Invoices and Payment Deadlines

#### 3.21.1 Track Due Payments and Issue Payment Documents

##### 3.21.1.1 Class Diagram

![Invoices and Payment Documents Class Diagram](assets/diagrams/cls-fe-21-coverage.png)

*Figure 4.108 Invoices and Payment Documents Class Diagram*

##### 3.21.1.2 Sequence Diagrams

###### 3.21.1.2.1 Payment Deadline and Document Sequence

![Payment Deadline and Document Sequence](assets/diagrams/seq-fe-21-payment-deadlines.png)

*Figure 4.109 Payment Deadline and Document Sequence*

###### 3.21.1.2.2 Issue One Alert After Payment Deadline Sequence

![Issue One Alert After Payment Deadline](assets/diagrams/seq-fe-21-alternate.png)

*Figure 4.110 Issue One Alert After Payment Deadline Sequence*

###### 3.21.1.2.3 Non-Tax Payment Notice vs Paid Receipt PDF Sequence

![Non-Tax Payment Notice vs Paid Receipt PDF Sequence](assets/diagrams/seq-fe-21-notice-vs-receipt.png)

*Figure 4.111 Non-Tax Payment Notice vs Paid Receipt PDF Sequence*

Acceptance starts the payment window and the invoice keeps the agreed amount, allocated deposit, and commission rate. The notice describes the amount due, and the receipt records settlement.

##### 3.21.1.3 Class Specifications

ServicePayment stores the due window and payment state for the occurrence. PaymentDueExpiryService scans outstanding balances and records notification progress. A repeated scan can distinguish a newly overdue balance from one already reported.

PaymentDocumentService selects the document appropriate to the payment state. PaymentDocumentRenderer produces the file from the recorded amounts, keeping the payment notice and receipt tied to the same obligation.

###### 3.21.1.3.a PaymentDueExpiryService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `scanOverduePayments()` | Start the scheduled check for overdue balances. |
| 2 | `runOnce(Instant now)` | Evaluate outstanding payments and record which overdue alerts have been issued. |

###### 3.21.1.3.b PaymentDocumentService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `render(UUID actorId, UUID inspectionId)` | Produce the payment notice or paid receipt for the selected payment. |

### 3.22 FE-22 Inspector Payout

#### 3.22.1 Settle an Inspector Payout

##### 3.22.1.1 Class Diagram

![Payouts and Refund Recovery Class Diagram](assets/diagrams/cls-fe-22-coverage.png)

*Figure 4.112 Payouts and Refund Recovery Class Diagram*

##### 3.22.1.2 Sequence Diagrams

###### 3.22.1.2.1 Inspector Payout Sequence

![Inspector Payout Sequence](assets/diagrams/seq-fe-22-inspector-payout.png)

*Figure 4.113 Inspector Payout Sequence*

Payout eligibility requires confirmed Customer settlement. A pending refund can hold the payout while the refund is resolved.

###### 3.22.1.2.2 Payout Blocked Until Customer Settlement Sequence

![Payout Blocked Until Customer Settlement](assets/diagrams/seq-fe-22-alternate.png)

*Figure 4.114 Payout Blocked Until Customer Settlement Sequence*

###### 3.22.1.2.3 Outgoing Sepay Payout and Bank Gate Sequence

![Outgoing Sepay Payout and Bank Gate Sequence](assets/diagrams/seq-fe-22-sepay-payout.png)

*Figure 4.115 Outgoing Sepay Payout and Bank Gate Sequence*

##### 3.22.1.3 Class Specifications

ContractWorkflowService determines eligibility for an InspectorPayout from the occurrence and the confirmed Customer settlement. The payout record holds the partner amount and transfer reference independently of the Customer payment.

A ServiceRefund may require an amount to be recovered from the Inspector. InspectorReceivable records that obligation, while InspectorReceivableRecovery records each amount recovered. This permits partial recovery across settlements.

###### 3.22.1.3.a ContractWorkflowController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `recordOccurrencePayout(Jwt jwt, UUID requestId, UUID occurrenceId, RecordOccurrencePayoutRequest request)` | Receive the transfer details for an Inspector’s payout. |

###### 3.22.1.3.b ContractWorkflowService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `createSepayPayoutLink(UUID actorId, UUID inspectionId)` | Check the payout conditions and prepare the outgoing transfer details. |
| 2 | `recordOccurrencePayout(UUID actorId, UUID requestId, UUID occurrenceId, RecordOccurrencePayoutRequest input)` | Verify Customer settlement and record the Inspector’s transfer reference. |

### 3.23 FE-23 Refunds and Inspector Receivables

#### 3.23.1 Refund a Payment and Recover the Inspector’s Share

##### 3.23.1.1 Class Diagram

![Refunds and Inspector Receivables Class Diagram](assets/diagrams/cls-fe-23-coverage.png)

*Figure 4.116 Refunds and Inspector Receivables Class Diagram*

##### 3.23.1.2 Sequence Diagrams

###### 3.23.1.2.1 Refund and Receivable Sequence

![Refund and Receivable Sequence](assets/diagrams/seq-fe-23-refunds-receivables.png)

*Figure 4.117 Refund and Receivable Sequence*

The Inspector payout reduction, Platform commission adjustment, and Platform absorbed amount must sum to the refund. A refund after a settled payout creates a receivable for the recoverable Inspector share.

###### 3.23.1.2.2 Post-Payout Receivable Recovery Sequence

![Post-Payout Receivable Recovery Sequence](assets/diagrams/seq-fe-23-receivable-recovery.png)

*Figure 4.118 Post-Payout Receivable Recovery Sequence*

Collections use a row lock and cannot exceed the outstanding receivable. An unpaid payout hold is released when pending refunds and completed refunds with missing allocation are resolved.

##### 3.23.1.3 Class Specifications

ServiceRefund records the refund decision and reference associated with a ServicePayment. ContractWorkflowService applies the financial allocation to the relevant commission, Inspector share and platform contribution.

InspectorReceivable tracks the outstanding partner share. Each InspectorReceivableRecovery preserves a separate recovery entry. Reconciliation can trace how the amount returned to the Customer relates to the remaining partner obligation.

###### 3.23.1.3.a ContractWorkflowService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `initiateOccurrenceRefund(UUID actorId, UUID requestId, UUID occurrenceId, InitiateOccurrenceRefundRequest input)` | Calculate the allocation and open a refund against the visit payment. |
| 2 | `completeOccurrenceRefund(UUID actorId, UUID requestId, UUID occurrenceId, UUID refundId, CompleteOccurrenceRefundRequest input)` | Record the completed transfer and any amount due from the Inspector. |
| 3 | `recordInspectorReceivableRecovery(UUID actorId, UUID requestId, UUID occurrenceId, UUID receivableId, RecordInspectorReceivableRecoveryRequest input)` | Apply a collection to the Inspector’s outstanding receivable. |

###### 3.23.1.3.b ServiceRefund

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `completeExternalTransfer(BigDecimal inspectorPayoutReduction, BigDecimal platformCommissionAdjustment, BigDecimal platformAbsorbedAmount, String externalReference, UUID actorId)` | Store the external transfer confirmation on the refund. |

###### 3.23.1.3.c InspectorReceivable

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `recordRecovery(BigDecimal amount, String reference, String note, UUID actorId)` | Apply a recovered amount to the receivable. |
| 2 | `getOutstandingAmount()` | Return the remaining balance after collections. |

### 3.24 FE-24 Re-inspection and Defect Verification

#### 3.24.1 Verify Findings During a Follow-Up Inspection

##### 3.24.1.1 Class Diagram

![Re-inspection Class Diagram](assets/diagrams/cls-fe-24-reinspection-verdict.png)

*Figure 4.119 Re-inspection Class Diagram*

##### 3.24.1.2 Sequence Diagrams

###### 3.24.1.2.1 Linked Re-Inspection Creation Sequence

![Linked Re-Inspection Creation Sequence](assets/diagrams/seq-fe-24-reinspection.png)

*Figure 4.120 Linked Re-Inspection Creation Sequence*

A quick re-inspection and a linked service request each carry the source inspection ID. The selected entry path checks existing active follow-ups before creating a new record.

###### 3.24.1.2.2 Follow-Up Defect Verification Sequence

![Follow-Up Defect Verification Sequence](assets/diagrams/seq-fe-24-verification-checklist.png)

*Figure 4.121 Follow-Up Defect Verification Sequence*

The follow-up carries the defects selected from the source inspection. The assigned Inspector evaluates each target, links supporting evidence, and records the verdict and its validity. Report readiness checks the verification results.

###### 3.24.1.2.3 Reject Expired Resolved Verdict Sequence

![Reject Expired Resolved Verdict](assets/diagrams/seq-fe-24-alternate.png)

*Figure 4.122 Reject Expired Resolved Verdict Sequence*

###### 3.24.1.2.4 Resolved Verdict Expiry Warning and Linked Follow-Up Sequence

![Resolved Verdict Expiry Warning and Linked Follow-Up Sequence](assets/diagrams/seq-fe-24-expiry-banner-reinspection.png)

*Figure 4.123 Resolved Verdict Expiry Warning and Linked Follow-Up Sequence*

##### 3.24.1.3 Class Specifications

ReinspectionVerificationService initializes checks against findings from the source inspection. ReinspectionDefectVerification identifies a particular finding and the follow-up decision. The Inspector links observations to the evidence collected on the follow-up visit.

The verification service checks the validity of resolved decisions when the workflow advances. An expired resolution requires a fresh assessment. Retaining the source relationship allows a reviewer to compare evidence across visits.

###### 3.24.1.3.a InspectionController

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `createQuickReinspection(Jwt jwt, UUID inspectionId, CreateReinspectionRequest request)` | Request a follow-up inspection linked to the source visit. |
| 2 | `getReinspectionVerifications(Jwt jwt, UUID inspectionId)` | Retrieve the source findings that require verification. |
| 3 | `updateReinspectionVerification(Jwt jwt, UUID inspectionId, UUID verificationId, UpdateDefectVerificationRequest request)` | Send a verification decision and its supporting details. |

###### 3.24.1.3.b ReinspectionVerificationService

| No | Method | Description |
| :---: | :--- | :--- |
| 1 | `initializeVerificationsForReinspection(UUID reinspectionId, UUID sourceInspectionId)` | Create checks for findings from the source inspection. |
| 2 | `getVerifications(UUID actorId, UUID inspectionId)` | Load the linked findings and their current verification decisions. |
| 3 | `updateVerification(UUID actorId, UUID inspectionId, UUID verificationId, UpdateDefectVerificationRequest request)` | Validate and store the Inspector’s verdict for one source finding. |
| 4 | `requireNoExpiredResolutions(UUID reinspectionId)` | Block progression when a resolved verdict has expired. |
