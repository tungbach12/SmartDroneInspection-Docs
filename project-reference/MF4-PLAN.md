# /plan MF4 — Báo cáo, thanh toán, làm lại và tái kiểm định

Ngày lập 19/12/2026 · [Đặc tả và ca nghiệm thu](MF4-SPEC.md)

Mục tiêu là truy được từng khoản thu, chi và hoàn về đúng kỳ dịch vụ, kể cả khi báo cáo bị trả nhiều lần hoặc Inspector phải bay lại. Đây là kế hoạch triển khai và kiểm thử. Các chức năng đã có cần được kiểm chứng trước khi sửa.

**Ứng dụng chỉ theo dõi và đối soát giao dịch ngân hàng.** MF4 không cung cấp ví điện tử, không giữ tiền, không quản lý số dư ví và không tự trích hoặc chuyển tiền. Manager xác nhận chuyển khoản từ tài khoản công ty sang tài khoản Inspector trong ứng dụng ngân hàng. Việc thu hồi ứng chỉ cập nhật sổ theo dõi.

## 1. Thứ tự thực hiện

| Bước | Người phụ trách | Việc cần làm | Điều kiện hoàn thành |
|---|---|---|---|
| P0 | BA, Manager, QA | Chốt chính sách ở mục 2. Tạo bộ dữ liệu gồm hợp đồng một kỳ, nhiều kỳ, ca chưa nghiệm thu, ca quá hạn và ca tái kiểm định có ba lỗi gốc. | Mỗi ca có ID, số tiền và trạng thái kỳ vọng. Tách môi trường thử nghiệm khỏi giao dịch thật. |
| P1 | Backend, frontend | Rà soát tạo, rút, trả, gửi lại, duyệt, xuất PDF, đánh giá và nghiệm thu. Hiển thị người trả, lý do, số lượt làm rõ còn lại. | T01–T04 đạt. Chỉ nghiệm thu một lần trên đúng báo cáo. |
| P2 | Backend, frontend, QA | Đối chiếu phân bổ cọc, số dư, lệnh SePay và VNPay, xác nhận thủ công, hủy lệnh, callback trễ và chứng từ. | T05–T09 đạt. Sổ thu khớp từng kỳ, không ghi nhận trùng. |
| P3 | Backend, web, mobile, QA | Giữ hạn mặc định 7 ngày và nhắc trước 3 ngày, 1 ngày, đúng hạn. Theo dõi công nợ quá hạn 1, 3, 7, 15 và 30 ngày. Cảnh báo riêng khi chưa xác nhận ứng tiền cho Inspector. | T10–T13 đạt. Chống trùng theo từng loại cảnh báo. Khi đã ứng đủ, tiếp tục nhắc nợ khách nhưng dừng cảnh báo ứng. Khi khách trả sau ứng, số phải chi thêm bằng 0. |
| P4 | Backend, frontend, QA | Kiểm tra hoàn một phần/toàn phần, tạm giữ chi, phân bổ hoàn, thu hồi công nợ, đối soát dữ liệu cũ. | T14–T17 đạt. Truy được chứng từ gốc và từng lần thu hồi. |
| P5 | Nhóm MF2, MF3, MF4 | Nối hai đường tạo tái kiểm định, phân công, bay, đối chiếu lỗi, sửa báo cáo và quyết toán. Xác định rõ đường nào tạo kỳ dịch vụ. | T18–T22 đạt. Ca gốc giữ nguyên lịch sử, không thể thu trên nhầm kỳ. |
| P6 | QA, người duyệt nghiệp vụ | Chạy hồi quy trên web và các điểm trả về mobile được hỗ trợ. So lịch sử theo vai trò, PDF, thông báo và nhật ký với dữ liệu backend. | T23–T24 đạt. Lưu bằng chứng, ghi rõ ca chưa chạy, cập nhật guideline theo quyết định đã duyệt. |

P1 và khâu chuẩn bị dữ liệu tái kiểm có thể làm song song. P3 phụ thuộc P2. P4 cần dữ liệu cả trước và sau P3. Chạy lại P1–P4 trên ca tái kiểm có hợp đồng ở P5.

### P3 — Hiển thị và thông báo hạn thanh toán (FE-21)

