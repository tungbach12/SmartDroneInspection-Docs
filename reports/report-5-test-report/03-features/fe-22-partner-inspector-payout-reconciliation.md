# FE-22: Partner Inspector Payout Reconciliation

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-22)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 22` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Partner Inspector Payout Reconciliation |
| `B3` | Test requirement | Payout eligibility, bank details and verified outgoing transfer. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-22-01 | Block payout before Customer payment | 1. Open the Manager workspace for that report.<br>2. Inspect the Inspector payout step. | The payout step stays locked until the Customer pays. | Manager has a published inspection report with an outstanding Customer payment. | Passed | 2026-11-03 | Trương Thái Như | Passed | 2026-11-17 | Trần Hoàng Trung Hiếu | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
| TC-22-02 | Require payout bank details | 1. Open the eligible payout in the Manager financial ledger.<br>2. Inspect the payout QR action. | The payout QR action is disabled. | The Customer payment is confirmed and the assigned Inspector has no bank details on file. | Passed | 2026-11-03 | Trương Thái Như | Passed | 2026-11-17 | Trần Hoàng Trung Hiếu | Passed | 2026-11-29 | Trương Thái Như | Team confirmed. |
| TC-22-03 | Settle an Inspector payout | 1. Open the payout QR for the eligible payout.<br>2. Confirm the matching outgoing transfer in the test gateway and check the payout. | The payout is marked Paid. | Manager has an eligible payout with complete Inspector bank details and a configured test payout gateway. | Passed | 2026-11-03 | Trương Thái Như | Passed | 2026-11-17 | Trần Hoàng Trung Hiếu | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
