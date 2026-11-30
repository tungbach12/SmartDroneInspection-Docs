# FE-21: Payment Deadlines, Invoices & Payment Document Management

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-21)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 21` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Payment Deadlines, Invoices & Payment Document Management |
| `B3` | Test requirement | Verifies acceptance-stamped payment due deadlines (default 15 days), single deduplicated overdue alerts and flag clearing on settlement without revoking report access, and role-scoped Payment Notice and Payment Receipt PDF downloads. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-21-01 | Report acceptance starts 15-day payment deadline, emits idempotent overdue alert, and clears overdue state on payment. | 1. Accept a published report as `CUSTOMER` and confirm the single 15-day payment deadline stamp.<br>2. Advance past the due date and trigger the overdue scan twice to verify alert deduplication while confirming published report access stays open.<br>3. Complete Customer payment confirmation and check overdue flags cleanly afterward. | Payment deadline sets once upon acceptance; overdue checks emit exactly one alert per recipient without duplicate timestamps or revoking report access; verified payment clears overdue state cleanly. | Accepted inspection report transitioning from unpaid to settled states with active Customer and Manager accounts. | Pending |  |  | Pending |  |  | Passed | 2026-11-27 | Trương Thái Như | Merged overdue alert and clearing-on-settlement checks (Nov 2026). |
| TC-21-02 | Customer downloads Payment Notice PDF while unpaid and Payment Receipt PDF after settlement, isolated from other tenants. | 1. Request the payment document before Customer accepts the report.<br>2. Accept the report and download `Payment Notice (PDF)` while unpaid across Web and Customer Mobile.<br>3. Settle the invoice, download `Payment Receipt (PDF)`, and test the download from another organization or unassigned Inspector account. | Unaccepted reports block download cleanly; unpaid orders return a Payment Notice PDF with breakdown and due date; paid orders return a Payment Receipt PDF with reference and timestamp; unauthorized accounts are denied access. | Published inspection report transitioning from unpaid to settled payment states. | Pending |  |  | Pending |  |  | Passed | 2026-11-19 | Trương Thái Như | Verified via payment deadline and document PDF tests (Nov 2026). |
