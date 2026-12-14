# Test Cases sheet source

This table mirrors the `Test Cases` sheet. The workbook columns and order are
fixed: `No`, `Function Name`, `Sheet Name`, `Description`, `Pre-Condition`.

## Project and environment notes

| Field | Value |
| --- | --- |
| Project Name | SmartDroneInspection |
| Project Code | GFA26SE139 |
| Test environment | Cloud Staging (https://smartdroneinspection.duckdns.org) and local Docker/Testcontainers environment with PostgreSQL 17, MinIO Object Storage, FFmpeg/FFprobe media transcoding runtime, FastAPI Ultralytics YOLO11 (MBDD2025) + OpenAI-Compatible Vision Inference Fallback, SmartDroneHub Telemetry Service, Sepay VietQR & VNPay v2.1.0, Spring Boot 4.1.0 (Java 21), React 19.2.8, and Flutter 3.47.2 with Dart 3.13.2. |
| Baseline | Version 3.41 covers 80 acceptance cases across 24 features. |

## Case index

The index follows `Feature 1` through `Feature 24` (80 active cases, 0 N/A).

| No | Function Name | Sheet Name | Description | Pre-Condition |
| ---: | --- | --- | --- | --- |
| 1 | [TC-01-01] FE-01 — Register a Customer account | Feature 1 | The account is ready to sign in. | An unused email address and valid Customer account details. |
| 2 | [TC-01-02] FE-01 — Reject an incorrect OTP | Feature 1 | The dialog shows a verification error. | Customer registration is waiting for a valid email code. |
| 3 | [TC-01-03] FE-01 — Block Customer access to Manager portal | Feature 1 | The Customer is denied access to the Manager portal. | Active Customer account and a known Manager portal link. |
| 4 | [TC-02-01] FE-02 — Submit a partner application | Feature 2 | The application appears in the pending review queue. | New applicant with the required identity scans and current pilot licence. |
| 5 | [TC-02-02] FE-02 — Require both sides of the ID card | Feature 2 | The application identifies the missing scan and blocks progression. | Applicant has entered all required application details and attached the front of the identity card. |
| 6 | [TC-02-03] FE-02 — Approve a partner application | Feature 2 | The application shows an approved status. | Manager account and a pending application with valid documents. |
| 7 | [TC-03-01] FE-03 — Submit a drone registration | Feature 3 | The registration appears as pending review. | Approved Inspector with the required drone details, documents and photo. |
| 8 | [TC-03-02] FE-03 — Require a drone document | Feature 3 | The registration form blocks submission. | Inspector has completed the drone registration form except for one required document. |
| 9 | [TC-03-03] FE-03 — Exclude a drone in maintenance | Feature 3 | The drone in maintenance cannot be selected. | Manager scheduling an inspection with an otherwise qualified Inspector who owns a drone marked In Maintenance. |
| 10 | [TC-04-01] FE-04 — Search for an address | Feature 4 | The map moves to the selected address. | A recognized street address in Vietnam is available for the test. |
| 11 | [TC-04-02] FE-04 — Block a no-fly-zone pin | Feature 4 | The location cannot be confirmed. | Known test coordinates are inside a prohibited zone. |
| 12 | [TC-04-03] FE-04 — Accept a clear-airspace pin | Feature 4 | The selected coordinates appear in the building form. | Known test coordinates are in clear airspace. |
| 13 | [TC-05-01] FE-05 — Filter contract deposits | Feature 5 | The ledger shows contract deposit rows only. | Manager account with at least one contract deposit and one remaining settlement in Financial History. |
| 14 | [TC-05-02] FE-05 — Hide Inspector payout from Customer | Feature 5 | The transaction does not display an Inspector payout amount. | Customer owns a paid inspection with an Inspector payout recorded. |
| 15 | [TC-05-03] FE-05 — Open a deposit receipt | Feature 5 | The receipt preview opens for the selected deposit. | Customer has a confirmed online deposit with a receipt. |
| 16 | [TC-06-01] FE-06 — Create a building | Feature 6 | The new building appears in the Customer's building list. | Active Customer and valid building details with a location in clear airspace. |
| 17 | [TC-06-02] FE-06 — Upload a reference PDF | Feature 6 | The PDF appears in the building's document list. | Customer owns an active building and has a valid reference PDF. |
| 18 | [TC-06-03] FE-06 — Archive a building | Feature 6 | The building is marked Retired. | Customer owns an active building eligible for archiving. |
| 19 | [TC-07-01] FE-07 — Show the restricted-zone warning | Feature 7 | The sign-in page shows an airspace warning. | New Customer email and known building coordinates in a restricted zone. |
| 20 | [TC-07-02] FE-07 — Save a building in a restricted zone | Feature 7 | The building is saved. | Active Customer and known building coordinates inside a restricted zone, outside all no-fly zones. |
| 21 | [TC-07-03] FE-07 — Warn about a no-fly overlap | Feature 7 | The form shows a warning about the overlap. | Customer has a building whose center is outside a no-fly zone and whose footprint overlaps it. |
| 22 | [TC-08-01] FE-08 — Review a one-time quote | Feature 8 | The quoted total is 11,000,000 VND. | The Manager has quoted 11,000,000 VND for a single inspection. |
| 23 | [TC-08-02] FE-08 — Check a monthly schedule at month end | Feature 8 | The February occurrence falls on the last day of February and the March occurrence falls on 31 March. | A registered building is available and the January start date meets the lead time. |
| 24 | [TC-08-03] FE-08 — Reject a start date inside the lead time | Feature 8 | The Customer cannot submit the request for that date. | A minimum lead time applies to this building. |
| 25 | [TC-08-04] FE-08 — Check the asset in the request summary | Feature 8 | The asset details match the building on the request. | The request includes a registered building. |
| 26 | [TC-08-05] FE-08 — Check standard items for a new building | Feature 8 | The building lists the standard checkpoints for its category. | The Admin has defined standard inspection items for this category. |
| 27 | [TC-08-06] FE-08 — Save an inspection item on a request | Feature 8 | The selected item appears in the request checkpoints. | The request is open for review and the catalog includes a suitable item. |
| 28 | [TC-09-01] FE-09 — Attach a signed contract | Feature 9 | The contract shows the signed document. | The Customer has accepted the quotation and a signed PDF under 10 MB is available. |
| 29 | [TC-09-02] FE-09 — Check the contract deposit | Feature 9 | The payment shows a deposit of 3,000,000 VND. | The signed contract totals 10,000,000 VND with a 30% deposit. |
| 30 | [TC-09-03] FE-09 — Assign an eligible Inspector | Feature 9 | The occurrence shows the selected Inspector and drone. | A signed order has a paid deposit and an available Inspector with a suitable drone. |
| 31 | [TC-09-04] FE-09 — Open the field review from dispatch | Feature 9 | The first review step opens for the selected occurrence. | The occurrence has an incomplete field review. |
| 32 | [TC-09-05] FE-09 — Cancel an unassigned occurrence | Feature 9 | The selected occurrence shows Cancelled and the assigned occurrence stays active. | A signed contract contains one assigned occurrence and one awaiting assignment. |
| 33 | [TC-09-06] FE-09 — Sort eligible pairs by rating | Feature 9 | The higher rated Inspector appears first. | Two eligible Inspectors have different ratings. |
| 34 | [TC-09-07] FE-09 — Block a conflicting assignment | Feature 9 | The schedule conflict is visible and Select pair is disabled. | An Inspector is booked for the same time on another order. |
| 35 | [TC-09-08] FE-09 — Reassign a declined occurrence | Feature 9 | The occurrence displays the new time and Inspector. | The assigned Inspector declined the occurrence and another pair is available. |
| 36 | [TC-10-01] FE-10 — Send a message to the order Manager | Feature 10 | The Manager sees the Customer message on this order. | A Manager has claimed the Customer request. |
| 37 | [TC-10-02] FE-10 — Keep partner messages private | Feature 10 | The Customer conversation does not display the partner message. | The order has an assigned Inspector and Manager. |
| 38 | [TC-10-03] FE-10 — Deny access to another Customer's chat | Feature 10 | The conversation content is hidden. | A link points to a private order conversation owned by the first Customer. |
| 39 | [TC-11-01] FE-11 — Release an unanswered assignment | Feature 11 | The occurrence awaits reassignment. | The Inspector has not responded to the assignment. |
| 40 | [TC-11-02] FE-11 — Accept a pending mission | Feature 11 | The mission shows the acceptance and allows permit entry. | The acceptance window is still open. |
| 41 | [TC-12-01] FE-12 — Open a new request notification | Feature 12 | The linked request opens. | A Customer has submitted a request while the Manager account is active. |
| 42 | [TC-12-02] FE-12 — Mark one notification as read | Feature 12 | The selected alert is marked as read. | The recipient has an unread message alert. |
| 43 | [TC-12-03] FE-12 — Clear the unread count | Feature 12 | The unread count clears and stays clear after refresh. | The recipient has at least two unread alerts. |
| 44 | [TC-13-01] FE-13 — Save a valid permit | Feature 13 | The permit is marked approved. | Inspection is Scheduled and accepted by the assigned Inspector. The permit dates cover the planned inspection. |
| 45 | [TC-13-02] FE-13 — Reject a permit that ends too early | Feature 13 | The form tells the Inspector that the permit must cover the scheduled end and blocks saving. | Inspection is Scheduled and accepted by the assigned Inspector. A valid PDF and all other permit details are ready. |
| 46 | [TC-13-03] FE-13 — Reschedule within the permit window | Feature 13 | The permit stays approved. | Scheduled inspection has an approved permit and an available Inspector and drone. |
| 47 | [TC-13-04] FE-13 — Reschedule outside the permit window | Feature 13 | Step 1 requires the Inspector to upload an updated permit. | Scheduled inspection has an approved permit and an available Inspector and drone. |
| 48 | [TC-14-01] FE-14 — Start a field session | Feature 14 | The inspection is marked In Progress. | Assigned Inspector has a valid permit, a completed pre-flight checklist and a safety note. The scheduled window is open. |
| 49 | [TC-14-02] FE-14 — Complete a field session | Feature 14 | The inspection is marked Field Completed. | Standard inspection with an active session, a recorded flight and completed post-flight checks and inspection items. |
| 50 | [TC-14-03] FE-14 — Abort the first field session | Feature 14 | The inspection returns to Scheduled. | The first field session is open and the Inspector has a valid abort reason. |
| 51 | [TC-15-01] FE-15 — Upload a JPEG | Feature 15 | The photo appears in the evidence list. | Assigned Inspector is on Field Evidence with a valid JPEG below the upload limit. |
| 52 | [TC-15-02] FE-15 — Reject an oversized JPEG | Feature 15 | The upload is rejected because the image exceeds the size limit. | Assigned Inspector is on Field Evidence and has an 11 MiB JPEG. |
| 53 | [TC-15-03] FE-15 — Resume an MP4 upload | Feature 15 | The upload resumes from the remaining parts. | Assigned Inspector has a supported MP4 large enough for the resumable upload flow. |
| 54 | [TC-16-01] FE-16 — Detect a defect on an image | Feature 16 | A defect box appears on the sample photo. | Assigned Inspector has one unanalysed sample photo that yields a YOLO11 detection. |
| 55 | [TC-16-02] FE-16 — Confirm a pending finding | Feature 16 | The finding is marked Confirmed. | Assigned Inspector has a visible pending finding. |
| 56 | [TC-16-03] FE-16 — Block progress with a pending finding | Feature 16 | Continue to Report is disabled. | Assigned Inspector has one pending finding and otherwise meets the requirements to continue. |
| 57 | [TC-17-01] FE-17 — Draft a finding note | Feature 17 | The editable note field shows the generated draft. | Inspector has an unconfirmed finding and the note drafting action is available. |
| 58 | [TC-17-02] FE-17 — Open finding references | Feature 17 | The matching references are displayed under that finding. | Inspector has an unconfirmed finding with a matching standard or case. |
| 59 | [TC-17-03] FE-17 — Regenerate the AI summary | Feature 17 | The card displays the returned summary after regeneration. | Inspector has a report preview with an AI Executive Summary and regeneration enabled. |
| 60 | [TC-18-01] FE-18 — Preview the findings report | Feature 18 | The preview displays the confirmed findings. | Assigned Inspector has completed field work and confirmed a nonempty findings list. |
| 61 | [TC-18-02] FE-18 — Keep the report step locked | Feature 18 | The report step is unavailable. | Assigned Inspector has completed field work and has an unconfirmed findings list. |
| 62 | [TC-18-03] FE-18 — Submit the first report | Feature 18 | The inspection report is marked Submitted. | Assigned Inspector has a ready report preview and no previously submitted report for this inspection. |
| 63 | [TC-19-01] FE-19 — Download the published report | Feature 19 | The PDF downloads for the selected report. | Customer owns an inspection with a published official report. |
| 64 | [TC-19-02] FE-19 — Request clarification | Feature 19 | The report displays confirmation that the clarification request was submitted. | Customer owns a published report that is awaiting acceptance. |
| 65 | [TC-19-03] FE-19 — Accept the published report | Feature 19 | The report is marked Accepted. | Customer owns an unaccepted published report with no unresolved clarification request. |
| 66 | [TC-20-01] FE-20 — Pay with Sepay VietQR | Feature 20 | The invoice is marked Paid after payment is confirmed. | Customer has accepted the published report. Sepay test payment is enabled and the invoice is due. |
| 67 | [TC-20-02] FE-20 — Pay with VNPay | Feature 20 | The invoice is marked Paid after payment is confirmed. | Customer has accepted the published report. VNPay sandbox checkout is enabled and the invoice is due. |
| 68 | [TC-20-03] FE-20 — Show the balance after deposit | Feature 20 | The checkout shows 7,700,000 VND due. | Accepted report with an 11,000,000 VND fee and a confirmed deposit of 3,300,000 VND. |
| 69 | [TC-21-01] FE-21 — Set a payment deadline | Feature 21 | The due date is 15 days after acceptance. | Customer owns an unaccepted published report. Payment due term is configured as 15 days. |
| 70 | [TC-21-02] FE-21 — Download the payment notice | Feature 21 | The payment notice shows 7,700,000 VND due. | Customer owns an accepted report with 7,700,000 VND outstanding. |
| 71 | [TC-21-03] FE-21 — Download the payment receipt | Feature 21 | The PDF receipt downloads for the settled payment. | Customer owns an invoice with a verified payment. |
| 72 | [TC-22-01] FE-22 — Block payout before Customer payment | Feature 22 | The payout step stays locked until the Customer pays. | Manager has a published inspection report with an outstanding Customer payment. |
| 73 | [TC-22-02] FE-22 — Require payout bank details | Feature 22 | The payout QR action is disabled. | The Customer payment is confirmed and the assigned Inspector has no bank details on file. |
| 74 | [TC-22-03] FE-22 — Settle an Inspector payout | Feature 22 | The payout is marked Paid. | Manager has an eligible payout with complete Inspector bank details and a configured test payout gateway. |
| 75 | [TC-23-01] FE-23 — Hold payout when a refund starts | Feature 23 | The Inspector payout shows a hold. | Manager has a paid Customer invoice, an unpaid Inspector payout and a valid refund amount. |
| 76 | [TC-23-02] FE-23 — Reject an amount above the balance | Feature 23 | Initiate refund is disabled. | Manager has access to an occurrence with a remaining refundable balance of 500,000 VND. |
| 77 | [TC-23-03] FE-23 — Record a completed refund | Feature 23 | The refund is marked Completed. | An initiated refund is awaiting a transfer. The Manager has a valid test transfer reference for the exact refund amount. |
| 78 | [TC-24-01] FE-24 — Open a linked re-inspection request | Feature 24 | The request form opens with a link to the source inspection. | Owning Customer has a completed inspection with a published report and no open follow-up. |
| 79 | [TC-24-02] FE-24 — Save a resolved verdict with fresh evidence | Feature 24 | The verdict is saved as Resolved. | Inspector has a completed re-inspection session and an eligible fresh photo for the target defect. |
| 80 | [TC-24-03] FE-24 — Require fresh evidence for Resolved | Feature 24 | The system prompts for fresh re-inspection evidence and leaves the verdict unsaved. | Inspector is verifying a target defect in a re-inspection. |
