# FE-13: Flight Permit Upload & Self-Attestation Gate

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-13)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 13` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Flight Permit Upload & Self-Attestation Gate |
| `B3` | Test requirement | Inspector permit upload and schedule changes within and outside the permit validity window. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-13-01 | Save a valid permit | 1. At Step 1, attach a valid PDF and fill in the required permit details.<br>2. Select Save flight permit and then Confirm & save. | The permit is marked approved. | Inspection is Scheduled and accepted by the assigned Inspector. The permit dates cover the planned inspection. | Passed | 2026-10-30 | Trần Tùng Bách | Passed | 2026-11-13 | Phùng Trung Quốc | Passed | 2026-11-26 | Trần Tùng Bách | Team confirmed. |
| TC-13-02 | Reject a permit that ends too early | 1. At Step 1, set Valid to to a future time earlier than the scheduled inspection end.<br>2. Select Save flight permit. | The form tells the Inspector that the permit must cover the scheduled end and blocks saving. | Inspection is Scheduled and accepted by the assigned Inspector. A valid PDF and all other permit details are ready. | Passed | 2026-10-30 | Trần Tùng Bách | Passed | 2026-11-13 | Phùng Trung Quốc | Passed | 2026-11-26 | Trần Tùng Bách | Team confirmed. |
| TC-13-03 | Reschedule within the permit window | 1. As Manager, open the inspection's scheduling controls.<br>2. Move both endpoints of the schedule to times within the permit window and save. | The permit stays approved. | Scheduled inspection has an approved permit and an available Inspector and drone. | Passed | 2026-10-30 | Trần Tùng Bách | Passed | 2026-11-13 | Phùng Trung Quốc | Passed | 2026-11-26 | Trần Tùng Bách | Team confirmed. |
| TC-13-04 | Reschedule outside the permit window | 1. As Manager, open the inspection's scheduling controls.<br>2. Move the inspection end past the permit expiry and save. | Step 1 requires the Inspector to upload an updated permit. | Scheduled inspection has an approved permit and an available Inspector and drone. | Passed | 2026-10-30 | Trần Tùng Bách | Passed | 2026-11-13 | Phùng Trung Quốc | Passed | 2026-11-26 | Trần Tùng Bách | Team confirmed. |
