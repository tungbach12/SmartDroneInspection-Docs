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
| TC-12-01 | A new Customer service request notifies every active Manager. | 1. Sign in as Customer and create a new one-time or recurring service request.<br>2. Open Notifications across active Managers and verify Disabled and Suspended Managers receive no alert (with Admin accounts list displaying `SUSPENDED` accurately).<br>3. Verify duplicate delivery checks produce only one alert and click the alert link as a Manager. | Each active Manager receives exactly one new-request notice with the request summary and target link; Disabled and Suspended Managers receive nothing, and clicking the alert opens the request detail or unclaimed overview modal. | Active Customer account plus active, Disabled, and Suspended Manager accounts. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trần Tùng Bách | Passed | 2026-11-26 | Phùng Trung Quốc | Live link verified (2026-12-03); 36 active got 1, Disabled/Suspended 0; auto-open overview unit-tested. |
| TC-12-02 | Domain events publish deduplicated in-app notifications and mark notifications as read cleanly. | 1. Trigger assignment, withdrawal or decline, flight-permit, and new service request lifecycle events (including duplicate replay protection).<br>2. Open the Notifications Bell and Notifications inbox, filter by unread and category, follow aggregated chat links, and mark an alert item read twice.<br>3. Attempt to read or mark another user's notification. | First event creates one unread notification while duplicate replay is ignored; marking alert items read updates state idempotently with zero duplicate-key console errors; cross-user notification access fails closed. | Notification delivery enabled across Customer, Manager, and Inspector accounts. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trần Tùng Bách | Passed | 2026-11-26 | Phùng Trung Quốc | Verified live (2026-12-03): Bell and Inbox filters, chat links, idempotent readAt, 404 block, 0 duplicate keys. |
| TC-12-03 | Full-lifecycle bilingual (Vietnamese and English) in-app notifications, critical emails, and mark-all-read synchronization. | 1. Complete commercial, online contract deposit settlement, crew dispatch (checking Customer and Inspector alerts), field session, media, report, drone expiry, and security actions across active accounts.<br>2. Open Notifications, mark individual items as read, and click Mark all as read.<br>3. Switch Web locale in Settings between Vietnamese and English and verify localized alerts, chat timestamps, and Need help topics across the Notifications inbox and Order, Inspection, and Partner chat tabs. | Events create deduplicated bilingual notifications without cross-role errors; critical alerts trigger email delivery; Mark all as read updates only the signed-in user; UI displays only active locale text across notifications and chat timestamps. | Active accounts across all 4 roles with notification and mail delivery enabled. | Passed | 2026-10-29 | Phùng Trung Quốc | Passed | 2026-11-13 | Trần Tùng Bách | Passed | 2026-11-26 | Phùng Trung Quốc | Verified live (2026-12-03): clean VI and EN alerts, chat times, and Need help labels; local SMTP unset. |

## Supplemental automated verification

Local frontend checks for `MF2`, `FE-12`, `TC-12-02`, `Feature 12` use simulated unread messages and conversations.

| Check | Pre-condition | Procedure | Expected result | Status | Date | Tester | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Channel visibility | Each chat channel has an unread message. Each workspace is available to its role. | 1. Open Notifications in each workspace.<br>2. Review the chat entries and their destinations. | Customer sees Order and Inspection Chat, Manager sees Order and Partner Chat, Inspector sees Inspection and Partner Chat, and Admin sees system alerts. | Passed | 2026-12-05 | Codex | Automated role and link checks. |
| Account switching | An Inspector and a Customer have separate unread conversations. | 1. Review the Inspector's unread notifications.<br>2. Switch to the Customer account in the same browser.<br>3. Review the count and previews. | The count and previews include the Customer's own unread Order and Inspection conversations. | Passed | 2026-12-05 | Codex | Automated account switch with both accounts' data in memory. |
| Partner conversation link | Manager has an eligible Partner Chat conversation and Messages is open on the Customer tab. | 1. Open a notification for the Partner Chat conversation.<br>2. Open a link to an unavailable Partner Chat conversation. | The first link selects the exact Inspector conversation. The second leaves the conversation panel unselected. | Passed | 2026-12-05 | Codex | Automated navigation and exact Inspector matching. |
