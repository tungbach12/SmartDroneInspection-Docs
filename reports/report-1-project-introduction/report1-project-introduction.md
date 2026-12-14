---
title: "Report 1 Project Introduction"
document_type: capstone-report
report_number: 1
source_docx: report1-project-introduction.docx
---

# I. Record of Changes

| Date | A*M, D | In charge | Change Description |
| --- | --- | --- | --- |
| 05 Oct 2026 | A | Phùng Trung Quốc | Initial project introduction covering background, scope, and product overview. |
| 27 Nov 2026 | M | Phùng Trung Quốc | Updated workflows, user roles, and feature list for final release. |
| 14 Dec 2026 | M | Phùng Trung Quốc | Clarified competing systems, feature scope and report publication. |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

*A - Added M - Modified D - Deleted

# II. Project Introduction

## 1. Overview

### 1.1 Project Information

- Project name: SmartDroneInspection: AI-Powered Infrastructure Inspection Coordination Platform
- Project code: GFA26SE139
- Group name: FA26SE112
- Software type: Web application, native mobile application, and self-hosted AI detection service

### 1.2 Project Team

| Full Name | Role | Email | Mobile |
| --- | --- | --- | --- |
| Phạm Minh Trí | Supervisor | tripm14@fpt.edu.vn | — |
| Đặng Ngọc Minh Đức | Supervisor | ducdnm2@fpt.edu.vn | — |
| Trần Hoàng Trung Hiếu | Leader | hieuthtse184212@fpt.edu.vn | 0963832382 |
| Phùng Trung Quốc | Member | quocptse170027@fpt.edu.vn | 0896986551 |
| Trần Tùng Bách | Member | bachttse180220@fpt.edu.vn | 0378351050 |
| Trương Thái Như | Member | nhuttse180082@fpt.edu.vn | 0328416716 |

## 2. Product Background

The project team in Ho Chi Minh City focuses on inspecting roofs, facades, and other building surfaces that are hard to assess from the ground. Drone imagery helps inspectors document these areas and compare observations across visits. When quotations, permits, evidence, and reports are handled separately, it is harder to trace a reported finding back to the inspection that produced it.

SmartDroneInspection connects the service request, quotation, Inspector and drone assignment, permit record, field evidence, findings, published report, and payment. Partner Inspectors conduct the flights and verify findings. The platform records their work and supports review with image analysis.

## 3. Existing Systems

Three existing products were studied as comparators. Each solves part of the problem; none of them solves the coordination problem that this project targets.

### 3.1 DroneDeploy

![DroneDeploy logo](assets/brands/dronedeploy.png)

*Figure 1.1 DroneDeploy logo.*

- **Description:** A cloud platform for drone-based aerial mapping and site documentation, widely used in construction and agriculture, with photogrammetry, progress tracking, and machine-learning analysis of aerial imagery.
- **Actors:** Construction teams and agricultural operators.
- **Features:** Aerial mapping, site imagery and progress tracking.
- **Link:** https://www.dronedeploy.com
- **Pros:** Mature flight planning and automated capture; strong photogrammetric reconstruction and site-accuracy tooling; a large integration ecosystem; well-suited to comparing site progress across time.
- **Cons:** Oriented toward the organisation that operates its own drones, so a building owner without a flight operation is not the primary user; no partner-marketplace model for dispatching an independent licensed inspector; the commercial chain from request to quotation to signed agreement to settlement sits outside the product.

### 3.2 Flyability Inspector

![Flyability logo](assets/brands/flyability.png)

*Figure 1.2 Flyability logo.*

- **Description:** A software suite and collision-tolerant indoor drone offering for confined-space and indoor inspection, with a structured inspection workflow and reporting aimed at asset owners and inspection service companies.
- **Actors:** Inspection providers and asset owners.
- **Features:** Indoor data capture, inspection records and reporting.
- **Link:** https://www.flyability.com
- **Pros:** Excellent fit for confined and indoor spaces where a conventional drone cannot safely fly; a structured, checklist-driven inspection flow; inspection-grade image and video capture; report generation built into the workflow.
- **Cons:** Hardware-coupled, so adopting it means adopting a specific aircraft; aimed mainly at industrial assets rather than the broader building portfolio; no cross-organisation dispatch of independent partner pilots and no customer-facing settlement process.

