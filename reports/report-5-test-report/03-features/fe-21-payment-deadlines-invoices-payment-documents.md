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
| TC-21-01 | Set a payment deadline | 1. Open Inspection Report and click Accept Report.<br>2. Click Confirm & Accept Report. Note the date in Vietnam.<br>3. In Service Payment, check Pay by. | Pay by shows the date 15 days after acceptance. | The Customer has a published report to accept. The QA payment term is 15 days. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | Accepted on Dec 3. Pay by showed Dec 18, 2026. |
| TC-21-02 | Download the payment notice | 1. Open Service Payment.<br>2. Click Download payment notice (PDF).<br>3. Open the PDF and read Amount due. | The Payment notice PDF shows 7,700,000 VND due. | The Customer accepted the report and still owes 7,700,000 VND. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | The PDF showed Amount due: 7,700,000 VND. |
| TC-21-03 | Download the payment receipt | 1. Open Service Payment.<br>2. Click Download payment receipt (PDF).<br>3. Open the PDF and read Total paid and Paid at (ICT). | The Payment receipt PDF shows the amount paid and the payment time. | The Customer has a paid invoice. The test amount and payment time are known. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | The PDF showed 11,000,000 VND total, 7,700,000 VND final payment, and Paid at (ICT). |
