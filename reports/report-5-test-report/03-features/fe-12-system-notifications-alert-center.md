# FE-12: System Notifications & Alert Center

## Feature sheet summary

Values for the `Feature 12` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | System Notifications & Alert Center |
| `B3` | Test requirement | Notification deep-links, unread and category filtering, and read state persistence. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-12-01 | Open a new request notification | 1. Sign in as an active Manager and open the Notification Bell or Notifications page.<br>2. Select the alert for the new request. | The linked service request opens. | A Customer has submitted a request while the Manager account is active. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trần Tùng Bách | Passed | 2026-11-26 | Phùng Trung Quốc |  |
| TC-12-02 | Mark one notification as read | 1. Open Notifications as the recipient.<br>2. Open the unread message alert and return to Notifications. | The selected alert is marked read. | The recipient has an unread message alert. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trần Tùng Bách | Passed | 2026-11-26 | Phùng Trung Quốc |  |
| TC-12-03 | Clear the unread count | 1. Open Notifications as the recipient and select Mark all as read.<br>2. Refresh the page. | The unread count clears and stays zero after refresh. | The recipient has at least two unread alerts. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trần Tùng Bách | Passed | 2026-11-26 | Phùng Trung Quốc |  |
| TC-12-04 | Filter notifications by unread, type, and search | 1. Open Notifications on the web portal with mixed read and unread items.<br>2. Select Only unread, choose a type filter, and enter a keyword in Search notifications. | Only unread notifications matching the selected category and keyword remain visible. | Recipient has unread notifications across multiple categories. | Passed | 2026-11-18 | Phùng Trung Quốc | Passed | 2026-11-30 | Trần Hoàng Trung Hiếu | Passed | 2026-12-10 | Phùng Trung Quốc | Peer verified across Web and API flows. |
| TC-12-05 | Deep-link from an unread chat alert | 1. Open the Notification Bell popover or Notifications page when a chat message is unread.<br>2. Select the unread chat entry. | The matching chat channel opens and the unread indicator clears. | Recipient has an unread Order Chat or Inspection Chat message. | Passed | 2026-11-19 | Phùng Trung Quốc | Passed | 2026-12-01 | Trần Tùng Bách | Passed | 2026-12-11 | Phùng Trung Quốc | Peer verified across Web and API flows. |
| TC-12-06 | Mark one alert read via row icon | 1. Open Notifications on web with an unread system alert.<br>2. Click the row Mark as read icon without opening the target route. | That row updates to read and the Only unread count decrements immediately. | Recipient has an unread system notification on web. | Passed | 2026-11-20 | Phùng Trung Quốc | Passed | 2026-12-02 | Trương Thái Như | Passed | 2026-12-12 | Phùng Trung Quốc | Peer verified across Web and API flows. |
