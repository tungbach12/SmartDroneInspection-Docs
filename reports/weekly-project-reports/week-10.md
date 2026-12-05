# Project Report — Week 10

**Project name:** SmartDroneInspection: AI-powered Infrastructure Inspection Management Platform
**Group:** FA26SE112
**Reporting period:** 9–15 November 2026
**Team members:** Trần Hoàng Trung Hiếu, Phùng Trung Quốc, Trần Tùng Bách, Trương Thái Như

> Week 10 delivered the Review 2 submission (`BM01`–`BM04`), formally removed the out-of-scope Maintenance module and organization-tenancy layers, converted Mobile to a Customer-only app, added resumable chunked video upload and `Decree 288` compliance checks, and progressed through Round 2 cross-testing.

## I. Status Report

| # | Project Task | In-charge | Status | Notes (Work Item in Details) |
|---:|---|---|---|---|
| 1 | Partner Inspector Applications & License Expiry Controls (`Backend`, `Web`, `Docs`) | Trần Hoàng Trung Hiếu | Completed | Implemented Partner Inspector onboarding review, pilot license expiry tracking, signed contract prerequisite checks before approval, and drone maintenance/delete controls. |
| 2 | Customer Payment & Inspector Payout History (`Backend` & `Web`) | Trần Hoàng Trung Hiếu | Completed | Added dedicated financial history pages allowing Customers to review payments and Inspectors to track payouts. |
| 3 | Customer Portal Refresh, OTP Email Config & Dashboard (`Backend` & `Web`) | Trần Hoàng Trung Hiếu | Completed | Configured email OTP delivery in Docker, refreshed Customer and building screens, and updated the admin dashboard layout. |
| 4 | Round 2 Cross-Testing (`FE-08`, `FE-09`, `FE-14`, `FE-17`) | Trần Hoàng Trung Hiếu | Completed | Independently cross-tested service requests, contracts, field sessions, and AI report summary flows for Round 2. |
| 5 | Streamlined `MF2` Requests, Single Quotes & Recurrence (`Backend`, `Web`, `Docs`) | Phùng Trung Quốc | Completed | Simplified commercial service requests and single-quote approvals, added recurring schedule validation, and synced SRS and Report 5 test evidence. |
| 6 | Recurring Partner Eligibility & License Expiry Warnings (`Backend` & `Web`) | Phùng Trung Quốc | Completed | Added automatic checks warning Managers if a partner's license expires before planned recurring inspection dates. |
| 7 | Commercial Message Inbox, SDI Branding & Tests (`Web` & `Backend`) | Phùng Trung Quốc | Completed | Built the `MF2` message inbox and progress tracker, applied consistent blue SDI branding on landing/auth pages, and added automated request/quote tests. |
| 8 | Round 2 Cross-Testing (`FE-03`, `FE-06`, `FE-13`, `FE-16`) | Phùng Trung Quốc | Completed | Independently cross-tested drone fleet, building registry, flight permits, and defect confirmation flows for Round 2. |
| 9 | Review 2 Submission & Scope Consolidation (`All Repos`) | Trần Tùng Bách | Completed | Finalized `BM01`–`BM04` Review 2 forms (`9 Nov`), removed the Maintenance module across all 4 repos (`11 Nov`), and tied building ownership directly to Customer accounts. |
| 10 | Flight Log Fallback & Configurable Drone Capabilities (`Backend`, `Web`, `Docs`) | Trần Tùng Bách | Completed | Added non-MAVLink flight log uploads and manual declarations, AI settings, Admin-configurable drone documents/capabilities, and capability-based partner matching. |
| 11 | Flight Permit Verification & Resumable Video Pipeline (`Backend`, `Web`, `Docs`) | Trần Tùng Bách | Completed | Built flight permit validation and review screens, resumable chunked MP4 video uploads, automatic thumbnails, and secure range video playback. |
| 12 | Customer-Only Mobile Redesign & Round 2 Testing (`Mobile`, `Web`, `Docs`) | Trần Tùng Bách | Completed | Redesigned Flutter Mobile into a Customer-only portal with light theme, updated web navigation/recovery flows, and cross-tested notifications (`FE-12`) in Round 2. |
| 13 | `Decree 288` Drone Tiers & Re-Inspection Alignment (`Backend`, `Web`, `Docs`) | Trương Thái Như | Completed | Enforced Decree 288 aircraft weight tiers, report resubmission, payout settlement, and re-inspection UI, and removed legacy maintenance text in Review 2 docs. |
| 14 | Refund Lifecycle & Unresolved Checkout Protection (`Backend`, `Web`, `Docs`) | Trương Thái Như | Completed | Implemented refund initiation and balanced allocation controls, Inspector receivable tracking, and safeguards blocking conflicting checkout attempts on unresolved orders. |
| 15 | Fail-Closed Qualification Expiry Guards (`Backend` & `Docs`) | Trương Thái Như | Completed | Enforced strict validation blocking mission dispatch whenever a pilot license or drone registration has expired. |
| 16 | Round 2 Cross-Testing (`FE-01`, `FE-02`, `FE-04`, `FE-07`, `FE-10`, `FE-11`, `FE-15`) | Trương Thái Như | Completed | Independently cross-tested authentication, partner applications, airspace screening, chat, assignment timeouts, and evidence uploads for Round 2. |

