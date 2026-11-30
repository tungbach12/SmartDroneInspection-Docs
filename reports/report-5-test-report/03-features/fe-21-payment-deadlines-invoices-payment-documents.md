# FE-21: Payment Deadlines, Invoices & Payment Document Management

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-21)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 21` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Payment Deadlines, Invoices & Payment Document Management |
| `B3` | Test requirement | Verifies acceptance-stamped payment due deadlines (default 15 days), single deduplicated overdue alerts and flag clearing on settlement without revoking report access, and role-scoped Payment Notice and Payment Receipt PDF downloads. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-21-01 | Report acceptance starts 15-day payment deadline, emits idempotent overdue alert, and clears overdue state on payment. | 1. Accept a published report as `CUSTOMER` and confirm the single 15-day payment deadline stamp.<br>2. Advance past the due date and trigger the overdue scan twice to verify alert deduplication while confirming published report access stays open.<br>3. Complete Customer payment confirmation and check overdue flags cleanly afterward. | Payment deadline sets once upon acceptance; overdue checks emit exactly one alert per recipient without duplicate timestamps or revoking report access; verified payment clears overdue state cleanly. | Accepted inspection report transitioning from unpaid to settled states with active Customer and Manager accounts. | Pending |  |  | Pending |  |  | Passed | 2026-11-30 | Trương Thái Như | 30 Nov automated deadline check verified a single overdue notice and continued access to the published report. |
| TC-21-02 | Customer downloads accurate payment notices and receipts; Web and Mobile settlement UIs show exact totals without fixed percentages or VAT rows. | 1. As Customer, open the published report before accepting it and verify its payment document is unavailable.<br>2. Accept a report for a Vietnamese-named asset on an 11,000,000 VND contract with a paid 3,300,000 VND deposit. Download the notice.<br>3. Settle the balance in the sandbox and download the receipt. Compare the amounts and the asset name across both PDFs.<br>4. Try the download as another Customer and an unassigned Inspector. With Sepay disabled in the test environment, download the settled receipt again.<br>5. As Manager, open the Web settlement card for an invoice with a recorded nonzero VAT rate, and check Customer Mobile settlement in Vietnamese for a 25% deposit (8,000,000 VND total, 2,000,000 VND deposit). | Before acceptance no payment PDF is available. The notice shows 7,700,000 VND due. The receipt shows 11,000,000 VND total, 3,300,000 VND deposit and 7,700,000 VND final payment. The PDFs preserve the Vietnamese asset name and omit VAT rows. Unrelated accounts are denied; a settled receipt remains available without Sepay. The Web card omits VAT keeping the total, and Customer Mobile renders localized `Số tiền cần thanh toán` for 6,000,000 VND without hardcoded `70%`. | Published report, confirmed deposit, Vietnamese asset name, scoped Customer access, Web invoice with VAT rate, and Customer Mobile client. | Pending |  |  | Pending |  |  | Passed | 2026-11-30 | Trương Thái Như | 30 Nov backend PDF, Web invoice card (5,000,000 VND), and Mobile 25% deposit widget checks passed. |