- P0 chuẩn bị kỳ mặc định 7 ngày, kỳ có hạn riêng, kỳ đến hạn trước 08:15, kỳ đã trả và hai kỳ của cùng một hợp đồng.
- Backend tính lịch từ hạn đã lưu của từng kỳ theo ngày lịch Việt Nam. Kiểm tra lại trạng thái trước khi gửi. Lưu riêng từng mốc theo kỳ, loại thông báo và người nhận.
- Ngay khi Customer nghiệm thu thành công, web và mobile hiển thị số tiền còn phải trả, ngày giờ đến hạn và số ngày còn lại trên màn hình thanh toán của đúng kỳ. Không cần tải lại trang hoặc mở lại ứng dụng.
- Tự cập nhật khi sang ngày mới, qua giờ đến hạn hoặc mở lại màn hình. Hiển thị số ngày quá hạn khi còn nợ. Dừng đếm khi đã trả, hết dư nợ hoặc hủy kỳ.
- QA kiểm tra liên kết tới đúng kỳ, người nhận và các mốc nhắc theo T10a–T10g. Đối chiếu số ngày và trạng thái trên cả web và mobile theo [T10h–T10k](MF4-SPEC.md#t10).
- Khi đồng bộ Report 3 §3.22, sửa mặc định 15 ngày thành 7 ngày và ghi đủ ba mốc mới. Không thay đổi các kỳ đã chốt hạn.

### P3 — Theo dõi công nợ và cảnh báo chưa ứng (FE-21, FE-22)

- **Backend** chạy lúc 08:15 giờ Việt Nam. Dùng ngày đến hạn D làm gốc. Nhắc Customer và Manager phụ trách ở D+1 và D+3. Từ D+7, tập trung xử lý nội bộ. Không gửi thêm một lượt quá hạn chung ngoài năm mốc.
- **Manager phụ trách** kiểm tra nợ ở D+7. Tại D+15, hệ thống thông báo cho cả Manager và Admin, yêu cầu Manager ghi phương án xử lý. Tại D+30, đánh dấu công nợ kéo dài và chuyển sang đối soát thủ công. Không tự phạt, trích tiền, xóa nợ hay khóa báo cáo.
- **Web Manager** hiển thị cảnh báo ứng riêng ở cả năm mốc nếu khách còn nợ và Inspector chưa được chi đủ. Phân biệt chưa tạo QR, đã tạo QR chờ xác nhận và đang bị chặn chi. Không yêu cầu chuyển lại khi chưa đối soát.
- **QA** kiểm tra lịch và người nhận theo [T10l–T10o](MF4-SPEC.md#t10), kiểm tra hai luồng dừng độc lập theo [T13e–T13h](MF4-SPEC.md#t13). Lưu bằng chứng theo từng kỳ và từng mốc.

### P3 — Ứng trước qua SePay (FE-22)

- **Web Manager** thay hẳn form ghi ứng thủ công bằng nút **Ứng trước qua SePay (VietQR)**. Hiển thị người nhận, tài khoản, số tiền thực nhận, nội dung chuyển khoản và trạng thái chờ xác nhận.
- **Backend** kiểm tra quyền, hạn thanh toán, công nợ và điều kiện chi của từng kỳ. Dùng lại mã khi mở lại QR. Chỉ ghi ứng khi webhook chi ra hợp lệ khớp giao dịch. Giữ lịch sử ứng cũ và tách riêng nghiệp vụ chi thường sau khi khách đã trả.
- **QA** dùng webhook mô phỏng để kiểm tra [T11–T13](MF4-SPEC.md#t11) với cả hai thứ tự nhận tiền khách và xác nhận chi. Đối chiếu sổ MF4, mã giao dịch và số còn phải chi. Nếu đã chuyển nhưng chưa có xác nhận, kiểm tra sao kê và webhook trước khi thao tác tiếp.

## 2. Quyết định sản phẩm còn mở

| Vấn đề | Đề xuất để kiểm thử | Tác động nếu chưa chốt |
|---|---|---|
| Inspector thiếu ảnh do lỗi tác nghiệp, cần bay bổ sung | Manager duyệt kế hoạch bay bổ sung và ghi bên chịu phí. Không tự thu thêm từ khách. | Chưa xác định có được mở phiên bay mới trên ca cũ hay phải tạo ca liên kết. |
| Khách đã sửa công trình và muốn kiểm chứng | Dùng yêu cầu dịch vụ mới có báo giá nếu thu phí. Luồng tạo nhanh chỉ hiển thị hành động tài chính khi có kỳ hợp lệ. | Không được suy ra tạo nhanh là miễn phí hoặc tự sao chép giá cũ. |
| Nguồn đã phát hành nhưng còn nợ | Hiển thị công nợ riêng. Nếu muốn chặn tái kiểm đến khi trả đủ, thống nhất cả hai đường tạo. | Kiểm tra nguồn hiện dựa trên COMPLETED. |
| Cọc đã thu rồi hủy kỳ, số dư bằng 0, hoàn cọc khi chưa thanh toán cuối | Chốt cách phân bổ lại, hoàn cọc và đóng kỳ với người phụ trách tài chính. | Không dùng API hoàn tiền của kỳ PAID để giả lập hoàn cọc riêng. |
| Khách khiếu nại sau nghiệm thu hoặc hết hai lượt | Manager tiếp nhận đối soát. Ghi quyết định sửa, hoàn hay mở yêu cầu mới và liên kết chứng từ. | Chưa coi đây là quy trình khiếu nại tự động. |
| Quy tắc cũ về cổng thu, thuế và giải ngân | Đối chiếu hợp đồng mẫu, cấu hình tài chính và phép tính backend trước khi cập nhật tài liệu. | Không áp thêm tỷ lệ từ slide vào số tiền hệ thống đã tính. |

## 3. Cách bàn giao và kiểm soát rủi ro

- Với mỗi ca T01–T24, lưu vai trò, requestId, occurrenceId, inspectionId, versionId, mã lệnh, trạng thái và số tiền trước/sau. Che thông tin tài khoản trên ảnh minh chứng.
- Kiểm thử đơn vị cho phép tính, thời hạn và chuyển trạng thái. Kiểm thử tích hợp với giao dịch đồng thời và callback giả lập. Kiểm thử đầu cuối bằng tài khoản riêng theo vai trò và cổng thử nghiệm.
- Ưu tiên xử lý lỗi thu trùng, chi trùng, lộ dữ liệu, gắn sai ca hoặc sửa báo cáo đã nghiệm thu trước lỗi hiển thị. Khi lệch tiền, dừng thao tác chi trên kỳ liên quan, đối chiếu mã ngân hàng và nhật ký trước khi thử lại.
- Chỉ đánh dấu hoàn tất khi tổng tiền khớp, các trường hợp từ chối giữ nguyên dữ liệu, quyết định còn mở có người duyệt và kết quả được ghi theo từng ca.