## II. Project Issues

| # | Project Issue | Owner | Status | Notes (Solution, Suggestion, etc.) |
|---:|---|---|---|---|
| 1 | Review 2 assessment noted that Maintenance Work Order features stretched scope away from core inspections | All Members | Resolved | Removed Maintenance modules across Backend, Web, Mobile, and Docs on 11 November to focus 100% on `MF1`–`MF4`. |
| 2 | Unresolved online payment orders could conflict with retries or gateway switching | Trương Thái Như | Resolved | Blocked overlapping payment attempts until prior pending orders expire or cancel cleanly, and added refund reconciliation. |
| 3 | Uploading large drone inspection videos strained memory and failed on unstable connections | Trần Tùng Bách | Resolved | Implemented resumable multi-part video uploads with background optimization and time-limited streaming tickets. |

## III. Next Week Plan

| # | Project Work Item | In-charge | Deadline | Notes (Task Details, etc.) |
|---:|---|---|---|---|
| 1 | Build `DroneKnowledgeAI` semantic search for past defect cases and standards | Trần Tùng Bách | 22 Nov 2026 | Add AI-assisted finding note drafting and historical case/standard retrieval across Web and Mobile. |
| 2 | Switch VietQR online settlement from `PayOS` to `Sepay VietQR` and enforce payment deadlines | Trương Thái Như | 22 Nov 2026 | Replace PayOS checkout with Sepay VietQR across Backend, Web, and Mobile, and add PDF payment notices/receipts. |
| 3 | Add Customer–Inspector inspection chat, assignment timeout, and scoped inboxes | Phùng Trung Quốc | 22 Nov 2026 | Deliver private per-inspection chat with verified attachments and automatic 24-hour dispatch timeout recovery. |
| 4 | Reorganize Reports 1–7 and Report 5 into 24 atomic features (`FE-01`–`FE-24`) and finish Round 2 | All Members | 22 Nov 2026 | Align SRS, SDD, diagrams, screenshots, and Round 2 cross-testing across all 24 features. |

## IV. Other Project Matters/Suggestions

| # | Project Matter/Suggestions | Raised By | Date | Notes |
|---:|---|---|---|---|
| 1 | Confirm Customer-only boundary for the Flutter Mobile app across SRS, User Guide, and UI | Trần Tùng Bách | 15 Nov 2026 | Inspector and Manager operations stay on Web portals while Mobile focuses strictly on Customer building, order, report, and payment flows. |
