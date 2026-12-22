# 06 — Đối chiếu User ↔ Driver: ba điểm cần thống nhất trước
Ngày 22/12/2026 · Task 00-004 · **Cập nhật theo quyết định của Tân: Car4=4, Car7=7; Trip không có DriverSessionId. Phân công/adapter/ranking chờ phối hợp.**
Phạm vi: loại xe, quyền sở hữu Trip/dispatch, nối DriverSession ngoài Trip và đề xuất ưu tiên auto-accept. Không triển khai, không sửa Driver, không khóa các chi tiết Phase 07–08 như kênh offer, timeout, payload realtime. Hai phía dùng cùng YMo-BE, một nguồn sự thật chuyến đi.

## A. Bằng chứng source
- BE dev/Tan: [1cd5714193982d2c3f56f438cbe1bf4b17086b03](https://github.com/YSuperApp/YMo-BE/commit/1cd5714193982d2c3f56f438cbe1bf4b17086b03). Quyen: [ef2462638281e130d714b29901190672dd72d0e4](https://github.com/YSuperApp/YMo-BE/commit/ef2462638281e130d714b29901190672dd72d0e4). FE Driver main: [f87d244ff941683264b0fc29e8c784edc4d67b4a](https://github.com/YSuperApp/YMo-FE-Driver/commit/f87d244ff941683264b0fc29e8c784edc4d67b4a).
- [DriverVehicle.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Entities/DriverVehicle.cs) và [DriverEnums.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Enums/DriverEnums.cs): VehicleType Motorcycle=1, Car=2; SeatCount int?, VehicleStatus Approved=2. [DriverVehicleConfiguration.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Data/Configurations/DriverVehicleConfiguration.cs) constraint SeatCount null hoặc 1–64; [DriverEligibilityPolicy.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Services/DriverEligibilityPolicy.cs) bắt buộc SeatCount >0 và <=64 khi mở phiên. [DriverDemoSeeder.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Data/DriverDemoSeeder.cs) seed Motorcycle SeatCount=2; FE Driver profile hiển thị Số chỗ, không ghi rõ gồm tài xế? Không tìm thấy đặc tả chính thức cho Car4/Car7.
- [IDriverTripGateway](https://github.com/YSuperApp/YMo-BE/blob/dev/Interfaces/IDriverIntegrations.cs): ReadSessionAsync(driverId, sessionId), CountCompletedInPeriodAsync(driverId, start, end); comment hiện yêu cầu đọc dữ liệu Trip thật theo DriverSessionId, khóa cùng DriverProfiles row và require Active + IsOnline. Theo quyết định mới của Tân, không đặt DriverSessionId trong Trip; cần thống nhất adapter đọc liên kết assignment thay vì cột Trip. BE dev chưa có Trip entity/API khách hàng; đăng ký UnavailableDriverTripGateway trả 503. [Quyen DemoDriverTripGateway](https://github.com/YSuperApp/YMo-BE/blob/Quyen/Services/DemoDriverTripGateway.cs) chỉ demo driver, trả false/0; không dùng cho Trip thật. FE Driver [trips.tsx](https://github.com/YSuperApp/YMo-FE-Driver/blob/main/src/app/(tabs)/trips.tsx) đọc demoTrips, không phải lịch sử thật.
- [DriverRepository](https://github.com/YSuperApp/YMo-BE/blob/dev/Repositories/DriverRepository.cs): WithDriverLockAsync thực hiện SELECT DriverProfiles FOR UPDATE, bắt đầu transaction, load vehicle/docs/open session, SaveChanges và commit. [DriverSessionConfiguration](https://github.com/YSuperApp/YMo-BE/blob/dev/Data/Configurations/DriverSessionConfiguration.cs): unique open session theo DriverId, EndedAt null. [DriverSessionService](https://github.com/YSuperApp/YMo-BE/blob/dev/Services/DriverSessionService.cs): stop/timeout fence IsOnline=false, Status=Closing, finalize qua gateway; TripSettledAsync đã có. [DriverConnectionTracker](https://github.com/YSuperApp/YMo-BE/blob/dev/Services/DriverConnectionTracker.cs) lưu heartbeat/closing intent trong memory; default timeout 90s, sweep 15s (config có thể khác); FE Driver heartbeat HTTP 25s khi foreground. Không coi Active/IsOnline là đủ nếu heartbeat đã hết hạn nhưng monitor chưa sweep.
- [DriverSessionsController](https://github.com/YSuperApp/YMo-BE/blob/dev/Controllers/Drivers/DriverSessionsController.cs) có /api/driver/sessions/eligibility, start, stop, current, heartbeat; hub /hubs/driver-sessions dành Driver role, SessionChanged/Heartbeat. Chưa có API nhận chuyến thật, customer trip hub hay location contract trong snapshot. Khảo sát source, không gọi runtime/authenticated API.

## B. Quyết định 1 — Loại xe (D-015, CONFIRMED bởi Tân)
Giữ nguyên VehicleType (Motorcycle=1, Car=2) và trường SeatCount của Driver; không sửa enum/schema của người khác. Phân loại đúng giá trị danh nghĩa, không trừ đi tài xế khi đặt tên hoặc phân nhóm dịch vụ.

| ServiceType (tên code đề xuất) | VehicleType | SeatCount theo nhóm MVP | Nhãn User/Driver |
|---|---|---:|---|
| Bike | Motorcycle | 2 (dữ liệu demo hiện có) | Xe máy |
| Car4 | Car | 4 | Ô tô 4 chỗ |
| Car7 | Car | 7 | Ô tô 7 chỗ |

Car SeatCount=5, 6, 8, null hoặc giá trị khác không tự map vào Car4/Car7. Không đổi nhãn thành xe 3 chỗ/6 chỗ, không quy đổi 4 thành 5. Nếu sau này cần giới hạn số hành khách thực tế, hai bên chốt quy tắc riêng theo thông tin phương tiện và yêu cầu sản phẩm; không suy diễn số khách được chở từ tên dịch vụ. Tận dụng VehicleType/SeatCount đã có; server xác định ServiceType cho quote và dispatch. Không làm hồ sơ Driver invalid chỉ vì không thuộc nhóm sản phẩm MVP. Kiểm chứng mapping dữ liệu test ở Phase 05, thông báo quy ước cho Driver.

## C. Quyết định 2 — Quyền sở hữu Trip/dispatch (D-016, PROPOSED)
**Một Trip/dispatch domain trong YMo-BE, một lifecycle, một source of truth.** Không dựng BE khác cho Driver hay hai bảng Trip có chức năng trùng nhau. Đề xuất Tân (nhánh Tan) sở hữu lõi Trip/dispatch và contract read/write, Quyen (nhánh Quyen) sở hữu domain Driver và adapter/endpoint Driver khi Phase 07/08 được chốt.

| Phần | Owner đề xuất | Cách phối hợp |
|---|---|---|
| Customer API, Quote, Trip entity/state/repo/service, dispatch transaction, Customer history/rating | Tân | Thêm file vào cấu trúc YMo_BE; dùng User/Driver auth scope phù hợp |
| Driver identity, hồ sơ/xe, eligibility, session/heartbeat, face, DriverRepository/lock | Quyen | Tân tái sử dụng interfaces và không sửa implementation trực tiếp |
| Driver-facing accept/reject/arrive/start/complete/history/FE Driver | Quyen hoặc người sở hữu Driver theo xác nhận | Endpoint mỏng gọi cùng Trip domain của Tân; không tự tạo state transition khác; chưa chốt route/event/timeout |
| Real IDriverTripGateway adapter implementation đọc Trips của Tân | Tân | Implement interface có sẵn, giữ semantics và phối hợp DI với Quyen |
| Program.cs/config, AppDbContext, migration snapshot, shared DTO/event | Hai bên chốt, một người sửa từng lát cắt | Review/merge PR tuần tự; sync dev trước migration mới, không force/reset/ghi đè |

BE Trip/dispatch kiểm tra và gán; FE User/Driver không tự chọn hoặc gán driverId/sessionId/trạng thái. Ràng buộc auth actor/ownership, trạng thái/version và idempotency; khóa cả Trip và Driver nhất quán (chốt thứ tự khóa Phase 07), DB constraint có thể bổ sung để phòng double assignment. Quyen có commit chưa merge đổi Program.cs/gateway demo/DriverSessionService; không overwrite, đồng bộ dev và thống nhất DI khi thay bằng gateway thật. Endpoint Driver hiện chưa có; không được coi mock history là dữ liệu thật.

## D. Quyết định 3 — Trip không lưu DriverSessionId (D-017 CONFIRMED; D-018 PROPOSED)
### Gán chuyến
- **Trip KHÔNG có trường DriverSessionId**, kể cả nullable, và không thêm trường tương đương trực tiếp vào Trip; Trip có thể giữ DriverId/VehicleId hiện tại theo contract. Tân chốt 22/12/2026.
- Đề xuất một record/bảng điều phối riêng TripAssignment (TripId, DriverId, DriverSessionId, AssignedAt, ReleasedAt/assignment outcome cần chốt), làm nơi lưu việc gán tài xế và liên kết lịch sử phiên. Có thể đọc bằng join TripAssignment → Trip, không đưa DriverSessionId vào Trip DTO User. Tạo assignment khi chấp nhận/gán thành công; không tạo liên kết phiên cho offer chưa được nhận. Server chọn DriverProfile.Id/DriverSession.Id thực tế, không tin sessionId do FE cung cấp. Lưu cùng transaction với Trip; nếu giữ DriverId/VehicleId trên Trip, cập nhật atomically theo assignment hiện hành, không để hai nguồn sự thật độc lập. Không dùng suy đoán theo thời gian để đếm chuyến theo phiên (reassign/closing có thể sai). Đây là phương án D-018 chờ thống nhất với Driver, không tự thay implementation.
- Tận dụng phiên và lock có sẵn. Trước commit, dưới **cùng khóa DriverProfiles row** (WithDriverLockAsync hoặc transaction tương thích reviewed), re-read DriverAggregate: DriverStatus.Active; VehicleStatus.Approved + nhóm xe/capacity phù hợp; IsOnline=true; open session Active, EndedAt null, đúng driver; heartbeat chưa hết hạn theo cùng timeout policy/connection tracker; không có chuyến đã gán chưa kết thúc. Dùng logic Driver-side hiện có, không gọi thẳng policy Evaluate vì nó kiểm tra chưa có open session (dùng khi mở phiên, không phải dispatch). Cần interface/helper kiểm tra freshness không mở lại lock, thống nhất với Quyen; tránh gọi CurrentAsync/SweepAsync/TripSettledAsync trong khóa (có thể tự khóa/nested transaction). Tracker in-memory cần xem lại trước scale-out nhưng không redesign phiên ở task này.
- Kiểm tra song song booking/accept của hai driver hoặc hai booking cùng driver; transaction + unique constraint/state precondition đảm bảo tối đa một driver cho trip và một chuyến phục vụ chưa kết thúc cho mỗi driver. Chỉ publish sau commit. Khi reassign, lưu assignment history và không đổi binding của chuyến đang phục vụ tùy tiện; chi tiết chốt sau.
- FK DriverSessionId của TripAssignment đến DriverSessions.Id / DriverId đến profile, kiểm chứng cặp thuộc cùng tài xế; TripAssignment.TripId đến Trip.Id. Nếu cần composite DB constraint thì phối hợp migration, không tự sửa entity Driver. Không có FK DriverSessionId trực tiếp từ Trip. Giữ snapshot lịch sử phương tiện cần thiết; không giả lập session mới.

### Kết thúc phiên
- Session Active: có thể tìm/nhận chuyến nếu đủ điều kiện.
- Stop online/heartbeat timeout: dùng Fence hiện có: IsOnline=false, SessionStatus.Closing. Không gửi/gán chuyến mới; offer chưa accept phải hết hiệu lực theo contract. Chuyến đã assign/arrived/in-progress tiếp tục hoặc được xử lý theo quyền Trip, không tự hủy/đóng vì offline. Auth + ownership + trạng thái Trip quyết định quyền hoàn thành/cancel; suspension có chính sách riêng, không mặc nhiên cho phép.
- Gateway ReadSessionAsync(driverId, sessionId): HasInProgressTrip phải có nghĩa **bất kỳ chuyến đã gán chưa terminal** (assigned/arrived/in-progress; không chỉ tên trạng thái InProgress); xác thực cặp driver/session; CompletedTripCount = đếm distinct Trip Completed thuộc assignment thực tế kết thúc chuyến, theo đúng sessionId qua join TripAssignment (không đọc cột DriverSessionId trên Trip; không đếm assignment cũ đã release/reassign). Không lấy số liệu từ FE, không trả 0 giả. Offer chưa gán không giữ phiên; invalidate trên fence.
- CountCompletedInPeriodAsync: đếm chuyến completed thật của driver trong [start,end) theo thời điểm hoàn thành, không lấy session counter hoặc payment state; thống nhất quy ước thời gian với DriverTime.
- Khi trip terminal Completed/Cancelled, commit transaction trước, sau đó gọi IDriverSessionService.TripSettledAsync(driverId, sessionId) (idempotent/retry nếu lỗi, monitor có thể tự finalize). Không gọi trong driver lock. Nếu phiên Closing còn trip, giữ Closing; nếu không còn, service hiện có finalize theo ClosingIntent thành Completed (stop bình thường) / Terminated (timeout); chưa có Trips integration thì giữ Closing, 503 chứ không chốt giả.
- Assignment giữ lịch sử theo phiên lúc gán; không thay DriverSessionId của assignment cũ khi driver mở phiên khác, không tự tạo session mới cho chuyến đang chạy. Khi release/reassign, TripAssignment ghi kết quả giải phóng; gọi TripSettledAsync sau commit cho phiên cũ khi không còn chuyến gán đang phục vụ. Gateway đọc join, không suy đoán theo ngày/giờ. Giữ nguyên chữ ký IDriverTripGateway và chỉ phối hợp cập nhật comment/adapter DI, không bắt Driver redesign.

### Những tình huống cần test khi code Phase 06–07
1. Bike/Car4/Car7 mapping, Car chỉ SeatCount=4 hoặc 7; SeatCount 5/null/khác group không tự map; nhãn ô tô 4/7 chỗ. Trip schema/DTO không chứa DriverSessionId; assignment join đúng chủ sở hữu.
2. Driver offline, suspended, xe không approved, session Closing/expired, sai driverId/sessionId: từ chối, kể cả sweep chậm.
3. Race stop/assign, double accept/double booking: chỉ commit hợp lệ; không gán sau fence.
4. Stop/timeout lúc assigned/arrived/in-progress: Closing + no new rides; gateway giữ đến terminal; after-commit TripSettled chốt đúng.
5. CompletedTripCount đúng qua assignment join, daily count theo thời gian; cancelled/released không đếm, reassign không double count; gateway unavailable không finalize giả.
6. Quyen demo adapter chỉ test demo không có trip, integration thật phải dùng real adapter. Source review chưa phải build/UAT.

## E. Ưu tiên điều phối khi tài xế bật tự động nhận chuyến (D-019, PROPOSED)
Tân đưa thứ tự tham khảo: gần nhất → ít chuyến hoặc doanh thu ngày hơn → rating cao → random. Đề xuất ưu tiên theo thứ tự, không cộng điểm tùy tiện. Áp dụng lúc **backend chọn tài xế cho một yêu cầu đặt xe**; auto-accept phải do tài xế chủ động bật và server ghi nhận, không coi mọi tài xế online đều đồng ý tự động nhận. Khi tài xế tắt auto-accept vẫn theo quy trình offer/thủ công sẽ chốt ở Phase 07.

### Bước 1 — Lọc điều kiện bắt buộc (không dùng để xếp hạng)
- Đúng ServiceType (Bike/Car4/Car7), xe approved, tài xế active/online, phiên Active, heartbeat còn hạn, vị trí mới và hợp lệ, không có chuyến đang phục vụ, trong vùng phục vụ/cự ly tìm kiếm được cấu hình, chế độ tự động nhận chuyến đang bật ở server. Không tự sinh schema cho Driver setting; chốt contract với Quyen Phase 07.
- Kiểm tra lại toàn bộ dưới driver lock lúc gán, kể cả auto-accept bị tắt trong lúc tìm. Không tin vị trí/rating/count do User client gửi. Nếu mất cạnh tranh, chọn ứng viên kế tiếp, không gán 2 chuyến cùng lúc.

### Bước 2 — Xếp ưu tiên từ trên xuống
| Ưu tiên | Quy tắc đề xuất | Nguồn dữ liệu |
|---|---|---|
| 1 | Gần điểm đón nhất. Ưu tiên ETA thực tế đến pickup nếu routing khả dụng (không tính khoảng cách đến điểm đến). Nếu ETA chênh trong ngưỡng nhỏ thì coi cùng nhóm gần (đề xuất 60 giây); khi không có ETA, dùng cùng một metric khoảng cách và nhóm gần nhất + 500m. | Backend + vị trí Driver mới + routing/distance |
| 2 | Số chuyến **Completed** trong ngày ít hơn. Không dùng số tiền ở MVP vì giá/loại dịch vụ/ưu đãi/thanh toán có thể khác và chưa có chính sách doanh thu. | Gateway CountCompletedInPeriodAsync theo [start,end) ngày Asia/Ho_Chi_Minh; đếm từ Trips thật, không chỉ phiên hiện tại |
| 3 | Đánh giá trung bình cao hơn. Với người mới/chưa đủ đánh giá, dùng điểm trung tính/điểm nền thống kê có cấu hình, không mặc định là 0; chốt cách tính khi có rating thực tế. | DriverProfile.AverageRating, RatingCount; backend đọc |
| 4 | Random công bằng giữa ứng viên vẫn ngang nhau. Lưu kết quả thứ tự/tie-break cho dispatch round, không để retry cùng request sinh gán trùng. | Server, audit idempotency |

**Group gần:** tìm ứng viên gần nhất theo metric thống nhất của round; chọn nhóm các tài xế trong ETA_min + tolerance hoặc distance_min + tolerance. Trong nhóm, sort completedToday ASC, ratingEffective DESC, random tie. Nếu không còn ứng viên hợp lệ, loại nhóm/ứng viên đã thử, tính lại gần nhất theo nhóm tiếp theo/radius escalation theo chính sách sau này. Tolerance là đề xuất có thể cấu hình (0 = bắt buộc gần nhất tuyệt đối), cần spike và owner chốt trước Phase 07. Không trộn ETA với distance vào cùng rank. Dữ liệu số chuyến unavailable không được giả là 0; fallback minh bạch bỏ tiêu chí tương ứng hoặc dừng theo chính sách chốt khi test. Không dùng số tiền khi chưa có ledger thu nhập authoritative.

### Ví dụ minh họa (không phải kết quả test)
ETA gần nhất 4 phút; A 4 phút/8 chuyến/4.9 sao, B 4 phút 30 giây/3 chuyến/4.7 sao, C 6 phút/1 chuyến/5 sao. Nếu tolerance=60s, A/B cùng nhóm gần; B ưu tiên vì ít chuyến hơn. C chỉ xét khi nhóm gần không còn ứng viên đủ điều kiện. Nếu tolerance=0, A ưu tiên. Không kéo xa để cân bằng tuyệt đối, không để tài xế được gán vì rating cao nếu không đủ điều kiện.

### Acceptance Phase 07
- Mapping đúng 4/7, nearest-tier, ít completed trong cùng ngày (kể cả nhiều phiên), rating tie và random tie; test thời điểm qua nửa đêm.
- Lọc đúng auto-accept flag, freshness/active session, capacity nhóm xe, không nhận lặp; kiểm thử race bật/tắt/stop/heartbeat hết hạn, driver đang có trip và hai booking song song.
- TripAssignment ghi đúng liên kết phiên, idempotent transaction, release/reassign, gateway counts; test dữ liệu unavailable không dùng số 0 giả. Không đánh dấu DONE nếu mới chỉ mock.

## F. Hoãn chi tiết đến Phase tương ứng
- Phase 07: endpoint nhận/từ chối, auto-accept preference contract, TTL/retry/invalidation, state/event contract, thứ tự khóa, radius/tolerance và cách fallback khi dữ liệu thiếu, phân công API Driver.
- Phase 08: location payload/interval/privacy, Customer/Driver SignalR, reconnect lấy snapshot REST, actor chuyển trạng thái.
- Phase 09: thanh toán và rating. Không chốt provider, fare cụ thể hay payment state ở đây.

## G. Xác nhận / việc cần tiếp tục
- [x] Tân chốt SeatCount trên Car chỉ 4 hoặc 7 tương ứng nhãn xe 4 chỗ/7 chỗ; không quy đổi thành tên 3/6 chỗ (D-015).
- [x] Tân chốt loại bỏ DriverSessionId trực tiếp khỏi Trip (D-017).
- [ ] Quyen xác nhận mapping Car4/Car7 với dữ liệu Driver, không thay enum.
- [ ] Tân/Quyen thống nhất Trip/dispatch do Tân sở hữu, Driver adapter/endpoint thuộc Driver, shared files phối hợp (D-016).
- [ ] Tân/Quyen thống nhất assignment record ngoài Trip, join gateway, same row lock/heartbeat, closing/TripSettled semantics, không ghi sessionId vào Trip (D-018).
- [ ] Tân/Quyen thống nhất phương án ưu tiên auto-accept (D-019), thông số và chi tiết triển khai Phase 07.
Tân đã chốt 2 ràng buộc trên, chưa ghi nhận xác nhận độc lập của Quyen. 00-004 vẫn IN_PROGRESS đến khi chốt phân công và integration contract tối thiểu. D-011/chi tiết offer/location/realtime vẫn OPEN đến Phase 07–08. Không tự đánh DONE chỉ vì có draft.
