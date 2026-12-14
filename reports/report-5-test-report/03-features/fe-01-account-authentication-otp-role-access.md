# FE-01: Account Authentication, OTP & 4-Role Access Control

## Feature sheet summary

Values for the `Feature 1` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Account Authentication, OTP & 4-Role Access Control |
| `B3` | Test requirement | Account registration, OTP verification, password recovery, session revocation, and role access. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-01-01 | Register a Customer account | 1. On Create an account, enter the account fields and select Create account.<br>2. Enter the valid six-digit email code in the verification dialog and confirm. | The Customer account is verified and ready to sign in. | An unused email address and valid Customer account details. | Passed | 2026-10-25 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-22 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-01-02 | Reject an incorrect OTP | 1. Enter an incorrect six-digit code in the registration verification dialog.<br>2. Confirm the verification dialog. | The dialog shows a verification error and blocks registration. | Customer registration is waiting for a valid email code. | Passed | 2026-10-25 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-22 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-01-03 | Block Customer access to Manager portal | 1. Sign in as the Customer.<br>2. Open a Manager portal link in the browser. | The Customer is redirected to the access denied screen showing Workspace unavailable. | Active Customer account and a known Manager portal link. | Passed | 2026-10-25 | Trần Hoàng Trung Hiếu | Passed | 2026-11-09 | Trương Thái Như | Passed | 2026-11-22 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-01-04 | Reset a forgotten password via OTP | 1. On Sign in, choose Forgot password.<br>2. Enter the email and select Send OTP code.<br>3. Enter the six-digit code, new password, and confirmation, then select Reset password. | The password updates and the user can sign in with the new password. | Registered active user account and access to its email inbox. | Pending |  |  | Pending |  |  | Pending |  |  | Pending verification run. |
| TC-01-05 | Complete two-step login OTP verification | 1. Submit valid email and password on Sign in for an OTP-protected account.<br>2. Choose Delivery method and select Send verification code.<br>3. Enter the six-digit Verification code and select Verify and sign in. | The role workspace opens after the second verification step succeeds. | Active user account with login OTP verification enabled. | Pending |  |  | Pending |  |  | Pending |  |  | Pending verification run. |
| TC-01-06 | Sign out on every active device | 1. Open Settings and switch to the Security tab.<br>2. Select Sign out everywhere and confirm. | All active sessions are revoked and the user returns to Sign in. | Signed-in user with at least one active session on Web or Mobile. | Pending |  |  | Pending |  |  | Pending |  |  | Pending verification run. |
| TC-01-07 | Sign in with Google on Customer mobile | 1. On the mobile Sign in screen, tap Continue with Google.<br>2. Authenticate with a Google account and observe the landing screen. | Customer accounts open Home while non-Customer logins show the Customer-only access notice. | Customer mobile app with Google OAuth configured. | Pending |  |  | Pending |  |  | Pending |  |  | Pending verification run. |
| TC-01-08 | Require password update after Admin reset | 1. As Admin in Platform accounts, choose Manage and select Reset password.<br>2. Sign in with the temporary password, complete Set your password, and select Save password and continue. | The temporary password forces a password change before opening the workspace. | Admin account and an active target user account. | Pending |  |  | Pending |  |  | Pending |  |  | Pending verification run. |
