---
title: "Capstone Error-Prevention Guide"
description: "Checklist giúp nhóm tránh các lỗi phổ biến khi làm tài liệu, phát triển, kiểm thử và bảo vệ dự án SmartDroneInspection."
weight: 30
---

# Hướng dẫn tránh lỗi Capstone cho nhóm SmartDroneInspection

> [Báo cáo kiểm thử](../reports/report-5-test-report/) ghi nhận phạm vi và kết quả theo từng vòng. Đối chiếu các bước trong 24 tính năng với phiên bản thực hiện kiểm thử.

Tài liệu này chuyển các lưu ý trong *Cẩm nang tránh lỗi Capstone SE* thành checklist thực hành cho nhóm. Nguyên tắc quan trọng nhất: **tài liệu, mã nguồn, dữ liệu kiểm thử và nội dung demo phải mô tả cùng một hệ thống**. Không ghi một tính năng là đã hoàn thành nếu chưa có mã nguồn và bằng chứng kiểm thử tương ứng.

## 1. Sáu rủi ro cần ưu tiên

| Rủi ro | Dấu hiệu | Cách phòng tránh | Bằng chứng cần giữ |
|---|---|---|---|
| Tài liệu không khớp sản phẩm | SRS có chức năng nhưng demo hoặc code không có | Chốt baseline và cập nhật traceability sau mỗi sprint | Commit, test, ảnh màn hình, API contract |
| Mô hình mâu thuẫn | Actor, use case, workflow, ERD và màn hình dùng tên khác nhau | Dùng một từ điển thuật ngữ và một bộ role chính thức | Glossary, diagram source, review record |
| Thiếu luồng ngoại lệ | Chỉ mô tả happy path | Hỏi “Nếu... thì sao?” cho mọi bước quan trọng | Alternative/exception flows và test case |
| Hardcode nghiệp vụ | Giá, trạng thái, timeout hoặc role nằm rải rác trong code | Đưa cấu hình đúng chỗ và dùng enum/policy tập trung | Config, migration, policy test |
| AI bị trình bày quá khả năng | Kết quả AI được coi là kết luận cuối cùng | Công bố model/version/metric; bắt buộc người dùng xác minh | Dataset, metric, model version, review log |
| Demo thiếu chuẩn bị | Dữ liệu sai, mạng lỗi, thành viên không biết luồng | Diễn tập theo script và chuẩn bị phương án dự phòng | Demo script, seed data, video dự phòng |

## 2. Quy tắc viết và kiểm tra tài liệu

- Dùng đúng template chính thức, giữ cấu trúc, style, header/footer và đánh số trang.
- Xóa toàn bộ nội dung mẫu, placeholder, hướng dẫn trong ngoặc và bookmark lỗi trước khi nộp.
- Tên figure đặt **bên dưới** hình; tên table đặt **bên trên** bảng. Mọi figure/table quan trọng phải được nhắc đến trong phần mô tả.
- Cập nhật mục lục, số trang và cross-reference bằng Word trước khi xuất PDF.
- Dùng một ngôn ngữ nhất quán trong tài liệu tiếng Anh; chỉ giữ từ viết tắt đã được định nghĩa.
- Không mô tả planned feature như implemented feature. Ghi rõ ranh giới phiên bản và trạng thái triển khai.
- Trước khi nộp, mở Print Preview hoặc PDF và kiểm tra từng trang: không tràn bảng, không cắt hình, không có trang trắng bất thường.

## 3. Giữ mô hình hệ thống nhất quán

### Vai trò và phạm vi truy cập

1. Admin quản lý tài khoản, thông số và danh mục.
2. Manager xét hồ sơ đối tác, lập báo giá, điều phối, duyệt báo cáo và đối soát.
3. Customer quản lý công trình, yêu cầu dịch vụ, nghiệm thu và thanh toán cho đơn hàng của mình.
4. Inspector quản lý đội bay của mình và thực hiện các nhiệm vụ được giao.

Khi kiểm tra quyền, đối chiếu vai trò, chủ sở hữu, người được phân công và điều kiện nghiệp vụ ở máy chủ.

### Use case, workflow và activity diagram

- Use-case diagram trả lời **ai được làm gì**, không thay cho business workflow.
- Workflow/activity diagram trả lời **công việc diễn ra theo thứ tự nào**, ai chịu trách nhiệm và điều kiện chuyển bước là gì.
- Mỗi use case chính phải có precondition, trigger, main flow, alternative/exception flow và postcondition.
- Tên actor, trạng thái và đối tượng phải giống nhau trong SRS, UI, API và code.

