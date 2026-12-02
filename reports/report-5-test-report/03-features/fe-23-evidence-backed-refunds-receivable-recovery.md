# FE-23: Evidence-Backed Refunds & Receivable Recovery

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-23)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 23` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Evidence-Backed Refunds & Receivable Recovery |
| `B3` | Test requirement | Verifies refund initiation holding unpaid partner payouts, transfer-reference completion with exact three-bucket commission-only allocation (`Inspector payout reduction + Platform commission adjustment + Platform absorbed amount = Refund amount`), individual allocation reconciliation, post-payout Inspector receivable creation and manual recovery, and cumulative caps. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-23-01 | Refund lifecycle, three-bucket allocation reconciliation, post-payout Inspector receivables, and payout holds. | 1. Initiate a refund and confirm unpaid Inspector payout is automatically placed on hold.<br>2. Complete refund with valid external reference and exact three-bucket commission-only allocation; verify duplicate or mismatched totals reject.<br>3. Record allocation reconciliation on an unallocated completed refund row.<br>4. Initiate a refund after payout was already marked Paid and record partial then full manual receivable recovery. | Payout holds enforce pre-transfer safety; completed refunds are terminal and traceable; three-bucket allocations reconcile to the refund amount; post-payout refunds create an audit receivable preserving historical payouts. | Captured payment, pending and paid payout fixtures, Manager and Inspector test accounts. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Verified via automated integration & regression suite (2026-12-01). |
| TC-23-02 | Refund allocation bounds, terminal completed refunds, and Inspector receivable recovery caps. | 1. Initiate or complete a refund with negative allocation, missing reference, or on an already completed refund.<br>2. Record a receivable recovery exceeding the outstanding balance or missing a note or reference. | Negative allocations and missing references reject cleanly; completed refunds remain terminal; receivable recovery blocks amounts above outstanding balance. | Refundable occurrence and outstanding Inspector receivable record. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Verified via refund (13/13) & receivable (7/7) test suites. |
