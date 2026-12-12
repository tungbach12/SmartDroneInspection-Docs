# December MF4 regression

Date: 2026-12-02. This record covers the integration based on Backend `cd677a1` and Web `acc6c4a`. It does not rerun or replace the three historical acceptance rounds.

- `TC-18-02`: Web checks cover choosing a revision destination, reading the return reason, navigating to the requested step, compiling a changed summary, and preventing resubmission of a historical returned version. A live cross-role walkthrough is pending.
- `TC-20-02`: Backend automated checks verify both Sepay simulations are refused by default without touching payment state. No live payment was attempted. Local demos can opt in via `APP_PAYMENT_MOCK_ENABLED=true`; keep it off in shared or production environments.

## Finance data and report navigation checks

These supplemental checks cover the MF4 change set. The historical acceptance round totals are unchanged.

| Feature | Check | Execution | Result |
| --- | --- | --- | --- |
| FE-05, FE-22 | An Inspector payout update sends a refresh signal to the Customer. The signal excludes the amount, method, and transfer reference. | Automated backend regression | Passed |
| FE-05 | The active Customer account cannot reuse payment history cached by another Customer account in the same tab. | Automated Web cache isolation check | Passed |
| FE-21 | An unpaid invoice with a deadline just after midnight in Vietnam appears under that local date. | Automated backend regression | Passed |
| FE-18 | A published-report notification resolves to the Report tab on Customer Mobile. | Standalone Dart route check | Passed |
| FE-18 | A Customer opens a published-report notification on an installed app and lands on the Report tab. | Mobile end-to-end | Pending |

The related backend suite passed 113 tests, and the related Web suite passed 240 tests. The Mobile route check does not exercise the installed app. Flutter suite execution requires the project SDK. Database-backed regression and live Sepay and VNPay settlements were not executed for this change set.
