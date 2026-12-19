# Đặc tả MF4 — Báo cáo và quyết toán kiểm định

SmartDroneInspection — Đặc tả yêu cầu chức năng cho web và mobile

## 1. Phạm vi và trách nhiệm

MF4 bắt đầu khi Inspector có đủ dữ liệu thực địa để lập báo cáo. Kết quả cần đạt là Customer nhận đúng báo cáo đã phát hành, từng khoản thu và chi đối chiếu được với đúng kỳ dịch vụ, mọi lần sửa hoặc tái kiểm đều truy được về nguồn. Một báo cáo đã phát hành vẫn có thể còn chờ nghiệm thu. Một kỳ đã chi đủ cho Inspector vẫn có thể còn nợ từ Customer.

**Ứng dụng chỉ theo dõi và đối soát giao dịch.** Tiền đi qua ngân hàng hoặc cổng thanh toán. Hệ thống không giữ tiền, không tạo ví, không có số dư để nạp hoặc rút và không tự chuyển tiền từ tài khoản công ty.

### 1.1. Bản đồ chức năng

| Mã | Phạm vi và kết quả | Report 3 | Nghiệm thu |
|---|---|---|---|
| FE-05 | Tra cứu sổ thu, chi, hoàn, công nợ và doanh thu theo quyền. | §3.6 | T05, T23–T24 |
| FE-18 | Lập, sửa, duyệt độc lập và phát hành đúng phiên bản báo cáo. | §3.19 | T01–T02 |
| FE-19 | Làm rõ, nghiệm thu và đánh giá Inspector. | §3.20 | T03–T04 |
| FE-20 | Thu số tiền còn lại qua SePay, VNPay hoặc xác nhận chuyển khoản. | §3.21 | T05–T09 |
| FE-21 | Chốt hạn, đếm ngày, nhắc nợ và xuất chứng từ. | §3.22 | T10a–T10o |
| FE-22 | Chi thường, ứng trước và đối soát khoản đã ứng. | §3.23 | T11–T13h |
| FE-23 | Hoàn tiền, phân bổ chi phí và thu hồi khoản phải thu. | §3.24 | T14–T17 |
| FE-24 | Tạo ca tái kiểm và xác minh từng lỗi gốc. | §3.25 | T18–T22 |

### 1.2. Vai trò và giới hạn quyền

| Vai trò | Trách nhiệm | Giới hạn |
|---|---|---|
| Customer | Xem báo cáo đã phát hành của mình, yêu cầu làm rõ, nghiệm thu, thanh toán, tải chứng từ, đánh giá và yêu cầu tái kiểm. | Không xem bản nháp, tài khoản Inspector, hoa hồng, mã chi hoặc ghi chú xử lý nợ. |
| Inspector | Trên ca được giao, chuẩn bị báo cáo, sửa theo yêu cầu, xác minh lỗi tái kiểm, xem thu nhập và khoản phải hoàn trả của mình. | Không duyệt báo cáo, nghiệm thu thay khách hoặc xác nhận thu, chi, hoàn. |
| Manager | Duyệt độc lập trong phạm vi được phép. Manager phụ trách đơn theo dõi công nợ, đối soát thu, chi, ứng, hoàn và xử lý ngoại lệ. | Không tự duyệt, không nghiệm thu thay Customer. Quyền đọc lịch sử không cấp quyền thao tác trên mọi đơn. |
| Admin | Cấu hình điều khoản tài chính, cổng thanh toán, tiêu chí đánh giá. Giám sát sổ và nhật ký, đọc lịch sử xử lý công nợ. | Không thay Manager duyệt chuyên môn, tạo ca tái kiểm, ghi phương án hoặc chi ứng. |
| Ngân hàng và cổng | Thực hiện giao dịch, cung cấp xác nhận và mã tham chiếu. | Chỉ xác nhận hợp lệ, khớp với lệnh đang chờ mới được cập nhật sổ. |

Backend kiểm tra quyền, quan hệ sở hữu và sự liên kết giữa đơn, kỳ, ca và phiên bản ở mỗi lần đọc, tải tệp hoặc ghi dữ liệu. Khi từ chối, hệ thống không trả nội dung của bên khác, không thay đổi trạng thái và không tạo giao dịch.

## 2. Đơn vị quản lý và vòng đời

### 2.1. Dữ liệu liên kết

MF2 cung cấp đơn dịch vụ, hợp đồng, giá đã chốt, cọc và phân công. MF3 cung cấp ca, phiên thực địa, bằng chứng và lỗi đã xác nhận. MF4 dùng các mã dưới đây để theo dõi một kỳ xuyên suốt các bước.

| Đối tượng | Khóa và dữ liệu cần lưu | Quy tắc |
|---|---|---|
| Đơn và kỳ | requestId, occurrenceId, số thứ tự kỳ, chủ đơn, Manager, giá và phần cọc phân bổ. | Một đơn có thể có nhiều kỳ. Mỗi khoản thu cuối, chi, hoàn và cảnh báo phải truy được đúng kỳ. |
| Ca và báo cáo | inspectionId, versionId, số phiên bản, tác giả, người duyệt, thời điểm và lý do trả. | Liên kết nghiệm thu với chính phiên bản đã phát hành. Không thay bằng phiên bản mới nhất khi đọc lịch sử. |
| Nghĩa vụ thu | Số còn phải thu, thời điểm nghiệm thu, paymentDueAt, trạng thái, phương thức, mã và thời điểm xác nhận. | Mốc nợ tính từ nghiệm thu. Thời điểm hết hiệu lực QR là dữ liệu riêng. |
| Nghĩa vụ chi | Inspector, phí nền tảng, số ròng, khoản giữ, mã lệnh, số đã ứng, tham chiếu và số còn phải chi. | Trạng thái chi độc lập với trạng thái thu. Mọi lần xác nhận phải khớp số tiền còn phải chi. |
| Hoàn và thu hồi | refundId, số tiền, chứng từ, ba phần phân bổ, receivableId và từng lần thu hồi. | Giữ giao dịch gốc. Ghi sự kiện điều chỉnh có thể đối chiếu. |
| Tái kiểm | Mã ca nguồn, ca mới, lỗi gốc, verificationId, kết luận, bằng chứng mới và thời điểm xác minh. | Không sửa kết luận hoặc sổ tài chính của ca nguồn khi xử lý ca mới. |

### 2.2. Trạng thái và hiệu lực

| Đối tượng | Trạng thái | Điều kiện chuyển |
|---|---|---|
| Báo cáo | SUBMITTED, RETURNED, PUBLISHED, SUPERSEDED | Khi gửi, bản chờ duyệt. Nếu bị trả, Inspector sửa và gửi lại. Manager đủ quyền phê duyệt và phát hành. Bản bị thay thế chỉ có giá trị lịch sử. |
| Báo cáo cũ | APPROVED | Nếu dữ liệu còn bước phê duyệt riêng, phải hoàn tất phát hành trước khi Customer nghiệm thu. |
| Thu cuối kỳ | PENDING, PAYMENT_DUE, PAID | Chờ nghiệm thu, đến lúc phải thu, rồi xác nhận đã thu. Quá hạn là thuộc tính của khoản còn nợ. |
| Chi Inspector | PENDING, ELIGIBLE, PAID | Chờ, đủ điều kiện chi thường, đã chi. Ứng đủ là ngoại lệ cho phép chi trước khi thu đủ. Khoản giữ chi có ưu tiên chặn. |
| Hoàn tiền | INITIATED, COMPLETED, CANCELLED | Giữ số tiền khi khởi tạo. Hoàn tất sau chuyển khoản có chứng từ hoặc hủy khi chưa chuyển. |

**Luồng chuẩn.** Inspector tổng hợp bằng chứng và gửi báo cáo. Manager kiểm tra, trả sửa nếu cần và phát hành. Customer đọc, yêu cầu làm rõ hoặc nghiệm thu. Hệ thống chốt số phải thu và hạn. Sau xác nhận thu, Manager chi cho Inspector nếu còn nghĩa vụ. Các bên xem chứng từ theo quyền.

**Các nhánh ngoại lệ.** Nếu Customer trả muộn, hệ thống nhắc nợ và có thể cho ứng đủ. Nếu phải hoàn tiền, hệ thống giữ khoản chưa chi hoặc ghi khoản cần thu hồi sau chi. Nếu cần kiểm chứng sửa chữa vật lý, tạo ca tái kiểm có liên kết nguồn.

## 3. FE-18 — Lập và phát hành báo cáo

### 3.1. Chuẩn bị và gửi

1. Inspector mở ca được giao, kiểm tra phiên thực địa, ảnh và video còn hiệu lực, hạn mức bằng chứng và danh sách lỗi đã chốt. Với ca tái kiểm, kiểm tra thêm kết quả xác minh ở mục 10.
2. Hệ thống đối chiếu thời điểm cập nhật bằng chứng và lỗi với bản đang soạn. Nếu thiếu dữ liệu, chưa xác nhận phát hiện hoặc dữ liệu nguồn đã đổi, chặn gửi và chỉ rõ bước phải cập nhật.
3. Inspector tạo báo cáo từ dữ liệu ca hoặc biên soạn phần tóm tắt. Bản xem trước phải thể hiện công trình, phạm vi, các phát hiện, vị trí, minh chứng và kiến nghị. Nội dung AI chỉ hỗ trợ biên soạn. Inspector kiểm tra nội dung và chịu trách nhiệm gửi.
4. Hệ thống lưu phiên bản, thời điểm và tác giả. Khi báo cáo chuyển sang chờ duyệt, ca chuyển sang UNDER_REVIEW. Nếu thao tác tạo đã gửi bản chờ duyệt, bấm gửi lại cùng trạng thái trả về bản hiện hữu.
5. Tác giả được rút trước khi có quyết định của người duyệt. Sau khi đã duyệt hoặc phát hành, từ chối rút. Không cấp cho Customer quyền xem bản đang soạn hoặc đã rút.

### 3.2. Thẩm định độc lập và trả sửa

Manager đủ quyền và không phải tác giả mở đúng phiên bản, đối chiếu kết luận với lỗi và bằng chứng. Không tự duyệt theo thời gian. Admin nhận thông tin giám sát cũng không có quyền duyệt chuyên môn.

