# FE-10: Three-Channel Messaging (Order Chat, Partner Chat & Inspection Chat)

## Feature sheet summary

Values for the `Feature 10` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Three-Channel Messaging (Order Chat, Partner Chat & Inspection Chat) |
| `B3` | Test requirement | Check order and partner conversation privacy. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-10-01 | Send a message to the order Manager | 1. Open the order as the Customer.<br>2. Send a text message in its conversation.<br>3. Open the same conversation as the assigned Manager. | The Manager sees the Customer message on this order. | A Manager has claimed the Customer request. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-12 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc |  |
| TC-10-02 | Keep partner messages private | 1. Open the partner conversation as the Manager.<br>2. Send a message to the assigned Inspector.<br>3. Sign in as the Customer and open the order conversation. | The Customer conversation does not display the partner message. | The order has an assigned Inspector and Manager. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-12 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc |  |
| TC-10-03 | Deny access to another Customer's chat | 1. Sign in as a different Customer.<br>2. Open the saved conversation link. | The conversation content is hidden. | A link points to a private order conversation owned by the first Customer. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-12 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc |  |
