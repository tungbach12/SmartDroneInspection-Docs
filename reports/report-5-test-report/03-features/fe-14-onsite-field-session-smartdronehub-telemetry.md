# FE-14: On-Site Field Session & SmartDroneHub MAVLink Telemetry

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-14)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 14` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | On-Site Field Session & SmartDroneHub MAVLink Telemetry |
| `B3` | Test requirement | Inspection status changes on session start, completion and abort. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-14-01 | Start a field session | 1. Open Pre-flight Check.<br>2. Select Start session & Continue to Flight. | The inspection is marked In Progress. | Assigned Inspector has a valid permit, a completed pre-flight checklist and a safety note. The scheduled window is open. | Passed | 2026-10-30 | Trần Tùng Bách | Passed | 2026-11-14 | Trần Hoàng Trung Hiếu | Passed | 2026-11-26 | Trần Tùng Bách | Team confirmed. |
| TC-14-02 | Complete a field session | 1. Open the post-flight step.<br>2. Select Complete session & Continue to Evidence. | The inspection is marked Field Completed. | Standard inspection with an active session, a recorded flight and completed post-flight checks and inspection items. | Passed | 2026-10-30 | Trần Tùng Bách | Passed | 2026-11-14 | Trần Hoàng Trung Hiếu | Passed | 2026-11-26 | Trần Tùng Bách | Team confirmed. |
| TC-14-03 | Abort the first field session | 1. Select Abort session from the field operation.<br>2. Enter the reason and confirm the abort. | The inspection returns to Scheduled. | The first field session is open and the Inspector has a valid abort reason. | Passed | 2026-10-30 | Trần Tùng Bách | Passed | 2026-11-14 | Trần Hoàng Trung Hiếu | Passed | 2026-11-26 | Trần Tùng Bách | Team confirmed. |
