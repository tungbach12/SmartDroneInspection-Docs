# FE-11: Assignment Acceptance Timeout & Escalation Handling

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-11)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 11` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Assignment Acceptance Timeout & Escalation Handling |
| `B3` | Test requirement | Verifies Admin-configurable Step 4 assignment acceptance timeout (`1–720` hours, default `24` hours), automated expiry monitoring, revocation of unaccepted assignments back to `Pending Assignment`, Manager escalation notifications, Inspector `Accept mission` and `Decline mission` controls, post-acceptance `Need help?` Partner Chat escalation, and backend pre-field `decline` versus post-abort `409` rejection. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-11-01 | Pending assignment enforces Admin-configurable acceptance timeout, reverts expired assignment, and notifies Manager. | 1. Sign in as `ADMIN`, open Platform Settings (Operations & Dispatch), and configure the assignment acceptance timeout window (`1–720` hours, default `24` hours).<br>2. Sign in as `MANAGER` and dispatch a Partner Inspector and Drone without Inspector acceptance before the deadline passes.<br>3. Allow the timeout monitor to run, then inspect the occurrence status and the Manager's Notifications inbox. | Expired unaccepted assignment cancels cleanly, occurrence returns to `Pending Assignment` for re-dispatch, and owning `MANAGER` receives an escalation notification linking to the service request. | Active `ADMIN`, `MANAGER`, and `INSPECTOR` accounts with a dispatched unaccepted occurrence. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc | Verified live (2026-12-02): 0 or 721 blocked, 2h saved, monitor reverted overdue mission to Pending Assignment with Manager alert. |
| TC-11-02 | Inspector accepts or declines pending assignments, escalates post-accept issues via `Need help?`, and backend blocks withdrawal after field start. | 1. Open a pending assignment as the assigned Inspector to verify `Accept mission` and `Decline mission` with a written reason.<br>2. Accept another pending assignment before field work, verify Stage 1 Flight Permit controls (`Save flight permit`) and workspace header `Need help?`, and submit an escalation.<br>3. Verify the Manager receives the urgent escalation card in Partner Chat and recovers via `Assign another team`.<br>4. Verify backend `decline` accepts pre-field cancellation yet rejects calls once field work started (`409` after session start or abort). | Pending `Decline mission` frees the occurrence for reassignment; accepted Stage 1 missions coordinate crew requests via `Need help?` Partner Chat; backend allows pre-field decline and rejects post-abort withdrawal (`409`). | Scheduled inspections for the assigned Inspector both before field work and after an aborted session. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc | Verified live (2026-12-02): Pending `Decline mission` and `Need help?` Partner Chat recovery worked; post-abort decline returned 409. |
