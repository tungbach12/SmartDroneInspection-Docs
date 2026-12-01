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
| TC-21-01 | Report acceptance starts 15-day payment deadline, emits idempotent overdue alert, and clears overdue state on payment. | 1. Accept a published report as `CUSTOMER` and confirm the single 15-day payment deadline stamp.<br>2. Advance past the due date and trigger the overdue scan twice to verify alert deduplication while confirming published report access stays open.<br>3. Complete Customer payment confirmation and check overdue flags cleanly afterward. | Payment deadline sets once upon acceptance; overdue checks emit exactly one alert per recipient without duplicate timestamps or revoking report access; verified payment clears overdue state cleanly. | Accepted inspection report transitioning from unpaid to settled states with active Customer and Manager accounts. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Phùng Trung Quốc | Passed | 2026-11-30 | Trương Thái Như | 30 Nov automated deadline check verified a single overdue notice and continued access to the published report. |
| TC-21-02 | Customer and Manager download accurate payment notices and receipts while Web and Mobile settlement views display exact deposit-adjusted balances. | 1. Open a published report as Customer before acceptance and confirm payment documents stay locked, then accept (`11,000,000 VND` order on a Vietnamese-named asset with a `3,300,000 VND` deposit) and download the Payment Notice PDF.<br>2. Settle the remaining `7,700,000 VND` balance and download the Payment Receipt PDF (verifying receipt retrieval works offline from gateways and unrelated accounts are denied).<br>3. Open the Manager Web settlement card for the invoice and compare its summary totals against the downloaded PDFs.<br>4. Open Customer Web (`Amount to pay`) and Customer Mobile in Vietnamese (`Số tiền cần thanh toán`) on a `25%` deposit order (`8,000,000 VND` order, `2,000,000 VND` deposit) and verify the displayed balance. | Payment documents block pre-acceptance and cross-tenant requests; the notice displays `7,700,000 VND` due and the receipt displays `11,000,000 VND` total, `3,300,000 VND` deposit, and `7,700,000 VND` final payment with intact Vietnamese asset names. Manager Web, Customer Web, and Customer Mobile consistently display the exact deposit-adjusted remaining balance (`7,700,000 VND` for `30%`, `6,000,000 VND` for `25%`) using localized labels. | Published report with confirmed deposit (`30%` and `25%` cases), Vietnamese asset name, Customer Web, Manager Web, and Customer Mobile client. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Phùng Trung Quốc | Passed | 2026-11-29 | Trương Thái Như | Verified PDF amounts, Vietnamese asset rendering, and Web and Mobile balances across 30% and 25% deposits. |