| Quyết định | Dữ liệu bắt buộc | Kết quả |
|---|---|---|
| Trả phần báo cáo | Lý do và bước rà soát, gửi báo cáo. | Hiển thị người trả và nội dung cần sửa. Inspector chỉnh kết luận rồi gửi lại. |
| Trả phần phát hiện | Lý do và lỗi cần kiểm tra. | Quay lại bước xác nhận lỗi. Với ca tái kiểm, mở phần xác minh lỗi gốc. |
| Trả bằng chứng | Lý do và nội dung thiếu hoặc sai. | Quay lại bước bằng chứng hoặc xác minh tái kiểm. Nếu cần bay bổ sung, áp dụng mục 11. |
| Duyệt phát hành | Đúng phiên bản đang chờ, đủ bằng chứng và thỏa điều kiện tái kiểm. | Lưu Manager và thời điểm. Ca hoàn thành, Customer nhận đường dẫn và tải PDF chính thức trước khi trả tiền. |

Nếu hai quyết định đến đồng thời, chỉ quyết định còn hợp lệ được ghi. Người thao tác sau phải thấy trạng thái mới. Bản đã công bố và lịch sử quyết định được giữ lại khi có bản cập nhật.

### 3.3. Chống trùng thông báo nộp báo cáo

Mỗi lượt nộp hợp lệ tạo tối đa một thông báo cho mỗi người nhận đủ quyền. Loại người nộp khỏi danh sách. Một người có nhiều vai trò vẫn chỉ nhận một thông báo. Mở đúng trang duyệt hoặc trang giám sát theo vai trò.

Dùng mã phiên bản, thời điểm của lượt nộp và người nhận để nhận diện bản trùng. Khi xử lý lại hoặc ghi đồng thời, bỏ qua đúng bản đã có, giữ trạng thái đã đọc và tiếp tục gửi cho người còn thiếu. Báo cáo bị trả rồi nộp lại là lượt mới, kể cả khi hai lượt diễn ra trong cùng một giây. Đối chiếu cả khóa cũ khi phát lại sự kiện tồn đọng.

## 4. FE-19 — Nghiệm thu, làm rõ và đánh giá

### 4.1. Quyết định của Customer

Customer sở hữu ca mở phiên bản chính thức, xem PDF và chọn một trong hai hành động trước nghiệm thu. Web và mobile hiển thị số lần làm rõ đã dùng, số còn lại và tình trạng phản hồi.

| Hành động | Kiểm tra | Kết quả |
|---|---|---|
| Yêu cầu làm rõ | Bản đã phát hành còn hiệu lực, chưa nghiệm thu, có lý do và chưa dùng đủ hai lượt. | Ghi yêu cầu, tăng bộ đếm của ca, đưa về sửa và duyệt lại. Chưa chốt hạn trả tiền. |
| Chấp nhận báo cáo | Đúng chủ, đúng phiên bản đang có hiệu lực, chưa có nghiệm thu. | Lưu người chấp nhận, phiên bản và thời điểm, cập nhật kỳ, thông báo Manager và mở phần thanh toán ngay. |
| Bản cũ hoặc yêu cầu lặp | Đã có bản thay thế, đã nghiệm thu hoặc có thao tác đồng thời. | Chặn ghi thêm. Trả trạng thái hiện tại để giao diện không tạo hóa đơn hay hạn mới. |

Hai lượt làm rõ được tính xuyên suốt các phiên bản của cùng ca. Lần trả nội bộ của Manager không tiêu hao lượt của Customer. Khi hết lượt hoặc đã nghiệm thu, hiển thị hướng liên hệ Manager và giữ lịch sử. Nghiệm thu không đồng nghĩa đã trả tiền.

### 4.2. Đánh giá Inspector

Khi ca COMPLETED có Inspector được giao, Customer chủ sở hữu và Manager có quyền đánh giá độc lập. Mỗi bên ghi tối đa một đánh giá trên ca, chấm tổng thể và các tiêu chí tương ứng do Admin cấu hình từ 1 đến 5 điểm. Cho phép sửa trong 7 ngày kể từ lúc tạo. Thời gian sửa không gia hạn sau mỗi lần thay đổi.

Hệ thống thông báo cho các bên liên quan, cập nhật điểm tổng hợp trong chi tiết ca và khi chọn đối tác. Customer không đọc được nhận xét riêng của Customer khác. Không dùng đánh giá để thay đổi số phải thu hoặc số đã chi.

## 5. FE-05 — Sổ giao dịch và công nợ

### 5.1. Tra cứu và đối chiếu

Từ lịch sử giao dịch, người dùng lọc theo khoảng ngày, trạng thái, phương thức và mã đơn, mở từng kỳ để xem khoản gốc và các điều chỉnh theo thứ tự thời gian. Mỗi dòng thể hiện loại nghiệp vụ, mã kỳ, thời điểm, số tiền VND, trạng thái và mã tham chiếu được phép xem. Khi không có kết quả, giữ bộ lọc và cho phép xóa lọc. Khi lỗi tải, cho thử lại và không thay dữ liệu thiếu bằng số 0.

Customer xem cọc, thu cuối, tiền được hoàn và chứng từ của mình. Inspector xem số ròng, khoản giữ, đã nhận và phải hoàn trả của mình. Manager đối chiếu đơn phụ trách. Admin giám sát tổng hợp và truy ngược từ số liệu về từng giao dịch. Cùng một bộ lọc phải cho tổng tương ứng với toàn bộ kết quả, kể cả khi phân trang.

### 5.2. Quy tắc tính theo kỳ

| Chỉ tiêu | Cách xác định |
|---|---|
| Giá trị kỳ | Dùng giá đã chốt theo hợp đồng. Tính bằng VND nguyên theo dữ liệu tài chính của kỳ. Không áp lại cấu hình mới cho giao dịch cũ. |
| Cọc được trừ | Chỉ trừ cọc đã xác nhận và phân bổ cho kỳ. Tổng phân bổ không vượt cọc đã thu. Miễn cọc thì trừ 0. |
| Phải thu cuối kỳ | Giá trị kỳ trừ cọc được phân bổ. Sau khi thu đủ, dư nợ bằng 0. Nếu ngay từ đầu kết quả không dương, dừng tạo lệnh và xem mục 11. |
| Phải chi Inspector | Giá trị kỳ trừ phí nền tảng và các khoản giảm chi hợp lệ. Trừ số đã chi hoặc ứng đúng một lần để xác định phần còn phải chi. Tách khoản phải thu hồi nếu đã chi vượt quyền lợi sau điều chỉnh. |
| Dòng tiền | Tổng thu đã xác nhận gồm cọc và thu cuối. Trừ tiền đã hoàn để tính thu ròng từ khách. Theo dõi riêng chi Inspector và khoản Inspector hoàn trả. Không cộng lệnh chờ hoặc bút toán bù ứng vào dòng tiền thực. |
| Kết quả nền tảng | Tách phí nền tảng, phần giảm phí và phần nền tảng chịu khi hoàn. Không tính toàn bộ tiền khách chuyển là doanh thu phí. |

Ví dụ một kỳ giá 11.000.000 VND, đã nhận cọc 3.300.000 VND và phí nền tảng 1.650.000 VND. Customer còn trả 7.700.000 VND. Inspector được nhận 9.350.000 VND. Nếu đã ứng đủ, khi nhận tiền khách chỉ đối trừ khoản ứng trong sổ. Tổng chi ngân hàng vẫn là 9.350.000 VND.

## 6. FE-20 — Thu tiền sau nghiệm thu

### 6.1. Khởi tạo và xác nhận

Customer mở kỳ đã nghiệm thu còn dư nợ. Hiển thị giá, cọc, số phải trả, hạn, số ngày và các phương thức khả dụng. Backend kiểm tra lại chủ đơn, phiên bản, trạng thái kỳ, số tiền và lệnh đang mở trước khi cấp mã. Khi kỳ đã trả đủ, trả về biên nhận. Không cho nhập số tiền tùy ý để tất toán.

| Phương thức | Thao tác | Điều kiện ghi thu |
|---|---|---|
| SePay | Tạo VietQR đến tài khoản công ty. Hiển thị người nhận, số tiền, nội dung SDI kèm mã lệnh và thời hạn QR. Customer chuyển bằng ứng dụng ngân hàng. | Webhook xác thực, chiều tiền vào (in), đúng tài khoản nhận, mã đang chờ, số tiền và giao dịch chưa hạch toán. |
| VNPay | Tạo URL cho đúng kỳ. Mở cổng và quay lại web hoặc mobile. Đọc trạng thái mới nhất từ backend. | Kiểm tra chữ ký, mã đơn, số tiền sau quy đổi đơn vị, mã kết quả và trạng thái giao dịch qua IPN hợp lệ. |
| Chuyển khoản thủ công | Hiển thị hướng dẫn chuyển và mã đối chiếu. Khi đang chờ xác nhận, chặn mở checkout mới. | Manager phụ trách đối chiếu sao kê, xác nhận đúng kỳ, đủ tiền và tham chiếu chưa sử dụng. Lưu người xác nhận và thời điểm. |

Một lần xác nhận hợp lệ cập nhật lệnh và kỳ thành đã thu, ghi sổ, cấp biên nhận, dừng nhắc nợ và đánh giá điều kiện chi. Nếu từng ứng, xử lý theo mục 8. Trên màn hình chờ, cho phép kiểm tra lại trạng thái. Đóng cửa sổ, quay về từ cổng hoặc gửi ảnh chuyển khoản đều chưa đủ căn cứ ghi thu.

### 6.2. Đổi phương thức và xử lý lỗi

- Mở lại lệnh còn hiệu lực của cùng phương thức khi có thể. Khi hủy hoặc đổi cổng, kiểm tra lệnh chưa thanh toán và vô hiệu hóa lệnh cũ trước khi tạo mới. Hủy checkout vẫn giữ nghĩa vụ và hạn ban đầu.
- Cổng bị tắt thì ẩn hoặc vô hiệu hóa lựa chọn đó. Nếu hết phương thức trực tuyến, hiển thị hướng dẫn liên hệ Manager hoặc chuyển khoản khi được hỗ trợ.
- Xác nhận trùng trả lại kết quả đã xử lý. Nếu sai chiều, sai tiền, sai tài khoản, mã không khớp hoặc giao dịch đến muộn sau hủy, giữ nguyên nghĩa vụ và đưa giao dịch có căn cứ vào đối soát. Không chuyển tiền thừa sang kỳ khác.
- Nếu nhận hai giao dịch ngân hàng khác nhau cho cùng nghĩa vụ, chỉ tất toán một lần. Manager kiểm tra giao dịch còn lại trước khi xử lý hoàn. Khi mất kết nối sau xác nhận, tải lại dữ liệu trước khi cho phép thử tiếp.

## 7. FE-21 — Hạn thanh toán, thông báo và chứng từ

