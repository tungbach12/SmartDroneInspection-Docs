# FE-17: AI Case & Standard Retrieval (Semantic RAG), Note Drafting & Report Summary

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-17)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 17` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | AI Case & Standard Retrieval (Semantic RAG), Note Drafting & Report Summary |
| `B3` | Test requirement | Editable AI note drafts, matching references and regeneration of the AI executive summary. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-17-01 | Draft a finding note | 1. Open the unconfirmed finding.<br>2. Select Draft note with AI. | The editable note field shows the generated draft. | Inspector has an unconfirmed finding and the note drafting action is available. | Passed | 2026-11-01 | Trần Tùng Bách | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trần Tùng Bách | Team confirmed. |
| TC-17-02 | Open finding references | 1. Open the finding.<br>2. Select References. | The matching references are displayed under that finding. | Inspector has an unconfirmed finding with a matching standard or case. | Passed | 2026-11-01 | Trần Tùng Bách | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trần Tùng Bách | Team confirmed. |
| TC-17-03 | Regenerate the AI summary | 1. Open the AI Executive Summary.<br>2. Select Regenerate. | The card displays the returned summary after regeneration. | Inspector has a report preview with an AI Executive Summary and regeneration enabled. | Passed | 2026-11-01 | Trần Tùng Bách | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Trần Tùng Bách | Team confirmed. |
