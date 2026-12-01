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
| TC-22-01 | Manager reconciles eligible Partner Inspector payouts with duplicate reference guards and holds. | 1. Open Manager Inspector Payouts and select an Eligible payout.<br>2. Submit bank transfer payout reference and confirm status transitions to Paid.<br>3. Attempt duplicate reference or settlement while payout hold is active.<br>4. With the Customer balance paid, try recording payout before the Inspector adds bank details. After the Inspector adds them, record the transfer and repeat the same confirmation. | Valid reconciliation settles payout with transfer reference and audit trail; duplicate references and held payouts are blocked cleanly. Missing bank details block disbursement. Repeating the same valid confirmation does not create a second payout. | Settled Customer order producing an eligible payout, an active Manager, and an Inspector who can configure bank details. | Passed | 2026-11-03 | Trương Thái Như | Passed | 2026-11-17 | Trần Hoàng Trung Hiếu | Passed | 2026-11-30 | Trương Thái Như | 30 Nov automated finance regression verified bank-detail gating, the recorded reference, and repeated confirmation. |
| TC-22-02 | Inspector payout is blocked before final Customer payment and settles after a matching outgoing transfer. | 1. As Manager, open a published report with an unpaid Customer balance and verify the Inspector payout action is gated and creation is refused.<br>2. Settle the Customer balance in the sandbox, then create the payout QR.<br>3. Simulate a mismatched outgoing transfer amount, then simulate the matching transfer and check payout status and reference. | Early payout is disabled in Web and rejected while Customer payment is outstanding, stating the outstanding-balance requirement. A mismatched transfer does not settle payout; once Customer payment is confirmed, a matching outgoing transfer marks the eligible payout paid without altering report publication. | Published report, unpaid Customer balance that can be settled in the sandbox, and complete Inspector bank details. | Passed | 2026-11-03 | Trương Thái Như | Passed | 2026-11-17 | Trần Hoàng Trung Hiếu | Passed | 2026-11-29 | Trương Thái Như | Verified Customer payment gate, amount validation, and Sepay outgoing payout settlement. |
