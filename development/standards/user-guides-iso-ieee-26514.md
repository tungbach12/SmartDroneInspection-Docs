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
- **USG-04 MUST** keep screenshot callouts (`Step N — ...`, `Figure 6.*`, numbered markers `❶ ❷ ❸`) synchronized with real `.png` files under `assets/` so every screenshot visually confirms the documented step (`test_readability.py`).
- **USG-05 MUST** **visually inspect** every annotated screenshot after drawing or updating red highlight boxes and numbered markers (`❶ ❷ ❸`) to confirm that each box wraps the exact target button/field cleanly without offset, drift, clipping, or overlapping adjacent UI labels.
- **USG-06 MUST** phrase all instructions cleanly in the **present state (`STD-10`)**: remove discontinued UI workflows and obsolete screenshots completely rather than leaving footnotes or before-after negatives (*"without quoting..."*, *"without waiting for..."*, *"previously..."*), and describe active screen actions directly.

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
