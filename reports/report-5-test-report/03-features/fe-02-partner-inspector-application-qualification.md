# FE-02: Partner Inspector Application & Qualification Management

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-02)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 2` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Partner Inspector Application & Qualification Management |
| `B3` | Test requirement | Partner application submission, required identity evidence and Manager approval. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-02-01 | Submit a partner application | 1. Complete the partner Inspector application.<br>2. Verify the email code and submit the application for review. | The application appears in the pending review queue. | New applicant with the required identity scans and current pilot licence. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-02-02 | Require both sides of the ID card | 1. Leave the back of the identity card empty.<br>2. Attempt to continue from the identity step. | The application identifies the missing scan and blocks progression. | Applicant has entered all required application details and attached the front of the identity card. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-02-03 | Approve a partner application | 1. Open the pending application in Inspector Applications.<br>2. Approve the application. | The application shows an approved status. | Manager account and a pending application with valid documents. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |

## Supplemental automated verification

| Check | Pre-condition | Procedure | Expected result | Status | Date | Tester | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Admin application labels | A partner inspector application and a drone registration application are awaiting review. | 1. Open the Admin dashboard in English.<br>2. Switch to Vietnamese and read the application list. | The heading and application types use the selected language. Both application types show the same pending-review status. | Passed | 2026-12-05 | Codex | Dashboard UI and service checks in both languages. |

## Supporting verification

| Case ID | Description | Procedure | Expected results | Pre-conditions | Verification status | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WF1-022 | Open the existing sign-up from the Partner Inspector section | 1. Open the public landing page and locate **Become a Partner Inspector** below **About us**.<br>2. Select **Create an account** in that section.<br>3. Select **Log in** on the sign-up form.<br>4. Return at a 360 px viewport, switch to Vietnamese and select **Tạo tài khoản**. | The section shows one action in either language. It fits the small viewport and opens the existing Customer sign-up form. The form's **Log in** link opens the login screen. | Local web preview open in a signed-out browser. | Passed | 2026-12-05 | Automated browser verification | Chrome and Playwright verified Customer sign-up and login navigation at 1440 px and Vietnamese sign-up at 360 px. |
| WF1-023 | Check the Inspector application document layout | 1. Open Partner Inspector Registration at a desktop width and complete the account details step.<br>2. Select **Continue** and scroll to the end of the supporting document form.<br>3. Repeat at a 360 px viewport in Vietnamese. | The desktop illustration fills the visible left side during scrolling. Field labels are legible and upload controls fit the available width. The mobile form fits its viewport. | Local web preview open in a signed-out browser. | Passed | 2026-12-05 | Automated browser verification | Chrome and Playwright verified layout at 1440, 1024 and 360 px. |
| WF1-024 | Check identity scan feedback and manual address | 1. Upload a readable front identity photo at the identity step.<br>2. Verify the displayed citizen ID number, then enter a residential address or operating area.<br>3. Upload a readable back photo that shows a different address.<br>4. In a fresh application, upload an unreadable photo at the identity step. | The front scan fills the citizen ID number and leaves the address ready for manual entry. The back scan preserves the address entered by the applicant. Readable photos show their saved status. An unreadable photo shows the manual entry prompt. | Signed-out Inspector application at the identity step with readable and unreadable scan fixtures. | Passed | 2026-12-05 | Automated frontend verification | Vitest verified citizen ID pre-fill, preservation of the manual address and the unreadable scan prompt. |
| WF1-025 | Require a future pilot licence expiry | 1. Complete the Inspector application identity step with a blank licence expiry and select **Continue**.<br>2. Repeat with a past date and today's date.<br>3. Enter tomorrow's date and select **Continue**. | Blank and earlier dates show an error and block OTP. Tomorrow's date opens the OTP step. Direct submissions with missing or expired validity are rejected. | Public Inspector application with the other required details and evidence. | Passed | 2026-12-05 | Automated verification | Chrome checked the date input. Vitest checked OTP gating and JUnit checked expired and missing dates at submission. |
| WF1-032 | Confirm a pending Inspector application rejection | 1. Open a pending application as Manager and select **Reject**. Enter spaces, then select **Cancel**.<br>2. Select **Reject** again, enter a reason, and select **Confirm rejection**.<br>3. Open an approved application and check the decision area. Repeat with a pending application as Admin.<br>4. Open the rejection form while a second Manager decides the application and wait for the pending queue to refresh. | **Reject** opens a blank reason field. Spaces keep confirmation disabled, and **Cancel** discards the draft. A written reason allows confirmation. Approved applications display their status, Admin has read-only access, and decision controls are available only while the application is pending. | Pending and approved Inspector application fixtures with Manager and Admin accounts. | Passed | 2026-12-05 | Automated frontend verification | Vitest checked form visibility, cancellation, submission, approved and Admin views, and queue refresh. |
