# Project Report — Week 11

**Project name:** SmartDroneInspection: AI-powered Infrastructure Inspection Management Platform
**Group:** FA26SE112
**Reporting period:** 16–22 November 2026
**Team members:** Trần Hoàng Trung Hiếu, Phùng Trung Quốc, Trần Tùng Bách, Trương Thái Như

> Week 11 delivered `DroneKnowledgeAI` historical case and standard retrieval with AI note drafting, switched online QR settlement from PayOS to `Sepay VietQR`, added Customer–Inspector chat and 24-hour assignment timeouts, reorganized documentation into 24 features (`FE-01`–`FE-24`), and completed Round 2 cross-testing.

## I. Status Report

| # | Project Task | In-charge | Status | Notes (Work Item in Details) |
|---:|---|---|---|---|
| 1 | Manager Financial History & Duplicate Request Guard (`Backend` & `Web`) | Trần Hoàng Trung Hiếu | Completed | Added Manager-scoped financial history endpoints and screens, and prevented Customers from opening overlapping active requests for the same building. |
| 2 | Building Photo Gallery & Map Picker Polish (`Web`) | Trần Hoàng Trung Hiếu | Completed | Added a building photo gallery view and polished interactive map coordinate selection. |
| 3 | Mobile Action Button Cleanup (`Mobile`) | Trần Hoàng Trung Hiếu | Completed | Removed duplicate quick-action and empty-state buttons on Flutter Customer screens for cleaner navigation. |
| 4 | Round 2 Completion & Round 3 Kickoff (`FE-18`, `FE-19`, `FE-22`, `FE-01`, `FE-07`) | Trần Hoàng Trung Hiếu | Completed | Completed Round 2 cross-testing for report publication, acceptance, and payouts, and began Round 3 verification on authentication and restricted airspace alerts. |
| 5 | Scoped Request Inboxes, Chat Attachments & Profile Settings (`Backend`, `Web`, `Docs`) | Phùng Trung Quốc | Completed | Scoped Customer and Manager commercial inboxes, added verified chat file attachments, and added editable user profile settings. |
| 6 | Customer–Inspector Chat & Assignment Acceptance Timeout (`Backend`, `Web`, `Docs`) | Phùng Trung Quốc | Completed | Built private per-inspection Customer–Inspector chat and Admin-configurable dispatch acceptance timeouts (default 24 hours) with Manager escalation alerts. |
| 7 | Partner Contract PDF, Coverage Gate & Compact `MF2` UI (`Backend` & `Web`) | Phùng Trung Quốc | Completed | Restored partner contract PDF rendering and backend test coverage checks, enforced concise request titles, and compacted commercial workspace views. |
| 8 | Report 5 Test Sync & Round 2 Testing (`Docs`) | Phùng Trung Quốc | Completed | Synchronized Report 5 v3.3 verification records and cross-tested payment deadline and document flows (`FE-21`) in Round 2. |
| 9 | Standalone Re-Inspection, GPS Evidence & Clean Baseline (`Backend`, `Web`, `Docs`) | Trần Tùng Bách | Completed | Restored standalone re-inspection workflows, added GPS/map evidence previews, auto-numbered duplicate uploads, and consolidated database migrations into a clean baseline. |
| 10 | `DroneKnowledgeAI` RAG Retrieval & AI Note Drafting (`Backend`, `Web`, `Mobile`, `Docs`) | Trần Tùng Bách | Completed | Built local semantic search (`DroneKnowledgeAI`) surfacing similar past defect cases and engineering standards, plus `Draft note with AI` and confirmation filters. |
| 11 | Role Security Hardening, Admin Filters & Stakeholder Views (`Backend`, `Web`, `Mobile`, `Docs`) | Trần Tùng Bách | Completed | Hardened role access boundaries, redesigned Admin dialogs and audit filters, displayed stakeholder names on inspection views, and synced Customer Mobile views. |
| 12 | 24-Feature Report Split & Screenshot Recapture (`Docs` & `Diagrams`) | Trần Tùng Bách | Completed | Restructured Reports 1–7 and Report 5 into 24 atomic features (`FE-01`–`FE-24`), organized `.drawio` diagrams by diagram type, and recaptured 121 real UI screenshots. |
| 13 | Payment Deadlines, PDF Documents & Re-Inspection Expiry (`Backend`, `Web`, `Docs`) | Trương Thái Như | Completed | Added acceptance-based payment due dates, downloadable payment notice and receipt PDFs, time-boxed `Resolved` re-inspection verdicts, and fresh evidence rules. |
| 14 | Refund Allocation Controls & Report 5 Re-Verification (`Web` & `Docs`) | Trương Thái Như | Completed | Built Web refund allocation controls and re-verified payment, refund, and report authoring test scenarios in Report 5. |
| 15 | Transition from PayOS to `Sepay VietQR` Settlement (`Backend`, `Web`, `Mobile`, `Docs`) | Trương Thái Như | Completed | Replaced `PayOS` checkout with `Sepay VietQR` QR payments across Backend, Web, and Mobile, including automatic dialog closure upon payment confirmation. |
| 16 | Payment Flow Hardening & Round 2 Testing (`Backend`, `Web`, `Docs`) | Trương Thái Như | Completed | Hardened `Sepay` and `VNPay` webhook checks, scoped Inspector refunds, updated Report 5 and Report 6 finance guides, and cross-tested `FE-05` in Round 2. |

