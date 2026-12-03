# FE-04: Interactive Location Map & No-Fly Zone Airspace Screening

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-04)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 4` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Interactive Location Map & No-Fly Zone Airspace Screening |
| `B3` | Test requirement | Address search and building location selection across airspace classifications. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-04-01 | Search for an address | 1. Open the building location picker.<br>2. Search for the address and select the corresponding result. | The map moves to the selected address. | A recognized street address in Vietnam is available for the test. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-04-02 | Block a no-fly-zone pin | 1. Open the building location picker and pin the prohibited location.<br>2. Inspect the location confirmation control. | The location cannot be confirmed. | Known test coordinates are inside a prohibited zone. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-04-03 | Accept a clear-airspace pin | 1. Open the building location picker and pin the clear location.<br>2. Confirm the location. | The selected coordinates appear in the building form. | Known test coordinates are in clear airspace. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
