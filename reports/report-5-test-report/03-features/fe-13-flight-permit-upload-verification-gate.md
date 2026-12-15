# FE-13: Flight Permit Upload & Self-Attestation Gate

## Feature sheet summary

Values for the `Feature 13` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Flight Permit Upload & Self-Attestation Gate |
| `B3` | Test requirement | Inspector permit upload, replacement, and schedule changes relative to the permit window. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-13-01 | Save a valid permit | 1. On Step 1 Flight Permit, attach a valid PDF and fill Permit number, Issuing authority, Valid from, and Valid to.<br>2. Select Save flight permit and then Confirm & save. | The permit status chip displays Submitted by Inspector. | Inspection is Scheduled and accepted by the assigned Inspector. Permit dates cover the planned window. | Passed | 2026-10-30 | Trần Tùng Bách | Passed | 2026-11-13 | Phùng Trung Quốc | Passed | 2026-11-26 | Trần Tùng Bách | Team confirmed. |
| TC-13-02 | Reject a permit that ends too early | 1. On Step 1 Flight Permit, attach a PDF, enter permit details, and set Valid to before the planned end.<br>2. Select Save flight permit. | An error states the permit must cover the planned inspection end time and blocks saving. | Inspection is Scheduled and accepted by the assigned Inspector with a valid PDF ready. | Passed | 2026-10-30 | Trần Tùng Bách | Passed | 2026-11-13 | Phùng Trung Quốc | Passed | 2026-11-26 | Trần Tùng Bách | Team confirmed. |
| TC-13-03 | Reschedule within the permit window | 1. Open Inspection actions on the inspection as Manager and choose Reschedule & Reassign.<br>2. Move both timestamps inside the permit window and select Save schedule. | The permit status chip keeps Submitted by Inspector. | Scheduled inspection has a valid permit and an available Inspector and drone. | Passed | 2026-10-30 | Trần Tùng Bách | Passed | 2026-11-13 | Phùng Trung Quốc | Passed | 2026-11-26 | Trần Tùng Bách | Team confirmed. |
| TC-13-04 | Reschedule outside the permit window | 1. Open Inspection actions on the inspection as Manager and choose Reschedule & Reassign.<br>2. Move the end time past the permit expiry and select Save schedule. | Step 1 changes to Re-upload required and Step 2 locks in Waiting status. | Scheduled inspection has a valid permit and an available Inspector and drone. | Passed | 2026-10-31 | Trần Tùng Bách | Passed | 2026-11-14 | Phùng Trung Quốc | Passed | 2026-11-27 | Trần Tùng Bách | Team confirmed. |
| TC-13-05 | Replace an active flight permit | 1. On Step 1 Flight Permit, select Replace permit.<br>2. Attach a replacement PDF, verify dates, and select Save flight permit then Confirm & replace. | The new permit replaces the previous file under Submitted by Inspector. | Scheduled inspection with an active permit and a replacement PDF covering the window. | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-30 | Phùng Trung Quốc | Passed | 2026-12-11 | Trần Tùng Bách | Peer verified across Web and API flows. |
