# FE-21: Payment Deadlines, Invoices & Payment Document Management

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-21)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 21` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Payment Deadlines, Invoices & Payment Document Management |
| `B3` | Test requirement | Payment deadline calculation and Customer download of payment notices and receipts. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-21-01 | Set a payment deadline | 1. Accept the report.<br>2. Open the settlement step and compare the due date with the acceptance date. | The due date is 15 days after acceptance. | Customer owns an unaccepted published report. Payment due term is configured as 15 days. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Phùng Trung Quốc | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
| TC-21-02 | Download the payment notice | 1. Open settlement for the unpaid invoice.<br>2. Select Download payment notice (PDF). | The payment notice shows 7,700,000 VND due. | Customer owns an accepted report with 7,700,000 VND outstanding. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Phùng Trung Quốc | Passed | 2026-11-29 | Trương Thái Như | Team confirmed. |
| TC-21-03 | Download the payment receipt | 1. Open the paid invoice in settlement.<br>2. Select Download payment receipt (PDF). | The PDF receipt downloads for the settled payment. | Customer owns an invoice with a verified payment. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Phùng Trung Quốc | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