Khi Customer nghiệm thu báo cáo, hệ thống ghi hạn thanh toán của kỳ bằng thời điểm nghiệm thu cộng **7 ngày** theo mặc định. Giữ cấu hình riêng của Admin từ 1 đến 365 ngày. Thay đổi cấu hình chỉ áp dụng cho các kỳ nghiệm thu sau đó.

Gọi D là ngày của hạn đã lưu theo giờ Việt Nam (Asia/Ho_Chi_Minh). Mốc nhắc tính theo ngày lịch. Kỳ chỉ quá hạn khi đã qua thời điểm hết hạn chính xác. Không tự gia hạn đến cuối ngày.

| Mốc | Người nhận | Nội dung |
|---|---|---|
| D−3 | Customer sở hữu kỳ | Còn 3 ngày đến hạn thanh toán |
| D−1 | Customer sở hữu kỳ | Còn 1 ngày đến hạn thanh toán |
| D | Customer sở hữu kỳ | Hôm nay là hạn thanh toán |
| D+1 | Customer sở hữu kỳ và Manager phụ trách | Quá hạn 1 ngày. Nhắc khách thanh toán và báo Manager kiểm tra công nợ. |
| D+3 | Customer sở hữu kỳ và Manager phụ trách | Quá hạn 3 ngày. Nhắc lại số còn nợ và đề nghị Manager liên hệ khách. |
| D+7 | Manager phụ trách | Quá hạn 7 ngày. Kiểm tra nguyên nhân chưa thu được tiền và tình trạng liên hệ khách. |
| D+15 | Manager phụ trách và Admin đang hoạt động | Quá hạn 15 ngày. Cảnh báo Admin và yêu cầu Manager ghi phương án xử lý, người theo dõi và ngày kiểm tra tiếp theo. |
| D+30 | Manager phụ trách và Admin đang hoạt động | Quá hạn 30 ngày. Đánh dấu **Công nợ kéo dài**, chuyển sang đối soát thủ công và giữ nguyên số còn nợ. |

Thông báo nghiệm thu gửi Manager vẫn giữ nguyên. Ba mốc D−3, D−1 và D chỉ gửi cho Customer. Thông báo công nợ trong ứng dụng nêu công trình hoặc mã đơn, kỳ dịch vụ, số tiền còn phải trả bằng VND, ngày giờ hết hạn và liên kết mở đúng kỳ theo quyền. Khi quá hạn, tiêu đề ghi rõ số ngày quá hạn tại thời điểm gửi. Customer không nhận thông tin ứng tiền hoặc ghi chú xử lý nội bộ.

### 7.1. Số ngày thanh toán trên web và mobile

Ngay khi hệ thống xác nhận Customer đã nghiệm thu, phần thanh toán của báo cáo trên web và mobile phải hiển thị số tiền còn nợ, ngày giờ đến hạn và trạng thái dưới đây. Customer không cần tải lại trang, mở lại ứng dụng hoặc chờ thông báo. Dùng hạn thực tế của kỳ (`paymentDueAt`), kể cả khi Admin đã cấu hình khác 7 ngày.

| Thời điểm khi còn nợ | Nội dung hiển thị |
|---|---|
| Trước ngày D | Còn N ngày để thanh toán |
| Trong ngày D, đến đúng giờ hết hạn | Hôm nay đến hạn thanh toán |
| Đã qua giờ hết hạn trong ngày D | Đã quá hạn dưới 1 ngày |
| Từ ngày kế tiếp D | Đã quá hạn N ngày |

N là số ngày lịch chênh lệch giữa ngày hiện tại và D theo giờ Việt Nam. Ví dụ, với hạn 10:00 ngày 08/12, lúc 09:00 ngày 07/12 hiển thị “Còn 1 ngày để thanh toán”, sang ngày 09/12 hiển thị “Đã quá hạn 1 ngày”. Không hiển thị số âm hoặc “0 ngày”.

Web và mobile tự cập nhật khi qua nửa đêm, qua giờ hết hạn, quay lại màn hình hoặc nhận trạng thái thanh toán mới. Khi đã trả, thay số ngày bằng “Đã thanh toán”. Khi hủy kỳ hoặc không còn dư nợ, ẩn số ngày và cảnh báo quá hạn. Nếu chưa nhận được hạn, tải lại dữ liệu kỳ và không tự suy đoán số ngày.

### 7.2. Quy tắc gửi

- Chỉ gửi khi kỳ đang chờ thanh toán (PAYMENT_DUE) và còn số dư phải thu. Kiểm tra lại ngay trước khi gửi. Khi đã thanh toán, hủy kỳ hoặc hết số dư, bỏ các lần nhắc còn lại.
- Mỗi người nhận chỉ nhận một lần cho mỗi tổ hợp kỳ, loại thông báo và mốc, kể cả khi tác vụ chạy lại hoặc chạy đồng thời. Nhắc công nợ Customer và cảnh báo chưa ứng Inspector là hai loại độc lập. Manager có thể nhận cả hai tại cùng một mốc.
- Gửi theo năm mốc quá hạn lúc 08:15 giờ Việt Nam. D+1 là ngày lịch kế tiếp D. Nếu đã qua giờ hạn nhưng vẫn trong D, chỉ hiển thị trạng thái quá hạn. Không gửi lượt quá hạn chung hoặc nhắc hằng ngày giữa các mốc. Không gửi bù dồn nhiều mốc cũ.
- Sau D+30, giữ kỳ trong danh sách đối soát thủ công đến khi xử lý xong. Ghi lại người xử lý, thời điểm và phương án. Nhãn công nợ kéo dài không thay đổi trạng thái thanh toán. Khi khách trả đủ, kết thúc theo dõi nợ và giữ lịch sử.
- Dùng 08:15 giờ Việt Nam làm giờ nhắc thông thường. Nếu hạn đến trước hoặc đúng 08:15, lên lịch nhắc ngày D lúc 00:00 để vẫn gửi trước hạn. Nếu hạn đúng 00:00, gửi tại thời điểm đến hạn nếu còn nợ. Sau hạn chỉ gửi thông báo quá hạn.
- Với kỳ ngắn, bỏ những ngày nhắc đã qua trước khi nghiệm thu. Nếu nghiệm thu đúng ngày nhắc nhưng đã qua giờ gửi, nhắc ngay khi kỳ chuyển sang chờ thanh toán. Không gửi bù các mốc của ngày trước.
- Nhắc quá hạn không khóa báo cáo, không tự tính phạt, trích tiền, xóa nợ hoặc ngăn Customer thanh toán. Quyền ứng vẫn được xét ngay khi quá thời điểm hết hạn, không phải đợi D+1.

### 7.3. Theo dõi nợ và chứng từ

Từ D+15, Manager phụ trách ghi phương án tối đa 500 ký tự, người theo dõi tối đa 100 ký tự và ngày kiểm tra tiếp theo trong tương lai. Từ chối giá trị trống hoặc chỉ có khoảng trắng. Mỗi lần cập nhật thêm một dòng lịch sử có tác giả và thời điểm. Admin có quyền đọc. D+30 chuyển sang đối soát thủ công, vẫn cho khách trả đủ. Không sửa hoặc xóa lịch sử khi đã hết nợ.

| Tài liệu | Thời điểm và nội dung |
|---|---|
| PDF báo cáo | Từ lúc phát hành, đúng phiên bản và phạm vi quyền. Không khóa tải vì nợ. |
| Xác nhận cọc | Gắn với khoản cọc đã thu và phân bổ. Không dùng thay biên nhận thu cuối. |
| Thông báo thanh toán | Sau nghiệm thu, ghi đơn, kỳ, giá, cọc, số còn phải thu, hạn và hướng dẫn thanh toán. |
| Biên nhận | Chỉ phát hành sau xác nhận thu. Ghi đúng phương thức, số tiền, mã và thời điểm xác nhận. Khi tải lại vẫn truy đúng giao dịch. |

Các chứng từ đối soát trên không tự thay thế hóa đơn thuế. Mỗi lượt tải phải kiểm tra quyền với đối tượng gốc, kể cả khi mở từ thông báo cũ.

## 8. FE-22 — Chi trả cho Inspector

### 8.1. Chi thường

Sau khi khách trả đủ, Manager phụ trách kiểm tra Inspector được giao, thông tin ngân hàng, số ròng còn phải chi, khoản giữ và lệnh chờ. Chỉ cho chi khi kỳ hợp lệ, đủ điều kiện, còn số dương và không bị giữ. Hiển thị lý do nếu bị chặn.

- Với SePay, tạo QR chi đúng người và số tiền. Manager chuyển từ tài khoản công ty. Chỉ webhook chi hợp lệ khớp mã, chiều tiền ra, tài khoản và số tiền mới xác nhận đã chi.
- Nếu đã chuyển ngoài hệ thống, Manager chỉ được ghi nhận chi thường khi không có lệnh đang chờ hoặc giao dịch đã tất toán. Đối chiếu bằng mã chuyển khoản duy nhất, số tiền và chứng từ. Cách này không áp dụng cho ứng trước.
- Sau xác nhận, cập nhật sổ và thu nhập Inspector, báo kết quả và khóa thao tác chi trùng. Giao dịch không khớp giữ nguyên trạng thái để đối soát.

### 8.2. Ứng trước qua SePay

Chỉ Manager phụ trách yêu cầu được tạo QR ứng trước trên web. Kỳ phải có Inspector đã phân công, báo cáo đã được Customer nghiệm thu, còn nợ và đã qua thời điểm hết hạn. Tài khoản công ty phải được cấu hình cho SePay và Inspector phải có đủ thông tin ngân hàng. Chặn ứng khi kỳ bị hủy, đang giữ chi để xử lý hoàn tiền, đã chi, có lệnh chi khác không tương thích hoặc số thực nhận không dương.

### Cảnh báo riêng cho Manager khi chưa xác nhận ứng

Tại D+1, D+3, D+7, D+15 và D+30, nếu kỳ còn hiệu lực, khách vẫn quá hạn, đã phân công Inspector và còn số tiền ròng phải chi, gửi riêng cho Manager phụ trách. Cảnh báo ghi số ngày khách quá hạn, mã kỳ, Inspector, số tiền còn phải chi và liên kết đến màn hình chi của kỳ. Không gửi thông tin này cho Customer. Phân biệt ba tình huống sau theo thứ tự ưu tiên.

