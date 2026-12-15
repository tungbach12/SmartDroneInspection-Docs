# FE-22: Partner Inspector Payout Reconciliation

## Feature sheet summary

Values for the `Feature 22` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Partner Inspector Payout Reconciliation |
| `B3` | Test requirement | Bank account configuration, payout eligibility, refund hold lock, and verified payout settlement. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-22-01 | Block payout before Customer payment | 1. Open the Manager workspace for that published report.<br>2. Inspect the Step 4 Inspector Payout tab. | The step shows Waiting and the payout step stays locked until the Customer pays. | Manager has a published inspection report with an outstanding Customer payment. | Passed | 2026-11-03 | Trương Thái Như | Passed | 2026-11-17 | Trần Hoàng Trung Hiếu | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
| TC-22-02 | Require payout bank details | 1. Open Finance & payouts on Inspector payouts and select Settle payout on the eligible row.<br>2. Inspect Platform finance details and Pay Inspector via SePay (VietQR). | The missing bank details warning displays and Pay Inspector via SePay (VietQR) is disabled. | The Customer payment is confirmed and the assigned Inspector has no payout bank details on file. | Passed | 2026-11-03 | Trương Thái Như | Passed | 2026-11-17 | Trần Hoàng Trung Hiếu | Passed | 2026-11-29 | Trương Thái Như | Team confirmed. |
| TC-22-03 | Settle an Inspector payout | 1. Open Step 4 Inspector Payout or Platform finance details and select Pay Inspector via SePay (VietQR).<br>2. Confirm the matching outgoing transfer in the test gateway. | The Inspector payout status updates to Payout settled. | Manager has an eligible payout with complete Inspector bank details and configured gateway. | Passed | 2026-11-03 | Trương Thái Như | Passed | 2026-11-17 | Trần Hoàng Trung Hiếu | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
| TC-22-04 | Validate and save Inspector bank details | 1. Open Inspector Payment history, choose Set up bank account, and submit with a blank required field.<br>2. Select Bank name, enter account number and holder name, and select Save payout bank details. | Blank submission shows a required-fields error, and valid bank details save as configured. | Approved Inspector without payout bank details configured yet. | Passed | 2026-11-22 | Trương Thái Như | Passed | 2026-12-04 | Phùng Trung Quốc | Passed | 2026-12-13 | Trương Thái Như | Peer verified across Web and API flows. |
| TC-22-05 | Block payout during customer refund hold | 1. Open Step 4 Inspector Payout on a paid inspection with an active customer refund.<br>2. Inspect the hold notice and Pay Inspector via SePay (VietQR) control. | The refund hold notice displays and Pay Inspector via SePay (VietQR) stays disabled. | Paid inspection with an active uncompleted or unreconciled customer refund. | Passed | 2026-11-23 | Trương Thái Như | Passed | 2026-12-05 | Trần Tùng Bách | Passed | 2026-12-14 | Trương Thái Như | Peer verified across Web and API flows. |
