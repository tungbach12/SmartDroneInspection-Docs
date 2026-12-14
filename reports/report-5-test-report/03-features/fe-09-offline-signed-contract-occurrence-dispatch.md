# FE-09: Offline Signed Contract & Occurrence Dispatch Scheduling

## Feature sheet summary

Values for the `Feature 9` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Offline Signed Contract & Occurrence Dispatch Scheduling |
| `B3` | Test requirement | Verify signed documents, contract deposits, crew eligibility and scheduling. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-09-01 | Attach a signed contract | 1. Open the accepted quotation as the Manager.<br>2. Choose Upload signed scan and select the PDF.<br>3. Choose Confirm upload. | The contract shows the signed document. | The Customer has accepted the quotation and a signed PDF under 10 MB is available. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-12 | Trần Hoàng Trung Hiếu | Passed | 2026-11-25 | Phùng Trung Quốc |  |
| TC-09-02 | Check the contract deposit | 1. Open the signed contract as the Customer.<br>2. Select Sepay VietQR for the deposit.<br>3. Check the payment amount. | The payment shows a deposit of 3,000,000 VND. | The signed contract totals 10,000,000 VND with a 30% deposit. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-12 | Trần Hoàng Trung Hiếu | Passed | 2026-11-30 | Phùng Trung Quốc | Web and Mobile support Sepay VietQR and VNPay deposits. |
| TC-09-03 | Assign an eligible Inspector | 1. Open the occurrence as the Manager.<br>2. Choose Find eligible partners and select an eligible pair.<br>3. Choose Assign occurrence. | The occurrence shows the selected Inspector and drone. | A signed order has a paid deposit and an available Inspector with a suitable drone. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-12 | Trần Hoàng Trung Hiếu | Passed | 2026-11-25 | Phùng Trung Quốc |  |
| TC-09-04 | Open the field review from dispatch | 1. Open the assigned occurrence as its Manager.<br>2. Choose Open review. | The first review step opens for the selected occurrence. | The occurrence has an incomplete field review. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-12 | Trần Hoàng Trung Hiếu | Passed | 2026-11-25 | Phùng Trung Quốc |  |
| TC-09-05 | Cancel an unassigned occurrence | 1. Open the recurring contract as the Manager.<br>2. Select the outstanding unassigned occurrence.<br>3. Choose the cancellation action and confirm. | The selected occurrence shows Cancelled and the assigned occurrence stays active. | A signed contract contains one assigned occurrence and one awaiting assignment. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-12 | Trần Hoàng Trung Hiếu | Passed | 2026-11-25 | Phùng Trung Quốc |  |
| TC-09-06 | Sort eligible pairs by rating | 1. Open dispatch as the Manager.<br>2. Choose Find eligible partners.<br>3. Set Sort by to Highest rated first. | The higher rated Inspector appears first. | Two eligible Inspectors have different ratings. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-12 | Trần Hoàng Trung Hiếu | Passed | 2026-12-02 | Phùng Trung Quốc |  |
| TC-09-07 | Block a conflicting assignment | 1. Open the occurrence as its Manager.<br>2. Choose Find eligible partners and select All evaluated.<br>3. Open Details for the booked pair. | The schedule conflict is visible and Select pair is disabled. | An Inspector is booked for the same time on another order. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-12 | Trần Hoàng Trung Hiếu | Passed | 2026-12-02 | Phùng Trung Quốc |  |
| TC-09-08 | Reassign a declined occurrence | 1. Open the declined occurrence as the Manager.<br>2. Choose Reschedule & Reassign.<br>3. Choose an available time and a different eligible pair.<br>4. Choose Save changes. | The occurrence displays the new time and Inspector. | The assigned Inspector declined the occurrence and another pair is available. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-12 | Trần Hoàng Trung Hiếu | Passed | 2026-12-02 | Phùng Trung Quốc |  |
