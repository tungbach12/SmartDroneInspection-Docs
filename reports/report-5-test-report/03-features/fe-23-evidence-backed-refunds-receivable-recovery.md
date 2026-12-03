# FE-23: Evidence-Backed Refunds & Receivable Recovery

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-23)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 23` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Evidence-Backed Refunds & Receivable Recovery |
| `B3` | Test requirement | Refund amount validation, payout hold and completed transfer evidence. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-23-01 | Hold payout when a refund starts | 1. In the occurrence's refund panel, fill in the required refund details.<br>2. Select Initiate refund. | The Inspector payout shows a hold. | Manager has a paid Customer invoice, an unpaid Inspector payout and a valid refund amount. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Team confirmed. |
| TC-23-02 | Reject an amount above the balance | 1. Enter 600,000 VND as the refund amount.<br>2. Inspect Initiate refund. | Initiate refund is disabled. | Manager has access to an occurrence with a remaining refundable balance of 500,000 VND. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Team confirmed. |
| TC-23-03 | Record a completed refund | 1. Enter the external transfer reference for that refund.<br>2. Select Record completed transfer. | The refund is marked Completed. | An initiated refund is awaiting a transfer. The Manager has a valid test transfer reference for the exact refund amount. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Team confirmed. |