### ERD và kiến trúc

- ERD trong SRS nên là mô hình khái niệm hoặc mức cao; không trộn ký hiệu tùy ý hay biến nó thành bản dump database vật lý.
- Mỗi quan hệ phải có cardinality hợp lý và phản ánh đúng workflow.
- Architecture diagram phải thể hiện đúng stack thực tế (`Java 21`, `Spring Boot 4.1`, `Spring Modulith 2.1`, `PostgreSQL 17 pgvector`, `MinIO`, `FastAPI YOLO11`, `Sepay VietQR`, `VNPay`, `Google OAuth2`, `React 19`, `Flutter`).
- Không tự thêm hệ thống hoặc tích hợp ngoài vào sơ đồ nếu workflow, code và phạm vi dự án không có. Ảnh và video `video/mp4` kiểm tra được tải lên từ SD card, máy tính hoặc thiết bị di động (`file_picker`).

## 4. Business rule và luồng ngoại lệ

Mỗi business rule (`BR-01`–`BR-55`) cần có mã định danh, nội dung rõ ràng và liên kết đến requirement, code/policy và test. Với từng main flow (`MF1`–`MF4`), nhóm phải trả lời ít nhất năm câu hỏi:

1. Nếu dữ liệu đầu vào thiếu hoặc sai thì sao?
2. Nếu người dùng không có quyền hoặc truy cập đơn hàng của khách hàng khác thì sao?
3. Nếu người dùng thao tác đồng thời hoặc gửi lại yêu cầu thì sao?
4. Nếu dịch vụ ngoài, mạng hoặc lưu trữ tạm thời lỗi thì sao?
5. Nếu người dùng từ chối, yêu cầu sửa hoặc hủy giữa luồng thì sao?

Các điều kiện chính cần kiểm tra gồm

- Manager ghi nhận hợp đồng đối tác đã ký trước khi duyệt hồ sơ Inspector.
- Manager điều phối khi đơn dịch vụ có hợp đồng đã ký và tiền cọc theo yêu cầu. Kiểm tra lịch trống cho từng đợt.
- Inspector được phân công phải đáp ứng điều kiện hành nghề và tự xác nhận giấy phép bay cho đúng drone và khung giờ. Khi kiểm tra điều kiện bắt đầu, đối chiếu cả danh sách kiểm tra trước chuyến bay.
- Inspector rà soát các đề xuất còn chờ, xác nhận kết quả kiểm tra và gửi báo cáo. Manager độc lập duyệt và công bố báo cáo. Customer có quyền tải bản PDF khi báo cáo được công bố.
- Customer nghiệm thu trước khi thanh toán số tiền còn lại qua Sepay VietQR hoặc VNPay. Kiểm tra trạng thái thanh toán trước khi chi trả cho Inspector.
- Với đợt kiểm tra lại, Inspector đánh giá từng khuyết tật ban đầu bằng bằng chứng của đợt mới.

## 5. Tránh hardcode sai chỗ

- Role, state transition và authorization policy phải có định nghĩa tập trung.
- Secret, URL dịch vụ, thời hạn token và thông số môi trường đi qua configuration/secret management.
- Giá dịch vụ, ngưỡng vận hành hoặc nội dung có thể thay đổi phải đi qua dữ liệu/config phù hợp, không rải literal trong controller.
- Enum chỉ dùng cho tập giá trị ổn định; dữ liệu nghiệp vụ thường xuyên thay đổi nên lưu trong database.
- Mọi default quan trọng phải được ghi trong tài liệu triển khai và có thể override theo môi trường.

Ghi chú: "có comment giải thích" **không** thoả điều kiện "có thể override". Một hằng số được document vẫn là hằng số hardcode cho tới khi nó đọc được từ cấu hình.

## 6. AI/YOLO: trình bày đúng và có kiểm soát

- Ghi rõ model name/version, dataset, metric, ngưỡng confidence và ngày đánh giá.
- Không dùng accuracy chung chung nếu bài toán cần precision, recall, F1 hoặc mAP.
- Mô tả false positive, false negative và các điều kiện hình ảnh model hoạt động kém.
- Lưu kết quả AI dưới dạng candidate kèm confidence và bounding box; không tự động biến candidate thành defect chính thức.
- Inspector phải là người xác minh cuối cùng. Candidate bị reject hoặc chưa review không được đưa vào report.
- Khi AI lỗi hoặc không khả dụng, hệ thống phải cho phép quy trình manual phù hợp và ghi nhận lỗi để theo dõi.

