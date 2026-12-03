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
| TC-24-01 | Open a linked re-inspection request | 1. Open the published report.<br>2. Select Schedule Re-inspection. | The request form opens with a link to the source inspection. | Owning Customer has a completed inspection with a published report and no open follow-up. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Team confirmed. |
| TC-24-02 | Save a resolved verdict with fresh evidence | 1. Select Resolved and attach the eligible photo to the verification.<br>2. Select Save verification. | The verdict is saved as Resolved. | Inspector has a completed re-inspection session and an eligible fresh photo for the target defect. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Team confirmed. |
| TC-24-03 | Require fresh evidence for Resolved | 1. Select Resolved and leave the evidence reference empty.<br>2. Select Save verification. | The system prompts for fresh re-inspection evidence and leaves the verdict unsaved. | Inspector is verifying a target defect in a re-inspection. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Team confirmed. |