### 3.3 Skycatch

![Skycatch logo](assets/brands/skycatch.png)

*Figure 1.3 Skycatch logo.*

- **Description:** An enterprise drone data platform focused on construction and mining, providing automated capture, 3D reconstruction, volumetric analysis, and integration with project management systems.
- **Actors:** Mine operators and construction teams.
- **Features:** 3D site reconstruction, volume measurement and project integration.
- **Link:** https://www.skycatch.com
- **Pros:** Strong automation of the capture-to-model pipeline; useful volumetric and progress analytics; designed to feed existing project-management systems rather than replace them; industry-specific reporting.
- **Cons:** Mining and earthworks focus means building envelope defects such as facade cracks and leakage are not its primary detection target; no inspection-specific lifecycle from permit submission to independent report publication; not aimed at a marketplace of partner inspectors.

The three products reviewed focus on capturing or analysing drone imagery. SmartDroneInspection focuses on coordinating a building inspection between independent parties, from partner qualification and assignment to report publication and payment.

## 4. Business Opportunity


Building owners and facility operators need periodic inspections of roofs, facades, and other exterior surfaces. Licensed drone pilots can provide this service using their own equipment.

When quotations, flight records, and reports are shared separately, it is harder for an owner to verify what was agreed or trace a finding back to its evidence.

A shared inspection record helps owners plan repeat inspections and gives Inspectors a record of completed work.

## 5. Software Product Vision

SmartDroneInspection gives building owners, Managers, and Partner Inspectors a shared record from quotation and assignment through report publication and payment. AI suggests defects from uploaded evidence. The Inspector confirms findings before they appear in an official report.

## 6. Project Scope & Limitations

The scope of SmartDroneInspection covers the end-to-end coordination platform across the four-role web application (`Customer`, `Manager`, `Inspector`, `Admin`), the `Customer`-only native mobile client, and the backend services with AI-assisted defect detection and retrieval across four main operational flows (`MF1`–`MF4`).

### 6.1 Major Features (`FE-01`–`FE-24`)

Twenty-four atomic product features define the delivered scope across the four main operational flows (`MF1`–`MF4`):

