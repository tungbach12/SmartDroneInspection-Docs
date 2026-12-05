# FE-03: Inspector-Owned Drone Registration & Fleet Management

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-03)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 3` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Inspector-Owned Drone Registration & Fleet Management |
| `B3` | Test requirement | Owned drone registration, required documents and dispatch readiness. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-03-01 | Submit a drone registration | 1. Open the drone registration form and complete the required fields.<br>2. Submit the registration application. | The registration appears as pending review. | Approved Inspector with the required drone details, documents and photo. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Phùng Trung Quốc | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-03-02 | Require a drone document | 1. Leave the required document empty.<br>2. Attempt to submit the registration. | The registration form blocks submission. | Inspector has completed the drone registration form except for one required document. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Phùng Trung Quốc | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-03-03 | Exclude a drone in maintenance | 1. Open the inspection assignment form.<br>2. Select the Inspector and inspect the available drones. | The drone in maintenance cannot be selected. | Manager scheduling an inspection with an otherwise qualified Inspector who owns a drone marked In Maintenance. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Phùng Trung Quốc | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |

## Supporting verification

| Case ID | Description | Procedure | Expected results | Pre-conditions | Verification status | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WF1-026 | Check extracted registration expiry | 1. In the new drone registration form, scan a registration document with a past expiry date.<br>2. Select **Submit Application**.<br>3. Correct the expiry to tomorrow. | The extracted date is marked invalid and submission is blocked. A future correction clears the expiry error. | Inspector registration form open with an expired registration document fixture. | Passed | 2026-12-05 | Automated frontend verification | Vitest checked the calendar limit, expired extracted date and visible error, then verified that a future correction clears it. |
