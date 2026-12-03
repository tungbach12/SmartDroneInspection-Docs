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
| TC-19-01 | Download the published report | 1. Open the official report on the Customer portal.<br>2. Select the report PDF download action. | The PDF downloads for the selected report. | Customer owns an inspection with a published official report. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trương Thái Như | Team confirmed. |
| TC-19-02 | Request clarification | 1. Open the report and select the clarification action.<br>2. Enter a reason and submit it. | The report displays confirmation that the clarification request was submitted. | Customer owns a published report that is awaiting acceptance. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trương Thái Như | Team confirmed. |
| TC-19-03 | Accept the published report | 1. Select Accept Report.<br>2. Select Confirm & Accept Report. | The report is marked Accepted. | Customer owns an unaccepted published report with no unresolved clarification request. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trương Thái Như | Team confirmed. |
