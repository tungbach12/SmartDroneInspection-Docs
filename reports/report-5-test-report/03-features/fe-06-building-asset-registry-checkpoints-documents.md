# FE-06: Building Asset Registry, Checkpoints & Reference Documents

Synchronized with Report 3 SRS v2.2 and Report 4 SDD v2.4; upstream of the `(FE-06)` test sheet in `Report5_Test Report.xlsx`.

## Feature sheet summary

Values for the `Feature 6` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Building Asset Registry, Checkpoints & Reference Documents |
| `B3` | Test requirement | Covers Customer building asset creation with plain-text ownership, structural specifications, and stored inspection checkpoints. It covers the asset API checkpoint lock, role-specific checkpoint visibility in the web building detail, MinIO reference documents and duplicate-file checks, the no-fly-zone creation guard, and retirement. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WF1-011 | Customer registers a building in clear or restricted airspace with checkpoints and uploads an engineering document. | 1. Sign in as `ADMIN` and confirm or manage building categories in Asset Catalog.<br>2. Sign in as `CUSTOMER`, open Assets, create a new building with valid coordinates outside any No-Fly Zone and category checkpoints.<br>3. Upload a PDF blueprint on the building detail screen and download it back, then verify Customer hides checkpoints while Manager views them read-only. | Building is created in `ACTIVE` status with seeded checkpoints; document uploads with integrity checksum and downloads identically; Customer hides checkpoints while staff sees them read-only. | Active Customer, Manager, and Admin accounts with building categories seeded. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Pending |  |  | Passed | 2026-11-26 | Phùng Trung Quốc | Verified via automated integration & regression suite (Nov 2026). |
| WF1-012 | Building registry rejects No-Fly Zone coordinates, duplicate codes within the same Customer, empty files, and duplicate checksums. | 1. In Assets, try creating a building inside a prohibited No-Fly Zone or reusing an existing building code.<br>2. Try re-uploading an identical file to the same building.<br>3. Try uploading a 0-byte file. | No-Fly Zone coordinates, duplicate building codes for the same owner, duplicate identical files, and 0-byte uploads are all rejected cleanly with clear messages. | Existing Customer building with one uploaded reference document. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Pending |  |  | Passed | 2026-11-26 | Phùng Trung Quốc | Verified via automated integration & regression suite (Nov 2026). |
| WF1-013 | Customer retires a building (`ACTIVE -> RETIRED`) and the system blocks edits or new service requests. | 1. Sign in as `CUSTOMER`, open an active building, and click Retire building.<br>2. Try editing the retired building or creating a new service request for it.<br>3. Confirm an Inspector or Manager cannot retire a Customer's building. | Building transitions to `RETIRED` while preserving past inspections and reports; subsequent edits and new requests are rejected; unauthorized roles cannot retire buildings. | Active Customer building and Customer, Manager, and Inspector accounts. | Passed | 2026-10-26 | Trần Hoàng Trung Hiếu | Pending |  |  | Passed | 2026-11-26 | Phùng Trung Quốc | Verified via automated backend & Web regression suite (Nov 2026). |

> **Checkpoint lock contract (2026-11-23):** Building checkpoints remain editable at creation and lock permanently once any inspection exists (`Customer` sees the lock notice and `Manager` retains a read-only view; verified by automated backend and Web building tests).

> **Web building detail (2026-11-26):** Verified via automated Web building tests: Customer detail hides checkpoints both before and after locking, while Manager detail displays the read-only checkpoint list. The `WF1-011` execution results above remain unchanged.
