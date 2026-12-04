# Project Report — Week 8

**Project name:** SmartDroneInspection: AI-powered Infrastructure Inspection Management Platform
**Group:** FA26SE112
**Reporting period:** 26 October–1 November 2026
**Team members:** Trần Hoàng Trung Hiếu, Phùng Trung Quốc, Trần Tùng Bách, Trương Thái Như

> Week 8 realigned the platform around the Customer-to-Partner Inspector service workflow across all four repositories (airspace screening, VND quotations, partner dispatch, AI defect detection fallback, auto-compiled reports, and Customer re-inspection) and launched Round 1 acceptance testing.

## I. Status Report

| # | Project Task | In-charge | Status | Notes (Work Item in Details) |
|---:|---|---|---|---|
| 1 | Recurring Schedules & Building Retirement (`Backend` & `Web`) | Trần Hoàng Trung Hiếu | Completed | Added recurring inspection schedules (one active schedule per building), building inspection history, building retirement controls, and an Inspector schedule calendar. |
| 2 | Partner Onboarding & Email OTP Authentication (`Backend` & `Web`) | Trần Hoàng Trung Hiếu | Completed | Added Partner Inspector application uploads, disabled public Inspector self-signup, enabled email verification codes for Customer sign-up, Inspector sign-in, and password reset, and updated drone document uploads. |
| 3 | Interactive Airspace Flight Planner (`Web`) | Trần Hoàng Trung Hiếu | Completed | Added a flight planner map displaying no-fly radii, recommended takeoff points, and inspection checkpoints, and updated Report 3 and Report 5 records. |
| 4 | Round 1 Acceptance Testing (`FE-02`, `FE-03`, `FE-04`, `FE-06`, `FE-07`) | Trần Hoàng Trung Hiếu | Completed | Executed Round 1 functional tests covering Partner applications, drone registration, airspace map screening, building inventory, and restricted-zone advisories. |
| 5 | Vietnam Airspace Map & No-Fly Zone Blocking (`Backend`, `Web`, `Mobile`) | Phùng Trung Quốc | Completed | Built the interactive Vietnam airspace map with address search, safe takeoff hints, pre-flight airspace checks, and no-fly zone blocking when saving buildings. |
| 6 | AI Vision Enrichment & Vietnamese Localization (`Backend` & `Web`) | Phùng Trung Quốc | Completed | Combined YOLO11 defect detection with Vision AI review, prevented duplicate finding codes, expanded Vietnamese translations, and refined dark mode contrast. |
| 7 | Commercial Requests, VND Quotes & Partner Dispatch (`Backend` & `Web`) | Phùng Trung Quốc | Completed | Delivered the commercial workflow from Customer service request and VND quotation to contract upload and conflict-free Partner Inspector and drone dispatch. |
| 8 | Negotiation Chat & Round 1 `MF2` Testing (`Web` & `Docs`) | Phùng Trung Quốc | Completed | Built the floating multi-request negotiation chat with AI assistant handoff, updated `MF2` documentation, and completed Round 1 tests for `FE-08`–`FE-12`. |
| 9 | YOLO11 Weights, Vision Fallback & Findings Workspace (`Backend` & `Web`) | Trần Tùng Bách | Completed | Integrated trained YOLO11 defect detection weights, added automatic Vision AI fallback when no defects are initially detected, and redesigned the 4-step inspection workspace. |
| 10 | Streamlined Field Lifecycle & Auto-Compiled Reports (`Backend` & `Web`) | Trần Tùng Bách | Completed | Simplified field sessions by replacing postpone with reasoned abort and Manager recovery, added automatic report drafting with AI summaries, and updated the landing page. |
| 11 | Customer Progress Tracker, Video Playback & Mobile Uploads (`Backend`, `Web`, `Mobile`) | Trần Tùng Bách | Completed | Added Customer progress tracking, secure video evidence playback, unlocked published report PDFs, Mobile file picker uploads, and Google sign-in support. |
| 12 | Review 2 Docs Sync & Round 1 `MF3` Testing (`Docs`) | Trần Tùng Bách | Completed | Synchronized Reports 1–5 with the 31-table database model and Review 2 templates, and executed Round 1 acceptance tests for `FE-13`–`FE-18`. |
| 13 | Customer-Driven Re-Inspection Workflow (`Backend`, `Web`, `Mobile`) | Trương Thái Như | Completed | Replaced legacy post-inspection work orders with Customer-initiated re-inspection requests, defect verification links, and acceptance controls. |
| 14 | AI Cost Norms, Compliance Audit & Role Analytics (`Backend` & `Web`) | Trương Thái Như | Completed | Added AI-assisted cost norm and compliance suggestions, quick task/log actions, and live role-scoped operational analytics dashboards. |
| 15 | Web Performance & UI Consistency Fixes (`Web`) | Trương Thái Như | Completed | Improved Web page loading speed via bundle splitting, added VND quote display formatting, and fixed dark mode and table overflow issues. |
| 16 | Database Concurrency Guards & Docs Sync (`Backend` & `Docs`) | Trương Thái Như | Completed | Added concurrency protection for work records and synchronized Report 3, Report 4, and Report 5 for re-inspection and commercial workflow updates. |

## II. Project Issues

| # | Project Issue | Owner | Status | Notes (Solution, Suggestion, etc.) |
|---:|---|---|---|---|
| 1 | Legacy leasing terms and long multi-state inspection flows slowed user tasks | Trần Tùng Bách | Resolved | Aligned all repositories on the Customer–Partner Inspector service model and streamlined inspection and report states. |
| 2 | Concurrent AI defect batches occasionally generated duplicate finding codes | Phùng Trung Quốc | Resolved | Updated finding code generation to reserve unique sequence numbers safely before saving batch results. |

## III. Next Week Plan

| # | Project Work Item | In-charge | Deadline | Notes (Task Details, etc.) |
|---:|---|---|---|---|
| 1 | Integrate `VNPay` online checkout and `SmartDroneHub` flight telemetry/video sync | Trần Tùng Bách & Trương Thái Như | 8 Nov 2026 | Connect VNPay payment callbacks alongside VietQR and stream drone telemetry into active field sessions. |
| 2 | Complete remaining Round 1 tests for financial history and settlement (`FE-05`, `FE-19`–`FE-24`) | Trần Hoàng Trung Hiếu & Trương Thái Như | 4 Nov 2026 | Finish Round 1 verification across report acceptance, payment, payouts, refunds, and re-inspection. |
| 3 | Run SRS/SDD self-review (`BM02`) and finalize Review 2 package (`BM01`–`BM04`) | All Members | 8 Nov 2026 | Audit consistency between code, diagrams, and documentation ahead of the 9 November Review 2 submission. |

## IV. Other Project Matters/Suggestions

| # | Project Matter/Suggestions | Raised By | Date | Notes |
|---:|---|---|---|---|
| 1 | Unify all repos around the pure building inspection service model before Review 2 | Phùng Trung Quốc | 1 Nov 2026 | Agreed to finalize Review 2 documents and evaluate dropping remaining legacy maintenance scope next week. |