| Tình trạng | Nội dung và hành động |
|---|---|
| Đang giữ chi, thiếu thông tin ngân hàng hoặc có lệnh xung đột | Nêu lý do đang bị chặn và yêu cầu kiểm tra. Không mời chuyển tiền khi chưa đủ điều kiện. |
| Đã tạo QR nhưng SePay chưa xác nhận | Hiển thị **Chưa xác nhận giao dịch ứng** và mã lệnh. Yêu cầu kiểm tra sao kê, trạng thái SePay và mã giao dịch trước khi thao tác tiếp. Không kết luận Manager chưa chuyển tiền. |
| Chưa tạo QR và đủ điều kiện ứng | Hiển thị **Chưa ứng tiền cho Inspector**. Cho phép Manager mở **Ứng trước qua SePay (VietQR)**. |

Kiểm tra lại trạng thái trước khi gửi. Dừng cảnh báo ứng ngay khi SePay xác nhận ứng đủ, Inspector đã được chi đủ, khách trả đủ, kỳ bị hủy hoặc không còn số phải chi. Nếu đã ứng nhưng khách còn nợ, tiếp tục lịch nhắc công nợ. Nếu khách trả trước khi có xác nhận chi, theo dõi lệnh đang mở theo luồng chi thường. Không tự chuyển tiền hoặc tạo QR mới từ cảnh báo.

### Từ lúc mở QR đến khi đối soát

1. Manager chọn **Ứng trước qua SePay (VietQR)**. Ứng dụng tính toàn bộ số tiền Inspector thực nhận sau phí và các điều chỉnh hợp lệ, làm tròn đến đồng VND. Không cho ứng một phần hoặc nhập tay mã giao dịch và lý do để xác nhận ứng.
2. Ứng dụng hiển thị VietQR trỏ tới tài khoản Inspector, số tiền và nội dung `SDIPAY<mã lệnh>`. Tạo, đóng hoặc mở lại QR không làm phát sinh bút toán chi. Mở lại dùng cùng mã lệnh của kỳ.
3. Manager dùng ứng dụng ngân hàng của công ty quét QR, kiểm tra người nhận, giữ nguyên số tiền và nội dung, rồi xác nhận chuyển khoản **một lần**. Ngân hàng thực hiện chuyển tiền trực tiếp cho Inspector.
4. SePay gửi webhook giao dịch chi ra. Backend xác thực webhook, kiểm tra chiều chi, tài khoản nguồn công ty, mã lệnh, số tiền và điều kiện chi. Giao dịch sai hoặc chưa xác nhận không được ghi ứng. Webhook lặp không tạo bút toán thứ hai.
5. Nếu khách vẫn chưa trả, ứng dụng ghi mã tham chiếu ngân hàng, số tiền, thời điểm và Manager phụ trách vào lịch sử ứng. Inspector đã nhận đủ. Hóa đơn Customer vẫn ở `PAYMENT_DUE`, giữ nguyên số nợ và hạn thanh toán.

### Khi khách thanh toán

| Thứ tự xác nhận | Kết quả trên sổ theo dõi |
|---|---|
| SePay xác nhận ứng trước, khách trả sau | Khi khoản thu được xác nhận, chuyển hóa đơn sang `PAID`, ghi thu hồi ứng trên sổ và hiển thị còn phải chi Inspector **0 VND**. Không phát sinh giao dịch chuyển tiền mới. |
| Khách trả khi QR ứng đã mở, webhook chi về sau | Giữ cùng mã lệnh, không cho ghi thêm khoản chi thủ công. Khi webhook hợp lệ đến, ghi một khoản chi thường và không tạo khoản ứng. |
| Đã chuyển tại ngân hàng nhưng chưa thấy webhook | Kiểm tra trạng thái, sao kê và mã giao dịch. Không quét chuyển lại chỉ vì ứng dụng chưa cập nhật. |

Luồng này thay thế việc ghi ứng thủ công. Lịch sử ứng đã ghi trước đây vẫn được giữ. Chi thường sau khi khách thanh toán vẫn hỗ trợ QR hoặc ghi nhận giao dịch ngân hàng thủ công nếu không có lệnh ứng cần đối soát.

## 9. FE-23 — Hoàn tiền và thu hồi

### 9.1. Khởi tạo, hủy và hoàn tất

1. Manager phụ trách mở kỳ PAID đủ điều kiện, xem số đã thu được phép hoàn, số đã hoàn và số đang giữ cho các yêu cầu khác. Nhập lý do và số tiền dương không vượt phần còn khả dụng. Kiểm tra lại số dư khi lưu.
2. Tạo yêu cầu INITIATED và giữ chi Inspector ngay. Khoản đang giữ làm giảm số có thể yêu cầu hoàn tiếp. Nếu đang đối soát một lệnh chi đã chuyển, xác minh kết quả trước khi quyết định cách phân bổ.
3. Nếu chưa chuyển, cho phép hủy kèm lý do. Trả lại hạn mức tương ứng. Chỉ giải phóng giữ chi khi không còn yêu cầu mở, bản ghi thiếu phân bổ hay căn cứ giữ khác.
4. Sau khi chuyển tiền cho Customer tại ngân hàng, Manager ghi tham chiếu giao dịch duy nhất, số tiền thực hoàn và phân bổ. Chỉ hoàn tất khi ba phần không âm và cộng đúng số hoàn. Ghi sổ, cập nhật chứng từ và thông báo kết quả cho bên liên quan. Không cho hủy một khoản đã chuyển.

### 9.2. Phân bổ và khoản phải thu

| Phần phân bổ | Chưa chi Inspector | Đã chi hoặc ứng đủ |
|---|---|---|
| Phần Inspector chịu | Giảm số còn phải chi trong giới hạn quyền lợi. | Giữ giao dịch đã chi và tạo khoản phải thu từ Inspector tương ứng. |
| Giảm phí nền tảng | Giảm phí được hưởng trong giới hạn cho phép. | Điều chỉnh phí, không tạo nợ Inspector. |
| Nền tảng chịu | Ghi riêng chi phí nền tảng. | Giữ nguyên tiền đã chi Inspector đối với phần này. |

Ví dụ hoàn 100.000 VND gồm 60.000 VND phần Inspector, 20.000 VND giảm phí và 20.000 VND nền tảng chịu. Nếu đã chi đủ trước khi hoàn, ghi phải thu Inspector 60.000 VND. Khi xác nhận thu lại 20.000 VND, dư phải thu còn 40.000 VND.

Manager ghi từng lần thu hồi sau khi đối chiếu số tiền, ngày và mã giao dịch. Chặn số không dương, mã trùng và số vượt dư nợ kể cả khi ghi đồng thời. Khi dư bằng 0, đóng khoản phải thu. Không tự trích tiền hoặc tự trừ vào kỳ khác.

Với dữ liệu cũ đã hoàn nhưng thiếu phân bổ, đối chiếu từng giao dịch theo mã và ghi chú, bổ sung đủ ba phần đúng một lần. Không phát sinh giao dịch hoàn mới. Inspector chỉ thấy phần ảnh hưởng đến quyền lợi của mình. Customer thấy số đã hoàn và trạng thái, không xem phân bổ nội bộ.

## 10. FE-24 — Tái kiểm sau khắc phục

### 10.1. Mở ca và giữ liên kết nguồn

Điều kiện chung là ca nguồn COMPLETED, có báo cáo PUBLISHED và ít nhất một lỗi đã xác nhận. Customer phải sở hữu nguồn hoặc Manager phải có quyền quản lý. Hiển thị nợ của nguồn riêng theo mục 11. Từ chối sai quyền, nguồn không hợp lệ và yêu cầu thứ hai khi nguồn đang có tái kiểm hoạt động.

| Đường tạo | Dữ liệu và kết quả | Khi được mở tiếp |
|---|---|---|
| Tạo nhanh | Tạo ca liên kết trực tiếp và một bản ghi xác minh cho mỗi lỗi gốc đã chốt. Không sao chép giá. Chỉ mở chức năng tài chính khi có kỳ hợp lệ. | Ca nhanh đã hoàn thành hoặc bị hủy. |
| Qua MF2 | Giữ nguồn ngay từ khi tạo yêu cầu dịch vụ, trước phân công. Đi qua báo giá, hợp đồng, kỳ và phân công. Bảo toàn liên kết đến nguồn cho từng ca phát sinh. | Yêu cầu đã hủy hoặc mọi kỳ liên quan đều hủy hay đã nghiệm thu. |

Kiểm tra và giữ nguồn trong cùng giao dịch trên cả hai đường. Nếu hai yêu cầu đến cùng lúc, chỉ một yêu cầu thành công. Yêu cầu còn lại nhận thông tin ca đang mở trong phạm vi quyền. Nếu tạo thất bại, hoàn tác giữ nguồn.

### 10.2. Xác minh theo lỗi

Chỉ Inspector được giao sửa kết quả khi ca đã hoàn tất thực địa (FIELD_COMPLETED) và chưa bị khóa bởi báo cáo. Hiển thị mô tả, vị trí và bằng chứng gốc để đối chiếu. Lưu liên kết lỗi, người xác minh, kết luận, thời điểm, nhận xét và bằng chứng mới.

| Kết luận | Điều kiện chấp nhận |
|---|---|
| RESOLVED | Có bằng chứng mới của ca tái kiểm từ phiên thực địa đã hoàn tất, chụp trong khoảng thời gian hợp lệ của phiên. Từ chối ảnh gốc, ảnh ca khác hoặc ảnh ngoài phiên. |
| UNRESOLVED | Nêu lý do lỗi vẫn tồn tại và mô tả hiện trạng để người duyệt đối chiếu. |
| INCONCLUSIVE | Ghi rõ trở ngại khiến chưa thể kết luận và nội dung cần kiểm tra thêm. Không tính là đã khắc phục. |

Phải xử lý đủ các lỗi gốc. Tại lúc chuẩn bị, gửi và phát hành, kiểm tra lại thời hạn kết luận RESOLVED, mặc định 90 ngày kể từ khi xác minh. Nếu hết hạn, chỉ rõ lỗi cần xác minh lại. Khi đã gửi hoặc phát hành, khóa sửa trực tiếp. Manager trả đúng bước để Inspector xác minh lại và gửi phiên bản mới.

Báo cáo mới thể hiện từng lỗi gốc và kết quả đối chiếu. Áp dụng duyệt, làm rõ và nghiệm thu như mục 3–4. Nếu có kỳ tính phí, áp dụng mục 5–9 trên kỳ mới, giữ nguyên giao dịch và lịch sử của kỳ nguồn.

## 11. Chính sách còn cần phê duyệt

Các trường hợp sau chưa có quyết định nghiệp vụ cuối cùng. Khi gặp ngoại lệ, giữ nguyên chứng từ và chuyển Manager xem xét theo hướng trong bảng.

