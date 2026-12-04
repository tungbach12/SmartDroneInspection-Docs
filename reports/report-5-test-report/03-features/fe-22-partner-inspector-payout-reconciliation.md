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
| TC-22-01 | Block payout before Customer payment | 1. Open the inspection workspace as Manager.<br>2. Click Inspector Payout. | The page says Customer settlement required before Inspector payout. The Sepay payout button is not shown. | The assigned Manager has a published inspection. The Customer has not paid the balance. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | The payout button did not appear before payment. |
| TC-22-02 | Require payout bank details | 1. Open the inspection workspace as Manager.<br>2. Click Inspector Payout.<br>3. Check Pay Inspector via SePay (VietQR). | The page warns that bank details are missing. Pay Inspector via SePay (VietQR) is disabled. | The Customer has paid. The Inspector has not been paid, has no bank details on file, and has no refund hold. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | Missing bank details kept the payout button disabled. |
| TC-22-03 | Settle an Inspector payout through Sepay | 1. Open Inspector Payout in the Manager workspace.<br>2. Click Pay Inspector via SePay (VietQR).<br>3. Use the displayed bank details, Transfer amount and Transfer content for the outgoing test transfer in QA.<br>4. If the dialog is still open, click Check payout status. | The page shows Inspector payout settled after SePay confirms the outgoing transfer. | The assigned Manager has an eligible VND payout. The Inspector has bank details on file. QA can confirm an outgoing Sepay test transfer. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | Simulated outgoing Sepay confirmation. No Mock pay or bank transfer. |