## 7. Kiểm thử và traceability

- Test case phải xuất phát từ functional requirement, business rule và exception flow; không chỉ kiểm thử UI happy path.
- Lưu kết quả chạy test thực tế. Không dùng bảng test “Pass” nếu chưa chạy hoặc không có evidence.
- Kiểm tra việc truy cập đơn hàng của khách hàng khác, quyền của Inspector chưa được phân công và tính độc lập của người duyệt báo cáo.
- Viết case idempotency/concurrency cho các target write paths; chỉ ghi kết quả khi implementation tồn tại và test thực sự chạy. Report 5 target cases remain Pending until then.
- Ghi rõ khi test MinIO/AI adapters chưa chứng minh deployed integration hoặc workflow path.
- Traceability tối thiểu nên nối: `Workflow → Use Case → Requirement → Business Rule → Test Case → Demo Step`.

## 8. UI/UX và demo data

- Mỗi màn hình phải thể hiện quyền và trạng thái được hỗ trợ ở tested release; nút bị ẩn ở UI không thay thế authorization ở backend.
- Thông báo lỗi phải nói người dùng cần làm gì tiếp theo, không chỉ hiển thị mã kỹ thuật.
- Không lộ raw object-storage URL, token, secret, stack trace hoặc dữ liệu của khách hàng khác.
- Chuẩn bị demo data nhỏ cho các workflow slices actually present and verified; không seed target behavior để trông như đã chạy.
- Demo nên dùng một bộ dữ liệu ổn định; không sửa dữ liệu trực tiếp trong database giữa phần trình bày nếu không nằm trong kịch bản.

## 9. Demo script — historical v1 example (not the current target)

The sequence below describes the retired five-role WF1–WF4/marketplace baseline. It is not a current Enterprise SaaS demo script, and it must not be presented as an end-to-end run of the reset branch. A replacement demo script may cover only the slices that exist with recorded verification evidence: **MF1-02–MF1-07** (entitlement, workforce provisioning, credential records, Drone inventory/documents, permit records) and **MF3** (evidence, findings, report publication). MF1-01, MF1-08–MF1-14, MF2 and MF4 must not appear in a demo.

1. Historical example: Admin manages an account and role.
2. Historical example: Client registers an asset and recurring schedule (WF1).
3. Historical example: Service Manager reviews a request, prepares quotation/order and assigns an Inspector; Client approves and Inspector accepts (WF2).
4. Historical example: Inspector uploads evidence, reviews AI candidates, completes checklist and edits an AI-assisted report draft; Provider Manager releases; Client responds (v1 MF3/MF4).
5. Historical example: Service Manager creates a ticket; Maintenance Engineer assesses and repairs; Client approves changes/acceptance or requests rework (WF4).
6. For any actually runnable demo, show an access-denied or controlled-failure path and identify the tested software revision.

Chuẩn bị thêm video ngắn hoặc ảnh chụp cho các tích hợp phụ thuộc mạng, nhưng phải nói rõ đó là phương án dự phòng chứ không phải live demo.

## 10. Cách trả lời hội đồng

Dùng cấu trúc ngắn: **Có/Không → Lý do → Chỗ hiện thực → Hạn chế hoặc hướng cải tiến**.

Ví dụ: “Có. Báo cáo bắt buộc peer-review để giảm sai sót chuyên môn. Rule được kiểm tra tại service khi chuyển trạng thái; Inspector có `authorId` trùng report sẽ bị từ chối. Phiên bản hiện tại chưa hỗ trợ hội đồng review nhiều người.”

Nếu chưa làm, trả lời thẳng: “Chưa có trong phiên bản hiện tại”, sau đó nêu lý do ưu tiên và hướng mở rộng. Không ứng biến rằng tính năng đã có.

## 11. Quản lý nhóm và feedback

- Mỗi góp ý cần có bốn trường: vấn đề, người phụ trách, hạn xử lý, bằng chứng hoàn tất.
- Giữ lịch sử contribution qua issue, pull request, commit và review; không gom toàn bộ công việc vào một tài khoản.
- Sau mỗi buổi review, phân loại feedback thành: lỗi bắt buộc, rủi ro cần giảm, đề xuất cải thiện.
- Không đánh dấu feedback “done” chỉ vì đã sửa tài liệu; phải kiểm tra code/test/demo bị ảnh hưởng.

