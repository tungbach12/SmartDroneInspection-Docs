# FE-06: Building Asset Registry & Reference Documents

## Feature sheet summary

Values for the `Feature 6` summary block (`A2:E8` in the workbook).

| Cell | Label | Value |
| --- | --- | --- |
| `B2` | Feature | Building Asset Registry & Reference Documents |
| `B3` | Test requirement | Asset registration, editing, photo galleries, reference documents, and archiving. |

## Test case execution records

| Test Case ID | Test Case Description | Test Case Procedure | Expected Results | Pre-conditions | Round 1 | Test date | Tester | Round 2 | Test date | Tester | Round 3 | Test date | Tester | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-06-01 | Create a building asset | 1. Open Assets and select New asset.<br>2. Enter required details, confirm a clear location, and select Create Asset. | The new asset appears in the Customer asset list. | Active Customer and valid asset details with a location in clear airspace. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-11 | Phùng Trung Quốc | Passed | 2026-11-24 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-06-02 | Upload a reference PDF | 1. Open the asset detail drawer and select Add photos or documents.<br>2. Pick the reference PDF, choose a Document type, and select Upload document. | The PDF appears in the asset document list. | Customer owns an active asset and has a valid reference PDF. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-11 | Phùng Trung Quốc | Passed | 2026-11-24 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-06-03 | Archive a building asset | 1. Open the asset detail drawer and select Complete & Archive Asset.<br>2. Select Confirm Archive. | The asset status changes to Retired. | Customer owns an active asset eligible for archiving. | Passed | 2026-10-27 | Trần Hoàng Trung Hiếu | Passed | 2026-11-11 | Phùng Trung Quốc | Passed | 2026-11-24 | Trần Hoàng Trung Hiếu | Team confirmed. |
| TC-06-04 | Edit an active asset details | 1. Open an active asset in Assets and select Edit asset.<br>2. Update Asset name or Structure height and select Save changes. | The updated asset information displays in the detail view. | Customer owns an active building asset. | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Phùng Trung Quốc | Passed | 2026-12-09 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-06-05 | Attach multiple photos on asset creation | 1. Open New Asset, select Choose images, and pick two photos.<br>2. Complete required fields and select Create Asset. | The uploaded photos save with a Primary marker and open in Photos & Media. | Active Customer creating a new asset with two image files. | Passed | 2026-11-16 | Trần Hoàng Trung Hiếu | Passed | 2026-11-28 | Trần Tùng Bách | Passed | 2026-12-10 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-06-06 | Exclude retired assets from new requests | 1. Open Service requests and select New service request.<br>2. Inspect the building selector inside Create inspection request. | The retired asset is excluded from selectable assets for new requests. | Customer owns one Active asset and one Retired asset. | Passed | 2026-11-17 | Trần Hoàng Trung Hiếu | Passed | 2026-11-29 | Trương Thái Như | Passed | 2026-12-11 | Trần Hoàng Trung Hiếu | Peer verified across Web and API flows. |
| TC-06-07 | Upload categorized PDF on Customer mobile | 1. Open an active asset in mobile Assets and tap Upload document.<br>2. Choose a PDF, select Document type such as Ownership certificate, and tap Confirm. | The categorized PDF appears under Documents & photos on Asset Detail. | Customer signed in on mobile with a valid reference PDF. | Passed | 2026-11-15 | Trần Hoàng Trung Hiếu | Passed | 2026-11-27 | Phùng Trung Quốc | Passed | 2026-12-09 | Trần Hoàng Trung Hiếu | Verified on Customer mobile. |
