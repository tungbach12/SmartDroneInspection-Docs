# FE-07: Restricted Airspace Advisory Warning & Immediate Onboarding

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-07)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 7` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Restricted Airspace Advisory Warning & Immediate Onboarding |
| `B3` | Test requirement | Verifies amber `MSG28` flight-permit advisories (zone name, governing authority, ceiling altitude, and `cambay.mod.gov.vn` link) with immediate activation on Customer signup in Restricted Zones, perimeter proximity alerts against nearby No-Fly Zones, and altitude ceiling lookup propagation across requests and missions. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-07-01 | Restricted-zone Customer signup surfaces `MSG28` advisory and activates immediately after OTP without Admin hold. | 1. Open Customer Registration on Web and Mobile and pin initial building coordinates inside a Restricted Airspace Zone.<br>2. Inspect the amber `MSG28` notice (zone name, authority, altitude ceiling, and `cambay.mod.gov.vn` guidance), submit registration, and verify email OTP.<br>3. Sign in immediately and open the building and Service Request creation dialog. | Signup and initial building activate immediately after OTP verification without waiting in any Admin review queue; amber `MSG28` permit advisory displays consistently across signup, building detail, and request forms. | Customer registration enabled on Web and Mobile with seeded Restricted Zone data. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Trương Thái Như | Passed | 2026-11-22 | Trần Hoàng Trung Hiếu | Verified immediate restricted onboarding across Web & Mobile (Nov 2026). |
| TC-07-02 | Building perimeter overlap near No-Fly Zones warns accurately and displays Restricted Zone altitude ceilings. | 1. Pin building coordinates just outside a No-Fly Zone whose building perimeter buffer overlaps the prohibited boundary.<br>2. Query and view a Restricted Zone pin with a defined ceiling (for example `<= 120m AGL`) inside Building Detail and Overview cards.<br>3. Confirm the ceiling value remains consistent when carried into mission preparation and flight permit validation (`FE-13`). | Perimeter intrusion into an adjacent No-Fly Zone is flagged accurately; Restricted Zone altitude ceiling metadata matches seeded values and propagates consistently across asset, request, and permit views. | Seeded Restricted and No-Fly Zone polygons with altitude ceiling metadata. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Trương Thái Như | Passed | 2026-11-22 | Trần Hoàng Trung Hiếu | Verified via airspace boundary and ceiling lookup tests (Nov 2026). |
