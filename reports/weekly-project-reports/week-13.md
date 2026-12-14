# Project Report — Week 13

**Project name:** SmartDroneInspection: AI-powered Infrastructure Inspection Management Platform
**Group:** FA26SE112
**Reporting period:** 30 November–6 December 2026
**Team members:** Trần Hoàng Trung Hiếu, Phùng Trung Quốc, Trần Tùng Bách, Trương Thái Như

> Week 13 completed final release stabilization through 4 December 2026: mandatory front/back citizen ID uploads, online-only contract deposits with PDF receipts, commission-only settlement with accurate deposit deduction, real-time WebSocket updates, the zero-setup `SmartDroneHub` Windows tray telemetry bridge, and final export and verification of Reports 1–7 and all 80 acceptance test cases across three rounds.

## I. Status Report

| # | Project Task | In-charge | Status | Notes (Work Item in Details) |
|---:|---|---|---|---|
| 1 | Mandatory Citizen ID Front/Back Photos on Signup (`Backend`, `Web`, `Docs`) | Trần Hoàng Trung Hiếu | Completed | Required both front and back citizen ID (`CCCD`) photos on Partner Inspector registration, simplified web sign-in/sign-up UI, and updated Reports 3–5. |
| 2 | Final Submission & Self-Evaluation Coordination (`Docs`) | Trần Hoàng Trung Hiếu | Completed | Reviewed final report package (`Reports 1–7`), confirmed member role/contribution summaries in the self-evaluation form, and coordinated handover readiness. |
| 3 | Online-Only Contract Deposit & PDF Deposit Receipt (`Backend`, `Web`, `Mobile`, `Docs`) | Phùng Trung Quốc | Completed | Enforced online contract deposit settlement (`Sepay VietQR` or `VNPay`) with official PDF deposit receipt previews before dispatch across Web and Mobile. |
| 4 | Stakeholder Modals, Contract Replacement & Cancellation Sync (`Backend` & `Web`) | Phùng Trung Quốc | Completed | Added read-only Customer and Inspector contact modals, signed contract scan replacement before dispatch, Cancel draft reset, and partial cancellation sync. |
| 5 | Decline Recovery, Bilingual Alerts & Notification Links (`Backend` & `Web`) | Phùng Trung Quốc | Completed | Hardened assignment decline recovery (`Pending reassignment`), localized notifications, fixed deep links, and aligned `MF1`/`MF2` grouping across Reports 1–7. |
| 6 | Final SRS Context Diagram & Live `MF2` Verification (`Docs`) | Phùng Trung Quốc | Completed | Redrew the SRS Context diagram and completed live browser verification and Round 3 sign-off for `FE-08`–`FE-12` in Report 5 v3.32. The consolidated case register is Report 5 v3.41. |
| 7 | Post-Flight Edits, Partner Escalation & Unified Dispatch (`Backend`, `Web`, `Mobile`) | Trần Tùng Bách | Completed | Enabled post-flight edits, `Need help?` Partner Chat escalation, overdue/abort dispatch recovery, unified crew dispatch modal, and Mobile Customer parity. |
| 8 | Commission-Only Settlement & Real-Time WebSocket Sync (`Backend`, `Web`, `Mobile`, `Docs`) | Trần Tùng Bách | Completed | Switched settlement to a clean commission-only ledger across all clients, ordered Customer payment before Partner payout, and added live WebSocket status updates. |
| 9 | Zero-Setup `SmartDroneHub` Windows Tray Telemetry Bridge (`Backend` & `Web`) | Trần Tùng Bách | Completed | Built a one-click `SmartDroneHub` Windows tray bridge for live drone telemetry, auto-created Flight 1 on session start, shortened AI prompts, and added theme presets. |
| 10 | Final Reports 1–7 Export & Acceptance Verification (`Docs`) | Trần Tùng Bách | Completed | Reorganized Report 4 SDD and Report 6 Web Manual, rationalized Report 5 to 80 atomic cases (`80/80 Passed` across 3 rounds), tightened Word layout, and exported Reports 1–7. |
| 11 | Deposit Deduction & Commission Balance Fixes (`Backend`, `Web`, `Mobile`, `Docs`) | Trương Thái Như | Completed | Deducted paid online contract deposits consistently in remaining balance calculations and PDF notices/receipts across Backend, Web, and Customer Mobile. |
| 12 | `MF4` Acceptance, Payout & Refund Hardening (`Backend`, `Web`, `Mobile`) | Trương Thái Như | Completed | Hardened edge-case validation and role masking across report acceptance, Partner payout disbursement, and refund allocation workflows. |
| 13 | Round 3 Final Financial Verification (`FE-20`, `FE-21`, `FE-22`) | Trương Thái Như | Completed | Completed Round 3 acceptance testing for online payments, payment deadlines and documents, and Partner Inspector payouts. |

## II. Project Issues

| # | Project Issue | Owner | Status | Notes (Solution, Suggestion, etc.) |
|---:|---|---|---|---|
| 1 | Remaining balance invoices and PDFs needed to reflect online deposits after moving to commission-only settlement | Trương Thái Như & Trần Tùng Bách | Resolved | Updated settlement calculations and PDF documents across Backend, Web, and Mobile to deduct confirmed deposits accurately. |
| 2 | Connecting `SmartDroneHub` telemetry required manual steps before starting field flights | Trần Tùng Bách | Resolved | Delivered the zero-setup `SmartDroneHub` Windows tray bridge with automatic Flight 1 creation and clean telemetry reset when flights are deleted. |
| 3 | Bundled test cases and forced page breaks affected readability in exported Word and Excel reports | Trần Tùng Bách & Phùng Trung Quốc | Resolved | Refactored Report 5 into 80 atomic test scenarios (`80/80 Passed`) and cleaned Word pagination and diagram styling across Reports 1–7. |

## III. Next Week Plan

| # | Project Work Item | In-charge | Deadline | Notes (Task Details, etc.) |
|---:|---|---|---|---|
| 1 | Export complete weekly report workbooks (Weeks 1–13) and archive final deliverables | Trần Tùng Bách & Trương Thái Như | 5 Dec 2026 | Regenerate weekly Excel deliverables (`week-01`–`week-13`) and verify clean packaging with Reports 1–7. |
| 2 | Finalize defence slide deck and run full 4-role rehearsal walkthrough | All Members | 6 Dec 2026 | Rehearse end-to-end live demo across Web (`Admin`, `Manager`, `Customer`, `Inspector`), Customer Mobile, and `SmartDroneHub` bridge. |
| 3 | Deliver Capstone thesis defence and complete repository handover | All Members | Week 14 | Present final system and verification evidence to the evaluation council. |

## IV. Other Project Matters/Suggestions

| # | Project Matter/Suggestions | Raised By | Date | Notes |
|---:|---|---|---|---|
| 1 | All 24 features, 80 acceptance tests across 3 rounds (`80/80 Passed`), automated suites (`1,145` backend, `941+` web, `74` mobile), and Reports 1–7 are verified | Trần Hoàng Trung Hiếu | 4 Dec 2026 | Code and documentation are synchronized and ready for final defence and submission. |