1. **`FE-01` — Account Authentication, OTP & 4-Role Access Control.** Customer account creation, password sign-in with lockout and email one-time-code verification, Customer mobile Google sign-in, session refresh management, self-service profile updates, bilingual UI, and strict four-role access boundaries across Administrators, Managers, Customers, and Inspectors.
2. **`FE-02` — Partner Inspector Application & Qualification Management.** Public partner application with mandatory front and back citizen ID (CCCD) photos and pilot-licence scan, safe duplicate-email handling, signed partner contract before Manager approval and account creation, pilot-licence qualification profiles, flight history logs, and automated expiry readiness checks.
3. **`FE-03` — Inspector-Owned Drone Registration & Fleet Management.** Administrator-configurable document and capability requirements, Inspector drone submission or renewal with required documents, at least one real photograph, weight classification, and active, maintenance, or retired serviceability states.
4. **`FE-04` — Interactive Location Map & No-Fly Zone Airspace Screening.** Interactive Vietnam map coordinate picker across web and customer mobile, coordinate validation, and airspace zone screening refusing prohibited locations while displaying advisory restricted-zone permit warnings.
5. **`FE-05` — Financial History & Revenue and Payment Ledger.** Role-scoped Customer payment history, Inspector payout and receivable ledger, and Manager platform revenue, commission, and deposit settlement views with strict cross-customer isolation.
6. **`FE-06` — Building Asset Registry & Reference Documents.** Building registry across six supported structural categories with structural specifications, plain-text ownership details, duplicate-free engineering reference documents, and permanent retirement locking.
7. **`FE-07` — Restricted Airspace Advisory Warning & Immediate Onboarding.** Customers can save buildings in clear and restricted zones. The restricted-zone advisory explains the permit requirement and links to official airspace rules. No-fly zones block building registration.
8. **`FE-08` — Service Requests, Inspection Checkpoints & VND Quotations.** Commercial request, checkpoint, and quotation workflow covering Administrator category-standard checkpoints, building default checkpoint seeding (locked once inspected), per-request checkpoint configuration, one-time or monthly recurring cadences (2–100 occurrences, 20-day lead time), single-Manager claim, and VND quotation negotiation.
9. **`FE-09` — Offline Signed Contract & Occurrence Dispatch Scheduling.** Word agreement templates, contract drafts and signed paper agreement recording, Admin-configurable online contract deposit via `Sepay VietQR` or `VNPay` with official PDF deposit receipt proof before dispatch, automatic creation of recurring inspection occurrences, cross-customer schedule-conflict and qualification checks before dispatch, bulk crew assignment, abort recovery, and mobile tracking parity.
10. **`FE-10` — Messaging (Order Chat, Partner Chat & Inspection Chat).** Separated Customer–Manager commercial order chat, Manager–Partner Inspector pre-dispatch coordination chat, and private Customer–Inspector per-inspection coordination chat supporting up to five verified attachments (`10 MiB` per file, `20 MiB` per message), Administrator exclusion, and read-only Manager contact cards.
11. **`FE-11` — Assignment Acceptance Timeout & Escalation Handling.** Administrator-configurable assignment acceptance deadline (default 24 hours) enforced automatically to cancel unaccepted dispatches, free crew schedules, return occurrences for reassignment, and notify the owning Manager.
12. **`FE-12` — System Notifications & Alert Center.** Reliable, duplicate-free bilingual (Vietnamese and English) in-app and email notifications across all operational workflows, single-action mark-all-as-read synchronization, unread counters, and permission-aware navigation links.
13. **`FE-13` — Flight Permit Upload & Self-Attestation Gate.** Mission flight permit upload (`<= 25 MB` verified file with permit number, issuing authority, validity dates, and drone serial) immediately marking the permit ready via assigned Inspector self-attestation, automatic invalidation requiring re-upload if the drone changes or the schedule moves outside the permit window, pre-session enforcement, and read-only Manager and Administrator permit audit views.
14. **`FE-14` — On-Site Field Session & Flight Telemetry.** Field session lifecycle (start, complete, or reasoned abort reopening or preserving partial field progress), multi-sortie flight tracking, read-only ground-station telemetry and GPS trace capture during the assigned Inspector's active session, imported flight-log and manual flight declarations, role dashboards, and Inspector schedule calendar. The owning Customer can view flight data once the inspection report is published.
15. **`FE-15` — Field Evidence Intake & Chunked Video Processing Pipeline.** Metadata-preserving photo intake with automatic upright sizing and thumbnails, duplicate filename auto-numbering, resumable `2 GiB` chunked MP4 video uploads, background playback optimization, and secure time-limited video streaming.
16. **`FE-16` — AI Defect Detection & Findings Confirmation.** Automated detection of five building defect classes (crack, leakage, abscission, corrosion, bulge) on photos and video frames (`70%` default auto-confirm setting), optional secondary vision fallback respecting user opt-out, confirmation status filters (`All active`, `Unconfirmed`, `Confirmed`), explicit Inspector baseline confirmation, and fresh re-inspection evidence checks.
17. **`FE-17` — AI Case & Standard Retrieval, Note Drafting & Report Summary.** Customer-isolated `DroneKnowledgeAI` recommendation advisor retrieving relevant historical defect cases and engineering standards with keyword fallback, finding-level `Draft note with AI` and batch `Draft all notes`, collapsible mobile references, and AI executive summary grounding.
18. **`FE-18` — Inspection Report Compilation, Independent Review & Official Publication.** The Inspector submits a report based on confirmed findings and may withdraw it before review. An independent Manager returns it with reasons or publishes it by approving it. The Customer can download the published PDF. The system keeps earlier versions for reference.
19. **`FE-19` — Customer Report Acceptance & Clarification Workflow.** Customer review of published inspection reports, structured Customer and Manager Inspector rating against Administrator-configured criteria, formal deliverable acceptance gating commercial invoicing, and Customer-only pre-acceptance clarification requests.
20. **`FE-20` — Online Service Fee Payment (`Sepay` VietQR & `VNPay`).** Online checkout via Sepay (VietQR) and VNPay with verified gateway callbacks, unresolved order protection, and authorized manual payment fallback when gateways are disabled.
21. **`FE-21` — Payment Deadlines, Invoices & Payment Document Management.** Acceptance-stamped payment due deadline (default 15 days), single daily overdue reminder without revoking report access, and downloadable non-tax-invoice payment notice and receipt PDFs across web and mobile.
22. **`FE-22` — Partner Inspector Payout Reconciliation.** Post-publication Customer settlement unlocks Partner Inspector payout eligibility, followed by Manager payout reconciliation turning eligible balances into recorded disbursements via Sepay VietQR or manual bank transfer references with duplicate-payout prevention and active refund-hold caps.
23. **`FE-23` — Evidence-Backed Refunds & Receivable Recovery.** Refund initiation holding unpaid payouts, completion after external bank transfer with balanced three-bucket commission-only financial allocations, refund allocation reconciliation, and separate Inspector receivable recovery tracking.
24. **`FE-24` — Post-Remediation Re-inspection & Defect Verification.** Follow-up re-inspection creation linked to a published report, three-way defect verification (`Resolved`, `Unresolved`, `Inconclusive`), `Resolved` verdict expiry tracking with early warning banners, and Customer Mobile parity.

