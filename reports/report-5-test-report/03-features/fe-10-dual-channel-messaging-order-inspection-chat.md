# FE-10: Dual-Channel Messaging (Order Chat & Inspection Chat)

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-10)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 10` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Dual-Channel Messaging (Order Chat & Inspection Chat) |
| `B3` | Test requirement | Verifies separated Customer–Manager Order Chat, Customer–Inspector Inspection Chat, and Manager–Inspector Partner Chat across Web and Mobile, optional text with up to 5 private attachments (10 MiB each, 20 MiB total), authenticated image preview and download, and `ADMIN` plus cross-channel exclusion. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WF2-001 | Manager claims service request, exchanges Order and Inspection Chat attachments, issues quote, and dispatches occurrence. | 1. Create a service request as Customer; claim ownership as Manager and check read-only Manager contact view.<br>2. Send Order Chat and separate Inspection Chat messages with valid image, PDF, or DOCX attachments (up to 10 MiB each).<br>3. Submit oversized or unsupported files, and probe chat threads using Admin or an unassigned user.<br>4. Quote, upload signed contract, settle deposit, and dispatch the occurrence to an eligible Partner Inspector. | Owning Manager handles chat, quotes, contracts, and dispatch cleanly; attachments preview and download safely; invalid attachments fail validation; Admin and uninvolved users are blocked from reading chat. | Active Customer building, two Managers, Admin, Partner Inspector, and private document storage. | Passed | 2026-10-26 | Phùng Trung Quốc | Pending |  |  | Passed | 2026-11-26 | Phùng Trung Quốc | Verified via automated backend & Web regression suite (Nov 2026). |
| WF2-027 | Assigned Manager and Partner Inspector coordinate in private per-request Partner Chat, isolated from Customer and ADMIN. | 1. Sign in as the request's assigned `MANAGER` or an assigned `INSPECTOR`, open Messages (`Inspectors` tab for Manager or `Managers` tab for Inspector), and select the thread.<br>2. Send text and valid attachments (up to 10 MiB each, max 5 files / 20 MiB total), download an attachment, and mark messages read.<br>3. Try accessing Partner Chat threads, messages, or attachments while signed in as `CUSTOMER`, `ADMIN`, an unassigned `MANAGER`, or an unrelated `INSPECTOR`. | Partner Chat saves messages and attachments privately and updates read state, while denying `CUSTOMER`, `ADMIN`, and uninvolved accounts without leaking commercial Customer messages. | Claimed service request with assigned occurrence across Web portal accounts (`MANAGER`, `INSPECTOR`, `CUSTOMER`, `ADMIN`). | Passed | 2026-11-23 | Phùng Trung Quốc | Pending |  |  | Passed | 2026-11-26 | Phùng Trung Quốc | Verified via automated backend & Web regression suite (Nov 2026). |
| WF2-035 | Cross-order chat access denial and invalid attachment type or size rejection. | 1. Probe Customer-Manager and Manager-Inspector chat threads using an unassigned user or foreign Customer.<br>2. Upload a disallowed file extension or attachment exceeding size limits. | Unauthorized users receive 403/404 with zero message disclosure; oversized (>10 MiB per file / >20 MiB total) or unsupported attachments fail validation cleanly. | Two active service requests across different Customers and Managers. | N/A |  |  | N/A |  |  | Passed | 2026-11-27 | Phùng Trung Quốc | Verified via dual-channel chat & partner chat security suites (Nov 2026). |
