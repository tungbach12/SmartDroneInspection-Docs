# FE-07: Restricted Airspace Advisory Warning & Immediate Onboarding

## Feature sheet summary

Values for the `Feature 7` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Restricted Airspace Advisory Warning & Immediate Onboarding |
| `B3` | Test requirement | Restricted-zone asset registration, advisories, and perimeter overlap warnings. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-07-01 | Save an asset in a restricted zone | 1. Open Assets -> New asset and pin the restricted-zone location on Pick location on Google Maps.<br>2. Select Confirm this location, complete required fields, and select Create Asset. | The asset is saved and shows the Restricted Zone badge. | Active Customer and known coordinates inside a restricted zone outside all no-fly zones. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Trương Thái Như | Passed | 2026-11-22 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-07-02 | Warn about a no-fly overlap | 1. Open Service requests, select New service request, and choose that asset.<br>2. Inspect the airspace alert in Create inspection request. | The dialog shows a perimeter overlap warning for the overlapping no-fly zone. | Customer has a building whose center is outside a no-fly zone and whose footprint overlaps it. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Trương Thái Như | Passed | 2026-11-22 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-07-03 | Propagate Restricted Zone advisory to permit | 1. Open a request for a Restricted Zone asset and inspect its Overview.<br>2. After dispatch, open Step 1 Flight Permit in the inspection workspace. | The Restricted Zone badge and zone authority appear across the request and permit panel. | Scheduled inspection linked to an asset inside a restricted airspace zone. | Pending |  |  | Pending |  |  | Pending |  |  | Pending verification run. |
| TC-07-04 | Save restricted-zone coordinates on mobile | 1. In mobile Register asset, enter coordinates inside a restricted zone outside no-fly zones.<br>2. Complete required fields and tap Save. | The amber MSG28 advisory banner displays while Save completes cleanly. | Customer mobile account with known restricted-zone coordinates. | Pending |  |  | Pending |  |  | Pending |  |  | Pending verification run. |
| TC-07-05 | Show perimeter overlap warning in Manager dispatch | 1. Open a claimed request whose asset footprint overlaps a no-fly zone as Manager.<br>2. Inspect the quote workspace and Step 4 assignment step. | Both Manager views show the red Perimeter overlap warning banner. | Manager account reviewing a request with a no-fly footprint overlap. | Pending |  |  | Pending |  |  | Pending |  |  | Pending verification run. |
