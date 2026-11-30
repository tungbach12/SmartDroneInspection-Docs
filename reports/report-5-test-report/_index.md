---
title: "Report 5 — Test Report"
weight: 10
---

# Report 5 — Test Report

This folder is the editable source for the Report 5 workbook (`Report5_Test Report.xlsx`). The workbook
template is kept unchanged under `template/`; the Markdown files are the
working source for current test cases, execution rounds, and statistics across four login roles (`ADMIN`, `MANAGER`, `CUSTOMER`, `INSPECTOR`) and twenty-four atomic features (`FE-01` to `FE-24`) spanning four main flows (`MF1` to `MF4`). Legacy maintenance tests are retired from active coverage.

See [README.md](README.md) for the editing workflow.

Current scope revision: **3.29** (2026-11-30). Report 5 lists 80 active verified cases sequentially (`TC-01-01`–`TC-24-03`, zero N/A rows) across 24 feature sheets, each tested by its owning author (`FE-01`–`FE-07` Hiếu, `FE-08`–`FE-12` Quốc, `FE-13`–`FE-18` Bách, `FE-19`–`FE-24` Như). Round 1 records 44 Passed, 0 Failed, 6 Pending, and 30 N/A. Final Release Round 3 records 80 Passed (`100.00%` execution and pass rate). See the [test statistics](02-test-statistics/test-statistics.md) for round totals.
