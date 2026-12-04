# FE-24: Post-Remediation Re-inspection & Defect Verification

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-24)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 24` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Post-Remediation Re-inspection & Defect Verification |
| `B3` | Test requirement | Linked re-inspection and fresh evidence for resolved verdicts. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-24-01 | Open a linked re-inspection request | 1. Open Service Payment for the original inspection.<br>2. Click Schedule Re-inspection. | Create inspection request opens and shows Re-inspection linked to source inspection. | The Customer has a completed original inspection linked to a building. Its report is published and paid, with a confirmed defect and no active follow-up. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | Opened the form. No request was submitted. |
| TC-24-02 | Save a resolved verdict with a new photo | 1. Open Defect Verification for the re-inspection.<br>2. Select RESOLVED in Verification resolution.<br>3. Pick the new photo in Or select existing capture.<br>4. Click Save verification. | The defect shows RESOLVED. | The assigned Inspector completed the re-inspection field session and has a new photo from that session. The report is not submitted. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | After reload, the photo and RESOLVED status were still visible. |
| TC-24-03 | Require a new photo to mark a defect resolved | 1. Open Defect Verification for the re-inspection.<br>2. Select RESOLVED in Verification resolution.<br>3. Leave Or select existing capture set to None.<br>4. Click Save verification. | The page asks for a new re-inspection photo. The saved status does not change. | The assigned Inspector completed the re-inspection field session. The defect can still be edited and has no photo or saved RESOLVED status. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | The warning appeared and the saved status stayed the same. |
