# FE-12: System Notifications & Alert Center

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-12)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 12` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | System Notifications & Alert Center |
| `B3` | Test requirement | Verifies asynchronous deduplicated in-app notification dispatch across domain events, idempotent read-status updates, and deduplicated new-service-request alerts to every active Manager. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-12-01 | A new Customer service request notifies every active Manager. | 1. Sign in as Customer and create a new one-time or recurring service request.<br>2. Open Notifications across active Managers and verify an inactive Manager receives no alert.<br>3. Verify duplicate delivery checks produce only one alert and click the alert link as a Manager. | Each active Manager receives exactly one new-request notice with the request summary and target link; inactive Managers receive nothing, and clicking the alert opens the request detail. | Active Customer account plus active and inactive Manager accounts. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trần Tùng Bách | Passed | 2026-11-26 | Phùng Trung Quốc | Verified live (2026-12-02): 35 Active Managers got 1 alert each, Disabled got 0; Manager Alpha opened request link cleanly. |
| TC-12-02 | Domain events publish deduplicated in-app notifications and mark notifications as read cleanly. | 1. Trigger assignment, withdrawal or decline, flight-permit, and new service request lifecycle events (including duplicate replay protection).<br>2. Open the Notifications Bell and Notifications inbox, read alerts, and mark an item read twice.<br>3. Attempt to read or mark another user's notification. | First event creates one unread notification while duplicate replay is ignored; marking read updates state idempotently; cross-user notification access fails closed. | Notification delivery enabled across Customer, Manager, and Inspector accounts. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trần Tùng Bách | Passed | 2026-11-26 | Phùng Trung Quốc | Verified live (2026-12-02): Bell/Inbox filters, Order Chat aggregation, idempotent readAt, and 404 cross-user refusal passed. |
| TC-12-03 | Full-lifecycle bilingual (Vietnamese and English) in-app notifications, critical emails, and mark-all-read synchronization. | 1. Complete commercial, online contract deposit settlement, crew dispatch (checking Customer and Inspector alerts), field session, media, report, drone expiry, and security actions across active accounts.<br>2. Open Notifications, mark individual items as read, and click Mark all as read.<br>3. Switch Web locale between Vietnamese and English and verify localized alerts across the Notifications inbox and Order, Inspection, and Partner chat tabs. | Events create deduplicated bilingual notifications without cross-role errors; critical alerts trigger email delivery; Mark all as read updates only the signed-in user; UI displays only active locale text. | Active accounts across all 4 roles with notification and mail delivery enabled. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trần Tùng Bách | Passed | 2026-11-26 | Phùng Trung Quốc | Verified live (2026-12-02): VI and EN across events, unclipped 1110px tab, Mark-all isolation; local SMTP unset. |
