# FE-22: Partner Inspector Payout Reconciliation

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-22)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 22` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Partner Inspector Payout Reconciliation |
| `B3` | Test requirement | Verifies Platform Manager partner Inspector payout ledger transitions (`ELIGIBLE -> PAID`), manual bank transfer reference recording, idempotent duplicate-payout protection, and payout caps against captured occurrence revenue and active refund holds. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WF3-033 | Manager reconciles eligible Inspector payouts with a transfer reference. | 1. As Manager, open an eligible payout for a settled Customer order.<br>2. Try recording the transfer while the Inspector’s bank details are incomplete.<br>3. After the Inspector adds bank details, record the transfer reference.<br>4. Repeat the same confirmation and check that no second payout is recorded. | Missing bank details block disbursement. A valid transfer marks payout as paid and records an attributable reference. Repeating the same confirmation does not disburse again. Refund holds remain enforced. | Settled customer order producing an Eligible payout; active Manager account. | N/A |  |  | Pending |  |  | Passed | 2026-11-30 | Automated (JUnit) | Finance integration verified the bank-details gate, recorded reference, and idempotent confirmation. |
| WF3-036 | Payout is blocked before final Customer payment; outgoing Sepay confirmation settles it afterward. | 1. As Manager, open a published report with an unpaid Customer balance and try creating the Inspector payout QR.<br>2. Settle the Customer balance in the sandbox.<br>3. Create the Inspector payout QR and simulate the matching outgoing transfer.<br>4. Check the payout status and reference. | Payout checkout is refused until Customer payment is confirmed. A matching outgoing transfer changes the eligible Inspector payout to paid without altering report publication. | Published report, unpaid Customer balance, and complete Inspector receiving account. | N/A |  |  | N/A |  |  | Passed | 2026-11-30 | Automated (JUnit) | Sepay integration verified the payment gate and matching outgoing transfer; payout mismatch guards remain covered. |
