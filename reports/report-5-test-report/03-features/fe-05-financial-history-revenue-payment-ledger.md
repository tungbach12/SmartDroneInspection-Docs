# FE-05: Financial History & Revenue/Payment Ledger

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-05)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 5` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Financial History & Revenue/Payment Ledger |
| `B3` | Test requirement | Role-scoped ledger presentation, deposit filtering and receipt access. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-05-01 | Filter contract deposits | 1. Open the revenue ledger in Financial History.<br>2. Select the Contract deposits option in the Type filter. | The ledger shows contract deposit rows only. | Manager account with at least one contract deposit and one remaining settlement in Financial History. | Passed | 2026-11-03 | Trần Hoàng Trung Hiếu | Passed | 2026-11-17 | Trương Thái Như | Passed | 2026-11-29 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-05-02 | Hide Inspector payout from Customer | 1. Sign in as the Customer.<br>2. Open the transaction in Payment History. | The transaction does not display an Inspector payout amount. | Customer owns a paid inspection with an Inspector payout recorded. | Passed | 2026-11-03 | Trần Hoàng Trung Hiếu | Passed | 2026-11-17 | Trương Thái Như | Passed | 2026-11-29 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-05-03 | Open a deposit receipt | 1. Open the confirmed contract deposit in Payment History.<br>2. Select View receipt. | The receipt preview opens for the selected deposit. | Customer has a confirmed online deposit with a receipt. | Passed | 2026-11-03 | Trần Hoàng Trung Hiếu | Passed | 2026-11-17 | Trương Thái Như | Passed | 2026-11-29 | Trần Hoàng Trung Hiếu | Team confirmed. |
