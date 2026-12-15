# FE-17: AI Case & Standard Retrieval (Semantic RAG), Note Drafting & Report Summary

## Feature sheet summary

Values for the `Feature 17` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | AI Case & Standard Retrieval (Semantic RAG), Note Drafting & Report Summary |
| `B3` | Test requirement | AI note drafting, citation references, mobile knowledge cards, and summary regeneration. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-17-01 | Draft a finding note | 1. On Step 6 Defect Findings, locate an Awaiting review finding.<br>2. Select Draft note with AI. | The inline editor opens with the generated text in the editable Note field. | Inspector has an Awaiting review finding and the AI note drafting action is available. | Passed | 2026-11-01 | Trần Tùng Bách | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trần Tùng Bách | Team confirmed. |
| TC-17-02 | Open finding references | 1. On an Awaiting review finding in Step 6 Defect Findings, select Draft note with AI.<br>2. After drafting completes, select References. | The matching case and standard references expand under that finding. | Inspector has an Awaiting review finding matching a historical case or standard. | Passed | 2026-11-01 | Trần Tùng Bách | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trần Tùng Bách | Team confirmed. |
| TC-17-03 | Regenerate the AI summary | 1. On Step 7 Review & Submit, locate the AI Executive Summary card.<br>2. Select Regenerate. | The card displays the newly generated summary after regeneration. | Inspector has a report preview on Step 7 with AI Executive Summary enabled. | Passed | 2026-11-01 | Trần Tùng Bách | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trần Tùng Bách | Team confirmed. |
| TC-17-04 | Batch draft notes across findings | 1. On Step 6 Defect Findings with unconfirmed findings, select Draft all notes in the toolbar.<br>2. Wait for drafting to complete across the listed findings. | Drafted technical notes save onto each finding card with References where citations exist. | Assigned Inspector with multiple Awaiting review findings on Step 6. | Passed | 2026-11-20 | Trần Tùng Bách | Passed | 2026-12-02 | Trương Thái Như | Passed | 2026-12-12 | Trần Tùng Bách | Peer verified across Web and API flows. |
| TC-17-05 | View matched cases and standards on mobile | 1. Open a published inspection report on the Customer mobile app.<br>2. Inspect the AI Executive Summary card on the Report tab. | The card displays Matched cases & standards alongside the executive summary. | Customer mobile account owning a published report with retrieved knowledge references. | Passed | 2026-11-21 | Trần Tùng Bách | Passed | 2026-12-03 | Trần Hoàng Trung Hiếu | Passed | 2026-12-13 | Trần Tùng Bách | Verified on Customer mobile. |
