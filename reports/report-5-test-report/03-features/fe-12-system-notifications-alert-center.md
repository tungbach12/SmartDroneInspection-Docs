# FE-12: System Notifications & Alert Center

## Feature sheet summary

Values for the `Feature 12` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | System Notifications & Alert Center |
| `B3` | Test requirement | Check notification links and read status. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-12-01 | Open a new request notification | 1. Sign in as an active Manager.<br>2. Open the notification list.<br>3. Select the alert for the new request. | The linked request opens. | A Customer has submitted a request while the Manager account is active. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trần Tùng Bách | Passed | 2026-11-26 | Phùng Trung Quốc |  |
| TC-12-02 | Mark one notification as read | 1. Open the notification list as the recipient.<br>2. Open the unread message alert.<br>3. Return to the list. | The selected alert is marked as read. | The recipient has an unread message alert. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trần Tùng Bách | Passed | 2026-11-26 | Phùng Trung Quốc |  |
| TC-12-03 | Clear the unread count | 1. Open the notification list as the recipient.<br>2. Choose Mark all as read.<br>3. Refresh the page. | The unread count clears and stays clear after refresh. | The recipient has at least two unread alerts. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trần Tùng Bách | Passed | 2026-11-26 | Phùng Trung Quốc |  |
