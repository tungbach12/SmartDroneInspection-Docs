# FE-05: Financial History & Revenue/Payment Ledger

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-05)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 5` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Financial History & Revenue/Payment Ledger |
| `B3` | Test requirement | Verifies role-scoped financial history and revenue/payment ledger tables across Customer payment history, Partner Inspector earnings history, and Platform Manager revenue ledger filters without cross-tenant disclosure. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-05-01 | Role-scoped financial history ledgers, online contract deposit consolidation & access isolation. | 1. Sign in as Manager, open Financial History (`Revenue & payments`), test the **Type** filter across `All types`, `Contract deposits (30%)`, and `Remaining settlements`, and inspect both upfront contract deposits (`Sepay VietQR`, `VNPay`, or `0%` waived with `View receipt` and `Download` PDF actions) and flight settlements.<br>2. Sign in as Inspector to check Financial History, then sign in as Customer to open Payment History and test `View receipt` and `Download` on settled online deposits.<br>3. Attempt to navigate across restricted role financial views as Manager, Customer, and Inspector. | Each role sees accurate filtered financial KPIs and ledger rows across `All types`, `Contract deposits (30%)`, and `Remaining settlements` with working official PDF receipt preview and download; unauthorized cross-role routes redirect cleanly to Forbidden. | Active Manager, Inspector, and Customer accounts with settled occurrences and paid online contract deposits. | Passed | 2026-11-03 | Trần Hoàng Trung Hiếu | Passed | 2026-11-17 | Trương Thái Như | Passed | 2026-11-29 | Trần Hoàng Trung Hiếu | Verified backend and frontend suites, `Revenue & payments` toolbar filter, and PDF deposit receipts (2026-12-01). |
| TC-05-02 | Role-based financial data masking hides internal commission and payouts from Customers. | 1. Open or query occurrence finance breakdown as Manager.<br>2. Open the same occurrence as the assigned Inspector.<br>3. Open as the owning Customer and check cross-portal URLs. | Manager sees full revenue, commission, and payout breakdown; Inspector sees payout and commission breakdown with receivables and reviewer fields masked; Customer sees only the billed order fee (`Amount to pay` and deposit credits) with internal payouts hidden. | Settled inspection occurrence with calculated commission and payout. | Passed | 2026-11-03 | Trần Hoàng Trung Hiếu | Passed | 2026-11-17 | Trương Thái Như | Passed | 2026-11-29 | Trần Hoàng Trung Hiếu | Verified commission-only occurrence finance masking via unit and API integration tests (2026-12-01). |
