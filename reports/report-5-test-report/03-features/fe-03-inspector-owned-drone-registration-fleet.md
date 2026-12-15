# FE-03: Inspector-Owned Drone Registration & Fleet Management

## Feature sheet summary

Values for the `Feature 3` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Inspector-Owned Drone Registration & Fleet Management |
| `B3` | Test requirement | Owned drone registration, OCR spec extraction, fleet state changes, and dispatch readiness. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-03-01 | Submit a drone registration | 1. On My Drones, select Register New Drone and complete airframe specs, photo, and required documents.<br>2. Select Submit Application. | The registration appears under Submitted Applications as Pending. | Approved Inspector with drone details, photos, and required PDF documents. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Phùng Trung Quốc | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-03-02 | Require a drone document | 1. Open Register New Drone and upload a photo and details while leaving Drone Registration empty.<br>2. Select Submit Application. | The registration form highlights the missing document and blocks submission. | Inspector has completed Register New Drone except for Drone Registration. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Phùng Trung Quốc | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-03-03 | Exclude a drone in maintenance | 1. On Service requests assignment, select Find eligible partners.<br>2. Open Filters, set Eligibility to All evaluated, and expand Unavailable or unverified pairs. | The pair with the drone in maintenance displays Blocked and Select stays disabled. | Manager assigning an occurrence for a paid contract where an Inspector owns a drone marked In Maintenance. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Passed | 2026-11-10 | Phùng Trung Quốc | Passed | 2026-11-23 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-03-04 | Auto-fill specs from Technical Specs | 1. On My Drones -> Register New Drone, choose Upload PDF, DOCX, or Image under Technical Specs.<br>2. Inspect the extracted values in Airframe Specifications. | Extracted fields populate the form with Auto-filled — please verify badges. | Approved Inspector with a readable drone specification document. | Passed | 2026-11-14 | Trần Hoàng Trung Hiếu | Passed | 2026-11-26 | Phùng Trung Quốc | Passed | 2026-12-08 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-03-05 | Retire and reactivate an active drone | 1. On My Drones -> Active Fleet, select Retire on an Active drone.<br>2. Confirm Update is disabled while Retired, then select Set Active. | The drone switches to Retired with Update disabled, then returns to Active. | Approved Inspector owning at least one Active drone. | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trần Tùng Bách | Passed | 2026-12-09 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-03-06 | Update an active or rejected drone | 1. On My Drones, select Update on an Active drone or Resubmit Application on a rejected row.<br>2. Update Registration Expiry or supporting files and select Submit Application. | The updated submission appears under Submitted Applications as Pending. | Approved Inspector owning an Active drone or having a rejected drone application. | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-28 | Trương Thái Như | Passed | 2026-12-10 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-03-07 | Review a drone registration as Manager | 1. Sign in as Manager, open Drone registrations, and select Review application.<br>2. Inspect the airframe specs, photos, and documents, then approve or reject the submission. | The application status updates and an approved drone joins the Inspector's Active Fleet. | Manager account and a pending drone registration submission. | Passed | 2026-11-14 | Trần Hoàng Trung Hiếu | Passed | 2026-11-26 | Phùng Trung Quốc | Passed | 2026-12-08 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