| Tình huống | Hướng xử lý tạm thời | Điểm cần chốt |
|---|---|---|
| Inspector thiếu ảnh do lỗi tác nghiệp, cần bay bổ sung | Manager duyệt kế hoạch bay bổ sung và ghi bên chịu phí. Không tự thu thêm từ khách. | Chưa xác định có được mở phiên bay mới trên ca cũ hay phải tạo ca liên kết. |
| Khách đã sửa công trình và muốn kiểm chứng | Dùng yêu cầu dịch vụ mới có báo giá nếu thu phí. Luồng tạo nhanh chỉ hiển thị hành động tài chính khi có kỳ hợp lệ. | Không được suy ra tạo nhanh là miễn phí hoặc tự sao chép giá cũ. |
| Nguồn đã phát hành nhưng còn nợ | Hiển thị công nợ riêng. Nếu muốn chặn tái kiểm đến khi trả đủ, thống nhất cả hai đường tạo. | Kiểm tra nguồn hiện dựa trên COMPLETED. |
| Cọc đã thu rồi hủy kỳ, số dư bằng 0, hoàn cọc khi chưa thanh toán cuối | Chốt cách phân bổ lại, hoàn cọc và đóng kỳ với người phụ trách tài chính. | Không dùng API hoàn tiền của kỳ PAID để giả lập hoàn cọc riêng. |
| Khách khiếu nại sau nghiệm thu hoặc hết hai lượt | Manager tiếp nhận đối soát. Ghi quyết định sửa, hoàn hay mở yêu cầu mới và liên kết chứng từ. | Chưa coi đây là quy trình khiếu nại tự động. |
| Quy tắc cũ về cổng thu, thuế và giải ngân | Đối chiếu hợp đồng mẫu, cấu hình tài chính và phép tính backend trước khi cập nhật tài liệu. | Không áp thêm tỷ lệ từ slide vào số tiền hệ thống đã tính. |

## 12. Tích hợp và kiểm soát dữ liệu

### 12.1. Điểm tích hợp chính

Các đường dẫn dưới đây dùng để truy vết chức năng. I đại diện cho `/api/v1/inspections/{inspectionId}`. K đại diện cho `/api/v1/contracts/requests/{requestId}/occurrences/{occurrenceId}`. Các tên cùng nhóm là các thao tác riêng.

| Nhóm | Đường dẫn và thao tác |
|---|---|
| Báo cáo | I/report/draft và I/report/draft/manual. Dưới I/report/versions/{versionId} có verify, submit, withdraw, review, publish, accept và clarification. |
| Thanh toán | I/report/payment-status, I/report/payment-document và I/report/cancel-unpaid-order. |
| Tài chính kỳ | K/finance, K/collection và K/confirm-payment. |
| Lệnh thu và chi | K/sepay/create-payment-link, K/vnpay/create-payment-url, K/sepay/create-payout-link cho chi thường hoặc ứng, K/record-payout cho chi thường. |
| Đối soát SePay | POST /api/v1/webhooks/sepay. Phân biệt thu và chi theo hướng giao dịch, mã lệnh và tài khoản. |
| Hoàn và thu hồi | K/refunds. Dưới K/refunds/{refundId} có complete, cancel và reconcile-allocation. Thu hồi qua K/receivables/{receivableId}/recover. |
| Tái kiểm | I/reinspections và I/reinspection-verifications. |

### 12.2. Điều kiện áp dụng cho mọi luồng

- Backend xác thực vai trò và quan hệ giữa đơn, kỳ, ca, phiên bản và người dùng cho mỗi thao tác. Khi bị từ chối, không tiết lộ dữ liệu của đối tượng khác. Không tin số tiền hoặc trạng thái do giao diện gửi lên.
- Ghi thay đổi trạng thái, bút toán và dấu xử lý sự kiện một cách nguyên tử. Kiểm tra lại khi có hai phiên cùng thao tác. Nếu một bước ghi thất bại, hoàn tác phần liên quan. Khi dịch vụ gửi thông báo lỗi, thử gửi lại theo khóa sự kiện, không chạy lại nghiệp vụ tài chính.
- Nhật ký lưu đối tượng, người hoặc nguồn thực hiện, thời điểm, trạng thái trước và sau, mã đối chiếu, số tiền và lý do khi có. Không ghi bí mật cổng, thông tin xác thực hoặc tài khoản đầy đủ vào thông báo và nhật ký hiển thị.
- Web và mobile đọc lại trạng thái từ backend khi mở liên kết, quay về từ cổng hoặc mở lại ứng dụng. Không cho phép thao tác trên dữ liệu lỗi thời. Nếu hành động không được hỗ trợ ở thiết bị hiện tại, nêu cách tiếp tục trên kênh được phép.

## 13. Tiêu chí nghiệm thu T01–T24

Dùng tài khoản riêng theo vai trò, thêm một Customer khác và Manager không phụ trách để thử từ chối. Mỗi ca kiểm thử dùng dữ liệu độc lập, thời gian mô phỏng theo giờ Việt Nam và cổng thử nghiệm. Các số tiền tính bằng VND.

- A có một kỳ 1.000.000, đã cọc 300.000.
- B có hai kỳ 1.000.000 và 2.000.000, phân bổ cọc 300.000 và 600.000.
- C được miễn cọc. D là kỳ quá hạn theo T13. E là ca hoàn thành có ba lỗi đã xác nhận.

### T01–T09 · Báo cáo, nghiệm thu và thu tiền

| Ca | Thao tác và kết quả mong đợi |
|---|---|
| T01 | Chặn gửi khi chưa chốt lỗi. Sau khi chốt, tạo v1, gửi và rút trước khi duyệt. Không rút sau quyết định. |
| T02 | Chặn tự duyệt, Admin duyệt và trả thiếu lý do. Manager trả về đúng bước, Inspector sửa và gửi lại. Phát hành bản mới, giữ lịch sử và PDF trước thanh toán. |
| T03 | Chủ sở hữu yêu cầu làm rõ hai lần qua các phiên bản. Chặn lần ba, sai chủ và sau nghiệm thu. Phân biệt lượt trả nội bộ. |
| T04 | Chặn bản cũ, nghiệm thu đồng thời chỉ thành công một lần. Thử đánh giá riêng Customer và Manager, điểm 1–5, biên sửa 7 ngày và quyền đọc nhận xét. |
| T05 | A còn 700.000, B còn 700.000 và 1.400.000, C còn nguyên phí. Thanh toán kỳ thứ nhất không giảm nợ kỳ thứ hai. |
| T06 | SePay đúng tài khoản, mã và số tiền chỉ ghi thu một lần. Sai tiền, sai tài khoản hoặc thông báo lặp không tạo thêm khoản thu. |
| T07 | VNPay trên web và mobile. Mở lại màn hình không tự đánh dấu Paid. Chỉ xác nhận hợp lệ mới cập nhật đúng kỳ. |
| T08 | Đổi cổng, hủy, hết hạn rồi nhận callback cũ. Ghi nhận để đối soát, không thu trùng. Thử cả hai cổng bị tắt. |
| T09 | Lệnh thủ công đang chờ chặn checkout mới. Manager đúng quyền xác nhận đúng tiền. Đối chiếu biên nhận và thời điểm xác nhận. |

**T02a.** Gửi cùng một phiên bản hai lần và phát lại sự kiện. Mỗi người nhận hợp lệ chỉ có một thông báo nộp báo cáo. Tải lại danh sách và kiểm tra số chưa đọc.

**T02b.** Trả sửa rồi nộp lại hợp lệ. Phải có thông báo cho lượt mới, liên kết đúng lần nộp và giữ lịch sử lượt trước.

## T10

Ví dụ kiểm thử dùng kỳ nghiệm thu lúc 10:00 ngày 01/12, còn phải trả 700.000 VND và không có cấu hình riêng. Hạn là 10:00 ngày 08/12, cùng múi giờ Việt Nam.

| Ca | Thao tác và kết quả mong đợi |
|---|---|
| T10a | Xác nhận hạn mặc định 7 ngày. Đổi cấu hình thành 10 ngày, kỳ cũ giữ nguyên hạn và kỳ mới dùng 10 ngày. |
| T10b | Khi chưa trả, Customer nhận đúng một thông báo lúc 08:15 mỗi ngày 05/12, 07/12 và 08/12. Không nhắc ngày 06/12. Kiểm tra số tiền, giờ hạn và liên kết trên web và mobile. |
| T10c | Thanh toán ngày 06/12. Chỉ còn thông báo ngày 05/12 trong lịch sử. Không nhắc ngày 07/12, 08/12 hoặc sau hạn. Thử lại với kỳ đã hủy hoặc dư nợ bằng 0. |
| T10d | Chạy lại và chạy đồng thời cho hai kỳ cùng đơn. Ở D−3, D−1 và D, mỗi kỳ chỉ có một thông báo mỗi mốc cho đúng chủ sở hữu. Không gửi ba mốc này cho Manager, Inspector hoặc Customer khác. |
| T10e | Đặt hạn 1 ngày, nghiệm thu lúc 10:00. Bỏ D−3, nhắc D−1 ngay sau nghiệm thu và nhắc D theo lịch. |
| T10f | Đặt hạn 07:00 ngày 08/12. Nhắc đúng hạn lúc 00:00 ngày 08/12. Lúc 08:15 cùng ngày hiển thị quá hạn dưới 1 ngày, chưa gửi D+1. |
| T10g | Với hạn 10:00, đúng 10:00 chưa quá hạn. Sau 10:00 khách vẫn xem báo cáo và thanh toán được. Nếu còn nợ, lúc 08:15 ngày 09/12 gửi D+1 cho khách và Manager phụ trách. Quét lại không gửi trùng. |
| T10h | Nghiệm thu trên web rồi thử với kỳ độc lập trên mobile. Ngay khi thành công, mỗi màn hình hiện 700.000 VND, hạn 10:00 ngày 08/12 và “Còn 7 ngày để thanh toán” mà không cần tải lại. Thử lại với hạn riêng 10 ngày. |
| T10i | Giữ màn hình mở trên cả hai nền tảng. Ngày 05/12 còn 3 ngày, ngày 07/12 còn 1 ngày. Sang 08/12 hiện “Hôm nay đến hạn thanh toán” đến đúng 10:00. Từ 10:01 hiện “Đã quá hạn dưới 1 ngày”. |
| T10j | Kiểm tra từ 00:00 ngày 09/12 và 10/12, lần lượt quá hạn 1 và 2 ngày. Thử đưa ứng dụng xuống nền rồi mở lại và đổi múi giờ thiết bị. Hai nền tảng vẫn tính theo giờ Việt Nam. |
| T10k | Thanh toán trên một nền tảng, mở lại kỳ trên nền tảng kia. Cả hai hiện “Đã thanh toán”, không còn đếm ngày hoặc cảnh báo. Thử riêng kỳ hủy, kỳ hết dư nợ và kỳ chưa tải được hạn. Không hiển thị số ngày giả định. |
| T10l | Với D là 08/12, kiểm tra lúc 08:15 các ngày 09/12, 11/12, 15/12, 23/12 và 07/01 năm sau. Nếu vẫn nợ, Customer nhận 2 nhắc nợ, Manager phụ trách nhận 5, mỗi Admin đang hoạt động nhận 2. Đếm riêng cảnh báo ứng. |
| T10m | Khách trả đủ sau D+3 hoặc ngay trước lần gửi D+7. Không gửi D+7, D+15, D+30. Thử lại với kỳ hủy và kỳ hết dư nợ. |
| T10n | D+15 lưu phương án của Manager. D+30 chuyển đối soát thủ công. D+31 không gửi lặp, không cộng phí, không tự đóng nợ. Sau khi trả đủ, kiểm tra lịch sử xử lý còn nguyên. |
| T10o | Chạy lại và chạy đồng thời trên hai kỳ cùng đơn. Không gửi trùng, sai kỳ hoặc cho Manager không phụ trách. Kiểm tra tiêu đề ghi đúng số ngày và liên kết mở đúng kỳ. |

