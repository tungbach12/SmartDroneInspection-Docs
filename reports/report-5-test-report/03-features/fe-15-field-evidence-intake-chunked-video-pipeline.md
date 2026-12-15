# FE-15: Field Evidence Intake & Chunked Video Processing Pipeline

## Feature sheet summary

Values for the `Feature 15` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Field Evidence Intake & Chunked Video Processing Pipeline |
| `B3` | Test requirement | Photo intake, size limits, resumable chunked MP4 uploads, frame cropping, and deletion. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-15-01 | Upload a JPEG | 1. On Step 5 Field Evidence, select Choose files and pick a valid JPEG.<br>2. Select Upload. | The photo uploads and appears in the evidence list. | Assigned Inspector is on Step 5 Field Evidence with a JPEG under 10 MB. | Passed | 2026-10-31 | Trần Tùng Bách | Passed | 2026-11-14 | Trương Thái Như | Passed | 2026-11-27 | Trần Tùng Bách | Team confirmed. |
| TC-15-02 | Reject an oversized JPEG | 1. On Step 5 Field Evidence, select Choose files and pick an 11 MiB JPEG.<br>2. Inspect the upload message. | The upload rejects the file with the 10 MB limit message. | Assigned Inspector is on Step 5 Field Evidence with an 11 MiB JPEG. | Passed | 2026-10-31 | Trần Tùng Bách | Passed | 2026-11-14 | Trương Thái Như | Passed | 2026-11-27 | Trần Tùng Bách | Team confirmed. |
| TC-15-03 | Resume an MP4 upload | 1. Select Choose files with a supported MP4, select Upload, and interrupt the connection after one part.<br>2. Restore connection, pick the same MP4 via Choose files to confirm Resumable, and select Upload. | The upload resumes from the remaining parts and finishes cleanly. | Assigned Inspector has a supported MP4 large enough for chunked resumable upload. | Passed | 2026-10-31 | Trần Tùng Bách | Passed | 2026-11-14 | Trương Thái Như | Passed | 2026-11-27 | Trần Tùng Bách | Team confirmed. |
| TC-15-04 | Capture and crop a video frame | 1. On Step 5 Field Evidence, preview an uploaded MP4 and step to a defect frame.<br>2. Select Capture frame and Save cropped image to Evidence. | The cropped PNG is added to the active evidence list linked to the source video. | Assigned Inspector on Step 5 Field Evidence with a playable uploaded MP4. | Passed | 2026-11-19 | Trần Tùng Bách | Passed | 2026-12-01 | Trần Hoàng Trung Hiếu | Passed | 2026-12-11 | Trần Tùng Bách | Peer verified across Web and API flows. |
| TC-15-05 | Delete evidence with linked findings | 1. On Step 5 Field Evidence, choose an evidence item referenced by a finding and select Delete.<br>2. Inspect the linked-findings confirmation dialog and select Delete findings & captures. | Both the capture and its linked findings are removed from the inspection. | Active capture on Field Evidence referenced by an existing defect finding. | Passed | 2026-11-20 | Trần Tùng Bách | Passed | 2026-12-02 | Phùng Trung Quốc | Passed | 2026-12-12 | Trần Tùng Bách | Peer verified across Web and API flows. |
