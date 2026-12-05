# FE-10: Three-Channel Messaging (Order Chat, Partner Chat & Inspection Chat)

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-10)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 10` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Three-Channel Messaging (Order Chat, Partner Chat & Inspection Chat) |
| `B3` | Test requirement | Verifies isolated Customer–Manager Order Chat, Manager–Partner Inspector Partner Chat, and Customer–Inspector Inspection Chat across Web and Customer Mobile, optional text with up to five verified attachments (`10 MiB` per file, `20 MiB` total), read-only Manager contact cards, unread read-state synchronization, and Administrator plus cross-channel isolation. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-10-01 | Customer and claiming Manager exchange Order Chat messages and Customer–Inspector threads coordinate separately in Inspection Chat. | 1. Sign in as Customer, open Order Chat (`Manager` tab on Web `/client/messages` or the Order Chat card inside Service Request details on Customer Mobile) with the claiming Manager, send text plus image, PDF, or DOCX files (up to 10 MiB each), and inspect the read-only `Service Manager` contact strip and summary field.<br>2. Open a dispatched inspection's separate Inspection Chat thread (`Inspector` tab for Customer and `Customer` tab for assigned Inspector) and send field coordination messages and attachments.<br>3. Verify Order Chat messages never leak into Inspection Chat and `ADMIN` redirects away from Web Messages with refused chat access. | Messages and attachments upload, preview, and download safely in each isolated channel; Customer sees read-only Manager contact info without Order Chat mixing into field threads; `ADMIN` and uninvolved actors receive access refusal. | Active Customer, claiming Manager, dispatched Partner Inspector, and Admin accounts. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-12 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc | Verified live (2026-12-03): isolated Web chats, attachments, Manager text strip; Admin redirect and 403 block. |
| TC-10-02 | Assigned Manager and Partner Inspector coordinate in private request-scoped Partner Chat, isolated from Customer and Admin. | 1. Sign in as the request's assigned `MANAGER` or an assigned `INSPECTOR`, open Messages (`Inspector` tab for Manager or `Manager` tab for Inspector), and select the thread.<br>2. Send text and valid attachments (up to 5 files, 10 MiB each, 20 MiB total), download an attachment, and mark messages read.<br>3. Try accessing Partner Chat threads, messages, or attachments while signed in as `CUSTOMER`, `ADMIN`, an unassigned `MANAGER`, or an unrelated `INSPECTOR`. | Partner Chat saves messages and attachments privately and updates read state, while denying `CUSTOMER`, `ADMIN`, and uninvolved accounts without leaking commercial Customer messages. | Claimed service request with assigned occurrence across `MANAGER`, `INSPECTOR`, `CUSTOMER`, and `ADMIN`. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-12 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc | Verified live (2026-12-03): private Partner Chat, 5-file upload, mark read, Need help card, 403 barriers. |
| TC-10-03 | Cross-order chat access denial and attachment size or file-type limits hold across all three channels. | 1. Attempt to read or post in Customer–Manager Order Chat, Manager–Inspector Partner Chat, or Customer–Inspector Inspection Chat from an unrelated Customer or unassigned Manager.<br>2. Upload a disallowed file extension, more than 5 files, a single file over 10 MiB, or a message bundle exceeding 20 MiB total. | Unauthorized cross-order participants are blocked cleanly with zero message disclosure; disallowed extensions and oversized file or message payloads fail validation cleanly. | Two active service requests and dispatched inspections across separate Customer and Manager accounts. | Passed | 2026-10-28 | Phùng Trung Quốc | Passed | 2026-11-12 | Trương Thái Như | Passed | 2026-11-25 | Phùng Trung Quốc | Verified live (2026-12-03): cross-order 403 or 404 blocks plus payload limits (415, 400 >5 files, 413 >10 or 20 MiB). |

## Supplemental automated verification

| Case | Date | Tester | Result | Evidence |
| --- | --- | --- | --- | --- |
| TC-10-01 | 2026-12-05 | Codex | Passed | Local checks verified Order Chat access and the Customer's Messages action while the signed contract awaits deposit payment. |
| TC-10-02 | 2026-12-05 | Codex | Passed | Local checks verified assigned Manager and Inspector messaging and denied direct thread reads by the Customer and Admin. |

On the Web, the Customer's Step 3 Messages shortcut appears in the unpaid deposit section. The Manager opens Order Chat from Messages. Step 4 dispatch links the Manager to Partner Chat for the selected Inspector.
