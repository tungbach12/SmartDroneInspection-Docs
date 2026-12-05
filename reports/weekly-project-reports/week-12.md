# Project Report — Week 12

**Project name:** SmartDroneInspection: AI-powered Infrastructure Inspection Management Platform
**Group:** FA26SE112
**Reporting period:** 23–29 November 2026
**Team members:** Trần Hoàng Trung Hiếu, Phùng Trung Quốc, Trần Tùng Bách, Trương Thái Như

> Week 12 added document OCR auto-fill, bilingual full-lifecycle notifications, per-request checkpoints, Inspector ratings, self-attested flight permits, advisory restricted-zone warnings, demo Sepay confirmation, and completed nearly all Round 3 final verification.

## I. Status Report

| # | Project Task | In-charge | Status | Notes (Work Item in Details) |
|---:|---|---|---|---|
| 1 | Separated Auth Portals & Server Pagination (`Backend` & `Web`) | Trần Hoàng Trung Hiếu | Completed | Separated Customer and Inspector web sign-in/sign-up portals, added server-side pagination for buildings and drones, and made drone capabilities dynamic. |
| 2 | Cross-Portal Restricted Airspace Handling (`Backend` & `Web`) | Trần Hoàng Trung Hiếu | Completed | Handled restricted flight zone warnings and cancellation rules consistently across Customer, Manager, and Inspector views. |
| 3 | Document OCR Auto-Fill for Drones & Citizen IDs (`Backend` & `Web`) | Trần Hoàng Trung Hiếu | Completed | Added document scanning to auto-fill drone specs from photos or PDFs and extract citizen ID (`CCCD`) details during Inspector registration. |
| 4 | Report 4 SDD Sync & Round 3 Testing (`FE-02`–`FE-06`) | Trần Hoàng Trung Hiếu | Completed | Synchronized Report 4 SDD with 45 `.drawio` diagrams and completed Round 3 acceptance testing for `FE-02`, `FE-03`, `FE-04`, `FE-05`, and `FE-06`. |
| 5 | Checkpoint Locking, Request Checkpoints & Partner Chat (`Backend`, `Web`, `Docs`) | Phùng Trung Quốc | Completed | Locked building checkpoints after the first inspection, added per-request checkpoint editing, and launched Manager–Partner pre-dispatch chat with overview modals. |
| 6 | Full-Lifecycle Bilingual Notifications (`Backend`, `Web`, `Docs`) | Phùng Trung Quốc | Completed | Implemented duplicate-free Vietnamese and English in-app alerts and critical email notifications synchronized across all three chat channels. |
| 7 | Configurable Lead Days, Partner Rating Filters & Mobile Parity (`Backend`, `Web`, `Mobile`) | Phùng Trung Quốc | Completed | Made minimum request lead days Admin-configurable (with Mobile parity), added Inspector rating filters for dispatch, and polished `Cancelled` status views. |
| 8 | Sequence Diagrams & Round 3 `MF2` Testing (`Docs`) | Phùng Trung Quốc | Completed | Completed all 26 UML sequence diagrams across `MF1`–`MF4`, expanded Report 3 SRS, and verified `FE-08`, `FE-10`, `FE-11`, and `FE-12` in Round 3. |
| 9 | Early Official PDF Access & Inspector Ratings (`Backend`, `Web`, `Mobile`, `Docs`) | Trần Tùng Bách | Completed | Unlocked official report PDF download immediately upon Manager publication, added Customer/Manager Inspector ratings on Web and Mobile, and supported multi-flight sorties. |
| 10 | Self-Attested Permits & Role Separation (`Backend`, `Web`, `Mobile`, `Docs`) | Trần Tùng Bách | Completed | Switched flight permits to Inspector self-attestation, restricted `MF1B`/`MF3` adjudication to Managers, separated Admin vs. Manager dashboards, and switched restricted zones to warnings. |
| 11 | AI Summary Grounding, Flight Data Gate & Lifecycle Polish (`Backend`, `Web`, `Mobile`, `Docs`) | Trần Tùng Bách | Completed | Grounded AI executive summaries, gated Customer flight telemetry behind report publication, hid internal building checkpoints from Customers, and refined abort/no-findings UX. |
| 12 | Writing Standards, Unit Test Workbook, Report 6/7 & Round 3 Testing (`Docs`) | Trần Tùng Bách | Completed | Codified report standards in `README.md`, finalized `Report 5 Unit Test` (202 cases), annotated all `Report 6` user-guide steps, and verified `FE-13`–`FE-18` in Round 3. |
| 13 | Duplicate Re-Inspection Guard & Verdict Expiry Banner (`Backend`, `Web`, `Docs`) | Trương Thái Như | Completed | Blocked competing active re-inspections for the same source report and added 14-day verdict expiry warning banners on Web reports. |
| 14 | Demo Payment Confirmation & Validation Hardening (`Backend`, `Web`, `Mobile`) | Trương Thái Như | Completed | Added a staging demo payment confirmation action for `Sepay VietQR`, tightened numeric bounds on refunds and finance settings, and aligned Mobile input checks. |
| 15 | Report 5 & Report 6 Template Alignment (`Docs`) | Trương Thái Như | Completed | Aligned Report 5 (Test Report and Test Documentation) and Report 6 (Software User Guides) strictly with official templates and plain-language standards. |
| 16 | Round 3 Acceptance Testing (`FE-19`, `FE-23`, `FE-24`) | Trương Thái Như | Completed | Executed Round 3 final verification for Customer report acceptance, evidence-backed refunds, and post-remediation re-inspections. |

