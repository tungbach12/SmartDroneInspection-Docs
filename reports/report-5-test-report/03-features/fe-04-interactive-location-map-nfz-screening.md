# FE-04: Interactive Location Map & No-Fly Zone Airspace Screening

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-04)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 4` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Interactive Location Map & No-Fly Zone Airspace Screening |
| `B3` | Test requirement | Verifies interactive Web and Mobile airspace map classification (`Clear Zone`, `Restricted Zone`, `No-Fly Zone`), hard registration and building creation blocks inside prohibited zones, `MSG28` restricted-zone warnings, and coordinate range validation. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WF1-002 | Customer registration enforces No-Fly Zone airspace gate, immediate `Restricted Zone` advisory warning, and input validation. | 1. Open Customer Registration and pin initial building coordinates inside a prohibited No-Fly Zone.<br>2. Pin coordinates inside a Restricted Zone, verify OTP, and submit registration.<br>3. Try submitting a weak password (under 8 characters), an existing email or organization code, or an invalid OTP code. | Prohibited No-Fly Zone coordinates are blocked; restricted-zone registration activates the Customer account and building immediately with the amber `MSG28` advisory warning and no Admin hold queue; invalid passwords, duplicates, and bad OTPs are rejected. | Airspace zones seeded; Customer registration enabled on Web and Mobile. | Passed | 2026-10-22 | Trần Tùng Bách | Pending |  |  | Passed | 2026-11-26 | Trần Hoàng Trung Hiếu | Verified via automated integration & regression suite (Nov 2026). |
| WF2-004 | Web and Mobile interactive airspace maps classify coordinates into No-Fly Zone, Restricted Zone, or Clear Zone with `MSG28` warnings. | 1. Open the location picker on Web Registration (or Building Form) and Customer Mobile.<br>2. Pin coordinates inside a prohibited airport or security No-Fly Zone, inside a restricted zone, and inside clear airspace, plus test address search.<br>3. Inspect displayed badges, polygon overlays, and advisories. | Map displays accurate zone classification (`No-Fly Zone`, `Restricted Zone`, or `Clear Zone`), surfaces amber `MSG28` guidance and `cambay.mod.gov.vn` reference in restricted zones, and renders vector overlays cleanly. | Seeded Vietnam airspace zones; Web and Mobile map views open. | Passed | 2026-10-27 | Phùng Trung Quốc | Pending |  |  | Passed | 2026-11-26 | Trần Hoàng Trung Hiếu | Verified via automated backend & Web regression suite (Nov 2026). |
| WF2-005 | Airspace screening rejects out-of-range latitude and longitude coordinates. | 1. Enter out-of-range coordinates (`latitude = 95.0` or `longitude = 190.0`) in the coordinate inputs.<br>2. Attempt to evaluate or save the location. | Coordinates outside `[-90..90]` latitude and `[-180..180]` longitude are rejected with a clear validation error. | Web and Mobile airspace screening active. | Passed | 2026-10-27 | Phùng Trung Quốc | Pending |  |  | Passed | 2026-11-26 | Trần Hoàng Trung Hiếu | Verified via automated integration & regression suite (Nov 2026). |
