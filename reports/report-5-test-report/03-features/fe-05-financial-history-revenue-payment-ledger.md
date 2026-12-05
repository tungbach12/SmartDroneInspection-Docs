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

## Supplemental automated verification

The frontend checks use simulated Manager ledger responses and serve as supplemental evidence for `MF4`, `FE-05`, `Feature 5`.

| Screen | Pre-condition | Procedure | Expected result | Status | Date | Tester | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Revenue & payments | The Manager has collected payments, earned commissions, and net payouts. | 1. Open Revenue & payments.<br>2. Review the three summary cards. | Each card shows the full grouped amount followed by `₫`. | Passed | 2026-12-05 | Codex | One automated frontend check. |
| Inspector payouts | The Manager has eligible and settled payouts. The checks cover zero and positive held amounts. | 1. Open Inspector payouts.<br>2. Review the eligible, settled, and total net payout cards. | Each card shows the full grouped amount followed by `₫`. The cards show their status, with an On hold amount on the total card when funds are held. | Passed | 2026-12-05 | Codex | Two automated frontend checks. |
| Responsive summary cards | The Manager has revenue and payout summary amounts. | 1. Open Revenue & payments and Inspector payouts.<br>2. Vary the content width from narrow to wide.<br>3. Review each summary amount, label, and status. | Cards reflow into available columns. Amounts, labels, and statuses stay within the cards and remain legible. | Passed | 2026-12-05 | Codex | Chrome checked both pages at 260, 630, 700, and 1350 px of content width with simulated data. |
| Monthly revenue on Dashboard | The Manager has paid invoices for the current month. | 1. Open the Manager dashboard and read Monthly revenue in English.<br>2. Switch to Vietnamese and review the card. | The full amount appears with comma grouping in English and dot grouping in Vietnamese, followed by `₫`. A month with zero revenue shows `0 ₫`. | Passed | 2026-12-05 | Codex | Dashboard service checks cover zero and full amounts in both languages. |
| Platform volume on Admin dashboard | The platform has confirmed payments whose total exceeds one million VND. | 1. Open the Admin dashboard and read Platform volume in English.<br>2. Switch to Vietnamese and review the card. | The full amount appears with comma grouping in English and dot grouping in Vietnamese, followed by `₫`. | Passed | 2026-12-05 | Codex | Dashboard service verifies a total of 237,003,421 VND in both languages. |
