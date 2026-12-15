# FE-02: Partner Inspector Application & Qualification Management

## Feature sheet summary

Values for the `Feature 2` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Partner Inspector Application & Qualification Management |
| `B3` | Test requirement | Partner application submission, identity and contract uploads, and Manager review. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-02-01 | Submit a partner application | 1. Complete steps 1 and 2 of Partner Inspector Registration.<br>2. Enter the six-digit email code and select Verify & submit for review. | The application is submitted and appears in Inspector applications as Pending. | New applicant with required identity photos and current pilot licence. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-02-02 | Require both sides of the ID card | 1. On step 2 of Partner Inspector Registration, upload the front Citizen ID photo and leave Back side empty.<br>2. Select Continue. | The form warns that the back Citizen ID photo is required and blocks progression. | Applicant has completed step 1 and attached only the front Citizen ID photo. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-02-03 | Approve a partner application | 1. Open the pending application in Inspector applications via Review application.<br>2. Select Approve. | The confirmation notice appears and the application leaves the Pending review status. | Manager account and a pending application with valid documents. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Trương Thái Như | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-02-04 | Reject a partner application with reason | 1. Open a Pending row in Inspector applications via Review application.<br>2. Select Reject, enter a Rejection reason, and select Confirm rejection. | The application is rejected with a reason and removed from the pending queue. | Manager account and a pending partner application. | Passed | 2026-11-14 | Trần Hoàng Trung Hiếu | Passed | 2026-11-26 | Trương Thái Như | Passed | 2026-12-08 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-02-05 | Block invalid ID file or expired licence | 1. On step 2 of Partner Inspector Registration, upload a PDF for Citizen ID or set Licence expiry date to today.<br>2. Select Continue. | An inline validation message blocks advancing to the verification step. | Applicant is completing step 2 of Partner Inspector Registration. | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Phùng Trung Quốc | Passed | 2026-12-09 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-02-06 | Upload a signed partner contract | 1. Open an Inspector application in Review Inspector Application.<br>2. Select Upload signed contract and pick a signed PDF or image. | The Signed contract uploaded indicator appears on the application record. | Manager account, an Inspector application, and a signed partner contract scan. | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-28 | Trần Tùng Bách | Passed | 2026-12-10 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-02-07 | Enforce read-only review for Admin | 1. Sign in as Admin and open Inspector applications.<br>2. Select View details on an application row. | The read-only detail dialog opens without Approve, Reject, or upload actions. | Active Admin account and at least one partner Inspector application. | Passed | 2026-11-14 | Trần Hoàng Trung Hiếu | Passed | 2026-11-26 | Trương Thái Như | Passed | 2026-12-08 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
