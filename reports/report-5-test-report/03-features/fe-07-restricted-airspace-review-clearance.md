# FE-07: Restricted Airspace Advisory Warning & Immediate Onboarding

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-07)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 7` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Restricted Airspace Advisory Warning & Immediate Onboarding |
| `B3` | Test requirement | Restricted-zone onboarding and building footprint advisories. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-07-01 | Show the restricted-zone warning | 1. Create the Customer account at the restricted location and verify the email code.<br>2. Inspect the sign-in page after verification. | The sign-in page shows an airspace warning. | New Customer email and known building coordinates in a restricted zone. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Trương Thái Như | Passed | 2026-11-22 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-07-02 | Save a building in a restricted zone | 1. Create a building and select the restricted location.<br>2. Save the completed building form. | The building is saved. | Active Customer and known building coordinates inside a restricted zone, outside all no-fly zones. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Trương Thái Như | Passed | 2026-11-22 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-07-03 | Warn about a no-fly overlap | 1. Open a new service request and select that building.<br>2. Inspect the airspace notice in the request form. | The form shows a warning about the overlap. | Customer has a building whose center is outside a no-fly zone and whose footprint overlaps it. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Trương Thái Như | Passed | 2026-11-22 | Trần Hoàng Trung Hiếu | Team confirmed. |
