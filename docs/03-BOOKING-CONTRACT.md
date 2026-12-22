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
| DriverAssigned | Có tài xế hợp lệ, đang đến | Điều phối transaction; không có DriverSessionId trong Trip; không tạo liên kết Trip–Session; kiểm tra phiên online qua DriverId |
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

## Phối hợp BE Driver (không sửa code người khác)
Xem [đối chiếu code thực tế, quyết định và đề xuất D-015..D-021](06-USER-DRIVER-ALIGNMENT.md). Ưu tiên dùng code phiên/lock/gateway Driver có sẵn. Tân đã chốt Car4 4, Car7 7, không có DriverSessionId trên Trip; không tạo bảng nối phiên; phiên chỉ tổng số chuyến/tổng thời gian; owner Trip/dispatch và gateway aggregate cần hai bên xác nhận; offer/timeout/realtime chi tiết ở Phase 07–08.
- BE dev có IDriverTripGateway: ReadSessionAsync(driverId, sessionId), CountCompletedInPeriodAsync; comment hiện yêu cầu đọc authoritative Trips theo session và booking assignment lock cùng DriverProfiles row, require Active + IsOnline. Vì Trip không lưu DriverSessionId và không tạo bảng nối phiên, đề xuất adapter xác minh phiên theo driverId/sessionId, đọc chuyến chưa terminal theo DriverId và đếm completed theo cửa sổ tổng hợp phiên (xem quy ước Closing trong docs/06). Phiên đã đóng dùng tổng đã chốt; daily count từ Trips thật theo ngày. Phối hợp Quyen sửa comment/DI và chốt semantics, không tự đổi code. Kiểm tra implementation mới nhất trước thiết kế.
- Thống nhất điều phối, session eligibility / heartbeat hiện có; quyền accept/reject, online/offline, location update, arrival/start/end/cancel; ai sở hữu endpoint và transaction.
- Xe máy/ô tô 4 chỗ/7 chỗ: VehicleType hiện Motorcycle, Car. Car4 phải SeatCount=4, Car7 phải SeatCount=7; nhãn giữ 4/7 chỗ; không tự đổi enum/ID đã dùng.
- Hợp đồng event: type, tripId, version hoặc sequence, time, tối thiểu fields; fan-out scoped; FE không tự set authoritative state.
- Không lấy counters từ client; tránh đồng thời hai tài xế nhận một chuyến hoặc một tài xế nhận hai chuyến theo eligibility.
- Đồng bộ state giữa customer/driver; nếu chưa chốt Driver contract, mock/test double có nhãn DEV riêng, không báo UAT end-to-end thật.

## Auto-accept ranking (D-019, đề xuất Phase 07)
Lọc phía server theo auto-accept flag đã bật, eligibility/online/phiên, xe đúng nhóm, GPS mới, chưa có chuyến. Xếp theo nhóm gần pickup nhất (ETA/distance, ngưỡng đề xuất cấu hình), ít chuyến Completed trong ngày hơn, rating cao hơn, cuối cùng random tie. MVP ưu tiên số chuyến thay số tiền. Chi tiết, fallback và test tại [User–Driver alignment](06-USER-DRIVER-ALIGNMENT.md). Chưa có auto-accept API hoặc rank thật được xác nhận; không bỏ cơ chế offer thủ công cho driver tắt auto-accept.
