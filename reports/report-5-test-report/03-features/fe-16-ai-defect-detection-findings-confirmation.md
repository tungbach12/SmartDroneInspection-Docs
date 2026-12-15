# FE-16: AI Defect Detection & Findings Confirmation

## Feature sheet summary

Values for the `Feature 16` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | AI Defect Detection & Findings Confirmation |
| `B3` | Test requirement | YOLO11 detections, manual findings, remove or restore actions, and report progression gates. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-16-01 | Detect a defect on an image | 1. Open Step 6 Defect Findings.<br>2. Select Analyze all images (1). | An Awaiting review defect box appears on the analyzed photo. | Assigned Inspector has one unanalyzed sample photo meeting media quotas. | Passed | 2026-10-31 | Trần Tùng Bách | Passed | 2026-11-15 | Phùng Trung Quốc | Passed | 2026-11-28 | Trần Tùng Bách | Team confirmed. |
| TC-16-02 | Confirm a pending finding | 1. On Step 6 Defect Findings, open the Unconfirmed filter tab to view the Awaiting review finding.<br>2. Select Confirm on the finding card. | The finding badge updates to Confirmed. | Assigned Inspector has an Awaiting review finding card. | Passed | 2026-10-31 | Trần Tùng Bách | Passed | 2026-11-15 | Phùng Trung Quốc | Passed | 2026-11-28 | Trần Tùng Bách | Team confirmed. |
| TC-16-03 | Block progress with a pending finding | 1. On Step 6 Defect Findings with one Awaiting review finding remaining, inspect the bottom bar.<br>2. Inspect Continue to Report. | Continue to Report is disabled and displays 1 awaiting review. | Assigned Inspector has one Awaiting review finding and meets media quotas. | Passed | 2026-10-31 | Trần Tùng Bách | Passed | 2026-11-15 | Phùng Trung Quốc | Passed | 2026-11-28 | Trần Tùng Bách | Team confirmed. |
| TC-16-04 | Add a manual finding with photo region | 1. On Step 6 Defect Findings, select Add manual finding on a capture card.<br>2. Fill Defect label, Severity, and Note, mark a box via Apply region, and select Save finding. | The manual finding saves under the capture with Confirmed status. | Assigned Inspector on Defect Findings with at least one uploaded photo. | Passed | 2026-11-19 | Trần Tùng Bách | Passed | 2026-12-01 | Phùng Trung Quốc | Passed | 2026-12-11 | Trần Tùng Bách | Peer verified across Web and API flows. |
| TC-16-05 | Remove and restore a defect finding | 1. On Step 6 Defect Findings, select Remove on an active finding and confirm Remove finding.<br>2. Switch to Removed and select Restore Finding. | The finding moves to Removed when deleted and returns to active when restored. | Assigned Inspector has an active finding prior to report submission. | Passed | 2026-11-20 | Trần Tùng Bách | Passed | 2026-12-02 | Trương Thái Như | Passed | 2026-12-12 | Trần Tùng Bách | Peer verified across Web and API flows. |
| TC-16-06 | Confirm zero findings to open Report | 1. On Step 6 Defect Findings with required media met and zero active findings, select Continue to Report.<br>2. Select Confirm and continue in Confirm no findings. | Confirmation succeeds and navigates to Step 7 Review & Submit. | Assigned Inspector with completed field work and zero active defects. | Passed | 2026-11-21 | Trần Tùng Bách | Passed | 2026-12-03 | Trần Hoàng Trung Hiếu | Passed | 2026-12-13 | Trần Tùng Bách | Peer verified across Web and API flows. |
