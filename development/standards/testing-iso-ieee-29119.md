---
title: "Testing Standard: ISO/IEC/IEEE 29119 Software Testing"
weight: 30
---

# Testing Standard: ISO/IEC/IEEE 29119 Software Testing

Applies to **Report 5 — Test Documentation (`reports/report-5-test-documentation/`)**, **Report 5 — Test Report (`reports/report-5-test-report/`)**, and **Report 5 — Unit Test (`reports/report-5-unit-test/`)**.

---

## 1. Authoritative Basis

- **ISO/IEC/IEEE 29119** (*Software and systems engineering — Software testing*, formally superseding **IEEE Std 829**):
  - **Part 2 (29119-2):** Test processes (test planning, monitoring and control, test design and implementation, test execution, and test completion reporting).
  - **Part 3 (29119-3):** Test documentation tiers and artifacts: Organizational Test Policy/Strategy, **Test Plan**, **Test Design Specification**, **Test Case Specification**, **Test Procedure Specification**, **Test Execution Logs**, and **Test Completion / Summary Reports**.
  - **Part 4 (29119-4):** Test design techniques (Equivalence Partitioning, Boundary Value Analysis, Decision Table / State Transition Testing, Error Guessing).

---

## 2. Applying ISO/IEC/IEEE 29119-3 Across Report 5 Deliverables

| Artifact | Report 5 Location | Governing Rule |
| --- | --- | --- |
| **Test Strategy & Test Plan** | `reports/report-5-test-documentation/` | Define Scope (`FE-01`–`FE-24`, `NFR-01`–`NFR-08`), explicit **Items Not to be Tested**, systematic Test Techniques (**29119-4**), 4 Test Levels (Unit, Integration, System, Acceptance), test environment, and measured suite summaries. |
| **Test Case & Procedure Workbook** | `reports/report-5-test-report/` (`01-test-cases/`, `02-test-statistics/`, `03-features/fe-01`–`fe-24`) | Map 1 sheet per SRS feature (`Feature 1`–`Feature 24`). Separate **Test Case Description / Pre-conditions / Expected Results** (what is verified) from **Test Case Procedure** (how a tester executes it step by step). |
| **Unit Test Workbook** | `reports/report-5-unit-test/` | Code-level function verification backed by automated unit test suites (`Test Results` counts matching real test runners). |

---

## 3. Mandatory Test Case & Procedure Authoring Rules

- **TST-01 MUST** write every `Test Case Procedure` in `03-features/fe-*.md` as **reproducible, on-screen UI steps** (*Sign in -> Open screen -> Perform action -> Verify visible output*) so any QA tester can execute the test without reading source code or invoking internal service methods.
- **TST-02 MUST NOT** put Java/React symbols, SQL table/column names, migration `V*` tags, or raw REST endpoints inside `Test Case Procedure` cells (when verifying read-only views or permission limits, describe the check cleanly as *"Verify the interface opens in read-only mode without edit controls and unauthorized mutation requests are rejected"*).
- **TST-03 MUST** format `Test Case Procedure` strictly with `1. ` at the start and `<br>2. `, `<br>3. ` between steps—never inline whitespace followed by `<digits>. ` inside a step body (enforced by `test_report5.py`).
- **TST-04 MUST** keep `Note` concise (`<= 140` characters), status values strictly within `Passed`, `Failed`, `Pending`, `N/A`, and `Test date` in `YYYY-MM-DD` when executed.
- **TST-05 MUST** keep execution status honest per **29119-2/3**: never populate `Passed`, test date, or tester name for unexecuted cases; update obsolete rows only when formally rationalized and approved across Report 5 and companion traceability matrices.
- **TST-06 MUST** keep sequential `TC-XX-YY` IDs synchronized across `03-features/fe-*.md`, `01-test-cases/test-case-list.md`, `02-test-statistics/test-statistics.md`, and `report-5-test-report/README.md`, matching each feature's designated owner (`Tester`). Report 4 links to verification through the shared feature IDs.
- **TST-07 MUST** author every test case and Unit Test spec as a **green-field, present-state black-box QA specification (`STD-10`)** grounded in current live behavior: remove cases targeting deleted features or removed JUnit methods completely (never leaving nonexistent method names in `Report5_Unit Test.xlsx`), ban PR-diff or before-after negations (*"attempting the retired approval action"*, *"without hardcoded..."*, *"omit VAT rows"*, *"without VAT..."*, *"without quoting..."*, *"without waiting for..."*, *"instead of..."*, *"previously..."*, or *"zero maintenance work-order UI"*), never patch new PR checks onto the tail as `Step 5+`, and refactor updated rows cleanly into `<= 4` cohesive steps using unified test data.
