# Test Statistics sheet source

This file mirrors the active values on `Test Statistics`. In the workbook, rows
`11–34` calculate module counts via formulas pointing to sheets `Feature 1`–`Feature 24`.

## Project and environment metadata

| Field | Value |
| --- | --- |
| Project Name | SmartDroneInspection |
| Project Code | GFA26SE139 |
| Document Code | Report5_Test Report |
| Test round | Final Release — Round 3 (All 24 modules). Inventory comprises 80 active verified cases across 24 features (`TC-01-01`–`TC-24-03`, 0 N/A). Round 1 retains 44 Passed, 0 Failed, 6 Pending, 30 N/A; Round 3 records 80 Passed, 0 Failed, 0 Pending, 0 N/A. |
| Last updated | 2026-11-30 (Report 5 v3.31). Incorporated verified revised quotation, final payment, receipt, and Inspector payout coverage into existing case IDs. Web regressions verified exact manual collection, the amount-due label with a 25% deposit, PDF notice access, and the post-payment payout gate. All 80 cases and round totals remain intact. |

The focused MF4 Web run passed all 32 checks. The full Web run remains **Failed**: 905 passed, six failed, and four skipped. The same six failures reproduce on the unchanged baseline and concern report review controls, report draft feedback, and inspection list fee formatting. These suite results are separate from the 80 workbook cases and do not clear the full Web verification gate.

The 30 November Backend integration run passed all three tests, including a single 8,000,000 VND transaction checked through the Admin, Customer, Manager, and Inspector payment APIs. The accepted 25% deposit stayed at 2,000,000 VND after Admin restored the default to 30%; the final installment stayed at 6,000,000 VND. The Customer notice and receipt matched these figures. The Manager and assigned Inspector saw the same 6,120,000 VND payout after it was recorded. The original run exposed a fixed percentage in the early payout warning. The follow-up Backend run passed all 96 tests. For the 25% case, manual payout remained blocked while 6,000,000 VND was outstanding. The Sepay VietQR payout test also rejected early payout. Both checks verified the warning asks for the outstanding balance without quoting a fixed percentage. The Backend runs used synthetic data and did not exercise role screens or move money. Evidence supplements `TC-09-02`, `TC-20-02`, `TC-21-02`, and `TC-22-02` without changing any workbook round status.

## Module summary (`No` 1–24)

The historical Round 1 subtotal is 53 cases (44/53 Passed). Final Release Round 3 executes all 80 active cases across all 24 features (`80/80 Passed`, `0 Failed`, `0 Pending`, and `0 N/A`).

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
| **Current Round 1 subtotal** |  | **44** | **0** | **6** | **30** | **80** |
| **Historical Round 1 subtotal** |  | **44** | **0** | **6** | **3** | **53** |
| **Historical Review 2 baseline (original eight-feature snapshot)** |  | **60** | **0** | **4** | **0** | **64** |
| **Historical implementation-specific pending** |  | **0** | **0** | **1** | **0** | **1** |
| **Round 3 executed cases** |  | **80** | **0** | **0** | **0** | **80** |
| **V29 Round 3 cases** |  | **2** | **0** | **0** | **0** | **2** |
| **Current inventory** |  |  |  |  |  | **80** |

## Coverage metrics

- **Round 3 execution rate (`Test coverage`)** = `(80 + 0) * 100 / (80 - 0)` = **`100.00%`**
- **Round 3 pass rate (`Test successful coverage`)** = `80 * 100 / (80 - 0)` = **`100.00%`**
- **Round 1 execution rate (historical reference)** = `(44 + 0) * 100 / (80 - 30)` = **`88.00%`**
