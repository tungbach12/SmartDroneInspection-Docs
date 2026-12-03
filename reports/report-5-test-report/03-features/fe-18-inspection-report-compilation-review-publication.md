# FE-18: Inspection Report Compilation, Independent Review & Official Publication

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-18)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 18` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Inspection Report Compilation, Independent Review & Official Publication |
| `B3` | Test requirement | Inspector report preview and submission from a confirmed findings list. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-18-01 | Preview the findings report | 1. Open Review & Submit.<br>2. View the Findings report preview. | The preview displays the confirmed findings. | Assigned Inspector has completed field work and confirmed a nonempty findings list. | Passed | 2026-11-01 | Trần Tùng Bách | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-29 | Trần Tùng Bách | Team confirmed. |
| TC-18-02 | Keep the report step locked | 1. Open the inspection workspace.<br>2. Inspect the Review & Submit step. | The report step is unavailable. | Assigned Inspector has completed field work and has an unconfirmed findings list. | Passed | 2026-11-01 | Trần Tùng Bách | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-30 | Trần Tùng Bách | Team confirmed. |
| TC-18-03 | Submit the first report | 1. Select Submit for review.<br>2. Select Confirm and Submit. | The inspection report is marked Submitted. | Assigned Inspector has a ready report preview and no previously submitted report for this inspection. | Passed | 2026-11-01 | Trần Tùng Bách | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-29 | Trần Tùng Bách | Team confirmed. |
