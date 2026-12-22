# 06 — Đối chiếu User ↔ Driver: ba điểm cần thống nhất trước
Ngày 22/12/2026 · Task 00-004 · **PROPOSED / chờ Tân và người phụ trách Driver xác nhận**.
Phạm vi: loại xe, quyền sở hữu Trip/dispatch, nối DriverSession. Không triển khai, không sửa Driver, không khóa các chi tiết Phase 07–08 như kênh offer, timeout, payload realtime. Hai phía dùng cùng YMo-BE, một nguồn sự thật chuyến đi.

## A. Bằng chứng source
- BE dev/Tan: [1cd5714193982d2c3f56f438cbe1bf4b17086b03](https://github.com/YSuperApp/YMo-BE/commit/1cd5714193982d2c3f56f438cbe1bf4b17086b03). Quyen: [ef2462638281e130d714b29901190672dd72d0e4](https://github.com/YSuperApp/YMo-BE/commit/ef2462638281e130d714b29901190672dd72d0e4). FE Driver main: [f87d244ff941683264b0fc29e8c784edc4d67b4a](https://github.com/YSuperApp/YMo-FE-Driver/commit/f87d244ff941683264b0fc29e8c784edc4d67b4a).
- [DriverVehicle.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Entities/DriverVehicle.cs) và [DriverEnums.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Enums/DriverEnums.cs): VehicleType Motorcycle=1, Car=2; SeatCount int?, VehicleStatus Approved=2. [DriverVehicleConfiguration.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Data/Configurations/DriverVehicleConfiguration.cs) constraint SeatCount null hoặc 1–64; [DriverEligibilityPolicy.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Services/DriverEligibilityPolicy.cs) bắt buộc SeatCount >0 và <=64 khi mở phiên. [DriverDemoSeeder.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Data/DriverDemoSeeder.cs) seed Motorcycle SeatCount=2; FE Driver profile hiển thị Số chỗ, không ghi rõ gồm tài xế? Không tìm thấy đặc tả chính thức cho Car4/Car7.
- [IDriverTripGateway](https://github.com/YSuperApp/YMo-BE/blob/dev/Interfaces/IDriverIntegrations.cs): ReadSessionAsync(driverId, sessionId), CountCompletedInPeriodAsync(driverId, start, end); yêu cầu dữ liệu Trip thật, DriverSessionId, khóa cùng DriverProfiles row và require Active + IsOnline. BE dev chưa có Trip entity/API khách hàng; đăng ký UnavailableDriverTripGateway trả 503. [Quyen DemoDriverTripGateway](https://github.com/YSuperApp/YMo-BE/blob/Quyen/Services/DemoDriverTripGateway.cs) chỉ demo driver, trả false/0; không dùng cho Trip thật. FE Driver [trips.tsx](https://github.com/YSuperApp/YMo-FE-Driver/blob/main/src/app/(tabs)/trips.tsx) đọc demoTrips, không phải lịch sử thật.
- [DriverRepository](https://github.com/YSuperApp/YMo-BE/blob/dev/Repositories/DriverRepository.cs): WithDriverLockAsync thực hiện SELECT DriverProfiles FOR UPDATE, bắt đầu transaction, load vehicle/docs/open session, SaveChanges và commit. [DriverSessionConfiguration](https://github.com/YSuperApp/YMo-BE/blob/dev/Data/Configurations/DriverSessionConfiguration.cs): unique open session theo DriverId, EndedAt null. [DriverSessionService](https://github.com/YSuperApp/YMo-BE/blob/dev/Services/DriverSessionService.cs): stop/timeout fence IsOnline=false, Status=Closing, finalize qua gateway; TripSettledAsync đã có. [DriverConnectionTracker](https://github.com/YSuperApp/YMo-BE/blob/dev/Services/DriverConnectionTracker.cs) lưu heartbeat/closing intent trong memory; default timeout 90s, sweep 15s (config có thể khác); FE Driver heartbeat HTTP 25s khi foreground. Không coi Active/IsOnline là đủ nếu heartbeat đã hết hạn nhưng monitor chưa sweep.
- [DriverSessionsController](https://github.com/YSuperApp/YMo-BE/blob/dev/Controllers/Drivers/DriverSessionsController.cs) có /api/driver/sessions/eligibility, start, stop, current, heartbeat; hub /hubs/driver-sessions dành Driver role, SessionChanged/Heartbeat. Chưa có API nhận chuyến thật, customer trip hub hay location contract trong snapshot. Khảo sát source, không gọi runtime/authenticated API.

## B. Quyết định 1 — Loại xe (D-015, PROPOSED)
Giữ nguyên VehicleType (Motorcycle=1, Car=2), SeatCount và dữ liệu đã lưu. Driver quản lý loại/phê duyệt phương tiện. Đề nghị chuẩn hóa SeatCount = tổng số chỗ đăng ký **gồm tài xế**; suy luận từ demo Motorcycle=2 nhưng phải được Driver xác nhận trước áp dụng. PassengerCapacity = SeatCount - 1 (không sửa trực tiếp SeatCount thành khách).

ServiceType là nhóm sản phẩm đặt xe thuộc Trip/Quote; không thêm Car4/Car7 vào enum VehicleType. Tên code dưới là đề xuất, không phải API đã có.
| ServiceType | VehicleType | SeatCount hợp lệ đề xuất cho MVP | Số khách tối đa |
|---|---|---:|---:|
| Bike | Motorcycle | 2 | 1 |
| Car4 | Car | 4 hoặc 5 | 3 hoặc 4, theo xe thực tế |
| Car7 | Car | 7 | 6 |

Car4 là nhóm xe phổ thông 4 chỗ, thường gồm xe 5 chỗ đăng ký; đây là lựa chọn sản phẩm đề xuất, phải chốt với Driver. Nếu UX không hỏi số khách, không được hứa 4 khách cho xe SeatCount=4; đề xuất nhập số khách và matching PassengerCapacity >= passengerCount, hiển thị "tối đa ... khách" chính xác theo offer/xe hoặc chọn chỉ xe 5 chỗ nếu nhóm Car4 cam kết 4 khách. Không tự động nâng/hạ nhóm giá. Car6, Car8+, SeatCount null/khác group hoặc dữ liệu bất nhất: không đưa vào dispatch MVP cho đến khi thống nhất quy tắc; không làm hỏng hồ sơ Driver chỉ vì không thuộc sản phẩm MVP. Không đụng migration VehicleType/SeatCount; review sample dữ liệu test trước acceptance. Quote/dispatch server xác định mapping, FE User/Driver chỉ dùng hợp đồng.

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

## D. Quyết định 3 — Driver session binding (D-017, PROPOSED)
### Gán chuyến
- Trip chưa assign: DriverId/DriverSessionId có thể null. Khi assignment hợp lệ thành công, server lấy DriverProfile.Id và DriverSession.Id của driver đang mở phiên; liên kết cùng trip trong một transaction. Không nhận sessionId do khách/tài xế tự khai báo thay cho kiểm chứng server.
- Tận dụng phiên và lock có sẵn. Trước commit, dưới **cùng khóa DriverProfiles row** (WithDriverLockAsync hoặc transaction tương thích reviewed), re-read DriverAggregate: DriverStatus.Active; VehicleStatus.Approved + nhóm xe/capacity phù hợp; IsOnline=true; open session Active, EndedAt null, đúng driver; heartbeat chưa hết hạn theo cùng timeout policy/connection tracker; không có chuyến đã gán chưa kết thúc. Dùng logic Driver-side hiện có, không gọi thẳng policy Evaluate vì nó kiểm tra chưa có open session (dùng khi mở phiên, không phải dispatch). Cần interface/helper kiểm tra freshness không mở lại lock, thống nhất với Quyen; tránh gọi CurrentAsync/SweepAsync/TripSettledAsync trong khóa (có thể tự khóa/nested transaction). Tracker in-memory cần xem lại trước scale-out nhưng không redesign phiên ở task này.
- Kiểm tra song song booking/accept của hai driver hoặc hai booking cùng driver; transaction + unique constraint/state precondition đảm bảo tối đa một driver cho trip và một chuyến phục vụ chưa kết thúc cho mỗi driver. Chỉ publish sau commit. Khi reassign, lưu assignment history và không đổi binding của chuyến đang phục vụ tùy tiện; chi tiết chốt sau.
- FK DriverSessionId đến DriverSessions.Id / DriverId đến profile, kiểm chứng cặp thuộc cùng tài xế; nếu cần composite DB constraint thì phối hợp migration, không tự sửa entity Driver. Giữ snapshot lịch sử phương tiện cần thiết; không giả lập session mới.

### Kết thúc phiên
- Session Active: có thể tìm/nhận chuyến nếu đủ điều kiện.
- Stop online/heartbeat timeout: dùng Fence hiện có: IsOnline=false, SessionStatus.Closing. Không gửi/gán chuyến mới; offer chưa accept phải hết hiệu lực theo contract. Chuyến đã assign/arrived/in-progress tiếp tục hoặc được xử lý theo quyền Trip, không tự hủy/đóng vì offline. Auth + ownership + trạng thái Trip quyết định quyền hoàn thành/cancel; suspension có chính sách riêng, không mặc nhiên cho phép.
- Gateway ReadSessionAsync(driverId, sessionId): HasInProgressTrip phải có nghĩa **bất kỳ chuyến đã gán chưa terminal** (assigned/arrived/in-progress; không chỉ tên trạng thái InProgress); xác thực cặp driver/session; CompletedTripCount = đếm chuyến Completed thuộc chính DriverSessionId từ DB. Không lấy số liệu từ FE, không trả 0 giả. Offer chưa gán không giữ phiên; invalidate trên fence.
- CountCompletedInPeriodAsync: đếm chuyến completed thật của driver trong [start,end) theo thời điểm hoàn thành, không lấy session counter hoặc payment state; thống nhất quy ước thời gian với DriverTime.
- Khi trip terminal Completed/Cancelled, commit transaction trước, sau đó gọi IDriverSessionService.TripSettledAsync(driverId, sessionId) (idempotent/retry nếu lỗi, monitor có thể tự finalize). Không gọi trong driver lock. Nếu phiên Closing còn trip, giữ Closing; nếu không còn, service hiện có finalize theo ClosingIntent thành Completed (stop bình thường) / Terminated (timeout); chưa có Trips integration thì giữ Closing, 503 chứ không chốt giả.
- Chuyến giữ lịch sử theo phiên đã gán; không cập nhật lại DriverSessionId khi driver mở phiên khác, không tự tạo session mới cho chuyến đang chạy.

### Những tình huống cần test khi code Phase 06–07
1. Bike/Car4/Car7 mapping, SeatCount thiếu/khác group; số khách vượt capacity không gán.
2. Driver offline, suspended, xe không approved, session Closing/expired, sai driverId/sessionId: từ chối, kể cả sweep chậm.
3. Race stop/assign, double accept/double booking: chỉ commit hợp lệ; không gán sau fence.
4. Stop/timeout lúc assigned/arrived/in-progress: Closing + no new rides; gateway giữ đến terminal; after-commit TripSettled chốt đúng.
5. CompletedTripCount theo phiên, daily count theo thời gian; cancelled không đếm; gateway unavailable không finalize giả.
6. Quyen demo adapter chỉ test demo không có trip, integration thật phải dùng real adapter. Source review chưa phải build/UAT.

## E. Hoãn chi tiết đến Phase tương ứng
- Phase 07: endpoint nhận/từ chối, offer TTL/retry/invalidation, state/event contract chi tiết, double acceptance, phân công endp Driver.
- Phase 08: location payload/interval/privacy, Customer/Driver SignalR, reconnect lấy snapshot REST, actor chuyển trạng thái.
- Phase 09: thanh toán và rating. Không chốt provider, fare cụ thể hay payment state ở đây.

## F. Xác nhận hai người (chưa nhận)
- [ ] Tân + người phụ trách Driver thống nhất SeatCount gồm tài xế và Car4 4/5 chỗ, Car7 7 chỗ; quy tắc passenger capacity.
- [ ] Tân + người phụ trách Driver thống nhất Trip/dispatch do Tân sở hữu, Driver adapter/endpoint thuộc Driver, shared files phối hợp.
- [ ] Tân + người phụ trách Driver thống nhất bind DriverId/DriverSessionId, same row lock và heartbeat guard, closing/gateway/TripSettled semantics.
Khi xác nhận từng mục, cập nhật DECISIONS D-015..D-017 thành CONFIRMED và ghi người/ngày/bằng chứng, 00-004 DONE nếu đủ acceptance. D-011 phần chi tiết offer/location/realtime vẫn OPEN đến Phase 07–08. Không tự đánh DONE chỉ vì có draft.
