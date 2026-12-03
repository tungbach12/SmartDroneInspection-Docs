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
