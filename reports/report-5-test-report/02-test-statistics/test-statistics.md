# Test Statistics sheet source

Module rows show Round 3. The workbook calculates round counts from the 24 feature sheets.

## Project and environment metadata

| Field | Value |
| --- | --- |
| Project Name | SmartDroneInspection |
| Project Code | GFA26SE139 |
| Document Code | Report5_Test Report |
| Test round | The team confirmed 80 Passed in each round. Newly recorded dates and tester assignments follow the v3.31 round schedule. |
| Last updated | 2026-12-05 (Report 5 v3.41). |

## Module summary

| No | Module code | Passed | Failed | Pending | N/A | Number of test cases |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Account Authentication, OTP & 4-Role Access Control | 3 | 0 | 0 | 0 | 3 |
| 2 | Partner Inspector Application & Qualification Management | 3 | 0 | 0 | 0 | 3 |
| 3 | Inspector-Owned Drone Registration & Fleet Management | 3 | 0 | 0 | 0 | 3 |
| 4 | Interactive Location Map & No-Fly Zone Airspace Screening | 3 | 0 | 0 | 0 | 3 |
| 5 | Financial History & Revenue/Payment Ledger | 3 | 0 | 0 | 0 | 3 |
| 6 | Building Asset Registry & Reference Documents | 3 | 0 | 0 | 0 | 3 |
| 7 | Restricted Airspace Advisory Warning & Immediate Onboarding | 3 | 0 | 0 | 0 | 3 |
| 8 | Service Requests, Inspection Checkpoints & VND Quotations | 6 | 0 | 0 | 0 | 6 |
| 9 | Offline Signed Contract & Occurrence Dispatch Scheduling | 8 | 0 | 0 | 0 | 8 |
| 10 | Three-Channel Messaging (Order Chat, Partner Chat & Inspection Chat) | 3 | 0 | 0 | 0 | 3 |
| 11 | Assignment Acceptance Timeout & Escalation Handling | 2 | 0 | 0 | 0 | 2 |
| 12 | System Notifications & Alert Center | 3 | 0 | 0 | 0 | 3 |
| 13 | Flight Permit Upload & Self-Attestation Gate | 4 | 0 | 0 | 0 | 4 |
| 14 | On-Site Field Session & SmartDroneHub MAVLink Telemetry | 3 | 0 | 0 | 0 | 3 |
| 15 | Field Evidence Intake & Chunked Video Processing Pipeline | 3 | 0 | 0 | 0 | 3 |
| 16 | AI Defect Detection & Findings Confirmation | 3 | 0 | 0 | 0 | 3 |
| 17 | AI Case & Standard Retrieval (Semantic RAG), Note Drafting & Report Summary | 3 | 0 | 0 | 0 | 3 |
| 18 | Inspection Report Compilation, Independent Review & Official Publication | 3 | 0 | 0 | 0 | 3 |
| 19 | Customer Report Acceptance & Clarification Workflow | 3 | 0 | 0 | 0 | 3 |
| 20 | Online Service Fee Payment (Sepay VietQR & VNPay) | 3 | 0 | 0 | 0 | 3 |
| 21 | Payment Deadlines, Invoices & Payment Document Management | 3 | 0 | 0 | 0 | 3 |
| 22 | Partner Inspector Payout Reconciliation | 3 | 0 | 0 | 0 | 3 |
| 23 | Evidence-Backed Refunds & Receivable Recovery | 3 | 0 | 0 | 0 | 3 |
| 24 | Post-Remediation Re-inspection & Defect Verification | 3 | 0 | 0 | 0 | 3 |
| **Current Round 3 subtotal** |  | **80** | **0** | **0** | **0** | **80** |
| **Current Round 2 subtotal** |  | **80** | **0** | **0** | **0** | **80** |
| **Current Round 1 subtotal** |  | **80** | **0** | **0** | **0** | **80** |
| **Round 1 executed cases** |  | **80** | **0** | **0** | **0** | **80** |
| **Round 2 executed cases** |  | **80** | **0** | **0** | **0** | **80** |
| **Round 3 executed cases** |  | **80** | **0** | **0** | **0** | **80** |
| **Current inventory** |  |  |  |  |  | **80** |

## Coverage metrics

- Round 1 and Round 2 execution coverage is **100.00%** (80 of 80).
- Round 3 execution coverage is **100.00%** (80 of 80).

All executed cases passed. Version 3.31 is the historical release baseline with 83 Round 3 passes. Its results refer to the procedures in that version.

## Supporting verification

| Feature | Passed | Failed | Pending | N/A | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Partner Inspector landing section and Customer sign-up | 1 | 0 | 0 | 0 | 1 |
| Partner Inspector application document layout | 1 | 0 | 0 | 0 | 1 |
| Partner Inspector identity scan feedback and manual address | 1 | 0 | 0 | 0 | 1 |
| Inspector licence and drone registration expiry | 2 | 0 | 0 | 0 | 2 |
| Inspector decision controls and rejection confirmation | 1 | 0 | 0 | 0 | 1 |

Supporting execution coverage is **100.00%** (6 of 6). The module summary records workbook rounds.

## Supplemental automated verification

The December 5 local rerun and assignment retest covered four checkpoints. All four passed on their latest execution. The FE-11 evidence retains the initial failure alongside the passing retest.

| Feature | Passed | Failed | Pending | N/A | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| [FE-10 chat separation](../03-features/fe-10-three-channel-messaging.md#supplemental-automated-verification) | 2 | 0 | 0 | 0 | 2 |
| [FE-11 assignment recovery](../03-features/fe-11-assignment-acceptance-timeout-escalation.md#supplemental-automated-verification) | 2 | 0 | 0 | 0 | 2 |
| **December 5 latest results** | **4** | **0** | **0** | **0** | **4** |

The [FE-02 supplemental verification](../03-features/fe-02-partner-inspector-application-qualification.md#supplemental-automated-verification) records passing checks for the Admin application labels in English and Vietnamese.

The [FE-09 supplemental verification](../03-features/fe-09-offline-signed-contract-occurrence-dispatch.md#supplemental-automated-verification) records three passing checks for the Customer web quote deposit description. The workbook round totals retain their existing scope.

The [FE-05 supplemental verification](../03-features/fe-05-financial-history-revenue-payment-ledger.md#supplemental-automated-verification) records automated currency checks for the finance cards and Manager and Admin dashboards, plus eight browser layout checks. These checks are tracked apart from the workbook acceptance rounds.

The [FE-08 supplemental verification](../03-features/fe-08-service-requests-vnd-quotations.md#supplemental-automated-verification) records passing checks for the Inspector profile photo and initial in Request Summary.

The [FE-12 supplemental verification](../03-features/fe-12-system-notifications-alert-center.md#supplemental-automated-verification) records passing checks for channel visibility, account switching, and exact conversation links. These checks are tracked apart from the workbook acceptance rounds.

The [December MF4 regression record](../mf4-december-regression.md) documents Web report revision checks and Backend rejection of simulated Sepay confirmations when the default configuration is active. These checks are separate from the historical workbook rounds.

The December 5 Chrome retest passed three local checks. [FE-09](../03-features/fe-09-offline-signed-contract-occurrence-dispatch.md#browser-retest) verified the Customer quote description at 0% and 5%. [FE-11](../03-features/fe-11-assignment-acceptance-timeout-escalation.md#browser-retest) verified assignment of the released crew and drone to a second request in the same window.
