# FE-01: Account Authentication, OTP & 4-Role Access Control

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-01)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 1` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Account Authentication, OTP & 4-Role Access Control |
| `B3` | Test requirement | Customer email verification and role-based access. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-01-01 | Register a Customer account | 1. On the Customer registration page, choose Create account.<br>2. Enter the valid email verification code and confirm. | The account is ready to sign in. | New Customer email and completed account and building details for a clear location. | Passed | 2026-10-25 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-22 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-01-02 | Reject an incorrect OTP | 1. Enter an incorrect six-digit code in the registration verification dialog.<br>2. Confirm the code. | The dialog shows a verification error. | Customer registration is waiting for a valid email code. | Passed | 2026-10-25 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-22 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-01-03 | Block Customer access to Manager portal | 1. Sign in as the Customer.<br>2. Open the Manager portal link. | The Customer is denied access to the Manager portal. | Active Customer account and a known Manager portal link. | Passed | 2026-10-25 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-22 | Trần Hoàng Trung Hiếu | Team confirmed. |
