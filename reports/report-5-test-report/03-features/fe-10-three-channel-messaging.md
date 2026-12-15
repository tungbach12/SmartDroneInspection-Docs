# FE-10: Three-Channel Messaging (Order Chat, Partner Chat & Inspection Chat)

## Feature sheet summary

Values for the `Feature 10` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Three-Channel Messaging (Order Chat, Partner Chat & Inspection Chat) |
| `B3` | Test requirement | Role-scoped messaging channels, attachments, read receipts, and conversation privacy. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-10-01 | Send a message to the order Manager | 1. Open Messages on the Manager tab as the Customer and send a text message.<br>2. Open Messages on the Customer tab as the assigned Manager. | The Manager sees the Customer message on this order. | A Manager has claimed the Customer request. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-12 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc |  |
| TC-10-02 | Keep partner messages private | 1. Open Messages on the Inspector tab as the Manager and send a partner message.<br>2. Sign in as the Customer and open the order conversation. | The Customer conversation does not display the partner message. | The order has an assigned Inspector and Manager. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-12 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc |  |
| TC-10-03 | Deny access to another Customer's chat | 1. Sign in as a different Customer.<br>2. Open the saved conversation link. | The saved conversation content from the other Customer is not displayed. | A link points to a private order conversation owned by the first Customer. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-12 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc |  |
| TC-10-04 | Exchange attachments in Inspection chat | 1. In Customer Messages on the Inspector tab (or mobile Inspection chat), select Attach files, add a PNG or PDF, and send.<br>2. Open Messages on the Customer tab as the assigned Inspector. | The Inspector views the attachment while Manager and Admin have no access. | Active assigned inspection shared by Customer and Inspector. | Passed | 2026-11-17 | Phùng Trung Quốc | Passed | 2026-11-29 | Trần Tùng Bách | Passed | 2026-12-10 | Phùng Trung Quốc | Peer verified across Web and API flows. |
| TC-10-05 | Reject unsupported or oversized chat files | 1. Open any conversation in Web Messages and select Attach files.<br>2. Choose an unsupported file such as TXT or a file exceeding 10 MB. | The composer shows a file format or size validation error and blocks sending. | Authenticated Customer, Manager, or Inspector on Web Messages. | Passed | 2026-11-18 | Phùng Trung Quốc | Passed | 2026-11-30 | Trương Thái Như | Passed | 2026-12-11 | Phùng Trung Quốc | Peer verified across Web and API flows. |
| TC-10-06 | Update Seen status and clear unread badge | 1. Send a message from Manager to Inspector in Messages -> Inspector.<br>2. Open Messages -> Manager as the Inspector, then return to the Manager thread. | The indicator updates from Sent to Seen and the Unread badge clears. | Active Partner Chat conversation between Manager and assigned Inspector. | Passed | 2026-11-19 | Phùng Trung Quốc | Passed | 2026-12-01 | Trần Hoàng Trung Hiếu | Passed | 2026-12-12 | Phùng Trung Quốc | Peer verified across Web and API flows. |
