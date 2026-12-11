# December MF4 regression

Date: 2026-12-02. This record covers the integration based on Backend `cd677a1` and Web `acc6c4a`. It does not rerun or replace the three historical acceptance rounds.

- `TC-18-02`: Web checks cover choosing a revision destination, reading the return reason, navigating to the requested step, compiling a changed summary, and preventing resubmission of a historical returned version. A live cross-role walkthrough is pending.
- `TC-20-02`: Backend automated checks verify both Sepay simulations are refused by default without touching payment state. No live payment was attempted. Local demos can opt in via `APP_PAYMENT_MOCK_ENABLED=true`; keep it off in shared or production environments.
