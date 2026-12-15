# FE-18: Inspection Report Compilation, Independent Review & Official Publication

## Feature sheet summary

Values for the `Feature 18` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Inspection Report Compilation, Independent Review & Official Publication |
| `B3` | Test requirement | Inspector report preview, submission or withdrawal, Manager return, SoD approval, and publication. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-18-01 | Preview the findings report | 1. Open Step 7 Review & Submit.<br>2. View the Findings report tab. | The preview displays the confirmed findings. | Assigned Inspector has completed field work and confirmed a nonempty findings list. | Passed | 2026-11-01 | Trần Tùng Bách | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-29 | Trần Tùng Bách | Team confirmed. |
| TC-18-02 | Keep the report step locked | 1. Open the inspection workspace.<br>2. Inspect the Step 7 Review & Submit step. | Step 7 stays in Waiting status and displays Report not ready. | Assigned Inspector has completed field work and has an unconfirmed findings list. | Passed | 2026-11-01 | Trần Tùng Bách | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-30 | Trần Tùng Bách | Team confirmed. |
| TC-18-03 | Submit the first report | 1. On Step 7 Review & Submit, select Submit for review.<br>2. Select Confirm and Submit. | The inspection report is marked Submitted. | Assigned Inspector has a ready report preview and no previously submitted report. | Passed | 2026-11-01 | Trần Tùng Bách | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-29 | Trần Tùng Bách | Team confirmed. |
| TC-18-04 | Withdraw an unreviewed submitted report | 1. Open Step 7 Review & Submit on a Submitted report before Manager review.<br>2. Select Withdraw submission and revise. | The submission is withdrawn so findings or summary can be revised. | Submitted report v1 with no Manager review decision recorded yet. | Passed | 2026-11-20 | Trần Tùng Bách | Passed | 2026-12-02 | Trần Hoàng Trung Hiếu | Passed | 2026-12-12 | Trần Tùng Bách | Peer verified across Web and API flows. |
| TC-18-05 | Return report and compile new version | 1. As an independent Manager on Report Decision, select Return with reason, choose a revision area, enter Reason for return, and confirm.<br>2. As Inspector on Review & Submit, edit Report summary, select Compile & submit new version, and select Confirm and Submit. | Version 1 becomes Returned with the reason visible, and resubmission creates Submitted version 2. | Independent Manager reviewing a Submitted report version 1. | Passed | 2026-11-21 | Trần Tùng Bách | Passed | 2026-12-03 | Phùng Trung Quốc | Passed | 2026-12-13 | Trần Tùng Bách | Peer verified across Web and API flows. |
| TC-18-06 | Block self-review and publish independently | 1. Sign in as the report author Manager and open Report Decision.<br>2. Sign in as an independent Manager, select Approve report, and confirm Approve report. | The author sees the separation-of-duties notice without decision actions, while the second Manager publishes directly. | Report submitted by Manager A alongside an independent Manager B account. | Passed | 2026-11-22 | Trần Tùng Bách | Passed | 2026-12-04 | Trương Thái Như | Passed | 2026-12-14 | Trần Tùng Bách | Peer verified across Web and API flows. |