## II. Project Issues

| # | Project Issue | Owner | Status | Notes (Solution, Suggestion, etc.) |
|---:|---|---|---|---|
| 1 | `PayOS` gateway handling was brittle and slowed instant VietQR confirmation demos | Trương Thái Như | Resolved | Replaced `PayOS` with `Sepay VietQR` across Backend, Web, Mobile, and documentation alongside `VNPay`. |
| 2 | Duplicate evidence filenames and `(0, 0)` GPS coordinates caused confusion in review views | Trần Tùng Bách | Resolved | Added automatic duplicate filename numbering on upload and filtered invalid zero-coordinate GPS points. |
| 3 | Dispatched assignments left unaccepted by Inspectors lacked automatic escalation | Phùng Trung Quốc | Resolved | Added configurable acceptance timeouts (default 24h) that release the slot and notify the owning Manager. |

## III. Next Week Plan

| # | Project Work Item | In-charge | Deadline | Notes (Task Details, etc.) |
|---:|---|---|---|---|
| 1 | Add OCR auto-fill for drone registration & citizen IDs (`CCCD`), and separate auth portals | Trần Hoàng Trung Hiếu | 29 Nov 2026 | Allow scanning drone documents and citizen IDs to auto-fill onboarding forms, and paginate asset/drone lists. |
| 2 | Complete per-request checkpoints, bilingual notifications, lead-day policy, and sequence diagrams | Phùng Trung Quốc | 29 Nov 2026 | Lock default checkpoints after first inspection, localize all alerts, and finish all 26 sequence diagrams. |
| 3 | Streamline flight permit self-attestation, role dashboards, 4-role cleanup, and User Guide callouts | Trần Tùng Bách | 29 Nov 2026 | Separate Admin vs. Manager views, switch restricted zones to warnings, and annotate Report 6 screenshots. |
| 4 | Prevent duplicate re-inspections, add demo Sepay confirmation, and execute Round 3 testing | Trương Thái Như & All Members | 29 Nov 2026 | Complete Round 3 verification across `FE-02`–`FE-24` and prepare final template exports. |

## IV. Other Project Matters/Suggestions

| # | Project Matter/Suggestions | Raised By | Date | Notes |
|---:|---|---|---|---|
| 1 | Standardize all reports and test workbooks around the 24-feature index (`FE-01`–`FE-24`) | Trần Tùng Bách | 21 Nov 2026 | Splitting into 24 atomic features establishes clear ownership (`Hiếu 1–7`, `Quốc 8–12`, `Bách 13–18`, `Như 19–24`) for final testing and defence. |
