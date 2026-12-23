# Test Cases sheet source

This table mirrors the `Test Cases` sheet. The workbook columns and order are
fixed: `No`, `Function Name`, `Sheet Name`, `Description`, `Pre-Condition`.

## Project and environment notes

| Field | Value |
| --- | --- |
| Project Name | SmartDroneInspection |
| Project Code | GFA26SE139 |
| Test environment | Cloud Staging (https://smartdroneinspection.duckdns.org) and local Docker/Testcontainers environment with PostgreSQL 17, MinIO Object Storage, FFmpeg/FFprobe media transcoding runtime, FastAPI Ultralytics YOLO11 (MBDD2025) + OpenAI-Compatible Vision Inference Fallback, SmartDroneHub Telemetry Service, Sepay VietQR & VNPay v2.1.0, Spring Boot 4.1.0 (Java 21), React 19.2.8, and Flutter 3.47.2 with Dart 3.13.2. |
| Baseline | Version 3.44 covers 154 acceptance cases across 24 features (154 Passed, 0 Pending). |

## Case index

The index follows `Feature 1` through `Feature 24` (154 active cases: 154 Passed, 0 Failed, 0 Pending, 0 N/A).

Supporting verification for [FE-03, Feature 3](../03-features/fe-03-inspector-owned-drone-registration-fleet.md#submission-order) covers TC-03-01, TC-03-06 and TC-03-07. It checks submission order when an Inspector has an older approved registration and resubmits a correction on the same day.

| No | Function Name | Sheet Name | Description | Pre-Condition |
| ---: | --- | --- | --- | --- |
| 1 | [TC-01-01] FE-01 — Register a Customer account | Feature 1 | The Customer account is verified and ready to sign in. | An unused email address and valid Customer account details. |
| 2 | [TC-01-02] FE-01 — Reject an incorrect OTP | Feature 1 | The dialog shows a verification error and blocks registration. | Customer registration is waiting for a valid email code. |
| 3 | [TC-01-03] FE-01 — Block Customer access to Manager portal | Feature 1 | The Customer is redirected to the access denied screen showing Workspace unavailable. | Active Customer account and a known Manager portal link. |
| 4 | [TC-01-04] FE-01 — Reset a forgotten password via OTP | Feature 1 | The password updates and the user can sign in with the new password. | Registered active user account and access to its email inbox. |
| 5 | [TC-01-05] FE-01 — Complete two-step login OTP verification | Feature 1 | The role workspace opens after the second verification step succeeds. | Active user account with login OTP verification enabled. |
| 6 | [TC-01-06] FE-01 — Sign out on every active device | Feature 1 | All active sessions are revoked and the user returns to Sign in. | Signed-in user with at least one active session on Web or Mobile. |
| 7 | [TC-01-07] FE-01 — Sign in with Google on Customer mobile | Feature 1 | Customer accounts open Home while non-Customer logins show the Customer-only access notice. | Customer mobile app with Google OAuth configured. |
| 8 | [TC-01-08] FE-01 — Require password update after Admin reset | Feature 1 | The temporary password forces a password change before opening the workspace. | Admin account and an active target user account. |
| 9 | [TC-02-01] FE-02 — Submit a partner application | Feature 2 | The application is submitted and appears in Inspector applications as Pending. | New applicant with required identity photos and current pilot licence. |
| 10 | [TC-02-02] FE-02 — Require both sides of the ID card | Feature 2 | The form warns that the back Citizen ID photo is required and blocks progression. | Applicant has completed step 1 and attached only the front Citizen ID photo. |
| 11 | [TC-02-03] FE-02 — Approve a partner application | Feature 2 | The confirmation notice appears and the application leaves the Pending review status. | Manager account and a pending application with valid documents. |
| 12 | [TC-02-04] FE-02 — Reject a partner application with reason | Feature 2 | The application is rejected with a reason and removed from the pending queue. | Manager account and a pending partner application. |
| 13 | [TC-02-05] FE-02 — Block invalid ID file or expired licence | Feature 2 | An inline validation message blocks advancing to the verification step. | Applicant is completing step 2 of Partner Inspector Registration. |
| 14 | [TC-02-06] FE-02 — Upload a signed partner contract | Feature 2 | The Signed contract uploaded indicator appears on the application record. | Manager account, an Inspector application, and a signed partner contract scan. |
| 15 | [TC-02-07] FE-02 — Enforce read-only review for Admin | Feature 2 | The read-only detail dialog opens without Approve, Reject, or upload actions. | Active Admin account and at least one partner Inspector application. |
| 16 | [TC-03-01] FE-03 — Submit a drone registration | Feature 3 | The registration appears under Submitted Applications as Pending. | Approved Inspector with drone details, photos, and required PDF documents. |
| 17 | [TC-03-02] FE-03 — Require a drone document | Feature 3 | The registration form highlights the missing document and blocks submission. | Inspector has completed Register New Drone except for Drone Registration. |
| 18 | [TC-03-03] FE-03 — Exclude a drone in maintenance | Feature 3 | The pair with the drone in maintenance displays Blocked and Select stays disabled. | Manager assigning an occurrence for a paid contract where an Inspector owns a drone marked In Maintenance. |
| 19 | [TC-03-04] FE-03 — Auto-fill specs from Technical Specs | Feature 3 | Extracted fields populate the form with Auto-filled — please verify badges. | Approved Inspector with a readable drone specification document. |
| 20 | [TC-03-05] FE-03 — Retire and reactivate an active drone | Feature 3 | The drone switches to Retired with Update disabled, then returns to Active. | Approved Inspector owning at least one Active drone. |
| 21 | [TC-03-06] FE-03 — Update an active or rejected drone | Feature 3 | The updated submission appears under Submitted Applications as Pending. | Approved Inspector owning an Active drone or having a rejected drone application. |
| 22 | [TC-03-07] FE-03 — Review a drone registration as Manager | Feature 3 | The application status updates and an approved drone joins the Inspector's Active Fleet. | Manager account and a pending drone registration submission. |
| 23 | [TC-04-01] FE-04 — Search for an address | Feature 4 | The map moves to the selected address. | Active Customer and a recognized street address in Vietnam. |
| 24 | [TC-04-02] FE-04 — Block a no-fly-zone pin | Feature 4 | The footer warns the pin is inside a no-fly zone and Confirm this location stays disabled. | Known coordinates inside a prohibited no-fly zone. |
| 25 | [TC-04-03] FE-04 — Accept a clear-airspace pin | Feature 4 | The selected location fills the Location field in New Asset. | Known coordinates located in clear airspace. |
| 26 | [TC-04-04] FE-04 — Draw a polygon footprint boundary | Feature 4 | The vertex count and calculated Footprint area populate in New Asset. | Active Customer creating a new asset in clear airspace. |
| 27 | [TC-04-05] FE-04 — Search using a pasted Google Maps link | Feature 4 | The map moves the pin to the parsed coordinates from the link. | Valid Google Maps share link containing coordinates. |
| 28 | [TC-04-06] FE-04 — Toggle no-fly and restricted map layers | Feature 4 | Each airspace overlay toggles on and off independently on the map. | Active Customer viewing Pick location on Google Maps. |
| 29 | [TC-04-07] FE-04 — Block no-fly coordinates on mobile | Feature 4 | The red no-fly warning banner appears and Save stays disabled. | Customer signed in on the mobile app with no-fly test coordinates. |
| 30 | [TC-05-01] FE-05 — Filter contract deposits | Feature 5 | The ledger shows contract deposit rows only. | Manager account with at least one contract deposit and one remaining settlement. |
| 31 | [TC-05-02] FE-05 — Hide Inspector payout from Customer | Feature 5 | Payment details does not display an Inspector payout amount. | Customer owns a paid inspection with an Inspector payout recorded. |
| 32 | [TC-05-03] FE-05 — Open a deposit receipt preview | Feature 5 | The contract deposit receipt preview opens for the selected order. | Customer has a confirmed online deposit with a receipt. |
| 33 | [TC-05-04] FE-05 — Filter Payout history as an Inspector | Feature 5 | The Payout history table updates to display matching records only. | Inspector account with recorded assignment payout entries. |
| 34 | [TC-05-05] FE-05 — Inspect Manager Order reconciliation details | Feature 5 | Platform finance details shows contract value, deposit status, balance, and net payout figures. | Manager account with active paid or partially paid orders. |
| 35 | [TC-05-06] FE-05 — Enforce read-only Finance oversight for Admin | Feature 5 | Financial ledgers and gateway audit logs are viewable without payout settlement actions. | Admin account with existing platform financial records. |
| 36 | [TC-05-07] FE-05 — Filter Finance History on Customer mobile | Feature 5 | The filtered history displays cleanly and the deposit receipt PDF downloads. | Customer mobile account with settled deposits and flight invoices. |
| 37 | [TC-06-01] FE-06 — Create a building asset | Feature 6 | The new asset appears in the Customer asset list. | Active Customer and valid asset details with a location in clear airspace. |
| 38 | [TC-06-02] FE-06 — Upload a reference PDF | Feature 6 | The PDF appears in the asset document list. | Customer owns an active asset and has a valid reference PDF. |
| 39 | [TC-06-03] FE-06 — Archive a building asset | Feature 6 | The asset status changes to Retired. | Customer owns an active asset eligible for archiving. |
| 40 | [TC-06-04] FE-06 — Edit an active asset details | Feature 6 | The updated asset information displays in the detail view. | Customer owns an active building asset. |
| 41 | [TC-06-05] FE-06 — Attach multiple photos on asset creation | Feature 6 | The uploaded photos save with a Primary marker and open in Photos & Media. | Active Customer creating a new asset with two image files. |
| 42 | [TC-06-06] FE-06 — Exclude retired assets from new requests | Feature 6 | The retired asset is excluded from selectable assets for new requests. | Customer owns one Active asset and one Retired asset. |
| 43 | [TC-06-07] FE-06 — Upload categorized PDF on Customer mobile | Feature 6 | The categorized PDF appears under Documents & photos on Asset Detail. | Customer signed in on mobile with a valid reference PDF. |
| 44 | [TC-07-01] FE-07 — Save an asset in a restricted zone | Feature 7 | The asset is saved and shows the Restricted Zone badge. | Active Customer and known coordinates inside a restricted zone outside all no-fly zones. |
| 45 | [TC-07-02] FE-07 — Warn about a no-fly overlap | Feature 7 | The dialog shows a perimeter overlap warning for the overlapping no-fly zone. | Customer has a building whose center is outside a no-fly zone and whose footprint overlaps it. |
| 46 | [TC-07-03] FE-07 — Propagate Restricted Zone advisory to permit | Feature 7 | The Restricted Zone badge and zone authority appear across the request and permit panel. | Scheduled inspection linked to an asset inside a restricted airspace zone. |
| 47 | [TC-07-04] FE-07 — Save restricted-zone coordinates on mobile | Feature 7 | The amber MSG28 advisory banner displays while Save completes cleanly. | Customer mobile account with known restricted-zone coordinates. |
| 48 | [TC-07-05] FE-07 — Show perimeter overlap warning in Manager dispatch | Feature 7 | Both Manager views show the red Perimeter overlap warning banner. | Manager account reviewing a request with a no-fly footprint overlap. |
| 49 | [TC-08-01] FE-08 — Review a one-time quote | Feature 8 | The quoted total is 11,000,000 VND. | The Manager has quoted 11,000,000 VND for a single inspection. |
| 50 | [TC-08-02] FE-08 — Check a monthly schedule at month end | Feature 8 | The February occurrence falls on the last day of February and the March occurrence falls on 31 March. | A registered building is available and the January start date meets the lead time. |
| 51 | [TC-08-03] FE-08 — Reject a start date inside the lead time | Feature 8 | The form shows the minimum lead-time warning and keeps Submit service request disabled. | A minimum lead time applies to this building. |
| 52 | [TC-08-04] FE-08 — Check the asset in the request summary | Feature 8 | The asset details match the building on the request. | The request includes a registered building. |
| 53 | [TC-08-05] FE-08 — Check standard items for a new building | Feature 8 | The asset lists the standard checkpoints for its category. | The Admin has defined standard inspection items for this category. |
| 54 | [TC-08-06] FE-08 — Save catalog items on a quote | Feature 8 | The selected items appear in Current quote and the Overview Inspection items list. | The request is claimed for quoting and the catalog includes a suitable item. |
| 55 | [TC-08-07] FE-08 — Edit a quote and accept on Customer web | Feature 8 | The request advances to Accepted and opens the Sign contract step. | A Manager has claimed and quoted an active Customer request. |
| 56 | [TC-08-08] FE-08 — Accept a quotation on Customer mobile | Feature 8 | The request status updates to Accepted and activates the Contract step. | Customer has a quoted service request on the mobile app. |
| 57 | [TC-08-09] FE-08 — Cancel an open or quoted request | Feature 8 | The request status updates to Cancelled and the asset becomes available for new requests. | Manager has claimed an Open or Quoted request prior to contract signing. |
| 58 | [TC-08-10] FE-08 — Reject zero or blank quote line prices | Feature 8 | An inline error requiring a positive price for each item blocks saving. | Manager is preparing a quote on a claimed request. |
| 59 | [TC-08-11] FE-08 — Assign or reassign a Manager as Admin | Feature 8 | The chosen Manager appears as the assigned service manager. | Admin account and at least one Open or active service request. |
| 60 | [TC-09-01] FE-09 — Attach a signed contract | Feature 9 | The contract displays Signed scan recorded with the uploaded document. | The Customer has accepted the quotation and a signed PDF under 10 MB is available. |
| 61 | [TC-09-02] FE-09 — Check the contract deposit | Feature 9 | The payment shows a deposit of 3,000,000 VND. | The signed contract totals 10,000,000 VND with a 30% deposit. |
| 62 | [TC-09-03] FE-09 — Assign an eligible Inspector | Feature 9 | The occurrence shows the selected Inspector and drone. | A signed order has a paid deposit and an available Inspector with a suitable drone. |
| 63 | [TC-09-04] FE-09 — Open the field review from dispatch | Feature 9 | The Field & Evidence Audit workspace opens for the selected inspection. | The occurrence has an assigned inspection. |
| 64 | [TC-09-05] FE-09 — Cancel an unassigned occurrence | Feature 9 | The selected occurrence shows Cancelled and the assigned occurrence stays active. | A signed contract contains one assigned occurrence and one awaiting assignment. |
| 65 | [TC-09-06] FE-09 — Sort eligible pairs by rating | Feature 9 | The higher rated Inspector appears first. | Two eligible Inspectors have different ratings. |
| 66 | [TC-09-07] FE-09 — Block a conflicting assignment | Feature 9 | The schedule conflict is visible and Select pair is disabled. | An Inspector is booked for the same time on another order. |
| 67 | [TC-09-08] FE-09 — Reassign a declined occurrence | Feature 9 | The occurrence displays the replacement Inspector and drone. | The assigned Inspector declined the occurrence and another pair is available. |
| 68 | [TC-09-09] FE-09 — Replace signed contract scan before dispatch | Feature 9 | The new file replaces the previous contract document under Signed scan recorded. | Signed contract has no dispatched occurrences yet. |
| 69 | [TC-09-10] FE-09 — Pay contract deposit with VNPay | Feature 9 | The contract deposit is marked paid and Step 4 dispatch unlocks. | Customer has a signed contract with an outstanding deposit. |
| 70 | [TC-09-11] FE-09 — Bulk-assign remaining recurring occurrences | Feature 9 | Conflict-free remaining occurrences assign the crew while conflicting ones report inline. | Recurring paid contract with multiple unassigned occurrences. |
| 71 | [TC-09-12] FE-09 — Cancel an active unstarted assignment | Feature 9 | The occurrence returns to unassigned and clears the crew booking. | Manager viewing an assigned occurrence prior to field work. |
| 72 | [TC-09-13] FE-09 — Reschedule and change crew in Inspections | Feature 9 | The inspection saves with the updated schedule and replacement crew. | Scheduled inspection with another eligible Inspector and drone available. |
| 73 | [TC-10-01] FE-10 — Send a message to the order Manager | Feature 10 | The Manager sees the Customer message on this order. | A Manager has claimed the Customer request. |
| 74 | [TC-10-02] FE-10 — Keep partner messages private | Feature 10 | The Customer conversation does not display the partner message. | The order has an assigned Inspector and Manager. |
| 75 | [TC-10-03] FE-10 — Deny access to another Customer's chat | Feature 10 | The saved conversation content from the other Customer is not displayed. | A link points to a private order conversation owned by the first Customer. |
| 76 | [TC-10-04] FE-10 — Exchange attachments in Inspection chat | Feature 10 | The Inspector views the attachment while Manager and Admin have no access. | Active assigned inspection shared by Customer and Inspector. |
| 77 | [TC-10-05] FE-10 — Reject unsupported or oversized chat files | Feature 10 | The composer shows a file format or size validation error and blocks sending. | Authenticated Customer, Manager, or Inspector on Web Messages. |
| 78 | [TC-10-06] FE-10 — Update Seen status and clear unread badge | Feature 10 | The indicator updates from Sent to Seen and the Unread badge clears. | Active Partner Chat conversation between Manager and assigned Inspector. |
| 79 | [TC-11-01] FE-11 — Release an unanswered assignment | Feature 11 | The timeout alert appears and the occurrence awaits reassignment. | The Inspector has not responded before the acceptance period expired. |
| 80 | [TC-11-02] FE-11 — Accept a pending mission | Feature 11 | The mission updates to Scheduled immediately without a confirmation dialog and allows permit entry. | The acceptance window is still open. |
| 81 | [TC-11-03] FE-11 — Decline a pending mission with a reason | Feature 11 | The assignment marks Declined and flags Reassignment required for the Manager. | Inspector has an unaccepted assignment with the acceptance window open. |
| 82 | [TC-11-04] FE-11 — Escalate an accepted mission via Need help | Feature 11 | A structured escalation message is posted into Partner Chat with the Manager. | Inspector has an accepted inspection assigned by a Manager. |
| 83 | [TC-11-05] FE-11 — Validate acceptance timeout setting bounds | Feature 11 | Out-of-range values trigger inline validation while a value in 1 to 720 hours saves cleanly. | Active Admin account on platform settings. |
| 84 | [TC-12-01] FE-12 — Open a new request notification | Feature 12 | The linked service request opens. | A Customer has submitted a request while the Manager account is active. |
| 85 | [TC-12-02] FE-12 — Mark one notification as read | Feature 12 | The selected alert is marked read. | The recipient has an unread message alert. |
| 86 | [TC-12-03] FE-12 — Clear the unread count | Feature 12 | The unread count clears and stays zero after refresh. | The recipient has at least two unread alerts. |
| 87 | [TC-12-04] FE-12 — Filter notifications by unread, type, and search | Feature 12 | Only unread notifications matching the selected category and keyword remain visible. | Recipient has unread notifications across multiple categories. |
| 88 | [TC-12-05] FE-12 — Deep-link from an unread chat alert | Feature 12 | The matching chat channel opens and the unread indicator clears. | Recipient has an unread Order Chat or Inspection Chat message. |
| 89 | [TC-12-06] FE-12 — Mark one alert read via row icon | Feature 12 | That row updates to read and the Only unread count decrements immediately. | Recipient has an unread system notification on web. |
| 90 | [TC-13-01] FE-13 — Save a valid permit | Feature 13 | The permit status chip displays Submitted by Inspector. | Inspection is Scheduled and accepted by the assigned Inspector. Permit dates cover the planned window. |
| 91 | [TC-13-02] FE-13 — Reject a permit that ends too early | Feature 13 | An error states the permit must cover the planned inspection end time and blocks saving. | Inspection is Scheduled and accepted by the assigned Inspector with a valid PDF ready. |
| 92 | [TC-13-03] FE-13 — Reschedule within the permit window | Feature 13 | The permit status chip keeps Submitted by Inspector. | Scheduled inspection has a valid permit and an available Inspector and drone. |
| 93 | [TC-13-04] FE-13 — Reschedule outside the permit window | Feature 13 | Step 1 changes to Re-upload required and Step 2 locks in Waiting status. | Scheduled inspection has a valid permit and an available Inspector and drone. |
| 94 | [TC-13-05] FE-13 — Replace an active flight permit | Feature 13 | The new permit replaces the previous file under Submitted by Inspector. | Scheduled inspection with an active permit and a replacement PDF covering the window. |
| 95 | [TC-14-01] FE-14 — Start a field session | Feature 14 | The inspection is marked In Progress and opens Step 3 Flight Operation. | Assigned Inspector has a Submitted by Inspector permit and the scheduled window is open. |
| 96 | [TC-14-02] FE-14 — Complete a field session | Feature 14 | The inspection is marked Field Completed and opens Step 5 Field Evidence. | Standard inspection with an active session and a recorded flight or log. |
| 97 | [TC-14-03] FE-14 — Abort the first field session | Feature 14 | The inspection returns to Scheduled. | The first field session is open and the Inspector has a valid abort reason. |
| 98 | [TC-14-04] FE-14 — Import an offline flight log | Feature 14 | Flight log saved appears and Continue to Post-flight & Items enables. | Open field session on Flight Operation with an offline flight log file up to 15 MB. |
| 99 | [TC-14-05] FE-14 — Save a manual flight declaration | Feature 14 | Manual declaration saved appears and Continue to Post-flight & Items enables. | Open field session on Flight Operation when live telemetry and log export are unavailable. |
| 100 | [TC-15-01] FE-15 — Upload a JPEG | Feature 15 | The photo uploads and appears in the evidence list. | Assigned Inspector is on Step 5 Field Evidence with a JPEG under 10 MB. |
| 101 | [TC-15-02] FE-15 — Reject an oversized JPEG | Feature 15 | The upload rejects the file with the 10 MB limit message. | Assigned Inspector is on Step 5 Field Evidence with an 11 MiB JPEG. |
| 102 | [TC-15-03] FE-15 — Resume an MP4 upload | Feature 15 | The upload resumes from the remaining parts and finishes cleanly. | Assigned Inspector has a supported MP4 large enough for chunked resumable upload. |
| 103 | [TC-15-04] FE-15 — Capture and crop a video frame | Feature 15 | The cropped PNG is added to the active evidence list linked to the source video. | Assigned Inspector on Step 5 Field Evidence with a playable uploaded MP4. |
| 104 | [TC-15-05] FE-15 — Delete evidence with linked findings | Feature 15 | Both the capture and its linked findings are removed from the inspection. | Active capture on Field Evidence referenced by an existing defect finding. |
| 105 | [TC-16-01] FE-16 — Detect a defect on an image | Feature 16 | An Awaiting review defect box appears on the analyzed photo. | Assigned Inspector has one unanalyzed sample photo meeting media quotas. |
| 106 | [TC-16-02] FE-16 — Confirm a pending finding | Feature 16 | The finding badge updates to Confirmed. | Assigned Inspector has an Awaiting review finding card. |
| 107 | [TC-16-03] FE-16 — Block progress with a pending finding | Feature 16 | Continue to Report is disabled and displays 1 awaiting review. | Assigned Inspector has one Awaiting review finding and meets media quotas. |
| 108 | [TC-16-04] FE-16 — Add a manual finding with photo region | Feature 16 | The manual finding saves under the capture with Confirmed status. | Assigned Inspector on Defect Findings with at least one uploaded photo. |
| 109 | [TC-16-05] FE-16 — Remove and restore a defect finding | Feature 16 | The finding moves to Removed when deleted and returns to active when restored. | Assigned Inspector has an active finding prior to report submission. |
| 110 | [TC-16-06] FE-16 — Confirm zero findings to open Report | Feature 16 | Confirmation succeeds and navigates to Step 7 Review & Submit. | Assigned Inspector with completed field work and zero active defects. |
| 111 | [TC-17-01] FE-17 — Draft a finding note | Feature 17 | The inline editor opens with the generated text in the editable Note field. | Inspector has an Awaiting review finding and the AI note drafting action is available. |
| 112 | [TC-17-02] FE-17 — Open finding references | Feature 17 | The matching case and standard references expand under that finding. | Inspector has an Awaiting review finding matching a historical case or standard. |
| 113 | [TC-17-03] FE-17 — Regenerate the AI summary | Feature 17 | The card displays the newly generated summary after regeneration. | Inspector has a report preview on Step 7 with AI Executive Summary enabled. |
| 114 | [TC-17-04] FE-17 — Batch draft notes across findings | Feature 17 | Drafted technical notes save onto each finding card with References where citations exist. | Assigned Inspector with multiple Awaiting review findings on Step 6. |
| 115 | [TC-17-05] FE-17 — View matched cases and standards on mobile | Feature 17 | The card displays Matched cases & standards alongside the executive summary. | Customer mobile account owning a published report with retrieved knowledge references. |
| 116 | [TC-18-01] FE-18 — Preview the findings report | Feature 18 | The preview displays the confirmed findings. | Assigned Inspector has completed field work and confirmed a nonempty findings list. |
| 117 | [TC-18-02] FE-18 — Keep the report step locked | Feature 18 | Step 7 stays in Waiting status and displays Report not ready. | Assigned Inspector has completed field work and has an unconfirmed findings list. |
| 118 | [TC-18-03] FE-18 — Submit the first report | Feature 18 | The inspection report is marked Submitted. | Assigned Inspector has a ready report preview and no previously submitted report. |
| 119 | [TC-18-04] FE-18 — Withdraw an unreviewed submitted report | Feature 18 | The submission is withdrawn so findings or summary can be revised. | Submitted report v1 with no Manager review decision recorded yet. |
| 120 | [TC-18-05] FE-18 — Return report and compile new version | Feature 18 | Version 1 becomes Returned with the reason visible, and resubmission creates Submitted version 2. | Independent Manager reviewing a Submitted report version 1. |
| 121 | [TC-18-06] FE-18 — Block self-review and publish independently | Feature 18 | The author sees the separation-of-duties notice without decision actions, while the second Manager publishes directly. | Report submitted by Manager A alongside an independent Manager B account. |
| 122 | [TC-19-01] FE-19 — Download the published report | Feature 19 | The official report PDF downloads for the selected report. | Customer owns an inspection with a published official report. |
| 123 | [TC-19-02] FE-19 — Request clarification | Feature 19 | The workspace confirms the clarification submission and returns the report for revision. | Customer owns a published report awaiting acceptance. |
| 124 | [TC-19-03] FE-19 — Accept the published report | Feature 19 | The report is marked Accepted and advances to Service Payment. | Customer owns an unaccepted published report with no unresolved clarification request. |
| 125 | [TC-19-04] FE-19 — Enforce two-clarification limit | Feature 19 | Online clarification submission is blocked with the maximum of two requests notice. | Customer owns a published report version 3 with two prior clarifications. |
| 126 | [TC-19-05] FE-19 — Submit a Customer Inspector rating | Feature 19 | The rating saves and displays the score with Edit rating. | Customer owns an eligible published inspection within the rating window. |
| 127 | [TC-19-06] FE-19 — Submit a Manager performance rating | Feature 19 | The Manager rating saves on the performance card. | Manager account reviewing a published inspection eligible for rating. |
| 128 | [TC-20-01] FE-20 — Pay with Sepay VietQR | Feature 20 | The dialog closes and the invoice updates to Paid after confirmation. | Customer has accepted the published report and the invoice is due. |
| 129 | [TC-20-02] FE-20 — Pay with VNPay | Feature 20 | The invoice is marked Paid after payment confirmation. | Customer has accepted the published report and VNPay sandbox checkout is enabled. |
| 130 | [TC-20-03] FE-20 — Show the balance after deposit | Feature 20 | Both Service invoice and Sepay checkout show 7,700,000 VND due. | Accepted report with an 11,000,000 VND fee and a confirmed deposit of 3,300,000 VND. |
| 131 | [TC-20-04] FE-20 — Reset unpaid order and confirm wire transfer | Feature 20 | The unresolved gateway order clears and the invoice marks Paid. | Unpaid accepted inspection with an active gateway payment order. |
| 132 | [TC-20-05] FE-20 — Retry after cancelled VNPay checkout | Feature 20 | A cancelled-payment warning displays and both payment methods stay active for retry. | Customer with an unpaid accepted inspection returning from cancelled VNPay checkout. |
| 133 | [TC-20-06] FE-20 — Settle Sepay VietQR on Customer mobile | Feature 20 | The QR dialog closes and mobile Settlement updates to Paid. | Customer mobile account owning a published report ready for acceptance and payment. |
| 134 | [TC-21-01] FE-21 — Set a payment deadline | Feature 21 | The due date is 15 days after acceptance. | Customer owns an unaccepted published report with a configured 15-day payment term. |
| 135 | [TC-21-02] FE-21 — Download the payment notice | Feature 21 | The downloaded PDF payment notice shows 7,700,000 VND due. | Customer owns an accepted report with 7,700,000 VND outstanding. |
| 136 | [TC-21-03] FE-21 — Download the payment receipt | Feature 21 | The PDF receipt downloads for the settled payment. | Customer owns an invoice with a verified payment. |
| 137 | [TC-21-04] FE-21 — Flag overdue invoice and open Pay now | Feature 21 | The invoice shows an Overdue chip and Pay now navigates directly to Service Payment. | Customer owns an accepted inspection past its Pay by deadline. |
| 138 | [TC-21-05] FE-21 — Download Notice and Receipt PDF on mobile | Feature 21 | Notice PDF downloads before settlement and Receipt PDF downloads after payment. | Customer mobile account with an accepted inspection invoice. |
| 139 | [TC-22-01] FE-22 — Block payout before Customer payment | Feature 22 | The step shows Waiting and the payout step stays locked until the Customer pays. | Manager has a published inspection report with an outstanding Customer payment. |
| 140 | [TC-22-02] FE-22 — Require payout bank details | Feature 22 | The missing bank details warning displays and Pay Inspector via SePay (VietQR) is disabled. | The Customer payment is confirmed and the assigned Inspector has no payout bank details on file. |
| 141 | [TC-22-03] FE-22 — Settle an Inspector payout | Feature 22 | The Inspector payout status updates to Payout settled. | Manager has an eligible payout with complete Inspector bank details and configured gateway. |
| 142 | [TC-22-04] FE-22 — Validate and save Inspector bank details | Feature 22 | Blank submission shows a required-fields error, and valid bank details save as configured. | Approved Inspector without payout bank details configured yet. |
| 143 | [TC-22-05] FE-22 — Block payout during customer refund hold | Feature 22 | The refund hold notice displays and Pay Inspector via SePay (VietQR) stays disabled. | Paid inspection with an active uncompleted or unreconciled customer refund. |
| 144 | [TC-23-01] FE-23 — Hold payout when a refund starts | Feature 23 | The refund starts and Inspector payout shows an active hold. | Manager has a paid Customer invoice, an unpaid Inspector payout, and a valid refund amount. |
| 145 | [TC-23-02] FE-23 — Reject an amount above the balance | Feature 23 | An error states the amount exceeds the remaining refundable balance and Initiate refund stays disabled. | Manager has access to an occurrence with a remaining refundable balance of 500,000 VND. |
| 146 | [TC-23-03] FE-23 — Record a completed refund | Feature 23 | The refund is marked Completed. | An initiated refund awaits transfer confirmation with an external transfer reference ready. |
| 147 | [TC-23-04] FE-23 — Cancel an untransferred refund and lift hold | Feature 23 | The refund updates to Cancelled and clears the Inspector payout hold. | Initiated refund before any completed external transfer. |
| 148 | [TC-23-05] FE-23 — Record post-payout refund and receivable recovery | Feature 23 | The paid payout stays unchanged and the outstanding receivable balance decreases by the recovery amount. | Manager account with a paid Inspector payout and a valid refund plus recovery reference. |
| 149 | [TC-24-01] FE-24 — Open a linked re-inspection request | Feature 24 | The request form opens with a link to the source inspection. | Owning Customer has a paid inspection with a published report, confirmed findings, and no open follow-up. |
| 150 | [TC-24-02] FE-24 — Save a resolved verdict with fresh evidence | Feature 24 | The verdict is saved as Resolved. | Inspector has a completed re-inspection session and an eligible fresh photo for the target defect. |
| 151 | [TC-24-03] FE-24 — Require fresh evidence for Resolved | Feature 24 | The form warns that fresh re-inspection evidence is required and leaves the verdict unsaved. | Inspector is verifying a target defect in a re-inspection. |
| 152 | [TC-24-04] FE-24 — Save Unresolved verdict with field notes | Feature 24 | Saving without capture or notes is blocked, while saving with notes unlocks Proceed to Verification Report. | Inspector on Defect Verification with a field-completed re-inspection. |
| 153 | [TC-24-05] FE-24 — Block duplicate follow-up and expired verdicts | Feature 24 | Duplicate follow-up requests are blocked, and expired verdicts show the expiry banner and block publication. | Source paid inspection with an active follow-up or a re-inspection holding an expired verdict. |
| 154 | [TC-24-06] FE-24 — Request a linked re-inspection on mobile | Feature 24 | A linked one-time re-inspection request is created and opens its request detail screen. | Customer mobile account with a paid inspection that has confirmed findings and no active follow-up. |
