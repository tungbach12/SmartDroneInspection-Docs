# FE-14: On-Site Field Session & SmartDroneHub Telemetry

## Feature sheet summary

Values for the `Feature 14` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | On-Site Field Session & SmartDroneHub Telemetry |
| `B3` | Test requirement | Field session start, abort, offline log import, manual declaration, and completion. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-14-01 | Start a field session | 1. On Step 2 Pre-flight Check, complete the Pre-flight safety checklist.<br>2. Select Start session & Continue to Flight. | The inspection is marked In Progress and opens Step 3 Flight Operation. | Assigned Inspector has a Submitted by Inspector permit and the scheduled window is open. | Passed | 2026-10-30 | Trần Tùng Bách | Passed | 2026-11-14 | Trần Hoàng Trung Hiếu | Passed | 2026-11-26 | Trần Tùng Bách | Team confirmed. |
| TC-14-02 | Complete a field session | 1. On Step 4 Post-flight & Items, complete the post-flight checks and Target Building Inspection Items.<br>2. Select Complete session & Continue to Evidence. | The inspection is marked Field Completed and opens Step 5 Field Evidence. | Standard inspection with an active session and a recorded flight or log. | Passed | 2026-10-30 | Trần Tùng Bách | Passed | 2026-11-14 | Trần Hoàng Trung Hiếu | Passed | 2026-11-26 | Trần Tùng Bách | Team confirmed. |
| TC-14-03 | Abort the first field session | 1. On Step 3 Flight Operation, select Abort session.<br>2. Enter the abort reason and confirm with Abort session. | The inspection returns to Scheduled. | The first field session is open and the Inspector has a valid abort reason. | Passed | 2026-10-30 | Trần Tùng Bách | Passed | 2026-11-14 | Trần Hoàng Trung Hiếu | Passed | 2026-11-26 | Trần Tùng Bách | Team confirmed. |
| TC-14-04 | Import an offline flight log | 1. On Step 3 Flight Operation, expand Unable to connect and Import a flight log.<br>2. Select Choose log and upload a valid SRT, CSV, KML, or GPX log within 15 MB. | Flight log saved appears and Continue to Post-flight & Items enables. | Open field session on Flight Operation with an offline flight log file up to 15 MB. | Passed | 2026-11-19 | Trần Tùng Bách | Passed | 2026-12-01 | Trương Thái Như | Passed | 2026-12-11 | Trần Tùng Bách | Peer verified across Web and API flows. |
| TC-14-05 | Save a manual flight declaration | 1. On Step 3 Flight Operation, open Declare flight manually.<br>2. Choose Reason for no live tracking, fill duration and Field note, tick confirmation, and select Save manual declaration. | Manual declaration saved appears and Continue to Post-flight & Items enables. | Open field session on Flight Operation when live telemetry and log export are unavailable. | Passed | 2026-11-20 | Trần Tùng Bách | Passed | 2026-12-02 | Trần Hoàng Trung Hiếu | Passed | 2026-12-12 | Trần Tùng Bách | Peer verified across Web and API flows. |
