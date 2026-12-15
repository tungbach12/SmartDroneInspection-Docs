# FE-04: Interactive Location Map & No-Fly Zone Airspace Screening

## Feature sheet summary

Values for the `Feature 4` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Interactive Location Map & No-Fly Zone Airspace Screening |
| `B3` | Test requirement | Address or link search, polygon footprint picking, airspace layers, and no-fly screening. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-04-01 | Search for an address | 1. Open Assets -> New asset and select Pick on Google Maps.<br>2. Enter the address in the search box and select Search. | The map moves to the selected address. | Active Customer and a recognized street address in Vietnam. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-04-02 | Block a no-fly-zone pin | 1. Open Pick location on Google Maps and pin the prohibited location.<br>2. Inspect the picker footer and Confirm this location. | The footer warns the pin is inside a no-fly zone and Confirm this location stays disabled. | Known coordinates inside a prohibited no-fly zone. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-04-03 | Accept a clear-airspace pin | 1. Open Pick location on Google Maps and pin the clear location.<br>2. Select Confirm this location. | The selected location fills the Location field in New Asset. | Known coordinates located in clear airspace. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-04-04 | Draw a polygon footprint boundary | 1. Open Pick location on Google Maps and switch to Polygon Boundary.<br>2. Place three or more corners on clear airspace and select Confirm this location. | The vertex count and calculated Footprint area populate in New Asset. | Active Customer creating a new asset in clear airspace. | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trần Tùng Bách | Passed | 2026-12-08 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-04-05 | Search using a pasted Google Maps link | 1. Open Pick location on Google Maps.<br>2. Paste a Google Maps URL into the search box and select Search. | The map moves the pin to the parsed coordinates from the link. | Valid Google Maps share link containing coordinates. | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-28 | Trương Thái Như | Passed | 2026-12-09 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-04-06 | Toggle no-fly and restricted map layers | 1. Open Pick location on Google Maps.<br>2. Select the No-fly zone and Restricted zone legend controls. | Each airspace overlay toggles on and off independently on the map. | Active Customer viewing Pick location on Google Maps. | Passed | 2026-11-17 | Trần Hoàng Trung Hiếu | Passed | 2026-11-29 | Phùng Trung Quốc | Passed | 2026-12-10 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-04-07 | Block no-fly coordinates on mobile | 1. On the mobile app, open Assets and tap Register asset.<br>2. Enter Latitude and Longitude coordinates inside a no-fly zone. | The red no-fly warning banner appears and Save stays disabled. | Customer signed in on the mobile app with no-fly test coordinates. | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trần Tùng Bách | Passed | 2026-12-08 | Trần Hoàng Trung Hiếu | Verified on Customer mobile. |
