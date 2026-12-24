# 03 — Luồng đặt xe & hợp đồng tích hợp (DRAFT)

**Đây là yêu cầu/đề xuất, không phải danh sách endpoint đã triển khai.** Đối chiếu Swagger/API/code và thống nhất với người phụ trách Driver trước khi đóng contract. Không ghi lại/tạo mới API đã có nếu tương thích.

## Luồng chính
1. Mở YMo → trang chủ/bản đồ.
2. Nhập điểm đến → xác nhận điểm đón (GPS hoặc thủ công).
3. Hiển thị lộ trình và giá dự kiến từng loại; chọn xe máy / ô tô 4 chỗ / ô tô 7 chỗ.
4. Xác nhận thông tin → lựa chọn thanh toán, áp ưu đãi nếu có → đặt xe.
5. Tìm tài xế; nếu không có → thông báo, tìm lại hoặc đổi xe/hủy (quote mới nếu hết hạn).
6. Nếu có → tài xế đang đến → đã đến điểm đón → bắt đầu chuyến → hoàn thành.
7. Thanh toán theo phương thức đã được chốt → xác nhận trạng thái thanh toán từ server → đánh giá tài xế.

Luồng bổ sung: denied GPS, địa chỉ không hợp lệ, quote hết hạn, không có tuyến, timeout/no driver, mất mạng, đổi tài xế theo quy tắc, cancel do khách/tài xế/hệ thống, duplicate click, app bị tắt/mở lại, event out-of-order/duplicate, thanh toán pending/failed/refund theo chính sách.

## State machine dự kiến
| Trạng thái chuyến (tên đề xuất) | Ý nghĩa | Điều kiện |
|---|---|---|
| Searching | Đã tạo booking; tìm tài xế | Quote còn hiệu lực + phiên khách hàng; idempotency |
| NoDriver | Hết thời gian tìm / không có tài xế | Chính sách retry / chọn lại xe |
| DriverAssigned | Có tài xế hợp lệ, đang đến | Điều phối transaction; D-049 cho phép reuse TripAssignment.DriverSessionId hiện có; kiểm tra đúng Driver/phiên active và online ở server |
| DriverArrived | Tài xế đã đến | Driver được gán xác nhận theo quyền |
| InProgress | Đã bắt đầu chuyến | Từ trạng thái hợp lệ, không do khách tự chuyển |
| Completed | Kết thúc chuyến | Server chốt dữ liệu chuyến/giá phải trả |
| Cancelled | Hủy theo quyền và chính sách | Lý do/actor/time rõ, không chuyển ngược tùy ý |

Payment state **độc lập** với Trip state: Unpaid/Pending/Paid/Failed/Refunded (đề xuất, phụ thuộc phương thức). Rating chỉ từ khách của chuyến đã hoàn thành, một lần hoặc chỉnh sửa theo chính sách đã thống nhất. Không biến failure payment thành chuyến chưa hoàn thành.

## Năng lực API tối thiểu cần có (path/name chỉ đề xuất sau khi khảo sát)
| Contract | Request/response chính | Bảo vệ |
|---|---|---|
| Session / me | Customer identity, granted scopes, expiry | Customer auth; Dev exchange server-gated |
| Place search / reverse geocode / route | Position/place identifier, address, polyline, distanceMeters, durationSeconds | Quota, permission, key restriction, data minimization |
| Quote | pickup/dropoff, danh sách vehicle service; quoteId, amount/currency, expiration, route summary | Server calculation, TTL, không tin amount client |
| Create booking | quoteId + service choice, payment selection, optional promo, idempotencyKey; tripId/state | Customer role/ownership, validate quote/service; unique request |
| Active trip / trip detail / history | tripId, state/version, driver summary, payment state, paging | Chỉ khách sở hữu; response không lộ PII không cần |
| Cancel / retry | tripId, reason, request key; authoritative state | Actor + transition + policy + concurrency |
| Payment | tripId, chọn phương thức, server payment reference/status | Amount server, provider verification, idempotency |
| Rating | tripId, star/comment hợp lệ; rating reference | Owner, completed, unique |
| Realtime | trip state changed, assignment, authorized driver location, payment state | Customer scoped hub, version, reconnect REST snapshot |

DTOs: dùng format/time/error naming hiện tại của repo; timestamp UTC ISO 8601, amount theo đơn vị rõ ràng (VND nếu local), lat/lng validate range, money BE decimal/integer phù hợp; không đưa field nhạy cảm ra client. Chốt OpenAPI/JSON mẫu và contract tests trước FE integration. Tránh expose user/driver IDs có thể dùng để query dữ liệu người khác.

## Phối hợp BE Driver

Nguồn hiện hành: [thống nhất User–Driver](06-USER-DRIVER-ALIGNMENT.md), D-015/D-016/D-017/D-019/D-022. Các quy tắc dưới đây không khẳng định endpoint/dispatch đã tồn tại.

- Tân sở hữu lõi Trip/Dispatch; Quyền sở hữu Driver/Vehicle/session/auth/online-offline/statistics/income và endpoint Driver. Endpoint Driver về Trip gọi chung Trip Service; shared files phải phối hợp trước khi sửa.
- Car4 = Car, SeatCount 4; Car7 = Car, SeatCount 7; Motorcycle giữ dữ liệu Driver, không tự đặt thêm ràng buộc =2 cho phân nhóm User. Không trừ số chỗ/đổi enum.
- **D-049: bỏ cấm liên kết Trip–Session, reuse TripAssignment.DriverSessionId hiện có khi cần.** Không cần nhân đôi quan hệ, User DTO không expose session ID; Trip/Dispatch kiểm tra eligibility server-side; offline/expired không nhận mới và không tự hủy chuyến đang phục vụ.
- Không triển khai aggregate phiên, thống kê thời gian/thu nhập, Closing/finalize/callback thay Quyền. Nếu Driver cần dữ liệu Trip, cung cấp qua interface chung được phối hợp đúng Phase. IDriverTripGateway/DatabaseDriverTripGateway hiện dùng assignment-session; giữ để phối hợp Phase 07, không tự thay implementation phiên của Quyền.
- Auto-accept: eligibility hợp lệ trước, gần pickup/ETA trước, ít Completed trong ngày hơn, rating cao hơn, random khi tương đương; ngưỡng nhóm ETA có thể cấu hình. **Dispatch sở hữu daily Completed count cho ranking**, không dùng doanh thu MVP hoặc giả count=0 khi unavailable. Chi tiết metric/tolerance/fallback, preference, transaction/lock/constraint/TTL/retry chốt Phase 07.
- Đề xuất SignalR offer + REST manual accept/reject; Backend có quyền tự gán khi auto-accept bật và đủ điều kiện. API/event cụ thể phối hợp Quyền, không xây trùng.
- User xem driver/vehicle/plate/location/ETA sau gán, Driver xem customer/pickup/dropoff/route/fare cần thiết theo giai đoạn/quyền. Exact DTO chốt lúc triển khai.
- Driver được xác nhận arrived/start/complete; User/Driver hủy theo policy. Backend kiểm tra actor/ownership/state/version, chống double assignment; FE không tự chuyển state.
- Ưu tiên realtime/location hiện có, REST snapshot để reconnect/resume. Payload/hub/interval/privacy Phase 08; không mở role/ownership của hub Driver cho Customer.
- 00-004 chỉ chốt nền tảng/phân công/dependencies. Chưa có code/test/UAT Dispatch thật; acceptance Phase 06–08 mới kiểm chứng concurrency, integration và realtime. Không để các chi tiết chưa đến Phase chặn nền tảng User độc lập.