## II. Project Issues

| # | Project Issue | Owner | Status | Notes (Solution, Suggestion, etc.) |
|---:|---|---|---|---|
| 1 | Hard-blocking restricted airspace prevented valid buildings that can fly with permits | Trần Tùng Bách & Trần Hoàng Trung Hiếu | Resolved | Converted restricted airspace into clear permit advisory warnings while keeping prohibited no-fly zones strictly blocked. |
| 2 | Concurrent re-inspection requests from the same report caused conflicting defect states | Trương Thái Như | Resolved | Added server-side guards blocking duplicate open re-inspections linked to the same source inspection. |
| 3 | Editing default building checkpoints after launch could alter active inspection scopes | Phùng Trung Quốc | Resolved | Locked default building checkpoints after the first inspection and isolated per-request checkpoint snapshots at dispatch. |

## III. Next Week Plan

| # | Project Work Item | In-charge | Deadline | Notes (Task Details, etc.) |
|---:|---|---|---|---|
| 1 | Enforce mandatory front and back citizen ID photos on Inspector registration | Trần Hoàng Trung Hiếu | 30 Nov 2026 | Require both ID sides on public partner applications and simplify auth screens. |
| 2 | Enforce online-only contract deposits with PDF receipts and verify `MF2` live flows | Phùng Trung Quốc | 3 Dec 2026 | Require deposit settlement before dispatch, add contact modals, and verify `FE-09` in Round 3. |
| 3 | Switch settlement to commission-only, build `SmartDroneHub` tray bridge, and export Reports 1–7 | Trần Tùng Bách | 4 Dec 2026 | Remove separate tax rows, add zero-setup telemetry tray app and live WebSocket updates, and finalize Reports 1–7. |
| 4 | Finalize deposit deduction in settlements and complete Round 3 finance checks (`FE-20`–`FE-22`) | Trương Thái Như | 1 Dec 2026 | Ensure remaining invoice balances deduct paid contract deposits accurately across Web, Mobile, and PDFs. |

## IV. Other Project Matters/Suggestions

| # | Project Matter/Suggestions | Raised By | Date | Notes |
|---:|---|---|---|---|
| 1 | Enforce strict present-state writing standards and zero code leaks in final business reports | Trần Tùng Bách | 25 Nov 2026 | Updated documentation guidelines so Reports 1–3, 5, and 6 remain clear, non-technical, and verified against live code before export. |
