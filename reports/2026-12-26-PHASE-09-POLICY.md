# Phase 09 — Chính sách tiền mặt MVP
Ngày 26/12/2026. Tân chọn: tiền mặt trước, hoàn thiện hóa đơn và đánh giá; tích hợp online sau (D-057).
## Đối chiếu mã nguồn
- BE dev 9a7aeb9: CustomerBookingService chỉ cho `cash`, lưu TripFare.FareAmount từ quote đã xác minh, PaymentStatus Pending. Query owner-bound; cancel trước start; hiện completed không còn driver summary do chỉ chọn assignment đang mở.
- DriverDispatchService hoàn thành chuyến gọi DriverTripWalletSettlement trong cùng transaction. Cash chỉ ghi phí nền tảng, không cộng khoản tiền mặt tài xế tự nhận. Online yêu cầu paid + PaidAt trước complete, không có provider integration. Không thay wallet, commission, session, thống kê/income.
- FE dev 541bbf5: chỉ cash; trạng thái payment tách Trip state; chưa có receipt/rating UI.
- DriverProfile có AverageRating / RatingCount, chưa có bảng/review của khách gắn với chuyến tại source đọc. Rating mới cần unique trip, completed owner, đúng completed assignment; phối hợp Quyền trước cập nhật aggregate/shared schema.
## Phạm vi thiết kế
1. Cash-only, server fare đã chốt, không phụ phí mới/online/provider/ưu đãi/refund online. Chưa xác nhận thực thu thì không hiển thị "đã thanh toán". Owner xác nhận tài xế thu đủ tiền trước khi bấm Hoàn thành. Với chuyến cash quote-bound mới được complete, BE ghi Paid/PaidAt trong cùng transaction, không backfill chuyến đã hoàn thành trước khi áp dụng.
2. Receipt cước chuyến từ dữ liệu BE, mã chuyến, thời gian, điểm đi/đến, loại xe, cước VND, trạng thái thanh toán đúng thực tế; không giả hóa đơn thuế, không tiết lộ thông tin riêng.
3. Rating 1–5 sao, đánh giá của chính khách sở hữu chuyến completed, duy nhất một rating/chuyến, driver lấy từ assignment completed, không tin driverId từ client. Phải phối hợp cách cập nhật aggregate tránh ghi đè hoặc double-count. Chưa triển khai API/migration.
4. DEV test completed/cancelled, không double-paid/double-rating, ownership, idempotent retry, restore.
09-001 DONE theo owner; 09-002/003 IN_PROGRESS; không triển khai online, không thực hiện giao dịch thật hoặc thay Driver code.
