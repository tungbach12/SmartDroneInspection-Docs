# FE-05: Financial History & Revenue/Payment Ledger

## Feature sheet summary

Values for the `Feature 5` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Financial History & Revenue/Payment Ledger |
| `B3` | Test requirement | Role-scoped ledger views, filtering, order reconciliation, and contract deposit receipts. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-05-01 | Filter contract deposits | 1. Open Finance & payouts on the Revenue & cashflow tab.<br>2. Choose Contract deposits (30%) in the Type filter. | The ledger shows contract deposit rows only. | Manager account with at least one contract deposit and one remaining settlement. | Passed | 2026-11-03 | Trần Hoàng Trung Hiếu | Passed | 2026-11-17 | Trương Thái Như | Passed | 2026-11-29 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-05-02 | Hide Inspector payout from Customer | 1. Sign in as the Customer and open Billing & Payments on the Transactions tab.<br>2. Select Details on the paid settlement row. | Payment details does not display an Inspector payout amount. | Customer owns a paid inspection with an Inspector payout recorded. | Passed | 2026-11-03 | Trần Hoàng Trung Hiếu | Passed | 2026-11-17 | Trương Thái Như | Passed | 2026-11-29 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-05-03 | Open a deposit receipt preview | 1. Open the contracted order in Service requests on the signed contract deposit card.<br>2. Select View receipt. | The contract deposit receipt preview opens for the selected order. | Customer has a confirmed online deposit with a receipt. | Passed | 2026-11-03 | Trần Hoàng Trung Hiếu | Passed | 2026-11-17 | Trương Thái Như | Passed | 2026-11-29 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-05-04 | Filter Payout history as an Inspector | 1. Sign in as Inspector and open Payment history.<br>2. Filter by Status and payment Method. | The Payout history table updates to display matching records only. | Inspector account with recorded assignment payout entries. | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trương Thái Như | Passed | 2026-12-09 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-05-05 | Inspect Manager Order reconciliation details | 1. Sign in as Manager and open Finance & payouts on the Order reconciliation tab.<br>2. Select Details on an order with a deposit or settlement. | Platform finance details shows contract value, deposit status, balance, and net payout figures. | Manager account with active paid or partially paid orders. | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-28 | Phùng Trung Quốc | Passed | 2026-12-10 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-05-06 | Enforce read-only Finance oversight for Admin | 1. Sign in as Admin and open Finance oversight.<br>2. Check Revenue & cashflow, Order reconciliation, and Gateway audit log. | Financial ledgers and gateway audit logs are viewable without payout settlement actions. | Admin account with existing platform financial records. | Passed | 2026-11-17 | Trần Hoàng Trung Hiếu | Passed | 2026-11-29 | Trần Tùng Bách | Passed | 2026-12-11 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-05-07 | Filter Finance History on Customer mobile | 1. Open Payment & Finance History on the Customer mobile app.<br>2. Select status or method filter chips and tap Download deposit receipt. | The filtered history displays cleanly and the deposit receipt PDF downloads. | Customer mobile account with settled deposits and flight invoices. | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trương Thái Như | Passed | 2026-12-09 | Trần Hoàng Trung Hiếu | Verified on Customer mobile. |
