# FE-04: Interactive Location Map & No-Fly Zone Airspace Screening

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-04)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 4` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Interactive Location Map & No-Fly Zone Airspace Screening |
| `B3` | Test requirement | Verifies interactive Web and Mobile map coordinate pickers, address search, polygon overlays classifying `Clear Zone`, `Restricted Zone`, and `No-Fly Zone`, hard submission blocking inside prohibited areas across registration and buildings, and strict latitude or longitude bounds validation. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-04-01 | Interactive map coordinate picker and address search classify zones across Web and Mobile screens. | 1. Open the interactive location picker in Web Building creation and Customer Mobile Registration or Buildings.<br>2. Search a Vietnam street address or pan and click map pins across clear, restricted, and prohibited airspace polygons.<br>3. Confirm map marker updates, zone status chips, and coordinate preview sync cleanly on both clients. | Address search moves the map marker accurately, zone chips distinguish `Clear Zone`, `Restricted Zone`, and `No-Fly Zone`, and vector polygon overlays render cleanly on both Web and Mobile. | Seeded Vietnam airspace zones with Web and Customer Mobile map views open. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Refocused purely on Web and Mobile map picker & zone overlays (Nov 2026). |
| TC-04-02 | Airspace screening enforces hard No-Fly Zone block compared with Restricted Zone and Clear Zone results. | 1. Pin coordinates inside a prohibited airport or security No-Fly Zone during Customer registration and building creation.<br>2. Pin coordinates inside a Restricted Zone and then inside Clear airspace.<br>3. Inspect zone classification banners, distance evaluation, and submit button availability. | Prohibited No-Fly Zone disables submission in the UI and blocks saving with `No-Fly Zone` rejection; Restricted Zone surfaces the amber permit advisory; Clear Zone saves without restrictions. | Active airspace zones containing No-Fly, Restricted, and Clear polygons. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Verified via automated backend & Web regression suite (Nov 2026). |
| TC-04-03 | Airspace screening rejects out-of-range latitude and longitude coordinates. | 1. Enter out-of-range coordinates (`latitude = 95.0` or `longitude = 190.0`) or malformed blanks in coordinate inputs.<br>2. Attempt to evaluate airspace or save the building location. | Coordinates outside `[-90..90]` latitude and `[-180..180]` longitude fail validation cleanly before saving any record. | Web and Mobile airspace screening active. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Verified via automated integration & regression suite (Nov 2026). |
