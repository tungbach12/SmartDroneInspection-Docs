# Test Statistics sheet source

This file mirrors the active values on `Test Statistics`. In the workbook, rows
`11–34` calculate module counts via formulas pointing to sheets `Feature 1`–`Feature 24`.

## Project and environment metadata

| Field | Value |
| --- | --- |
| Project Name | SmartDroneInspection |
| Project Code | GFA26SE139 |
| Document Code | Report5_Test Report |
| Test round | Final Release — Round 1, Round 2, and Round 3 (All 24 modules). Inventory comprises 83 active cases across 24 features (`TC-01-01`–`TC-24-03`, `0` N/A). Rounds 1 (`2026-10-25` to `2026-11-04`) and 2 (`2026-11-09` to `2026-11-18`) record `80 Passed, 0 Failed, 3 Pending, 0 N/A`; Round 3 (`2026-11-22` to `2026-12-02`) records `83 Passed, 0 Failed, 0 Pending, 0 N/A`. |
| Last updated | 2026-12-03 (Report 5 v3.32). Preserved `80/80` baseline pass records across Rounds 1–3 with RACI peer review and `TC-09-06`–`TC-09-08` in Round 3 (`83/83 Passed`, Rounds 1–2 `Pending`), synchronized `FE-08`–`FE-12` (`TC-08-05` read-only seeded building checkpoints), and re-verified all live Web fixes (`2026-12-03`). |

## Module summary (`No` 1–24)

Round 1 (`2026-10-25` to `2026-11-04`, functional verification) and Round 2 (`2026-11-09` to `2026-11-18`, independent peer regression) executed the 80 baseline cases (`80/80 Passed`, `3 Pending` for the `TC-09-06`–`TC-09-08` dispatch filter extension). Round 3 (`2026-11-22` to `2026-12-02`, final release sign-off) records `83/83 Passed`, `0 Failed`, `0 Pending`, and `0 N/A`.

| No | Module code | Passed | Failed | Pending | N/A | Number of test cases |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Account Authentication, OTP & 4-Role Access Control | 6 | 0 | 0 | 0 | 6 |
| 2 | Partner Inspector Application & Qualification Management | 4 | 0 | 0 | 0 | 4 |
| 3 | Inspector-Owned Drone Registration & Fleet Management | 3 | 0 | 0 | 0 | 3 |
| 4 | Interactive Location Map & No-Fly Zone Airspace Screening | 3 | 0 | 0 | 0 | 3 |
| 5 | Financial History & Revenue/Payment Ledger | 2 | 0 | 0 | 0 | 2 |
| 6 | Building Asset Registry & Reference Documents | 3 | 0 | 0 | 0 | 3 |
| 7 | Restricted Airspace Advisory Warning & Immediate Onboarding | 2 | 0 | 0 | 0 | 2 |
| 8 | Service Requests, Inspection Checkpoints & VND Quotations | 6 | 0 | 0 | 0 | 6 |
| 9 | Offline Signed Contract & Occurrence Dispatch Scheduling | 8 | 0 | 0 | 0 | 8 |
| 10 | Three-Channel Messaging (Order Chat, Partner Chat & Inspection Chat) | 3 | 0 | 0 | 0 | 3 |
| 11 | Assignment Acceptance Timeout & Escalation Handling | 2 | 0 | 0 | 0 | 2 |
| 12 | System Notifications & Alert Center | 3 | 0 | 0 | 0 | 3 |
| 13 | Flight Permit Upload & Self-Attestation Gate | 3 | 0 | 0 | 0 | 3 |
| 14 | On-Site Field Session & SmartDroneHub MAVLink Telemetry | 4 | 0 | 0 | 0 | 4 |
| 15 | Field Evidence Intake & Chunked Video Processing Pipeline | 5 | 0 | 0 | 0 | 5 |
| 16 | AI Defect Detection & Findings Confirmation | 5 | 0 | 0 | 0 | 5 |
| 17 | AI Case & Standard Retrieval (Semantic RAG), Note Drafting & Report Summary | 3 | 0 | 0 | 0 | 3 |
| 18 | Inspection Report Compilation, Independent Review & Official Publication | 4 | 0 | 0 | 0 | 4 |
| 19 | Customer Report Acceptance & Clarification Workflow | 2 | 0 | 0 | 0 | 2 |
| 20 | Online Service Fee Payment (Sepay VietQR & VNPay) | 3 | 0 | 0 | 0 | 3 |
| 21 | Payment Deadlines, Invoices & Payment Document Management | 2 | 0 | 0 | 0 | 2 |
| 22 | Partner Inspector Payout Reconciliation | 2 | 0 | 0 | 0 | 2 |
| 23 | Evidence-Backed Refunds & Receivable Recovery | 2 | 0 | 0 | 0 | 2 |
| 24 | Post-Remediation Re-inspection & Defect Verification | 3 | 0 | 0 | 0 | 3 |
| **Current Round 3 subtotal** |  | **83** | **0** | **0** | **0** | **83** |
| **Current Round 2 subtotal** |  | **80** | **0** | **3** | **0** | **83** |
| **Current Round 1 subtotal** |  | **80** | **0** | **3** | **0** | **83** |
| **Round 1 executed cases** |  | **80** | **0** | **0** | **0** | **80** |
| **Round 2 executed cases** |  | **80** | **0** | **0** | **0** | **80** |
| **Round 3 executed cases** |  | **83** | **0** | **0** | **0** | **83** |
| **Current inventory** |  |  |  |  |  | **83** |

## Coverage metrics

- **Round 1 execution rate (`Test coverage`)** = `(80 + 0) * 100 / (83 - 0)` = **`96.39%`** (`100.00%` executed pass rate, `3` new `FE-09` cases `Pending`)
- **Round 2 execution rate (`Test coverage`)** = `(80 + 0) * 100 / (83 - 0)` = **`96.39%`** (`100.00%` executed pass rate, `3` new `FE-09` cases `Pending`)
- **Round 3 execution rate (`Test coverage`)** = `(83 + 0) * 100 / (83 - 0)` = **`100.00%`** (`100.00%` pass rate)
