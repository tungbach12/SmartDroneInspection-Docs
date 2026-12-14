---
title: "Report 3 - User Requirements"
document_type: report3-srs-section
weight: 25
source: "report3-software-requirement-specification.docx"
---

## 2. User Requirements

### 2.1 Actors

| # | Actor | Description |
| --- | --- | --- |
| 1 | Administrator (`ADMIN`) | Manages accounts, building categories, pricing references and platform settings. Reviews activity and can read applications, registrations and reports. |
| 2 | Manager (`MANAGER`) | Reviews applications, agrees on terms with Customers, assigns visits, reviews submitted reports and handles payouts and refunds. |
| 3 | Customer (`CUSTOMER`) | Registers buildings, requests inspections, accepts quotations, follows visits, reviews published reports and pays for services. |
| 4 | Inspector (`INSPECTOR`) | Registers owned drones, responds to assignments, provides permits and evidence, confirms findings and submits reports. |
| 5 | Partner applicant | Submits identity and pilot credentials for review. The applicant receives an Inspector account after approval. |
| 6 | Automated System (`SYSTEM`) | Checks airspace and scheduling conflicts, sends notices and tracks assignment deadlines. These internal tasks require no user sign-in. |
| 7 | AI services | Analyse photographs, suggest defects and help draft notes and summaries. The Inspector reviews the results. |
| 8 | Google Sign-In | Verifies the identity of a Customer signing in on mobile. |
| 9 | Payment service | Sepay and VNPay send transaction confirmations for reconciliation. |
| 10 | SmartDroneHub | Supplies read-only flight data and mission video for a field session. |
| 11 | Email service | Delivers verification codes and notices to recipients. |

### 2.2 Use Cases

#### 2.2.1 Use Case Diagram

A portal user is an Admin, Manager, Customer or Inspector acting within their access rights. The diagram shows who performs each task and the main services involved. Repeated Inspector and Manager symbols refer to the same roles. The descriptions also identify people with read-only access.

![Actors and inspection service use cases](assets/diagrams/use-case-overview.png)

*Figure 2.1 — Actors and use cases for the inspection service.*

#### 2.2.2 Descriptions

| ID | Use Case | Actors | Use Case Description |
| --- | --- | --- | --- |
| UC-01 | Sign In and Manage Account | All roles, Google Sign-In | Users sign in with a password or a one-time code, update their profile and end their sessions. Customers can also sign in with Google on mobile. |
| UC-02 | Govern Platform Accounts, Building Categories, and Finance | Admin | Admin manages platform accounts and the asset catalogue. Admin also maintains pilot-licence classes, required drone-document configuration, Inspector rating criteria, finance settings, and AI inference settings. |
| UC-03 | Register Customer Account | Customer, public | A prospective Customer provides account details and verifies the email address. After signing in, the Customer can add buildings. |
| UC-04 | Manage Buildings and Reference Documents | Customer | Customers register and maintain their buildings and reference documents, and may retire buildings permanently from future scheduling while preserving historical records. Building locations are screened for prohibited airspace. |
| UC-05 | Submit and Review Partner Inspector Application | Partner applicant, Manager, Admin (read-only) | A prospective partner Inspector submits a public application with identity, pilot-licence details, and a licence scan. The Manager records the signed contract before approval or rejects the application with a reason (Admin has read-only oversight). An account is created only after approval; approval does not require drone ownership. |
| UC-06 | Register and Review Inspector-Owned Drones | Inspector, Manager, Admin (configuration &amp; read-only) | An Inspector registers an owned drone with photographs, outdoor flight capabilities, safety checklist items, and the registration, ownership, and technical-inspection documents configured by Admin. Manager reviews and approves or rejects the application before the drone becomes eligible for assignment. |
| UC-07 | Request Inspection, Negotiate, and Accept a Quotation | Customer, Manager | A Customer submits a one-time or recurring service request for one or more buildings, exchanges messages with the assigned Manager, reviews a VND quotation, and accepts the current active quotation. Changes to commercial terms require a revised quotation. |
| UC-08 | Record Signed Service Agreement and Arrange Occurrences | Manager, Customer | After the parties sign an offline service agreement, Manager records the signed document. For a recurring request, the agreement covers the occurrences within its agreed term. Each occurrence is separately prepared for assignment and delivery. |
| UC-09 | Assign, Reschedule, Reassign, or Cancel an Inspection | Manager, Inspector, Automated System | Manager assigns a qualified Inspector and an eligible owned drone to an occurrence, accounting for availability across all customers. After an aborted field session, Manager may reschedule, reassign, or cancel the dispatch. |
| UC-10 | Provide Mission Flight Permit (Inspector Self-Attestation) | Inspector, Manager and Admin (read-only) | The assigned Inspector uploads the mission flight permit with structured metadata and is responsible for it. The system records the self-attestation immediately when the document and details pass validation. A drone change or an out-of-window reschedule invalidates the permit and requires an Inspector re-upload. The service's document check is not government authorization. |
| UC-11 | Record Field Session | Inspector | The assigned Inspector records the start, multi-flight sorties, normal completion, or abort of an on-site session, including the required pre-flight safety checklist and an outcome or abort reason. An abort prompts dispatch follow-up by Manager. |
| UC-12 | Capture Flight Evidence | Inspector, SmartDroneHub | The Inspector provides read-only flight telemetry, imports an exported flight log, submits an accountable manual flight declaration, or receives mission video, and the persisted flight trace can be reviewed afterwards. |
| UC-13 | Review Airspace Information | All Roles | Users may review airspace information relevant to building and mission locations. Information shown is advisory and does not constitute permission to fly. |
| UC-14 | Provide Inspection Evidence | Inspector, Manager, Customer | Inspectors upload building photographs and video, associate them with structural locations, and identify unusable captures. Authorized users review evidence according to their responsibilities. |
| UC-15 | Review Candidate Findings and Confirm Findings | Inspector, AI services | The service suggests candidate building defects from inspection images. The assigned Inspector reviews, edits, rejects, or supplements each suggestion, and confirms the findings baseline. Only human-confirmed findings become official inspection findings. |
| UC-16 | Prepare and Submit Inspection Report | Inspector, AI services | After confirming findings, the report author prepares and submits the inspection report for independent review. The service may supply an AI-drafted summary as advisory material. The Inspector selects the submission action when the report is ready. |
| UC-17 | Independently Review and Publish Inspection Report | Manager, Admin (read-only) | A Manager who is not the report author independently reviews a submitted report, publishes it through approval or returns it with reasons (Admin retains read-only visibility only). Published reports are preserved; corrections are issued as a new version. |
| UC-18 | Follow Inspection, Accept Report, Rate Inspector, and Pay Service Fee | Customer, Manager, Payment service | Customers follow inspection progress, review the published report, record acceptance, optionally rate the assigned Inspector against configured criteria, and settle the applicable service fee through Sepay VietQR or VNPay. Official deliverables are available from publication onward, and verified final payment makes the Inspector eligible for payout. Managers can also rate Inspectors. |
| UC-19 | Manage Partner Settlement, Payouts, and Refunds | Manager | Manager records Inspector payouts against verified customer payment, initiates and completes refunds with evidence-backed allocations, and records recovery of Inspector receivables. |
| UC-20 | View Role-Appropriate Dashboard, Calendar, and Notifications | All Roles | Users review operational information, inspection schedules, progress, and available notices within their authorized responsibilities. |
| UC-21 | Review Activity History | Authorized Roles | Authorized users review attributable records of important onboarding, commercial, inspection, payment, and acceptance decisions within their access scope. |
