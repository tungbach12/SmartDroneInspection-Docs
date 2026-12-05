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
| TC-11-01 | Pending assignment enforces Admin-configurable acceptance timeout, reverts expired assignment, and notifies Manager. | 1. Sign in as `ADMIN`, open Platform Settings (Operations & Dispatch), and configure the assignment acceptance timeout window (`1–720` hours, default `24` hours).<br>2. Sign in as `MANAGER` and dispatch a Partner Inspector and Drone without Inspector acceptance before the deadline passes.<br>3. Allow the timeout monitor to run, then inspect the occurrence status and the Manager's Notifications inbox. | Expired unaccepted assignment cancels cleanly, occurrence returns to `Pending Assignment` for re-dispatch, and owning `MANAGER` receives an escalation notification linking to the service request. | Active `ADMIN`, `MANAGER`, and `INSPECTOR` accounts with a dispatched unaccepted occurrence. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc | Verified live (2026-12-03): 0 or 721 blocked, 2h saved, monitor reverted overdue mission with Manager alert. |
| TC-11-02 | Inspector accepts or declines pending assignments, escalates post-accept issues via `Need help?`, and backend blocks withdrawal after field start. | 1. As the assigned Inspector, submit `Decline mission` with a written reason. As Manager, assign the same Inspector and drone to another request in the same window and verify that the original request retains the reason.<br>2. Accept another pending assignment before field work, verify Stage 1 Flight Permit controls (`Save flight permit`) and workspace header `Need help?`, and submit an escalation.<br>3. Verify the Manager receives the urgent escalation card in Partner Chat and recovers via `Assign another team`.<br>4. Verify backend `decline` accepts pre-field cancellation yet rejects calls once field work started (`409` after session start or abort). | Decline releases both resources for the other request and preserves recovery on the original occurrence. Stage 1 routes crew requests via `Need help?` Partner Chat, and withdrawal is refused after field work starts. | Scheduled inspections for the assigned Inspector both before field work and after an aborted session. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc | Verified live (2026-12-03): Accept hides Decline, Save permit, Need help Partner Chat, Reassign recovery, 409. |

## Supplemental automated verification

| Case | Date | Tester | Result | Evidence |
| --- | --- | --- | --- | --- |
| TC-11-01 | 2026-12-05 | Codex | Passed | The pending assignment held the slot one second before the default deadline. At 24 hours, the monitoring check cancelled the inspection, opened the occurrence for assignment, and cleared the Inspector and drone reservations. A separate alert check verified the assigned Manager's link to the service request. |
| TC-11-02 | 2026-12-05 | Codex | Failed | Decline saved the Inspector's reason, enabled Manager reassignment, and generated an alert for the assigned Manager in automated checks. A linked contract occurrence still reported the window as occupied when another service request checked the same Inspector and drone. The expected result is that the window becomes available after decline. |
| TC-11-02 retest | 2026-12-05 | Codex | Passed | The Manager assigned the same Inspector and drone to a second signed request in the same window. Conflict checks confirmed each resource was free after decline and the new assignment reserved the window. The original occurrence retained its decline record. |

The rerun used local test data.

## Browser retest

| Case | Date | Tester | Result | Evidence |
| --- | --- | --- | --- | --- |
| TC-11-02 | 2026-12-05 | Codex | Passed | In Chrome on the local web app, the Inspector declined with a written reason. The Manager saw that reason on the original request, found the same Inspector and drone serial eligible for 08:00–10:00 on December 7, and assigned them to a second request. The second request displayed `Assigned` and `Occurrence assigned.` |
