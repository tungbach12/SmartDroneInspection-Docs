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
| TC-20-01 | Pay with Sepay VietQR | 1. Open Service Payment.<br>2. Click Pay with VietQR (Sepay).<br>3. Use Amount to pay and Transfer content for the test transfer in QA.<br>4. If the dialog is still open, click Check payment status. | Service Payment shows Paid & Fulfilled after Sepay confirms payment. | The Customer has accepted the report but still owes the balance. The QA setup can confirm a Sepay test transfer. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | Simulated Sepay confirmation in local QA. No bank transfer. |
| TC-20-02 | Pay with VNPay | 1. Open Service Payment.<br>2. Click Pay with VNPay.<br>3. Pay in the VNPay sandbox.<br>4. Back in Service Payment, wait for payment confirmation. | Service Payment shows Paid & Fulfilled after VNPay confirms payment. | The Customer has accepted the report. Use a fresh or reset unpaid QA invoice and enable VNPay sandbox checkout. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | VNPay sandbox confirmed 7,700,000 VND. |
| TC-20-03 | Show the balance after deposit | 1. Open Service Payment.<br>2. Click Pay with VietQR (Sepay).<br>3. Read Amount to pay in the dialog. | Amount to pay shows 7,700,000 VND in the Sepay dialog. | One inspection costs 11,000,000 VND. The Customer accepted the report and paid a 3,300,000 VND deposit. The balance is unpaid and Sepay is enabled. | Pending |  |  | Pending |  |  | Passed | 2026-12-03 | Playwright UI automation | The QR dialog showed 7,700,000 VND. No transfer. |
