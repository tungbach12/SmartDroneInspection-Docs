# FE-19: Customer Report Acceptance & Clarification Workflow

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-19)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 19` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Customer Report Acceptance & Clarification Workflow |
| `B3` | Test requirement | Customer PDF download, clarification requests and published report acceptance. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-19-01 | Download the published report | 1. Open Inspection Report.<br>2. Click Findings report.<br>3. Click Download report. | The report downloads as a PDF. | The Customer has a published report to accept. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | Downloaded the report PDF. |
| TC-19-02 | Request clarification | 1. Open Inspection Report.<br>2. Click File a dispute / Request clarification.<br>3. Enter “Where is the crack shown in the report?” in Dispute details or questions.<br>4. Click Submit dispute request. | A message says the report was returned for revision. | The Customer has a published report to accept and has asked for clarification fewer than twice. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | The app confirmed the report was sent back for revision. |
| TC-19-03 | Accept the published report | 1. Open Inspection Report.<br>2. Click Accept Report.<br>3. Click Confirm & Accept Report.<br>4. Return to Inspection Report. | Inspection Report shows Accepted. | The Customer has a published report to accept. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | Accepted was visible after reopening the report. |
