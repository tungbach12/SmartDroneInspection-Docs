# FE-08: Service Requests, Inspection Checkpoints & VND Quotations

## Feature sheet summary

Values for the `Feature 8` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Service Requests, Inspection Checkpoints & VND Quotations |
| `B3` | Test requirement | Check request dates, checkpoint selection and quotation totals. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-08-01 | Review a one-time quote | 1. Open the request as its Customer.<br>2. Open the quotation and check the total. | The quoted total is 11,000,000 VND. | The Manager has quoted 11,000,000 VND for a single inspection. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-11 | Trần Hoàng Trung Hiếu | Passed | 2026-11-30 | Phùng Trung Quốc |  |
| TC-08-02 | Check a monthly schedule at month end | 1. Open the recurring request form as the Customer.<br>2. Choose a monthly interval with three occurrences starting on 31 January.<br>3. Review the occurrence dates. | The February occurrence falls on the last day of February and the March occurrence falls on 31 March. | A registered building is available and the January start date meets the lead time. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-11 | Trần Hoàng Trung Hiếu | Passed | 2026-11-24 | Phùng Trung Quốc |  |
| TC-08-03 | Reject a start date inside the lead time | 1. Open the request form as the Customer.<br>2. Try to choose a start date one day before the earliest available date. | The Customer cannot submit the request for that date. | A minimum lead time applies to this building. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-11 | Trần Hoàng Trung Hiếu | Passed | 2026-11-24 | Phùng Trung Quốc |  |
| TC-08-04 | Check the asset in the request summary | 1. Open an assigned request as its Manager.<br>2. Select the asset in the summary. | The asset details match the building on the request. | The request includes a registered building. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-11 | Trần Hoàng Trung Hiếu | Passed | 2026-11-24 | Phùng Trung Quốc |  |
| TC-08-05 | Check standard items for a new building | 1. Open the building form as the Customer.<br>2. Choose the configured category and save the building details.<br>3. Open its inspection checkpoints. | The building lists the standard checkpoints for its category. | The Admin has defined standard inspection items for this category. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-11 | Trần Hoàng Trung Hiếu | Passed | 2026-11-24 | Phùng Trung Quốc |  |
| TC-08-06 | Save an inspection item on a request | 1. Open the request for review as its Manager.<br>2. Choose Pick from catalog and select an inspection item.<br>3. Save and reopen the request. | The selected item appears in the request checkpoints. | The request is open for review and the catalog includes a suitable item. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-11 | Trần Hoàng Trung Hiếu | Passed | 2026-11-24 | Phùng Trung Quốc |  |
