---
title: "User Guides (ISO/IEC/IEEE 26514), PM Plan (PMBOK), and Synthesis"
weight: 40
---

# User Guides (ISO/IEC/IEEE 26514), PM Plan (PMBOK), and Synthesis

Applies to **Report 1 (`report-1-project-introduction/`)**, **Report 2 (`report-2-project-management-plan/`)**, **Report 6 (`report-6-software-user-guides/`)**, and **Report 7 (`report-7-final-project-report/`)**.

---

## 1. Report 6 — Software User Guides (`ISO/IEC/IEEE 26514:2022`)

### 1.1 Authoritative Basis

- **ISO/IEC/IEEE 26514:2022** (*Systems and software engineering — Design and development of information for users*): Establishes requirements for planning, structuring, writing, and validating user assistance products (user manuals, quick guides, installation instructions).

### 1.2 Mandatory Rules for Report 6

- **USG-01 MUST** adopt a **task-oriented, user-centered structure**: organize guides around real workflows per login role (`CUSTOMER`, `INSPECTOR`, `MANAGER`, `ADMIN`) and mobile usage, not internal code modules.
- **USG-02 MUST** use clear imperative instructions (*"Click Submit report for review"*, *"Select Flight operations tab"*) matching **exact live UI button, tab, and status labels**.
- **USG-03 MUST NOT** include developer jargon (API routes, database schemas, service class names, internal error enums) anywhere in end-user sections. Keep Part 2 installation steps limited to standard environment configuration and verification commands.
- **USG-04 MUST** keep screenshot callouts (`Step N — ...`, `Figure 6.*`, numbered markers `❶ ❷ ❸`) in strict **1:1 correspondence** with red highlight boxes on real `.png` files under `assets/`: every marker in prose matches one box on the image, every box corresponds to a marker in prose (never leave orphan unreferenced boxes or cram two prose steps into Box `1` while Box `2` points to an unrelated control).
- **USG-05 MUST** **visually inspect** every annotated screenshot and target **specific actionable controls** rather than boxing whole screens, full multi-row tables, or every unrelated panel on screen. Confirm each box encloses its complete target (including stepper text labels below numbered circles and complete modal headers/rows) cleanly without drift, clipping, or spilling onto modal backdrops.
- **USG-06 MUST** phrase all instructions cleanly in the **present state (`STD-10`)**: remove discontinued UI workflows, non-existent controls, and obsolete screenshots completely rather than leaving footnotes or before-after negatives (*"without quoting..."*, *"without waiting for..."*, *"previously..."*), and verify every documented control name against live frontend/backend code.
- **USG-07 MUST** follow strict **`A -> B -> C -> D` chronological workflow order**: sequence steps and workflows strictly along live system preconditions (Customer request -> Manager quote/contract/dispatch -> Inspector permit/field work/evidence/findings -> Report submit -> Manager approve/publish -> Customer accept/pay -> Manager payout/refund -> Re-inspection/rating). Do not prepend Admin config detours mid-Customer flow, document Inspector payout before Customer settlement, or interject post-settlement re-inspection guides inside payment-confirmation steps.
- **USG-08 MUST** capture screenshots in **authentic, chronologically matching runtime states and consistent English locale**: reject captures whose stepper shows future stages already completed, post-closure pages missing the active CTA button, contradictory seed states (`Payout settled` alongside `Awaiting customer`), non-English UI pages (`Tiếp tục`), or dev-test artifacts (`Test inspection`, `MF3 test`, informal test chat messages).
- **USG-09 MUST** keep reference/lookup sections concise and non-redundant: avoid cataloguing every sidebar page (`Account Details`, repeated table views, separate static taxonomy tables) when a workflow or admin overview already covers the task cleanly.

---

## 2. Report 2 — Project Management Plan (`PMI PMBOK`)

### 2.1 Authoritative Basis

- **PMI PMBOK** (*Project Management Body of Knowledge*): Defines project planning baselines across Scope (WBS), Schedule, Cost/Effort, Quality, Resources/Roles (RACI), Communications, and Risk Management.

### 2.2 Mandatory Rules for Report 2

- **PMP-01 MUST** align WBS decomposition strictly with the 24 active product features (`FE-01`–`FE-24`) plus cross-cutting engineering items (`CC-01`–`CC-04`) and effort estimates.
- **PMP-02 MUST** maintain quantified **Risk Register** entries (Likelihood/Possibility, Impact, Mitigation & Contingency Response), **Quality Gates**, **RACI** accountability (`D/R/S/I`), and **Communications Matrix**.
- **PMP-03 MUST** describe tools and process automation at a management-governance level without embedding source-code implementation tutorials.

---

## 3. Report 1 (Project Introduction) & Report 7 (Final Project Report)

- **Report 1 (Business Case):** Write persuasively for non-technical council evaluators and stakeholders—frame the real-world inspection pain points, objective comparison against benchmark tools (*Description, Actors, Features, Pros, Cons*), product vision, business value of `MF1`–`MF4`, and explicit non-goals (`LI-1`–`LI-8`).
- **Report 7 (Final Capstone Synthesis):** Assembled automatically by `tools/export_report7.py` directly from standalone Reports 1–6 plus `00-record-of-changes.md` and `07-submission-index.md`. Never create divergent prose in Report 7 that contradicts Reports 1–6; fix the authoritative source report first and keep cross-report figures (`24 FE`, table counts, test totals) identical.
