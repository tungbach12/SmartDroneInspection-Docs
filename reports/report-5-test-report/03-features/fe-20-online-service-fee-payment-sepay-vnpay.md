# FE-20: Online Service Fee Payment (Sepay VietQR & VNPay)

## Feature sheet summary

Values for the `Feature 20` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Online Service Fee Payment (Sepay VietQR & VNPay) |
| `B3` | Test requirement | Sepay VietQR, VNPay checkout, balance deduction, cancelled retry, and unpaid order reset. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-20-01 | Pay with Sepay VietQR | 1. Open Step 3 Service Payment and select Pay with VietQR (Sepay).<br>2. Complete the matching payment in the test gateway. | The dialog closes and the invoice updates to Paid after confirmation. | Customer has accepted the published report and the invoice is due. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-17 | Trần Tùng Bách | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
| TC-20-02 | Pay with VNPay | 1. Open Step 3 Service Payment and select Pay with VNPay.<br>2. Complete payment in the VNPay sandbox. | The invoice is marked Paid after payment confirmation. | Customer has accepted the published report and VNPay sandbox checkout is enabled. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-17 | Trần Tùng Bách | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
| TC-20-03 | Show the balance after deposit | 1. Open Step 3 Service Payment as the Customer.<br>2. Inspect Amount to pay on Service invoice and open Pay with VietQR (Sepay). | Both Service invoice and Sepay checkout show 7,700,000 VND due. | Accepted report with an 11,000,000 VND fee and a confirmed deposit of 3,300,000 VND. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-17 | Trần Tùng Bách | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
| TC-20-04 | Reset unpaid order and confirm wire transfer | 1. On Manager Step 3 Customer Settlement, select Collection & refund controls.<br>2. Select Reset order, enter a Wire reference, and select Confirm payment. | The unresolved gateway order clears and the invoice marks Paid. | Unpaid accepted inspection with an active gateway payment order. | Passed | 2026-11-21 | Trương Thái Như | Passed | 2026-12-03 | Trần Tùng Bách | Passed | 2026-12-12 | Trương Thái Như | Peer verified across Web and API flows. |
| TC-20-05 | Retry after cancelled VNPay checkout | 1. On Step 3 Service Payment, select Pay with VNPay.<br>2. Cancel the checkout on the VNPay sandbox to return to Service Payment. | A cancelled-payment warning displays and both payment methods stay active for retry. | Customer with an unpaid accepted inspection returning from cancelled VNPay checkout. | Passed | 2026-11-22 | Trương Thái Như | Passed | 2026-12-04 | Trần Hoàng Trung Hiếu | Passed | 2026-12-13 | Trương Thái Như | Peer verified across Web and API flows. |
| TC-20-06 | Settle Sepay VietQR on Customer mobile | 1. On mobile Settlement for a published report, tap Accept report and Confirm.<br>2. Tap Pay via Sepay (VietQR) and confirm the matching payment. | The QR dialog closes and mobile Settlement updates to Paid. | Customer mobile account owning a published report ready for acceptance and payment. | Passed | 2026-11-23 | Trương Thái Như | Passed | 2026-12-05 | Phùng Trung Quốc | Passed | 2026-12-14 | Trương Thái Như | Verified on Customer mobile. |
