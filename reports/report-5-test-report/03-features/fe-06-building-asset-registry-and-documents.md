# FE-06: Building Asset Registry & Reference Documents

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-06)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 6` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Building Asset Registry & Reference Documents |
| `B3` | Test requirement | Building creation, reference documents and archiving. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-06-01 | Create a building | 1. Open Buildings and start a new building record.<br>2. Enter the required details and save. | The new building appears in the Customer's building list. | Active Customer and valid building details with a location in clear airspace. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-11 | Phùng Trung Quốc | Passed | 2026-11-24 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-06-02 | Upload a reference PDF | 1. Open the building's documents section.<br>2. Select Upload document and upload the reference PDF. | The PDF appears in the building's document list. | Customer owns an active building and has a valid reference PDF. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-11 | Phùng Trung Quốc | Passed | 2026-11-24 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-06-03 | Archive a building | 1. Open the building and choose the archive action.<br>2. Choose Confirm Archive. | The building is marked Retired. | Customer owns an active building eligible for archiving. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-11 | Phùng Trung Quốc | Passed | 2026-11-24 | Trần Hoàng Trung Hiếu | Team confirmed. |