### 6.2 Limitations & Exclusions

- **`LI-1` — No aircraft control.** The platform does not pilot, steer, or command any aircraft. It records the governance around a flight — who is assigned, whose licence is valid, which permit the Inspector self-attested — and leaves the flight itself to the licensed human pilot.
- **`LI-2` — Buildings only.** The supported categories are high-rise office and curtain-wall towers, residential apartment towers, commercial malls and podiums, industrial factories and warehouses, hotel, hospital and public complexes, and telecom rooftop masts with antenna structures. Bridges, transmission towers, solar farms, roads, dams, tunnels, ports, and pipelines are outside the delivered scope, and the defect classes and inspection checkpoints shipped with this release are building-specific.
- **`LI-3` — No corrective maintenance module.** Work orders, repair-scope advisory, repair execution, completion reporting, maintenance acceptance, and cost reconciliation are outside the delivered scope. What the platform does provide is a re-inspection loop opened against a published report, in which each originally confirmed defect is re-assessed as resolved, unresolved, or inconclusive. That loop reuses the request, dispatch, field, and reporting flows rather than adding a maintenance flow.
- **`LI-4` — Detection is advisory.** Candidate findings and the drafted narrative summary are advisory output. A human must confirm every finding, self-attest every mission permit, and publish every report. No automated output becomes an official decision.
- **`LI-5` — No photogrammetric reconstruction.** Evidence is reviewed as individual photographs and video. Three-dimensional modelling, volumetric measurement, and change detection across flights are not provided.
- **`LI-6` — Advisory use of DroneKnowledgeAI.** The system suggests relevant inspection standards and similar defect cases during findings review and in the report summary. Retrieval is scoped to each Customer, with anonymized benchmarks available as references. The Inspector decides which findings to confirm.
- **`LI-7` — Mobile is Customer-only.** The native mobile application admits `Customer` accounts only. Field capture, permit handling, and report preparation are performed by inspectors in the operations web portal.
- **`LI-8` — Recorded status is not legal clearance.** An airspace screening result, a self-attested permit, and a published report are the platform's own governance records. They are not government flight authorisation, and they do not transfer any aviation or structural obligation away from the licensed pilot or the responsible engineer.
