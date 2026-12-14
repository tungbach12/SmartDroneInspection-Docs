# Report 5 — Test Report

Version 3.41 covers 80 acceptance cases on 24 feature sheets. The team recorded 80 passes in each of three rounds. See the [case index](01-test-cases/test-case-list.md), [statistics](02-test-statistics/test-statistics.md) and [layout](template-layout.md).

## Feature ownership

| FE | Report 3 § | Report 3 feature title | Owner | Cases |
| --- | --- | --- | --- | ---: |
| `FE-01` | `3.2` | Account Authentication, OTP & 4-Role Access Control | Trần Hoàng Trung Hiếu (`SE184212`) | 3 |
| `FE-02` | `3.3` | Partner Inspector Application & Qualification Management | Trần Hoàng Trung Hiếu (`SE184212`) | 3 |
| `FE-03` | `3.4` | Inspector-Owned Drone Registration & Fleet Management | Trần Hoàng Trung Hiếu (`SE184212`) | 3 |
| `FE-04` | `3.5` | Interactive Location Map & No-Fly Zone Airspace Screening | Trần Hoàng Trung Hiếu (`SE184212`) | 3 |
| `FE-05` | `3.6` | Financial History & Revenue/Payment Ledger | Trần Hoàng Trung Hiếu (`SE184212`) | 3 |
| `FE-06` | `3.7` | Building Asset Registry & Reference Documents | Trần Hoàng Trung Hiếu (`SE184212`) | 3 |
| `FE-07` | `3.8` | Restricted Airspace Advisory Warning & Immediate Onboarding | Trần Hoàng Trung Hiếu (`SE184212`) | 3 |
| `FE-08` | `3.9` | Service Requests, Inspection Checkpoints & VND Quotations | Phùng Trung Quốc (`SE170027`) | 6 |
| `FE-09` | `3.10` | Offline Signed Contract & Occurrence Dispatch Scheduling | Phùng Trung Quốc (`SE170027`) | 8 |
| `FE-10` | `3.11` | Three-Channel Messaging (Order Chat, Partner Chat & Inspection Chat) | Phùng Trung Quốc (`SE170027`) | 3 |
| `FE-11` | `3.12` | Assignment Acceptance Timeout & Escalation Handling | Phùng Trung Quốc (`SE170027`) | 2 |
| `FE-12` | `3.13` | System Notifications & Alert Center | Phùng Trung Quốc (`SE170027`) | 3 |
| `FE-13` | `3.14` | Flight Permit Upload & Self-Attestation Gate | Trần Tùng Bách (`SE180220`) | 4 |
| `FE-14` | `3.15` | On-Site Field Session & SmartDroneHub Telemetry | Trần Tùng Bách (`SE180220`) | 3 |
| `FE-15` | `3.16` | Field Evidence Intake & Chunked Video Processing Pipeline | Trần Tùng Bách (`SE180220`) | 3 |
| `FE-16` | `3.17` | AI Defect Detection & Findings Confirmation | Trần Tùng Bách (`SE180220`) | 3 |
| `FE-17` | `3.18` | AI Case & Standard Retrieval (Semantic RAG), Note Drafting & Report Summary | Trần Tùng Bách (`SE180220`) | 3 |
| `FE-18` | `3.19` | Inspection Report Compilation, Independent Review & Official Publication | Trần Tùng Bách (`SE180220`) | 3 |
| `FE-19` | `3.20` | Customer Report Acceptance & Clarification Workflow | Trương Thái Như (`SE180082`) | 3 |
| `FE-20` | `3.21` | Online Service Fee Payment (`Sepay` VietQR & `VNPay`) | Trương Thái Như (`SE180082`) | 3 |
| `FE-21` | `3.22` | Payment Deadlines, Invoices & Payment Document Management | Trương Thái Như (`SE180082`) | 3 |
| `FE-22` | `3.23` | Partner Inspector Payout Reconciliation | Trương Thái Như (`SE180082`) | 3 |
| `FE-23` | `3.24` | Evidence-Backed Refunds & Receivable Recovery | Trương Thái Như (`SE180082`) | 3 |
| `FE-24` | `3.25` | Post-Remediation Re-inspection & Defect Verification | Trương Thái Như (`SE180082`) | 3 |

## Editing workflow

1. Edit the feature file under `03-features/`. Give each case a unique sequential ID, one observable result and up to four numbered actions separated by `<br>`.
2. Record the outcome, date and tester for each executed round. Keep unexecuted cases pending with blank dates and names.
3. Synchronize the index, totals and cover metadata with the feature sheets.
4. Run `python -I -m unittest discover -s tools/tests -p "test_report5*.py" -v` from the repository root.
5. Run `python -I tools/export_report5.py` to generate the workbook. Keep the supplied template intact.
