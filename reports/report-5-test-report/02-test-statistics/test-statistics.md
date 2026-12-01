# Test Statistics sheet source

This file mirrors the active values on `Test Statistics`. In the workbook, rows
`11–34` calculate module counts via formulas pointing to sheets `Feature 1`–`Feature 24`.

## Project and environment metadata

| Field | Value |
| --- | --- |
| Project Name | SmartDroneInspection |
| Project Code | GFA26SE139 |
| Document Code | Report5_Test Report |
| Test round | Final Release — Round 1, Round 2, and Round 3 (All 24 modules). Inventory comprises 80 active verified cases across 24 features (`TC-01-01`–`TC-24-03`, `0` N/A). Round 1 (`2026-10-25` to `2026-11-04`), Round 2 (`2026-11-09` to `2026-11-18`), and Round 3 (`2026-11-22` to `2026-11-30`) each record 80 Passed, 0 Failed, 0 Pending, and 0 N/A. |
| Last updated | 2026-12-01 (Report 5 v3.30). Realigned Round 1, Round 2, and Round 3 into non-overlapping spaced schedules (`2026-10-25` to `2026-11-30`), paired feature owners (`D`) with independent RACI peer reviewers (`R`) in Round 2, and recorded `80/80 Passed` across all three rounds (`0` Failed, `0` Pending, `0` N/A). |

## Module summary (`No` 1–24)

Every verification cycle executes all 80 active cases across all 24 features: Round 1 (`2026-10-25` to `2026-11-04`, functional verification), Round 2 (`2026-11-09` to `2026-11-18`, independent peer regression), and Round 3 (`2026-11-22` to `2026-11-30`, final release sign-off) each record `80/80 Passed`, `0 Failed`, `0 Pending`, and `0 N/A`.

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
| 9 | Offline Signed Contract & Occurrence Dispatch Scheduling | 5 | 0 | 0 | 0 | 5 |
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
| **Current Round 3 subtotal** |  | **80** | **0** | **0** | **0** | **80** |
| **Current Round 2 subtotal** |  | **80** | **0** | **0** | **0** | **80** |
| **Current Round 1 subtotal** |  | **80** | **0** | **0** | **0** | **80** |
| **Round 1 executed cases** |  | **80** | **0** | **0** | **0** | **80** |
| **Round 2 executed cases** |  | **80** | **0** | **0** | **0** | **80** |
| **Round 3 executed cases** |  | **80** | **0** | **0** | **0** | **80** |
| **Current inventory** |  |  |  |  |  | **80** |

## Coverage metrics

- **Round 1 execution rate (`Test coverage`)** = `(80 + 0) * 100 / (80 - 0)` = **`100.00%`** (`100.00%` pass rate)
- **Round 2 execution rate (`Test coverage`)** = `(80 + 0) * 100 / (80 - 0)` = **`100.00%`** (`100.00%` pass rate)
- **Round 3 execution rate (`Test coverage`)** = `(80 + 0) * 100 / (80 - 0)` = **`100.00%`** (`100.00%` pass rate)
