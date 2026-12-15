# FE-11: Assignment Acceptance Timeout & Escalation Handling

## Feature sheet summary

Values for the `Feature 11` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Assignment Acceptance Timeout & Escalation Handling |
| `B3` | Test requirement | Mission acceptance, decline reason, timeout expiry, Manager escalation, and timeout settings. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-11-01 | Release an unanswered assignment | 1. Open the pending occurrence in Service requests as its Manager after the timeout window.<br>2. Refresh the occurrence. | The timeout alert appears and the occurrence awaits reassignment. | The Inspector has not responded before the acceptance period expired. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc |  |
| TC-11-02 | Accept a pending mission | 1. Open the pending mission in Inspections as the assigned Inspector.<br>2. Select Accept mission. | The mission updates to Scheduled immediately without a confirmation dialog and allows permit entry. | The acceptance window is still open. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc |  |
| TC-11-03 | Decline a pending mission with a reason | 1. Open a pending mission in Inspections as the assigned Inspector.<br>2. Select Decline mission, enter a Decline reason, and select Confirm decline. | The assignment marks Declined and flags Reassignment required for the Manager. | Inspector has an unaccepted assignment with the acceptance window open. | Passed | 2026-11-17 | Phùng Trung Quốc | Passed | 2026-11-29 | Trương Thái Như | Passed | 2026-12-10 | Phùng Trung Quốc | Peer verified across Web and API flows. |
| TC-11-04 | Escalate an accepted mission via Need help | 1. Open an accepted inspection as the Inspector and select Need help.<br>2. Pick Urgency level and Reason, enter details, and select Send to Manager. | A structured escalation message is posted into Partner Chat with the Manager. | Inspector has an accepted inspection assigned by a Manager. | Passed | 2026-11-18 | Phùng Trung Quốc | Passed | 2026-11-30 | Trần Hoàng Trung Hiếu | Passed | 2026-12-11 | Phùng Trung Quốc | Peer verified across Web and API flows. |
| TC-11-05 | Validate acceptance timeout setting bounds | 1. Sign in as Admin and open Operations settings.<br>2. Enter 0 or 721 in Assignment acceptance timeout (hours) and attempt to save, then save 24. | Out-of-range values trigger inline validation while a value in 1 to 720 hours saves cleanly. | Active Admin account on platform settings. | Passed | 2026-11-19 | Phùng Trung Quốc | Passed | 2026-12-01 | Trần Tùng Bách | Passed | 2026-12-12 | Phùng Trung Quốc | Peer verified across Web and API flows. |
