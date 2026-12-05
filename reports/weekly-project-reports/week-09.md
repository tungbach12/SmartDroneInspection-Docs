# Project Report — Week 9

**Project name:** SmartDroneInspection: AI-powered Infrastructure Inspection Management Platform
**Group:** FA26SE112
**Reporting period:** 2–8 November 2026
**Team members:** Trần Hoàng Trung Hiếu, Phùng Trung Quốc, Trần Tùng Bách, Trương Thái Như

> Week 9 integrated `VNPay` online payments and `SmartDroneHub` live telemetry/video synchronization, streamlined report publication and occurrence-level billing, completed Round 1 testing, and prepared the Review 2 package.

## I. Status Report

| # | Project Task | In-charge | Status | Notes (Work Item in Details) |
|---:|---|---|---|---|
| 1 | Password Policy Simplification & Workforce Filtering (`Backend` & `Web`) | Trần Hoàng Trung Hiếu | Completed | Simplified user password rules to 8+ characters and excluded Customer accounts from internal workforce management lists. |
| 2 | Location Map Pin Picker & Customer UI Polish (`Web`) | Trần Hoàng Trung Hiếu | Completed | Added an interactive map pin picker for building coordinates and refined Customer portal views. |
| 3 | Round 1 Testing (`FE-05`) & Review 2 Preparation (`Docs`) | Trần Hoàng Trung Hiếu | Completed | Verified financial history views in Round 1 (`FE-05`) and prepared `WF-01` demo scenarios and design review notes for Review 2. |
| 4 | Review 2 Demo Preparation & `WF-02` Cross-Check (`Docs`) | Phùng Trung Quốc | Completed | Reviewed SRS/Design Brief consistency and prepared end-to-end commercial quotation, contract, and dispatch walkthroughs (`DS-02a`, `DS-02b`) for Review 2. |
| 5 | `SmartDroneHub` Telemetry Sync & 2D/3D Map View (`Backend` & `Web`) | Trần Tùng Bách | Completed | Integrated `SmartDroneHub` flight telemetry and video sync with reconnect support, added 2D/3D Google Map flight visualization, video cropping, and checklist CRUD. |
| 6 | Streamlined Direct Report Publication (`Backend`, `Web`, `Docs`) | Trần Tùng Bách | Completed | Added pre-submission report preview, simplified direct Manager publish/return review, and removed redundant checksum fields across code and documentation. |
| 7 | Split Occurrence Billing & Flight Permit Preview (`Backend` & `Web`) | Trần Tùng Bách | Completed | Separated per-occurrence Customer invoicing and Inspector payout views, extracted structured inspection items, and added an inline flight permit preview. |
| 8 | Cross-Report Alignment for Review 2 (`Docs`) | Trần Tùng Bách | Completed | Synchronized Reports 1–5 and system diagrams to reflect the 8-feature / 4-mainflow baseline and updated test statistics. |
| 9 | `VNPay` Online Payment Gateway Integration (`Backend`, `Web`, `Docs`) | Trương Thái Như | Completed | Integrated `VNPay` checkout and signature-verified payment callbacks alongside VietQR, and updated SRS, test cases, and UML Use Case diagrams. |
| 10 | Template Alignment for Report 4 & Report 5 (`Docs` & `Backend`) | Trương Thái Như | Completed | Aligned Report 4 (SDD) and Report 5 (Test Documentation) strictly with official university templates and verified database migration test counts. |
| 11 | Round 1 Acceptance Testing (`FE-19`–`FE-24`) | Trương Thái Như | Completed | Executed Round 1 functional verification for report acceptance, online payments, payment notices, payouts, refunds, and re-inspections. |
| 12 | SRS/SDD Self-Review (`BM02`) Execution (`Docs`) | Trương Thái Như | Completed | Ran the Review 2 self-review check (`04 Nov 2026`), logging 8 findings across scope, feature IDs, and pending staging tests for follow-up. |

## II. Project Issues

| # | Project Issue | Owner | Status | Notes (Solution, Suggestion, etc.) |
|---:|---|---|---|---|
| 1 | `SmartDroneHub` rejected reconnect attempts after brief telemetry drops | Trần Tùng Bách | Resolved | Updated telemetry connection handling so Inspectors can reconnect cleanly to an active session without conflict errors. |
| 2 | Review 2 self-review (`BM02`) flagged leftover Maintenance scope and feature-ID mismatches | Trương Thái Như & Trần Hoàng Trung Hiếu | In Progress | Scheduled full removal of Maintenance references and SDD feature-ID alignment right after Review 2 submission. |

## III. Next Week Plan

| # | Project Work Item | In-charge | Deadline | Notes (Task Details, etc.) |
|---:|---|---|---|---|
| 1 | Finalize Review 2 forms (`BM01`–`BM04`) and present demo walkthroughs | All Members | 9 Nov 2026 | Submit final Review 2 commitment and design brief documents (`SEP490`) and demo core flows. |
| 2 | Remove out-of-scope Maintenance workflow across all repositories | Trần Tùng Bách | 11 Nov 2026 | Drop Maintenance screens, database tables, and mobile task menus to focus 100% on building inspections. |
| 3 | Streamline `MF2` quotes, Partner expiry controls, and `Decree 288` drone tiers | Phùng Trung Quốc, Trần Hoàng Trung Hiếu, Trương Thái Như | 15 Nov 2026 | Refine commercial request flows, Inspector license expiry gates, and refund/payout rules. |
| 4 | Execute Round 2 independent cross-testing across features (`FE-01`–`FE-17`) | All Members | 15 Nov 2026 | Have non-owners cross-test onboarding, airspace, commercial dispatch, and field workflows. |

## IV. Other Project Matters/Suggestions

| # | Project Matter/Suggestions | Raised By | Date | Notes |
|---:|---|---|---|---|
| 1 | Round 1 acceptance testing completed; team ready for Review 2 and cross-testing | Trương Thái Như | 8 Nov 2026 | All four workflows now have verified Round 1 coverage; Round 2 cross-testing starts next week with swapped testers. |
