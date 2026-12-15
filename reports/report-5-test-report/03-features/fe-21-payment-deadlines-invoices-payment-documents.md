# FE-21: Payment Deadlines, Invoices & Payment Document Management

## Feature sheet summary

Values for the `Feature 21` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Payment Deadlines, Invoices & Payment Document Management |
| `B3` | Test requirement | Net-15 deadlines, overdue visibility, and Customer payment notice and receipt PDFs. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-21-01 | Set a payment deadline | 1. Open Step 2 Inspection Report, select Accept Report, and select Confirm & Accept Report.<br>2. On Step 3 Service Payment, compare Pay by with the acceptance date. | The due date is 15 days after acceptance. | Customer owns an unaccepted published report with a configured 15-day payment term. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Phùng Trung Quốc | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
| TC-21-02 | Download the payment notice | 1. Open Step 3 Service Payment for the unpaid invoice.<br>2. Select Download payment notice (PDF). | The downloaded PDF payment notice shows 7,700,000 VND due. | Customer owns an accepted report with 7,700,000 VND outstanding. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Phùng Trung Quốc | Passed | 2026-11-29 | Trương Thái Như | Team confirmed. |
| TC-21-03 | Download the payment receipt | 1. Open Step 3 Service Payment for the paid invoice.<br>2. Select Download payment receipt (PDF). | The PDF receipt downloads for the settled payment. | Customer owns an invoice with a verified payment. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Phùng Trung Quốc | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
| TC-21-04 | Flag overdue invoice and open Pay now | 1. Open Billing & Payments for a Customer with an overdue invoice.<br>2. Inspect Pending & overdue payments and select Pay now. | The invoice shows an Overdue chip and Pay now navigates directly to Service Payment. | Customer owns an accepted inspection past its Pay by deadline. | Passed | 2026-11-21 | Trương Thái Như | Passed | 2026-12-03 | Trần Hoàng Trung Hiếu | Passed | 2026-12-13 | Trương Thái Như | Peer verified across Web and API flows. |
| TC-21-05 | Download Notice and Receipt PDF on mobile | 1. Open the Settlement tab for an unpaid accepted report on Customer mobile and tap Notice PDF.<br>2. Complete settlement payment and tap Receipt PDF. | Notice PDF downloads before settlement and Receipt PDF downloads after payment. | Customer mobile account with an accepted inspection invoice. | Passed | 2026-11-22 | Trương Thái Như | Passed | 2026-12-04 | Phùng Trung Quốc | Passed | 2026-12-14 | Trương Thái Như | Verified on Customer mobile. |
