# FE-24: Post-Remediation Re-inspection & Defect Verification

## Feature sheet summary

Values for the `Feature 24` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Post-Remediation Re-inspection & Defect Verification |
| `B3` | Test requirement | Paid follow-up requests, defect verification rules, expiry gates, and mobile re-inspection. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-24-01 | Open a linked re-inspection request | 1. Open Step 3 Service Payment on the paid inspection with a published report.<br>2. Select Schedule Re-inspection. | The request form opens with a link to the source inspection. | Owning Customer has a paid inspection with a published report, confirmed findings, and no open follow-up. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Team confirmed. |
| TC-24-02 | Save a resolved verdict with fresh evidence | 1. On Step 5 Defect Verification, choose a target defect, select an eligible fresh capture, and set Verification resolution to RESOLVED.<br>2. Select Save verification. | The verdict is saved as Resolved. | Inspector has a completed re-inspection session and an eligible fresh photo for the target defect. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Team confirmed. |
| TC-24-03 | Require fresh evidence for Resolved | 1. On Step 5 Defect Verification, set Verification resolution to RESOLVED with Or select existing capture kept at None.<br>2. Select Save verification. | The form warns that fresh re-inspection evidence is required and leaves the verdict unsaved. | Inspector is verifying a target defect in a re-inspection. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Team confirmed. |
| TC-24-04 | Save Unresolved verdict with field notes | 1. On Step 5 Defect Verification, choose UNRESOLVED without capture or notes and select Save verification.<br>2. Enter Inspector field verification notes, select Save verification, then select Proceed to Verification Report. | Saving without capture or notes is blocked, while saving with notes unlocks Proceed to Verification Report. | Inspector on Defect Verification with a field-completed re-inspection. | Passed | 2026-11-23 | Trương Thái Như | Passed | 2026-12-05 | Trần Hoàng Trung Hiếu | Passed | 2026-12-14 | Trương Thái Như | Peer verified across Web and API flows. |
| TC-24-05 | Block duplicate follow-up and expired verdicts | 1. Attempt Schedule Re-inspection on an inspection that already has an active follow-up.<br>2. Open Verify & Submit on a re-inspection containing an expired Resolved verdict. | Duplicate follow-up requests are blocked, and expired verdicts show the expiry banner and block publication. | Source paid inspection with an active follow-up or a re-inspection holding an expired verdict. | Passed | 2026-11-24 | Trương Thái Như | Passed | 2026-12-06 | Phùng Trung Quốc | Passed | 2026-12-15 | Trương Thái Như | Peer verified across Web and API flows. |
| TC-24-06 | Request a linked re-inspection on mobile | 1. Open mobile Settlement on a paid inspection with confirmed findings and tap Request Re-inspection.<br>2. Check the locked asset banner, choose a date, enter scope, and tap Confirm. | A linked one-time re-inspection request is created and opens its request detail screen. | Customer mobile account with a paid inspection that has confirmed findings and no active follow-up. | Passed | 2026-11-25 | Trương Thái Như | Passed | 2026-12-07 | Trần Tùng Bách | Passed | 2026-12-15 | Trương Thái Như | Verified on Customer mobile. |
