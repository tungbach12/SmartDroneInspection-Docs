# FE-19: Customer Report Acceptance & Clarification Workflow

## Feature sheet summary

Values for the `Feature 19` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Customer Report Acceptance & Clarification Workflow |
| `B3` | Test requirement | Customer PDF download, manual clarification entry and limits, report acceptance, and Inspector ratings. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-19-01 | Download the published report | 1. Open Step 2 Inspection Report on the Customer workspace.<br>2. Select Download report. | The official report PDF downloads for the selected report. | Customer owns an inspection with a published official report. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trương Thái Như | Team confirmed. |
| TC-19-02 | Request clarification | 1. Open Step 2 Inspection Report and select File a dispute / Request clarification.<br>2. Type the clarification details and select Submit dispute request. | The Customer's manually entered clarification is submitted, and the report returns for revision. | Customer owns a published report awaiting acceptance. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-12-21 | Automated UI regression | Automated UI check verified manual entry and submission. |
| TC-19-03 | Accept the published report | 1. Open Step 2 Inspection Report on the Customer workspace.<br>2. Select Accept Report and then Confirm & Accept Report. | The report is marked Accepted and advances to Service Payment. | Customer owns an unaccepted published report with no unresolved clarification request. | Passed | 2026-11-02 | Trương Thái Như | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trương Thái Như | Team confirmed. |
| TC-19-04 | Enforce two-clarification limit | 1. Open the third published report version after two prior clarification requests.<br>2. Open the File a dispute dialog and inspect the dispute form. | Online clarification submission is blocked with the maximum of two requests notice. | Customer owns a published report version 3 with two prior clarifications. | Passed | 2026-11-21 | Trương Thái Như | Passed | 2026-12-03 | Phùng Trung Quốc | Passed | 2026-12-12 | Trương Thái Như | Peer verified across Web and API flows. |
| TC-19-05 | Submit a Customer Inspector rating | 1. Open Step 3 Service Payment (or mobile Settlement) on a published inspection and select Rate Inspector.<br>2. Score Overall and the listed criteria, then select Submit rating. | The rating saves and displays the score with Edit rating. | Customer owns an eligible published inspection within the rating window. | Passed | 2026-11-22 | Trương Thái Như | Passed | 2026-12-04 | Trần Tùng Bách | Passed | 2026-12-13 | Trương Thái Như | Peer verified across Web and API flows. |
| TC-19-06 | Submit a Manager performance rating | 1. Open Manager Step 1 Review Report on a published inspection and select Rate Inspector.<br>2. Score Overall and Manager criteria, then select Submit rating. | The Manager rating saves on the performance card. | Manager account reviewing a published inspection eligible for rating. | Passed | 2026-11-23 | Trương Thái Như | Passed | 2026-12-05 | Trần Hoàng Trung Hiếu | Passed | 2026-12-14 | Trương Thái Như | Peer verified across Web and API flows. |