## T11

Kiểm tra chi thường. Khi chưa quá hạn và khách chưa trả, chặn cả chi thường và ứng trước. Sau khi khách trả đúng hạn, cho phép ghi nhận chi thường đúng quyền, đúng số tiền và chỉ một lần. Chặn khi thiếu tài khoản Inspector hoặc có yêu cầu giữ chi.

## T12

Kiểm tra QR chi thường và ứng trước. Thử sai quyền, sai tài khoản nguồn, sai mã, sai số tiền, webhook không xác thực và gửi lặp. Chỉ giao dịch hợp lệ đúng kỳ được ghi nhận một lần. Kiểm tra mở lại QR giữ nguyên mã và không làm thay đổi công nợ.

## T13

Dùng kỳ đã quá hạn, phí 11.000.000 VND, cọc đã thu 3.300.000 VND, khách còn nợ 7.700.000 VND và Inspector thực nhận 9.350.000 VND.

| Ca | Kết quả cần kiểm tra |
|---|---|
| T13a | Manager phụ trách mở QR ứng 9.350.000 VND. Không có form ghi ứng thủ công. Chưa có webhook thì số đã ứng vẫn bằng 0. |
| T13b | Webhook chi đúng 9.350.000 VND ghi ứng một lần. Khách vẫn nợ 7.700.000 VND, Inspector còn được chi 0 VND. |
| T13c | Khách trả đủ 7.700.000 VND sau T13b. Tổng thu gồm cọc là 11.000.000 VND. Sổ ghi thu hồi ứng 9.350.000 VND, không có lần chi thứ hai. |
| T13d | Thử lại từ T13a trên kỳ độc lập. Khách trả trước khi webhook chi đến. Giữ mã QR ban đầu, chặn ghi chi thủ công và ghi đúng một khoản chi thường sau khi SePay xác nhận. |
| T13e | Khách còn nợ và Manager chưa tạo QR suốt 30 ngày. Manager nhận 5 cảnh báo chưa ứng, tách biệt với 5 thông báo công nợ. Chạy lại từng mốc không phát sinh bản trùng. Customer không nhìn thấy cảnh báo ứng. |
| T13f | Tạo QR sau D+1, chưa có xác nhận tại D+3. Cảnh báo yêu cầu đối soát đúng mã lệnh. Khi SePay xác nhận đủ trước D+7, chỉ còn nhắc công nợ ở các mốc tiếp theo. |
| T13g | Khách trả đủ trước D+7 khi chưa xác nhận chi. Dừng cả hai loại cảnh báo. Inspector còn phải nhận tiền được theo dõi ở luồng chi thường. Không tạo thêm lệnh. |
| T13h | Thử giữ chi, thiếu tài khoản, kỳ đã hủy và số phải chi bằng 0. Hai trường hợp đầu chỉ cảnh báo nguyên nhân chặn chi trong luồng ứng. Hai trường hợp sau không gửi cảnh báo ứng. |

### T14–T24 · Hoàn tiền, tái kiểm và hồi quy

| Ca | Thao tác và kết quả mong đợi |
|---|---|
| T14 | Khởi tạo hoàn một phần giữ chi, chặn vượt số dư. Hủy khi chưa chuyển có lý do và kiểm tra giải phóng khoản giữ. |
| T15 | Hoàn 100.000 với giảm chi 60.000, giảm hoa hồng 20.000 và nền tảng chịu 20.000. Chặn lệch tổng hoặc trùng mã. Thử hoàn hết phần còn lại. |
| T16 | Hoàn sau chi, giữ nguyên khoản đã chi. Nếu nợ Inspector 60.000, thu 20.000 còn 40.000. Chặn thu vượt khi hai thao tác đồng thời. |
| T17 | Đối soát từng bản ghi cũ thiếu phân bổ. Giữ chi tới khi xử lý đủ. Inspector không thấy phần nền tảng chịu và ghi chú nội bộ. |
| T18 | E tạo nhanh đúng chủ hoặc Manager, sinh ba bản ghi xác minh. Thử sai vai trò, nguồn chưa hoàn thành, nguồn không có lỗi và nguồn còn nợ. |
| T19 | E qua MF2, báo giá, hợp đồng, phân công, kiểm tra liên kết nguồn và kỳ mới. Tạo đồng thời với đường nhanh chỉ có một ca hoạt động. |
| T20 | Chỉ Inspector được phân công sửa sau khi hoàn tất thực địa. Thử ba kết quả Resolved, Unresolved, Inconclusive. Chặn ảnh cũ và ảnh ngoài phiên cho Resolved. |
| T21 | Thử trước và sau hạn Resolved mặc định 90 ngày khi soạn, gửi và phát hành. Chặn khi hết hạn, xác minh lại rồi gửi duyệt. Kiểm tra khóa khi đã gửi. |
| T22 | Trả sửa báo cáo tái kiểm rồi chạy lại P1–P4 trên kỳ mới. Không thay đổi kỳ gốc. Kiểm tra thời điểm được mở ca tiếp theo sau hủy hoặc nghiệm thu các kỳ. |
| T23 | So lịch sử theo đơn và giao dịch với backend. Kiểm tra quyền tải báo cáo, thông báo thanh toán và biên nhận theo từng vai trò, kể cả khách khác. |
| T24 | Đối chiếu web, mobile tại các bước hỗ trợ, thông báo và nhật ký sau quay về từ cổng, tải lại và thử lại. Không lộ tài khoản hay nhân đôi bút toán. |

**Điều kiện đạt.** Đối chiếu số dư, mã lệnh, chứng từ, người nhận và nhật ký trước và sau từng ca. Thử lỗi ghi giữa chừng, mất kết nối sau xác nhận và gửi lại. Không được có bút toán dở dang, thông báo trùng, sai người nhận hoặc lộ dữ liệu. Lưu bằng chứng đã che tài khoản, đánh dấu riêng ca chưa chạy.

## 14. Nguồn và phạm vi xác nhận

Đối chiếu [kế hoạch MF4](MF4-PLAN.md), bảng rà soát T01–T24 tại mục 13 và [Report 3](../reports/report-3-software-requirement-specification/03-functional-requirements.md) tại các mục trong bảng 1.1. Khi tài liệu cũ ghi khác, dùng mặc định 7 ngày, lịch nhắc tại mục 7 và luồng ứng qua SePay tại mục 8. Không áp dụng quy tắc nhắc quá hạn một lần cho toàn bộ Manager.

