# FE-15: Field Evidence Intake & Chunked Video Processing Pipeline

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-15)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 15` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Field Evidence Intake & Chunked Video Processing Pipeline |
| `B3` | Test requirement | Photo intake, upload size limits and resuming an interrupted MP4 upload. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-15-01 | Upload a JPEG | 1. Select the JPEG on Field Evidence.<br>2. Complete the upload. | The photo appears in the evidence list. | Assigned Inspector is on Field Evidence with a valid JPEG below the upload limit. | Passed | 2026-10-31 | Trần Tùng Bách | Passed | 2026-11-14 | Trương Thái Như | Passed | 2026-11-27 | Trần Tùng Bách | Team confirmed. |
| TC-15-02 | Reject an oversized JPEG | 1. Select the 11 MiB JPEG on Field Evidence.<br>2. Inspect the upload message. | The upload is rejected because the image exceeds the size limit. | Assigned Inspector is on Field Evidence and has an 11 MiB JPEG. | Passed | 2026-10-31 | Trần Tùng Bách | Passed | 2026-11-14 | Trương Thái Như | Passed | 2026-11-27 | Trần Tùng Bách | Team confirmed. |
| TC-15-03 | Resume an MP4 upload | 1. Start the upload and interrupt it after a part has completed.<br>2. Restore the connection and select the same file. | The upload resumes from the remaining parts. | Assigned Inspector has a supported MP4 large enough for the resumable upload flow. | Passed | 2026-10-31 | Trần Tùng Bách | Passed | 2026-11-14 | Trương Thái Như | Passed | 2026-11-27 | Trần Tùng Bách | Team confirmed. |