## 12. Security, privacy và pháp lý

- Không commit password, JWT signing secret, API key hoặc file môi trường thật.
- Kiểm soát tải xuống evidence/report tại backend; không dựa vào URL khó đoán.
- Audit thao tác nhạy cảm nhưng không log password, access/refresh token hoặc dữ liệu bí mật.
- Nêu rõ quyền sử dụng dataset, ảnh drone, thư viện và model; lưu license/attribution cần thiết.
- Chuẩn bị chính sách retention/xóa dữ liệu phù hợp với phạm vi đồ án.

## 13. Lịch tự kiểm trước buổi review

### D-14

- Chốt scope, role, workflow và baseline tài liệu.
- Lập traceability và danh sách gap giữa tài liệu với code.
- Giao người chịu trách nhiệm cho từng gap.

### D-7

- Hoàn tất chức năng đã thực sự triển khai trong release scope và chạy các integration test tương ứng.
- Lập demo script chỉ cho các đường đi hiện có bằng chứng; không quảng bá MF1-01, MF1-08–MF1-14, MF2 hoặc MF4 như một luồng end-to-end đã chạy khi workflow còn chưa được implement.
- Đóng blocker đã xác minh và cập nhật sơ đồ/tài liệu theo trạng thái code hiện tại.

### D-3

- Đóng băng demo data và demo script.
- Review chéo Report 3, slide và câu trả lời hội đồng.
- Kiểm tra caption, TOC, số trang, link, chính tả và PDF export.

### D-1

- Diễn tập đủ thời lượng với đúng máy và môi trường sẽ dùng.
- Kiểm tra tài khoản, mạng, adapter, dữ liệu và bản backup.
- Không thêm feature lớn hoặc refactor rủi ro cao.

### Ngày bảo vệ

- Chạy smoke test trước giờ trình bày.
- Mở sẵn ứng dụng, tài liệu, log/evidence và demo data.
- Một người demo, một người theo dõi script/thời gian, các thành viên còn lại sẵn sàng trả lời phần mình phụ trách.

## 14. Câu hỏi nhóm phải tự trả lời được

- Tại sao hệ thống có đúng **bốn** vai trò này và quyền của từng role nằm ở đâu?
- Bằng cách nào ngăn truy cập chéo giữa các khách hàng, và bằng chứng nào ghi nhận Inspector tác giả đã xác minh/chỉnh sửa report draft trước khi Manager phát hành?
- Nếu YOLO đưa kết quả sai hoặc ngừng hoạt động, workflow tiếp tục ra sao?
- Requirement nào chứng minh một periodic request không bị tạo trùng?
- Khi Customer yêu cầu làm rõ báo cáo, hệ thống giới hạn số lần và kiểm soát quyền nghiệm thu thế nào?
- Dữ liệu nào được lưu ở PostgreSQL, dữ liệu nào ở MinIO, và quyền tải file được kiểm tra ra sao?
- Ảnh kiểm tra đi vào hệ thống bằng đường nào, được lưu ở đâu và ai có quyền truy cập?
- Bằng chứng nào cho thấy test đã chạy trên sản phẩm hiện tại?

## 15. Phiếu chấm rủi ro 0–2

Chấm từng mục: `0 = chưa có`, `1 = có nhưng chưa đủ bằng chứng`, `2 = hoàn chỉnh và đã kiểm tra`.

| Hạng mục | Điểm 0–2 |
|---|---:|
| Template, mục lục, caption và pagination đúng | |
| Actor/role nhất quán ở docs, code và demo | |
| MF1–MF4 có main/alternative/exception flows | |
| Use case, ERD, architecture và UI không mâu thuẫn | |
| Business rule có trace đến code và test | |
| AI có metric/version/human verification/fallback | |
| Quyền theo chủ sở hữu và nhiệm vụ đã test | |
| Demo data và script đã chạy end-to-end | |
| Test result có evidence thật | |
| Feedback và contribution có lịch sử | |
| Security/privacy/license đã rà soát | |
| Mỗi thành viên trả lời được phần phụ trách | |

Nếu bất kỳ mục bắt buộc nào có điểm `0`, chưa nên chốt bản nộp. Nếu tổng điểm dưới `20/24`, ưu tiên sửa tính nhất quán và bằng chứng trước khi bổ sung tính năng mới.
