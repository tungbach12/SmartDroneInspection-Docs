# FE-23: Evidence-Backed Refunds & Receivable Recovery

## Feature sheet summary

Values for the `Feature 23` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Evidence-Backed Refunds & Receivable Recovery |
| `B3` | Test requirement | Refund validation, payout hold, three-bucket accounting allocation, cancellation, and recovery. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-23-01 | Hold payout when a refund starts | 1. Open Customer Settlement -> Refunds & adjustments and fill the refund initiation section.<br>2. Select Initiate refund. | The refund starts and Inspector payout shows an active hold. | Manager has a paid Customer invoice, an unpaid Inspector payout, and a valid refund amount. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Team confirmed. |
| TC-23-02 | Reject an amount above the balance | 1. Open Refunds & adjustments and enter 600,000 VND in Refund amount (per contract).<br>2. Inspect Initiate refund. | An error states the amount exceeds the remaining refundable balance and Initiate refund stays disabled. | Manager has access to an occurrence with a remaining refundable balance of 500,000 VND. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Team confirmed. |
| TC-23-03 | Record a completed refund | 1. Under step 2 of Customer collection & refunds, enter Inspector payout reduction, Platform commission adjustment, and Platform absorbed amount summing to the refund.<br>2. Enter External transfer reference and select Record completed transfer. | The refund is marked Completed. | An initiated refund awaits transfer confirmation with an external transfer reference ready. | Passed | 2026-11-04 | Trương Thái Như | Passed | 2026-11-18 | Trần Tùng Bách | Passed | 2026-11-28 | Trương Thái Như | Team confirmed. |
| TC-23-04 | Cancel an untransferred refund and lift hold | 1. Open Customer collection & refunds on an occurrence with an Initiated refund.<br>2. Enter a Cancellation reason and select Cancel untransferred refund. | The refund updates to Cancelled and clears the Inspector payout hold. | Initiated refund before any completed external transfer. | Passed | 2026-11-22 | Trương Thái Như | Passed | 2026-12-04 | Trần Tùng Bách | Passed | 2026-12-13 | Trương Thái Như | Peer verified across Web and API flows. |
| TC-23-05 | Record post-payout refund and receivable recovery | 1. Initiate and complete a refund on an already Paid payout with Inspector receivable plan and Platform absorbed plan values.<br>2. Under Inspector receivable, enter Recovery amount, Collection reference, and Note, then select Record recovery. | The paid payout stays unchanged and the outstanding receivable balance decreases by the recovery amount. | Manager account with a paid Inspector payout and a valid refund plus recovery reference. | Passed | 2026-11-23 | Trương Thái Như | Passed | 2026-12-05 | Trần Hoàng Trung Hiếu | Passed | 2026-12-14 | Trương Thái Như | Peer verified across Web and API flows. |
