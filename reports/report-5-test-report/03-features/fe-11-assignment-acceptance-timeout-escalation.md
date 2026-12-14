# FE-11: Assignment Acceptance Timeout & Escalation Handling

## Feature sheet summary

Values for the `Feature 11` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Assignment Acceptance Timeout & Escalation Handling |
| `B3` | Test requirement | Verify acceptance and expiry of an assignment. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-11-01 | Release an unanswered assignment | 1. Open the pending occurrence as its Manager.<br>2. Allow the acceptance period to expire.<br>3. Refresh the occurrence after the timeout check. | The occurrence awaits reassignment. | The Inspector has not responded to the assignment. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc |  |
| TC-11-02 | Accept a pending mission | 1. Open the pending mission as the assigned Inspector.<br>2. Choose Accept mission and confirm. | The mission shows the acceptance and allows permit entry. | The acceptance window is still open. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc |  |