Đây là yêu cầu đích và bộ ca nghiệm thu. Mã tham chiếu cho phần nhắc nợ gồm [backend PR 249](https://github.com/tungbach12/SmartDroneInspection-Backend/pull/249) và [frontend PR 268](https://github.com/tungbach12/SmartDroneInspection-Frontend/pull/268). Bản sửa thông báo nộp báo cáo được đối chiếu ở commit backend cục bộ e8c62f91. Khi nghiệm thu cần kiểm tra cả việc chặn đường ghi ứng thủ công cũ ở backend, kể cả khi giao diện đã bỏ biểu mẫu.

Tài liệu không xác nhận phiên bản đang chạy trên máy chủ, mức hỗ trợ thực tế trên từng thiết bị hoặc kết quả giao dịch SePay thật. Ghi nhận các kết quả này riêng theo bản triển khai và bằng chứng kiểm thử.

## 15. Ngoại lệ theo từng bước

72 trường hợp dưới đây là tiêu chí xử lý và kiểm thử. Mã E dùng để tra cứu trong tài liệu. Với mỗi dòng, tạo điều kiện ở cột thứ hai, kiểm tra phản hồi và dữ liệu đã lưu, sau đó thực hiện bước khôi phục. Đối chiếu lại số lần ghi sổ và gửi thông báo sau khi thử lại.

**Nếu ngân hàng đã trừ tiền nhưng ứng dụng chưa xác nhận, không chuyển lại và không dùng nút giả lập.** Giữ mã lệnh, mã giao dịch, thời điểm và số tiền để Manager đối chiếu. Ứng dụng chỉ theo dõi giao dịch, không thể tự đảo giao dịch ngân hàng.

**Tách dữ liệu thử và thật.** Giả lập SePay cho cọc và thu cuối có thể thay đổi dữ liệu của kỳ. Giả lập thu cuối còn có thể mở điều kiện chi. Chỉ dùng trên dữ liệu thử, tắt chức năng giả lập ở backend và giao diện môi trường thật. VNPay Sandbox dùng để kiểm thử riêng. Không dùng kết quả thử làm căn cứ chi tiền thật cho Inspector.

### 15.1. Báo cáo và duyệt độc lập · FE-18 · T01–T02

| Mã | Bước và ngoại lệ | Phản hồi và dữ liệu | Xử lý tiếp |
|---|---|---|---|
| E01 | Mở ca sai phân công hoặc ca chưa đủ điều kiện thực địa | Chặn soạn và gửi. Không tạo phiên bản. | Inspector kiểm tra ca, Manager kiểm tra phân công. |
| E02 | Ảnh thiếu, hết hiệu lực, vượt hạn mức hoặc lỗi chưa chốt | Chỉ rõ mục chưa đạt. Giữ nội dung nháp hợp lệ. | Inspector bổ sung bằng chứng hoặc chốt lỗi. Nếu cần bay lại, xem mục 11. |
| E03 | AI không tạo được nội dung | Không tự gửi báo cáo trống. Cho phép soạn thủ công. | Inspector kiểm tra bản xem trước rồi gửi. |
| E04 | Ảnh hoặc lỗi đổi sau khi lập nháp | Chặn gửi bản dựa trên dữ liệu cũ. | Inspector cập nhật bản nháp và rà lại các mục đã đổi. |
| E05 | Gửi hai lần hoặc mất phản hồi khi gửi | Nếu đã chờ duyệt, trả bản đã lưu. Không nhân đôi phiên bản hoặc thông báo. | Inspector tải lại lịch sử trước khi thử lại. |
| E06 | Một người nhận thuộc nhiều vai trò hoặc sự kiện bị phát lại | Chỉ ghi một thông báo cho người đó trong lượt nộp. Không đặt lại trạng thái đã đọc. | Hệ thống chỉ gửi bù cho người còn thiếu. Lượt nộp mới sau trả sửa vẫn được báo. |
| E07 | Rút khi Manager vừa quyết định | Chỉ thao tác hợp lệ đầu tiên có hiệu lực. Nếu đã có quyết định, không cho rút. | Hai bên tải trạng thái mới. Nếu đã rút, Manager không duyệt bản đó. |
| E08 | Tác giả tự duyệt, Admin duyệt hoặc người duyệt sai quyền | Từ chối. Giữ trạng thái chờ duyệt. | Chuyển cho Manager độc lập đủ quyền. |
| E09 | Trả sửa thiếu lý do hoặc sai bước | Không lưu quyết định, không gửi thông báo trả. | Manager chọn bước phù hợp và nêu nội dung cần sửa. |
| E10 | Phát hành bản cũ hoặc thiếu xác minh tái kiểm | Không công bố, không mở nghiệm thu hay tính hạn. | Manager kiểm tra phiên bản và trả đúng bước khi cần. |

### 15.2. Làm rõ, nghiệm thu và đánh giá · FE-19 · T03–T04

| Mã | Bước và ngoại lệ | Phản hồi và dữ liệu | Xử lý tiếp |
|---|---|---|---|
| E11 | Khách khác mở liên kết hoặc khách mở bản đã bị thay thế | Từ chối truy cập trái quyền. Không cho nghiệm thu bản cũ. | Chỉ hướng chủ sở hữu đến bản đang có hiệu lực. |
| E12 | Làm rõ thiếu lý do, đã dùng hai lượt hoặc đã nghiệm thu | Không ghi thêm lượt. Không đặt lại bộ đếm khi đổi phiên bản. | Customer bổ sung lý do nếu còn lượt. Trường hợp khác liên hệ Manager. |
| E13 | Manager trả nội bộ trong khi khách đã dùng một lượt | Không trừ thêm lượt Customer. Chưa mở thanh toán. | Inspector sửa và trình duyệt lại. Khách vẫn còn một lượt. |
| E14 | Hai thiết bị đồng thời chấp nhận hoặc một bên yêu cầu làm rõ | Chỉ một quyết định thắng. Nếu làm rõ trước, không tạo hạn. Nếu chấp nhận trước, chỉ chốt hạn một lần. | Web và mobile tải cùng kết quả. Không yêu cầu khách chấp nhận lần hai. |
| E15 | Mất mạng sau khi bấm chấp nhận | Không tự dựng hạn 7 ngày từ đồng hồ máy hoặc tự mở lệnh thu. | Đọc lại phiên bản và kỳ. Nếu đã nghiệm thu, hiện ngay số tiền và hạn đã lưu. |
| E16 | Ca chưa hoàn thành, thiếu Inspector, điểm ngoài 1–5 hoặc quá hạn sửa | Từ chối thao tác không hợp lệ. Không đổi điểm tổng hợp. | Người đánh giá sửa dữ liệu nếu còn quyền. Không tạo bản mới để vượt hạn 7 ngày. |

### 15.3. Sổ giao dịch và số tiền · FE-05 · T05, T23–T24

| Mã | Bước và ngoại lệ | Phản hồi và dữ liệu | Xử lý tiếp |
|---|---|---|---|
| E17 | Kỳ không thuộc đơn hoặc người xem không có quyền | Không trả dữ liệu, cả khi truy cập bằng mã trực tiếp. | Người dùng chọn lại đơn được phép xem. |
| E18 | Không tải được lịch sử hoặc bộ lọc không khớp | Phân biệt lỗi tải và danh sách rỗng. Không hiển thị số dư 0 thay cho lỗi. | Thử tải lại hoặc bỏ lọc. Giữ nguyên sổ. |
| E19 | Cọc đang chờ, miễn cọc hoặc phân bổ lệch | Không trừ cọc chưa thu. Miễn cọc giữ nguyên phí. Chặn tạo lệnh nếu tổng phân bổ vượt tiền đã thu. | Manager đối chiếu cọc từng kỳ. Không lấy cọc kỳ khác bù vào. |
| E20 | Số phải thu ban đầu bằng 0, âm hoặc chưa xác định | Không tạo QR, không tự ghi PAID hay tự hoàn tiền. | Manager kiểm tra hợp đồng, cọc và chính sách ở mục 11. |
| E21 | Tổng sổ lệch với giao dịch ngân hàng | Dừng chi liên quan. Bảo toàn giao dịch gốc và mã tham chiếu. | Manager so sánh theo kỳ, tách lệnh chờ, hoàn và bù ứng. Ghi kết quả đối soát. |

### 15.4. Thu tiền thật và kiểm thử · FE-20 · T05–T09

| Mã | Bước và ngoại lệ | Phản hồi và dữ liệu | Xử lý tiếp |
|---|---|---|---|
| E22 | Chưa nghiệm thu, kỳ đã hủy hoặc đã thu đủ | Không tạo lệnh. Kỳ đã thu trả về giao dịch và biên nhận hiện hữu. | Customer kiểm tra đúng kỳ và trạng thái báo cáo. |
| E23 | Cổng tắt hoặc lỗi khi tạo QR, URL | Không xác nhận thu. Nếu chưa rõ lệnh đã tạo chưa, kiểm tra lệnh hiện có trước. | Mở lại lệnh hợp lệ hoặc đổi phương thức khi không còn xung đột. |
| E24 | Đổi cổng, hủy hoặc QR hết hạn | Không đổi hạn nợ. Không mở hai lệnh thu có hiệu lực cho cùng nghĩa vụ. | Nếu chưa chuyển, tạo lệnh mới sau khi lệnh cũ đã đóng. Nếu đã chuyển, đối soát trước. |
| E25 | Đã trừ tiền nhưng app vẫn chờ | Hiện “Đang chờ xác nhận, vui lòng không chuyển lại”. Không dùng giả lập hoặc tự ghi thu. | Customer cung cấp mã giao dịch. Manager tra sao kê và trạng thái webhook theo lệnh. |
| E26 | Webhook không xác thực hoặc IPN sai chữ ký | Từ chối cập nhật kỳ. Không dùng nội dung chưa xác thực làm chứng từ. | Bộ phận kỹ thuật kiểm tra cấu hình cổng và nhật ký đã che dữ liệu. |
| E27 | Sai chiều tiền, tài khoản, nội dung, chuyển thiếu hoặc thừa | Không tự tất toán hoặc tự chuyển chênh lệch sang kỳ khác. | Manager kiểm tra số thực nhận và mã ngân hàng trước khi quyết định xử lý. |
| E28 | Cùng giao dịch được báo nhiều lần | Trả kết quả đã xử lý. Không ghi thêm thu, biên nhận hoặc sự kiện mở chi. | Đối chiếu đúng một giao dịch trong sổ. |
| E29 | Hai giao dịch khác mã cho cùng kỳ hoặc tiền về sau khi hủy | Không bỏ qua tiền thật. Giữ giao dịch phát sinh để đối soát, không tất toán lần hai. | Manager xác minh khoản dư và xử lý hoàn nếu đủ điều kiện. |
| E30 | VNPay trả về thành công nhưng chưa có IPN hợp lệ | Giữ trạng thái chờ. Không tin tham số trên trình duyệt hoặc liên kết mobile. | Tải lại từ backend. Nếu cổng báo thất bại, kiểm tra lệnh trước khi thử lại. |
| E31 | Lệnh thủ công đang chờ, sai Manager hoặc trùng tham chiếu | Chặn checkout mới khi đang chờ. Từ chối xác nhận sai quyền, sai số tiền hay mã trùng. | Manager phụ trách đối chiếu sao kê và lệnh hiện hữu. |
| E32 | Nút giả lập hiện nhưng backend tắt hoặc người gọi sai quyền | Backend từ chối. Không tự chuyển sang thanh toán thật. | Kiểm tra cấu hình môi trường thử và quyền của chủ đơn hoặc Manager phụ trách. |
| E33 | Giả lập thu cuối khi chưa nghiệm thu, sai cổng hoặc thiếu mã lệnh | Nếu chưa PAID, trả 409 PAYMENT_NOT_PAYABLE khi không ở đúng bước chờ SePay. | Tạo đúng lệnh thu thử cho kỳ hợp lệ. Không đổi trạng thái trực tiếp. |
| E34 | Giả lập thu cuối với dư nợ không dương hoặc lặp sau PAID | Dư nợ không hợp lệ trả 400 PAYMENT_AMOUNT_INVALID nếu đã qua kiểm tra lệnh. Kỳ PAID giữ nguyên. | QA kiểm tra chỉ một lần ghi thu và mở điều kiện chi. |
| E35 | Giả lập cọc khi chưa ký hoặc sai phương thức | Không dùng lệnh thu cuối để xác nhận cọc. Không tạo thêm cọc nếu đã thu. | Kiểm tra hợp đồng và lệnh cọc SePay riêng. |
| E36 | Dùng nhầm giả lập trên dữ liệu thật | Dừng chi của kỳ, giữ nhật ký. Không coi trạng thái PAID do giả lập là chứng từ ngân hàng. | Manager đối chiếu cả thu và chi, chuyển xử lý sai lệch có kiểm soát trước khi mở lại. |

### 15.5. Hạn, thông báo và chứng từ · FE-21 · T10, T23

| Mã | Bước và ngoại lệ | Phản hồi và dữ liệu | Xử lý tiếp |
|---|---|---|---|
| E37 | Admin nhập hạn ngoài 1–365 ngày hoặc đổi sau nghiệm thu | Từ chối giá trị ngoài khoảng. Không tính lại kỳ đã chốt hạn. | Admin sửa cấu hình cho kỳ mới. |
| E38 | Hạn ngắn làm mốc nhắc rơi trước lúc nghiệm thu | Bỏ ngày đã qua. Nếu còn đúng ngày nhắc nhưng qua giờ gửi, nhắc ngay khi mở nợ. | Kiểm tra một thông báo cho mỗi mốc hợp lệ. |
| E39 | Hạn trước hoặc đúng 08:15, hay đã qua giờ hạn trong D | Nhắc D lúc 00:00. Đúng giờ hạn chưa quá hạn. Sau giờ hạn hiện quá hạn dưới 1 ngày. | Chỉ gửi D+1 vào ngày lịch kế tiếp. Dùng giờ Việt Nam. |
| E40 | Máy đổi múi giờ hoặc ứng dụng ngủ qua nửa đêm | Không dùng ngày thiết bị để ghi đè hạn. Không hiển thị số ngày âm. | Web và mobile đồng bộ khi trở lại, tính lại theo mục 7. |
| E41 | Khách trả, kỳ bị hủy hoặc Manager đổi ngay trước khi gửi | Kiểm tra lại dư nợ, hiệu lực và người nhận. Loại thông báo không còn phù hợp. | Nếu thiếu Manager, báo thiếu phân công cho bộ phận quản lý. Không phát cho toàn bộ Manager. |
| E42 | Tác vụ chạy trùng, chạy muộn hoặc gửi lỗi một phần | Không gửi dồn mốc cũ. Tách theo kỳ, loại cảnh báo, mốc và người nhận. | Thử lại người chưa nhận nếu mốc còn hợp lệ. Không gửi lại cho người đã nhận. |
| E43 | D+15 thiếu phương án, người theo dõi hoặc ngày hợp lệ | Từ chối lưu thiếu, quá độ dài, ngày không ở tương lai hoặc Admin sửa thay. | Manager phụ trách hoàn chỉnh dữ liệu. Giữ lịch sử trước đó. |
| E44 | D+30 vẫn còn nợ hoặc khách trả sau D+30 | Chuyển đối soát thủ công. Không tự phạt, khóa PDF hoặc gửi lặp mỗi ngày. | Manager theo dõi đến khi thu đủ rồi đóng theo dõi, giữ nhật ký. |
| E45 | Tải biên nhận trước thu hoặc tạo PDF bị lỗi | Chưa thu thì chỉ cho tải tài liệu đủ điều kiện. Lỗi PDF không đảo giao dịch. | Kiểm tra quyền và tạo lại từ dữ liệu gốc, không thu lại. |

### 15.6. Chi thường và ứng trước · FE-22 · T11–T13

| Mã | Bước và ngoại lệ | Phản hồi và dữ liệu | Xử lý tiếp |
|---|---|---|---|
| E46 | Khách chưa trả và chưa quá hạn | Chặn chi thường và ứng. Không tạo lệnh. | Manager kiểm tra lại khi khách trả đủ hoặc sau hạn. |
| E47 | Thiếu tài khoản, sai Inspector, giữ chi hoặc xung đột lệnh | Không cấp QR mới. Nếu đủ điều kiện cảnh báo, nêu lý do chặn riêng cho Manager. | Xác minh người nhận, xử lý khoản giữ hoặc đối soát lệnh cũ trước. |
| E48 | Muốn ứng một phần hoặc nhập tay khoản ứng | Từ chối cả giao diện và yêu cầu trực tiếp. Không tạo bút toán ứng. | Dùng QR SePay cho toàn bộ số ròng còn phải chi. |
| E49 | QR đã mở, quét lại hoặc mất kết nối sau chuyển | Không coi mở QR là đã chi. Không đổi mã hay ghi chi thủ công khi lệnh chờ. | Nếu đã chuyển, kiểm tra sao kê công ty và mã SDIPAY. Không chuyển lại. |
| E50 | Webhook chi sai chiều, mã, tiền, nguồn hoặc mất xác thực | Không tất toán. Nếu có dấu hiệu tiền đã ra, chặn chuyển thêm trong lúc đối soát. | Manager và bộ phận kỹ thuật kiểm tra giao dịch thực tế. |
| E51 | Webhook chi lặp hoặc hai người cùng xác nhận | Chỉ ghi một lần cho giao dịch hợp lệ. Không làm âm phần còn phải chi. | Đối chiếu sổ chi, thu nhập và số dư sau tải lại. |
| E52 | Khách trả khi QR ứng còn chờ | Dừng nhắc nợ và cảnh báo ứng. Giữ lệnh hiện có, chặn lệnh chi khác. | Khi webhook chi hợp lệ đến, ghi một khoản chi thường. |
| E53 | Ứng đã xác nhận rồi khách mới trả | Trước khi thu, giữ nguyên nợ khách và dừng cảnh báo ứng. Sau thu chỉ bù ứng trên sổ. | Manager kiểm tra số chuyển thêm bằng 0. |
| E54 | Quá hạn nhưng chưa ứng, QR chờ hoặc bị chặn | Ở năm mốc, tách cảnh báo ứng khỏi nhắc nợ. Ưu tiên lý do chặn, sau đó lệnh chờ, rồi mới đề nghị ứng. | Chỉ Manager phụ trách nhận. Dừng khi hết nợ, hết số phải chi hoặc kỳ hủy. |

### 15.7. Hoàn tiền và thu hồi · FE-23 · T14–T17

| Mã | Bước và ngoại lệ | Phản hồi và dữ liệu | Xử lý tiếp |
|---|---|---|---|
| E55 | Kỳ chưa PAID, hoàn âm, bằng 0 hoặc vượt phần còn lại | Không tạo yêu cầu, không giữ chi mới. Tính cả khoản đang giữ khi kiểm tra đồng thời. | Manager kiểm tra số có thể hoàn. Hoàn cọc riêng theo mục 11. |
| E56 | Đã có lệnh chi đang đối soát khi khởi tạo hoàn | Giữ chi mới. Chưa kết luận Inspector đã nhận tiền hay chưa. | Xác minh lệnh chi trước khi phân bổ phần giảm chi hoặc phải thu. |
| E57 | Hủy không lý do hoặc đã chuyển tiền hoàn | Không cho hủy. Không tự giải phóng khoản giữ. | Bổ sung lý do nếu chưa chuyển. Nếu đã chuyển, đối chiếu để hoàn tất. |
| E58 | Đã chuyển nhưng thiếu mã, trùng mã hoặc ba phần lệch tổng | Giữ yêu cầu chưa hoàn tất. Không ghi hoàn lần hai hoặc tạo nợ sai. | Manager sửa chứng từ và phân bổ, không chuyển lại. |
| E59 | Hoàn sau khi đã chi hoặc đã ứng | Giữ nguyên khoản chi gốc. Chỉ phần Inspector chịu tạo khoản phải thu. | Manager ghi thu hồi riêng. Không trừ tự động kỳ sau. |
| E60 | Hồ sơ cũ thiếu phân bổ hoặc còn yêu cầu khác | Không giải phóng toàn bộ khoản giữ sau khi xử lý một bản ghi. | Đối chiếu từng mã, bổ sung ghi chú và kiểm tra tất cả căn cứ giữ. |
| E61 | Hai lần thu hồi đồng thời, mã trùng hoặc vượt dư | Từ chối lần làm vượt dư. Không cho số phải thu âm. | Tải lại số còn phải thu. Đóng khi bằng 0. |

### 15.8. Tái kiểm và quay lại quy trình · FE-24 · T18–T22

| Mã | Bước và ngoại lệ | Phản hồi và dữ liệu | Xử lý tiếp |
|---|---|---|---|
| E62 | Nguồn chưa hoàn thành, thiếu bản phát hành hoặc chưa có lỗi xác nhận | Không tạo ca nhanh hoặc yêu cầu MF2. Không giữ nguồn khi thất bại. | Manager kiểm tra nguồn. Nợ cũ hiển thị riêng theo mục 11. |
| E63 | Tạo nhanh và qua MF2 đồng thời | Chỉ giữ nguồn một lần. Không tạo ca hoặc bản ghi xác minh thừa. | Mở ca đang hoạt động nếu đủ quyền. Chỉ mở tiếp theo mục 10. |
| E64 | Tạo nhanh chưa có kỳ hợp lệ | Không hiện hành động thu, chi. Không suy ra miễn phí. | Manager xác định dịch vụ và báo giá qua MF2 nếu cần. |
| E65 | Sai Inspector, chưa xong thực địa hoặc bản đã khóa | Từ chối sửa xác minh. Giữ kết quả và bằng chứng cũ. | Kiểm tra phân công, hoàn tất thực địa hoặc trả đúng bước. |
| E66 | Thiếu kết luận, dùng ảnh gốc, ảnh sai phiên hoặc thiếu lý do | Chặn hoàn tất lỗi tương ứng. Không tự đánh dấu đã khắc phục. | Inspector bổ sung ảnh mới cho RESOLVED hoặc lý do cho hai kết luận còn lại. |
| E67 | RESOLVED hết hạn trong lúc chờ duyệt | Kiểm tra lại khi soạn, gửi và phát hành. Không phát hành dựa vào lần kiểm tra trước. | Manager trả xác minh nếu đã khóa. Inspector xác minh lại và gửi phiên bản mới. |
| E68 | Hủy một kỳ nhưng còn kỳ khác chưa nghiệm thu | Không mở khóa nguồn MF2 chỉ vì một kỳ đã đóng. | Kiểm tra từng kỳ còn hoạt động. Không sửa sổ nguồn. |

### 15.9. Lỗi chung trên web, mobile và dịch vụ · T23–T24

| Mã | Bước và ngoại lệ | Phản hồi và dữ liệu | Xử lý tiếp |
|---|---|---|---|
| E69 | Phiên đăng nhập hết hạn khi đang thao tác | Dừng yêu cầu chưa được xác thực, không tự gửi lại lệnh tiền. | Đăng nhập lại, kiểm tra quyền và trạng thái trước khi tiếp tục. |
| E70 | Ghi dữ liệu lỗi giữa chừng hoặc phản hồi bị mất | Hoàn tác phần ghi chưa hoàn tất trong hệ thống. Không giả định ngân hàng đã hoàn tác. | Đọc lại bản ghi và tra mã ngân hàng trước khi thử lại. |
| E71 | Thông báo hoặc tải chứng từ lỗi sau khi nghiệp vụ đã thành công | Giữ trạng thái đã xác nhận, không phát lại lệnh thu hoặc chi. | Thử lại riêng bước gửi hoặc xuất tài liệu. |
| E72 | Liên kết cũ, màn hình lỗi thời hoặc quyền vừa bị thu hồi | Không hiển thị dữ liệu nhạy cảm hoặc cho thao tác dựa trên bản cũ. | Tải lại quyền và đối tượng. Hướng người dùng về danh sách hợp lệ. |
