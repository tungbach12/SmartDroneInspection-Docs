# FE-20: Online Service Fee Payment (Sepay VietQR & VNPay)

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-20)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 20` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Online Service Fee Payment (Sepay VietQR & VNPay) |
| `B3` | Test requirement | Sepay VietQR and VNPay checkout, including the remaining balance after deposit. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-20-01 | Pay with Sepay VietQR | 1. Open settlement and select Pay with VietQR (Sepay).<br>2. Complete the matching payment through the test gateway. | The invoice is marked Paid after payment is confirmed. | Customer has accepted the published report. Sepay test payment is enabled and the invoice is due. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-17 | Trần Tùng Bách | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
| TC-20-02 | Pay with VNPay | 1. Open settlement and select Pay with VNPay.<br>2. Complete the payment in the VNPay sandbox. | The invoice is marked Paid after payment is confirmed. | Customer has accepted the published report. VNPay sandbox checkout is enabled and the invoice is due. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-17 | Trần Tùng Bách | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
| TC-20-03 | Show the balance after deposit | 1. Open the Customer settlement step.<br>2. Select Pay with VietQR (Sepay). | The checkout shows 7,700,000 VND due. | Accepted report with an 11,000,000 VND fee and a confirmed deposit of 3,300,000 VND. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-17 | Trần Tùng Bách | Passed | 2026-11-30 | Trương Thái Như | Team confirmed. |
