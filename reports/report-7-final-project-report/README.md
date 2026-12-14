# Report 7 — Final Project Report Sources

`Report7_Final Project Report.docx` is assembled automatically by `tools/export_report7.py`:

- **Chapters I–VI** and all embedded figures/diagrams are pulled directly from the standalone report folders (`report-1-project-introduction/` through `report-6-software-user-guides/`) so Report 7 never drifts out of sync with the primary sources.
- This folder holds only the Report 7-specific wrapper sections:
  - `00-record-of-changes.md` — Report 7 change history table (1 consolidated milestone row plus blank template rows).
  - `01-acknowledgement-and-acronyms.md` — Report 7 Acknowledgement and Definition and Acronyms front matter.
  - `07-submission-index.md` — Capstone Deliverable Submission Package index table.

## Defense copy

The contents cover six outline levels. The List of Tables and List of Figures precede Acknowledgement and Definition and Acronyms. The book uses one Word sequence per caption type. Tables and figures carry their own titles below the object. Each standalone report starts its own sequences.

Run `python -I tools/export_all.py` and use the printed output directory with `./tools/verify_office_reports.ps1 -OutputDirectory <directory> -SaveRefreshedWord -WordPdf`. Submit the copies in `word-refreshed` and `pdf-previews`. Word calculates page references and starts page 1 after the cover. The original package retains the university template sections.

The SRS presents the system context, use cases, role-specific navigation, business entities and functional screenshots. The SDD presents system architecture, backend, frontend and mobile packages, activities and physical database keys. Each feature groups class structure, interactions and method tables. State views are available in [supplementary design views](../report-4-software-design-document/supplementary-design-views.md).
