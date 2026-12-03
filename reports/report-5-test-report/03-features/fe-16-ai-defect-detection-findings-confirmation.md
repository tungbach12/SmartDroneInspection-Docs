# FE-16: AI Defect Detection & Findings Confirmation

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-16)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 16` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | AI Defect Detection & Findings Confirmation |
| `B3` | Test requirement | YOLO11 detections, individual finding confirmation and the report progression gate. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-16-01 | Detect a defect on an image | 1. Open Defect Findings.<br>2. Select Analyze all images. | A defect box appears on the sample photo. | Assigned Inspector has one unanalysed sample photo that yields a YOLO11 detection. | Passed | 2026-10-31 | Trần Tùng Bách | Passed | 2026-11-15 | Phùng Trung Quốc | Passed | 2026-11-28 | Trần Tùng Bách | Team confirmed. |
| TC-16-02 | Confirm a pending finding | 1. Open that finding in Defect Findings.<br>2. Select Confirm on the finding. | The finding is marked Confirmed. | Assigned Inspector has a visible pending finding. | Passed | 2026-10-31 | Trần Tùng Bách | Passed | 2026-11-15 | Phùng Trung Quốc | Passed | 2026-11-28 | Trần Tùng Bách | Team confirmed. |
| TC-16-03 | Block progress with a pending finding | 1. Open Defect Findings with the finding still pending.<br>2. Inspect Continue to Report. | Continue to Report is disabled. | Assigned Inspector has one pending finding and otherwise meets the requirements to continue. | Passed | 2026-10-31 | Trần Tùng Bách | Passed | 2026-11-15 | Phùng Trung Quốc | Passed | 2026-11-28 | Trần Tùng Bách | Team confirmed. |
