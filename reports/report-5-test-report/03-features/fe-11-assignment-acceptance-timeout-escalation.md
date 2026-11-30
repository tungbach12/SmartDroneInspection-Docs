# FE-11: Assignment Acceptance Timeout & Escalation Handling

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-11)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 11` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Assignment Acceptance Timeout & Escalation Handling |
| `B3` | Test requirement | Verifies Admin-configurable Step 4 assignment acceptance timeout (default 24 hours), automated expiry monitoring, assignment revocation back to `Pending Assignment`, Manager timeout alert notification, and pre-field assignment withdrawal. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WF2-021 | Pending Step 4 assignment enforces Admin-configurable acceptance timeout, reverts expired assignment to `Pending Assignment`, and escalates alert to the owning Manager. | 1. Sign in as `ADMIN`, open Platform Settings (Operations & Dispatch), and configure the assignment acceptance timeout window.<br>2. Sign in as `MANAGER` and dispatch a Partner Inspector and Drone without Inspector acceptance before the deadline passes.<br>3. Allow the timeout monitor to run, then check the occurrence status and the Manager's Notifications inbox. | Expired unaccepted assignment cancels cleanly, occurrence returns to `Pending Assignment` for re-dispatch, and owning `MANAGER` receives an escalation notification linking to the service request. | Active `ADMIN`, `MANAGER`, and `INSPECTOR` accounts with a dispatched unaccepted occurrence. | N/A |  |  | Pending |  |  | Passed | 2026-11-26 | Phùng Trung Quốc | Verified via automated integration & regression suite (Nov 2026). |
| WF2-032 | Withdraw an accepted assignment before field work | 1. Open the scheduled, accepted inspection as the assigned Inspector and check withdrawal eligibility.<br>2. Submit a withdrawal request with a non-empty reason.<br>3. Verify the assignment status after withdrawal. | Withdrawal is allowed before field work starts. The request succeeds and marks the scheduled occurrence for reassignment. | Scheduled, accepted inspection with no started session for the current assignment. | N/A |  |  | N/A |  |  | Passed | 2026-11-26 | Phùng Trung Quốc | Verified via automated assignment withdrawal tests (Nov 2026). |
