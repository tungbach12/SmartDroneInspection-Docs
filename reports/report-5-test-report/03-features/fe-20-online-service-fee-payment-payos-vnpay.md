# FE-20: Online Service Fee Payment (Sepay VietQR & VNPay)

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-20)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 20` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Online Service Fee Payment (Sepay VietQR & VNPay) |
| `B3` | Test requirement | Verifies separate per-occurrence invoicing, Customer online payment, and Partner Inspector payout tracking, Sepay VietQR (authenticated transfer verification and duplicate-callback protection) and VNPay v2.1.0 (signed Return and IPN verification, plus cancelled/expired order release), whole-VND validation, and role-masked financial views. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WF3-018 | Separate billing, payment, and Inspector payout data models cleanly per occurrence | 1. Run database setup on a clean test database.<br>2. Inspect invoice, payment, and payout table definitions.<br>3. Save a scheduled inspection and verify invoice price, payment reference, and payout recipient details. | Setup succeeds cleanly. Separate billing, payment, and payout records are stored per occurrence, and legacy duplicate columns are removed. | Active test database with seeded service request, Customer, Inspector, drone, and inspection data. | N/A |  |  | N/A |  |  | Passed | 2026-11-05 | Trương Thái Như | Verified via automated integration tests (Nov 2026). |
| WF3-019 | Customer settlement updates billing and unlocks separate Manager-recorded payout. | 1. As Customer, open and accept the published report.<br>2. Confirm the outstanding balance via Sepay VietQR, VNPay, or Manager wire recording.<br>3. Verify that payout becomes eligible without auto-paying.<br>4. As Manager, record the payout and compare what the Manager, Inspector, and Customer can see. | The agreed invoice is unchanged. Paying the balance makes payout eligible, while Manager payout recording stores the recipient and transfer reference. Customer views mask internal financial details. | Published inspection report and occurrence with Customer, Inspector, Manager, and payment webhook test data. | N/A |  |  | N/A |  |  | Passed | 2026-11-30 | Automated (JUnit) | Finance, Sepay and VNPay integration checks verified settlement and payout eligibility. |
| WF3-039 | Sepay declines unauthorized or mismatched transfers and handles duplicates safely. | 1. Open Sepay checkout for a Customer order with a paid deposit.<br>2. In the sandbox, attempt a transfer with invalid authentication or mismatched receiving details.<br>3. Submit the full invoice amount as the final installment, then submit the correct remaining balance.<br>4. Replay the valid transfer confirmation. | Unauthorized transfers are refused. The gross amount does not settle the balance. The exact balance marks payment as paid once, with no duplicate settlement on replay. | Active Sepay payment order and webhook receiver configuration. | N/A |  |  | N/A |  |  | Passed | 2026-11-30 | Automated (JUnit) | Sepay integration verified invalid authentication, gross rejection, correct balance, and idempotent replay. |
| WF3-043 | Final settlement accepts only the balance after a paid deposit. | 1. As Customer, accept the published report for an order with a paid 30% deposit.<br>2. Open Sepay VietQR and verify it shows only the remaining amount.<br>3. In the sandbox, simulate payment for the full order total, then for the exact balance. | The full amount does not settle the order. The exact balance marks it paid and makes Inspector payout eligible without disbursing it. The invoice total and deposit are unchanged. | Accepted report, paid deposit, and active Sepay order. | N/A |  |  | N/A |  |  | Passed | 2026-11-30 | Automated (JUnit) | Automated amount checks and sandbox Chrome payment for 3,500,000 VND passed. |
