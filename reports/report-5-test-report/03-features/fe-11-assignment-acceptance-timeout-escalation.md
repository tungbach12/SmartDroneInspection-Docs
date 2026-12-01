# FE-11: Assignment Acceptance Timeout & Escalation Handling

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-11)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 11` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Assignment Acceptance Timeout & Escalation Handling |
| `B3` | Test requirement | Verifies Admin-configurable Step 4 assignment acceptance timeout (`1–720` hours, default `24` hours), automated expiry monitoring, revocation of unaccepted assignments back to `Pending Assignment`, Manager escalation notifications, Inspector Accept or Decline, pre-field assignment withdrawal, and blocking withdrawal once field work begins (including after abort). |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-11-01 | Pending assignment enforces Admin-configurable acceptance timeout, reverts expired assignment, and notifies Manager. | 1. Sign in as `ADMIN`, open Platform Settings (Operations & Dispatch), and configure the assignment acceptance timeout window (`1–720` hours, default `24` hours).<br>2. Sign in as `MANAGER` and dispatch a Partner Inspector and Drone without Inspector acceptance before the deadline passes.<br>3. Allow the timeout monitor to run, then inspect the occurrence status and the Manager's Notifications inbox. | Expired unaccepted assignment cancels cleanly, occurrence returns to `Pending Assignment` for re-dispatch, and owning `MANAGER` receives an escalation notification linking to the service request. | Active `ADMIN`, `MANAGER`, and `INSPECTOR` accounts with a dispatched unaccepted occurrence. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc | Verified via automated integration & regression suite (Nov 2026). |
| TC-11-02 | Inspector accepts, declines, or withdraws before field work, while withdrawal after a started or aborted session is blocked. | 1. Open a pending assignment as the assigned Inspector to test Accept and Decline with reason.<br>2. On an accepted scheduled inspection with no started field session, submit Withdraw from assignment with a written reason.<br>3. On another occurrence where a field session has already started (including after Abort), check whether withdrawal controls appear or succeed. | Pre-field withdrawal succeeds and marks the scheduled occurrence for Manager reassignment; once field work has started (even after an abort), the withdrawal option is disabled in UI and rejected cleanly. | Scheduled inspections for the assigned Inspector both before field work and after an aborted session. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc | Merged pre-field withdrawal and post-abort withdrawal rejection checks. |
