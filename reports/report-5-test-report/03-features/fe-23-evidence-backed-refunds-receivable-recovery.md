# FE-23: Evidence-Backed Refunds & Receivable Recovery

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-23)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 23` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Evidence-Backed Refunds & Receivable Recovery |
| `B3` | Test requirement | Refund limits, payout hold, recording a completed refund, and recovering an Inspector balance. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-23-01 | Hold payout when a refund starts | 1. In Customer Settlement, click Refunds & adjustments.<br>2. Enter 100000 in Refund amount (per contract). Fill in Request reference, Reason code and Service stage.<br>3. Fill in `Contract clause/reference`, Supporting evidence reference and Case details / reason.<br>4. Click Initiate refund. | Refunds & adjustments shows a hold on the Inspector payout. | The Customer has paid. The Inspector payout is unpaid and has no hold. At least 100,000 VND is refundable. Have valid refund details and evidence ready. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | The payout hold warning appeared after Initiate refund. |
| TC-23-02 | Reject an amount above the balance | 1. In Refunds & adjustments, enter 500000 in Refund amount (per contract).<br>2. Check that Initiate refund is enabled.<br>3. Replace 500000 with 600000. | The form shows a refund amount error and disables Initiate refund. | The assigned Manager has 500,000 VND left to refund and an unpaid Inspector payout. Fill the other fields with valid values. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | 500,000 VND was allowed. 600,000 VND disabled Initiate refund. |
| TC-23-03 | Record a completed refund | 1. In Customer Settlement, open Refunds & adjustments and find the initiated refund.<br>2. Enter 0 in Inspector payout reduction and Platform commission adjustment. Enter 100000 in Platform absorbed amount.<br>3. Fill in External transfer reference.<br>4. Click Record completed transfer. | The refund row shows COMPLETED. | The assigned Manager has started a 100,000 VND refund before paying the Inspector. Have a unique reference for the completed test transfer. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | Recorded with three allocations and a test transfer reference. |
| TC-23-04 | Record recovery of an Inspector balance | 1. In Refunds & adjustments, find the Inspector receivable showing 100,000 VND outstanding.<br>2. Enter 40000 in Recovery amount.<br>3. Fill in Collection reference and Note.<br>4. Click Record recovery. | The outstanding balance drops to 60,000 VND. | The assigned Manager has a completed refund made after payout. The Inspector owes 100,000 VND. Have a reference for a 40,000 VND test collection. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | Recorded 40,000 VND in QA; 60,000 VND remained. |
