# FE-13: Flight Permit Upload & Self-Attestation Gate

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-13)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 13` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Flight Permit Upload & Self-Attestation Gate |
| `B3` | Test requirement | Verifies assigned Inspector self-attested flight permit upload (up to 25 MB PDF, JPG, or PNG with matching aircraft registration, validity window, and Restricted Zone ceiling altitude), immediate Stage 2 field session readiness, Manager and Admin read-only permit and audit inspection, and automatic invalidation requiring replacement upload on drone change or out-of-window reschedule. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-13-01 | Assigned Inspector uploads self-attested flight permit with ceiling check, unlocking Stage 2 immediately without Manager approval. | 1. Sign in as the assigned `INSPECTOR`, open a Scheduled, Accepted inspection at Stage 1 (Flight Permit), and try uploading invalid inputs (over 25 MB, mismatched drone serial, expired dates, or missing altitude ceiling in a Restricted Zone).<br>2. Upload a valid PDF or image permit matching the assigned aircraft, scheduled dates, and Restricted Zone altitude ceiling, confirm self-attestation, and submit.<br>3. Verify permit status and Stage 2 availability immediately afterward. | Invalid uploads fail with clear field validation errors; valid self-attested upload marks the permit active immediately and unlocks Stage 2 Pre-flight Check without waiting for Manager approval. | Scheduled, accepted inspection assigned to active Inspector with active pilot licence and drone. | N/A |  |  | Pending |  |  | Passed | 2026-11-26 | Trần Tùng Bách | Verified self-attested permit upload and Stage 2 unlock (Nov 2026). |
| TC-13-02 | Manager and Admin inspect uploaded flight permits and audit history in read-only mode. | 1. Sign in as `MANAGER` and open an inspection carrying an Inspector-uploaded flight permit.<br>2. Inspect the uploaded permit preview, download action, validity dates, ceiling metadata, and submission audit timestamps.<br>3. Repeat the check while signed in as `ADMIN`. | Both `MANAGER` and `ADMIN` view the permit document, metadata, and audit trail strictly read-only without edit, upload, or decision controls. | Scheduled inspection carrying an active Inspector-uploaded flight permit. | N/A |  |  | Pending |  |  | Passed | 2026-11-26 | Trần Tùng Bách | Verified read-only permit and audit view across Manager and Admin (Nov 2026). |
| TC-13-03 | Changing drone or rescheduling outside permit window invalidates permit until replacement upload, then locks once field work starts. | 1. Reassign the occurrence to another Active drone or reschedule the inspection outside the uploaded permit's valid date range.<br>2. Inspect Stage 1 permit status and attempt to Start a field session in Stage 2.<br>3. Upload a valid replacement permit matching the updated drone or dates, start field work, and verify permit mutation controls lock thereafter. | Drone replacement or out-of-window rescheduling clears permit readiness and blocks Stage 2 Start until a matching replacement permit is uploaded; starting a field session locks permit replacement cleanly. | Scheduled inspection with valid active permit, alternate drone, and out-of-window reschedule dates. | N/A |  |  | Pending |  |  | Passed | 2026-11-26 | Trần Tùng Bách | Verified automatic permit reset and post-start lock (Nov 2026). |
