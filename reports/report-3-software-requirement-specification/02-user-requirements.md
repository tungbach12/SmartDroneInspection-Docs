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

A signed-in user (**Authenticated User**) represents an Administrator, Manager, Customer, or Inspector operating within their assigned permissions. Automated System performs scheduled checks, airspace conflict screening, and deadline tracking in the background, while Email service delivers verification codes and operational notices. The diagram below illustrates the interactions between these actors, external services, and system use cases described in Section 2.2.2.

![Actors and inspection service use cases](assets/diagrams/use-case-overview.png)

*Figure 2.1 — Actors and use cases for the inspection service.*

#### 2.2.2 Descriptions

| ID | Use Case | Actors | Use Case Description |
| --- | --- | --- | --- |
| UC-01 | Manage Account Access | All roles, Google Sign-In | Allows users to authenticate with a password or email verification code, reset a forgotten password, manage active sessions, and update profile preferences. Customers can also sign in with Google on mobile. |
| UC-02 | Manage System | Admin | Enables the Admin to manage platform user accounts, building categories, checklist templates, pilot-licence classes, required drone documents, Inspector rating criteria, finance settings, and AI settings. |
| UC-03 | Register Customer Account | Customer, public | Allows a prospective Customer to create an account by providing registration details and verifying their email address before adding buildings. |
| UC-04 | Manage Buildings | Customer | Enables Customers to register buildings and footprints, upload reference documents, configure inspection checkpoints, and retire buildings while retaining historical records. |
| UC-05 | Manage Partner Applications | Partner applicant, Manager, Admin (read-only) | Allows a prospective Inspector to submit identity and pilot credentials, while enabling the Manager to record the signed partner contract and approve or reject the application (Admin has read-only oversight). |
| UC-06 | Manage Inspector Drones | Inspector, Manager, Admin (configuration and read-only) | Allows an Inspector to register owned drones with photographs and documents, extract certificate specifications, and renew or retire aircraft, while the Manager approves or rejects applications. |
| UC-07 | Manage Service Requests | Customer, Manager | Enables a Customer to submit one-time or recurring inspection requests, exchange order messages with the assigned Manager, review VND quotations, and accept the active commercial offer. |
| UC-08 | Manage Signed Contracts | Manager, Customer | Enables the Manager to record an offline signed agreement for an inspection request and arrange scheduled occurrences, while the Customer pays the applicable contract deposit. |
| UC-09 | Manage Dispatch | Manager, Inspector, Automated System | Allows the Manager to assign a qualified crew and drone, reschedule, or cancel an inspection, allows the Inspector to respond to offers, and enables the Automated System to expire unaccepted assignments. |
| UC-10 | Submit Flight Permit | Inspector, Manager and Admin (read-only) | Enables the assigned Inspector to upload the self-attested mission flight permit before starting field work. Changing the drone or moving outside the declared window resets the permit for re-attestation. |
| UC-11 | Manage Field Session | Inspector | Allows the assigned Inspector to start a field session, complete required pre-flight and post-flight checklists across sorties, and record completion or an abort reason. |
| UC-12 | Capture Flight Evidence | Inspector, SmartDroneHub | Allows the Inspector to fetch read-only telemetry and mission video from SmartDroneHub, import an exported flight log, or submit a manual flight entry for the persisted mission record. |
| UC-13 | View Airspace Map | All Roles | Enables authenticated users to browse advisory airspace zones around building and mission sites. |
| UC-14 | Manage Inspection Media | Inspector, Manager, Customer | Allows Inspectors to upload building photographs and video linked to inspection locations, while enabling authorized Managers and Customers to view signed media deliverables. |
| UC-15 | Manage Findings | Inspector, AI services | Enables AI services to suggest candidate defects from captured media while allowing the assigned Inspector to review, author, restore, and confirm the official findings baseline. |
| UC-16 | Prepare Inspection Report | Inspector, AI services | Allows the assigned Inspector to compile and submit the inspection report for review, with AI services providing advisory case retrieval and drafted summary notes. |
| UC-17 | Review Inspection Report | Manager, Admin (read-only) | Enables an independent Manager to review a submitted report, publish the deliverable with its generated PDF upon approval, or return it with written reasons (Admin retains read-only access). |
| UC-18 | Confirm Report and Pay | Customer, Manager, Payment service | Allows Customers to review published reports, accept the deliverable, optionally request a linked re-inspection, rate the Inspector, and pay remaining fees through Sepay VietQR or VNPay (Managers can also rate Inspectors). |
| UC-19 | Manage Settlements | Manager | Enables the Manager to settle ordinary Inspector payouts, record platform-funded advances for overdue invoices, allocate evidence-backed refunds, and record recovery of Inspector receivables. |
| UC-20 | View Dashboard and Alerts | All Roles | Provides an operational overview of dashboards, schedules, progress metrics, and alerts within each user's authorized scope. |
| UC-21 | View Activity History | Authorized Roles | Displays a searchable audit log of key onboarding, commercial, inspection, settlement, and acceptance actions within the user's permission scope. |
