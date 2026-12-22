# 06 — Đối chiếu User ↔ Driver: ba điểm cần thống nhất trước
Ngày 22/12/2026 · Task 00-004 · **Cập nhật theo quyết định của Tân: Car4=4, Car7=7; Trip không có DriverSessionId. Phiên chỉ giữ tổng số chuyến và tổng thời gian; không tạo bảng liên kết Trip–Session. Phân công/adapter/ranking chờ phối hợp.**
Phạm vi: loại xe, quyền sở hữu Trip/dispatch, điều kiện và tổng hợp DriverSession độc lập Trip và đề xuất ưu tiên auto-accept. Không triển khai, không sửa Driver, không khóa các chi tiết Phase 07–08 như kênh offer, timeout, payload realtime. Hai phía dùng cùng YMo-BE, một nguồn sự thật chuyến đi.

## A. Bằng chứng source
- BE dev/Tan: [1cd5714193982d2c3f56f438cbe1bf4b17086b03](https://github.com/YSuperApp/YMo-BE/commit/1cd5714193982d2c3f56f438cbe1bf4b17086b03). Quyen: [ef2462638281e130d714b29901190672dd72d0e4](https://github.com/YSuperApp/YMo-BE/commit/ef2462638281e130d714b29901190672dd72d0e4). FE Driver main: [f87d244ff941683264b0fc29e8c784edc4d67b4a](https://github.com/YSuperApp/YMo-FE-Driver/commit/f87d244ff941683264b0fc29e8c784edc4d67b4a).
- [DriverVehicle.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Entities/DriverVehicle.cs) và [DriverEnums.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Enums/DriverEnums.cs): VehicleType Motorcycle=1, Car=2; SeatCount int?, VehicleStatus Approved=2. [DriverVehicleConfiguration.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Data/Configurations/DriverVehicleConfiguration.cs) constraint SeatCount null hoặc 1–64; [DriverEligibilityPolicy.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Services/DriverEligibilityPolicy.cs) bắt buộc SeatCount >0 và <=64 khi mở phiên. [DriverDemoSeeder.cs](https://github.com/YSuperApp/YMo-BE/blob/dev/Data/DriverDemoSeeder.cs) seed Motorcycle SeatCount=2; FE Driver profile hiển thị Số chỗ, không ghi rõ gồm tài xế? Không tìm thấy đặc tả chính thức cho Car4/Car7.
- [IDriverTripGateway](https://github.com/YSuperApp/YMo-BE/blob/dev/Interfaces/IDriverIntegrations.cs): ReadSessionAsync(driverId, sessionId), CountCompletedInPeriodAsync(driverId, start, end); comment hiện yêu cầu đọc dữ liệu Trip thật theo DriverSessionId, khóa cùng DriverProfiles row và require Active + IsOnline. Đây là comment hiện hữu cần cập nhật có phối hợp: không đặt DriverSessionId trong Trip hoặc tạo bảng nối phiên. Gateway có thể đọc Trips theo DriverId/trạng thái/thời gian thay vì FK (D-020/D-021). BE dev chưa có Trip entity/API khách hàng; đăng ký UnavailableDriverTripGateway trả 503. [Quyen DemoDriverTripGateway](https://github.com/YSuperApp/YMo-BE/blob/Quyen/Services/DemoDriverTripGateway.cs) chỉ demo driver, trả false/0; không dùng cho Trip thật. FE Driver [trips.tsx](https://github.com/YSuperApp/YMo-FE-Driver/blob/main/src/app/(tabs)/trips.tsx) đọc demoTrips, không phải lịch sử thật.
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
| Real IDriverTripGateway adapter implementation đọc Trips của Tân | Tân | Implement interface có sẵn khi phù hợp, phối hợp Quyen điều chỉnh semantics tổng hợp/DI; không tạo FK nối Trip với phiên |
| Program.cs/config, AppDbContext, migration snapshot, shared DTO/event | Hai bên chốt, một người sửa từng lát cắt | Review/merge PR tuần tự; sync dev trước migration mới, không force/reset/ghi đè |

BE Trip/dispatch kiểm tra và gán; FE User/Driver không tự chọn hoặc gán driverId/sessionId/trạng thái. Ràng buộc auth actor/ownership, trạng thái/version và idempotency; khóa cả Trip và Driver nhất quán (chốt thứ tự khóa Phase 07), DB constraint có thể bổ sung để phòng double assignment. Quyen có commit chưa merge đổi Program.cs/gateway demo/DriverSessionService; không overwrite, đồng bộ dev và thống nhất DI khi thay bằng gateway thật. Endpoint Driver hiện chưa có; không được coi mock history là dữ liệu thật.

## D. Quyết định 3 — Trip và DriverSession độc lập (D-017/D-020 CONFIRMED; D-021 PROPOSED)
### Phạm vi và nguồn dữ liệu
- Trip KHÔNG có DriverSessionId, kể cả nullable, và không có trường tương đương; Trip chỉ giữ DriverId/VehicleId và trạng thái/thời gian cần cho nghiệp vụ. Không thêm bảng TripAssignment hay cấu trúc khác chỉ để liên kết lịch sử Trip–Session; D-018 đã bị thay thế. Điều này không cấm audit/offer/dispatch record độc lập nếu sau này thật sự cần cho nghiệp vụ điều phối, nhưng không dùng để dựng lại quan hệ Trip–Session.
- Theo Tân trao đổi về phạm vi của Quyen: phiên chỉ hiển thị số chuyến và tổng thời gian hoạt động, không có danh sách chuyến chi tiết theo từng phiên. DriverSession hiện đã có CompletedTripCount, TotalOnlineSeconds, StartedAt, EndedAt. Không tạo lại các trường hay buộc Quyen thiết kế lại session UI.
- Trip là nguồn dữ liệu chuyến thật; DriverSession quản lý điều kiện online/heartbeat và tổng hợp phiên. Khi tài xế đang hoạt động, xác định phiên hiện hành theo DriverId, không nhận sessionId từ FE User và không lưu sessionId vào Trip.
- Phương án nhẹ D-021: dùng ReadSessionAsync(driverId, sessionId) hiện có để xác minh đúng phiên và lấy StartedAt; với phiên Active/Closing, kiểm tra có chuyến được gán chưa terminal bởi DriverId và đếm Trip Completed theo DriverId/CompletedAt trong cửa sổ từ lúc mở phiên đến thời điểm chụp tổng hợp. Chốt biên timestamp/UTC và nhất quán giao dịch với Quyen. Chỉ có một open session cho mỗi driver; không mở phiên mới cho tới khi phiên cũ đã đóng. Với phiên đã đóng dùng CompletedTripCount đã chốt, không truy xuất ngược danh sách chuyến thuộc phiên. Không cần join bảng assignment. Nếu cần hiển thị số chuyến khi phiên đang mở, Quyen có thể dùng cùng nguồn tổng hợp thật; không coi counter lưu lúc chốt là số live nếu chưa cập nhật.
- Đếm chuyến đã hoàn thành, không đếm hủy/offer/reassign chưa hoàn thành; xác định DriverId của tài xế hoàn thành thực sự và thời điểm CompletedAt do BE chốt, không tin FE. CountCompletedInPeriodAsync(driverId,start,end) đếm riêng trên Trips thật theo [start,end), cho ngày Asia/Ho_Chi_Minh (kể cả nhiều phiên); ranking auto-accept không lấy số chuyến trong phiên hiện tại.
- Phân biệt thời gian đếm tổng số chuyến của phiên đang Closing với TotalOnlineSeconds: chuyến đã gán hợp lệ có thể hoàn thành sau khi offline/heartbeat timeout và trước khi phiên thực sự finalize. Đề xuất vẫn tính chuyến đó vào tổng phiên đang Closing, nhưng không kéo dài thời gian online vượt cutoff do chính sách Driver hiện có. Đây là quy ước tổng hợp đề xuất, cần Quyen xác nhận; không dùng EndedAt (có thể là cutoff timeout) làm biên đếm để vô tình bỏ chuyến đó.
- Hạn chế có chủ đích: không thể truy vết chính xác quan hệ mỗi Trip thuộc session nào nếu cần báo cáo/audit theo phiên sau này. Không yêu cầu chức năng đó ở MVP. Cách tính theo thời gian dựa vào bất biến một phiên mở/một chuyến phục vụ; nếu thay đổi bất biến hoặc yêu cầu đối soát chi tiết, đánh giá lại thiết kế.

### Gán chuyến và kết thúc phiên
- Tận dụng cùng khóa DriverProfiles row (WithDriverLockAsync hoặc giao dịch tương thích reviewed), re-read trạng thái Driver Active, Vehicle Approved và đúng nhóm xe, IsOnline, open session Active/EndedAt null, heartbeat còn hiệu lực, không có chuyến đã gán chưa terminal. Dùng logic Driver hiện có; không dùng Evaluate mở phiên để dispatch. Không gọi CurrentAsync/SweepAsync/TripSettledAsync trong khóa tự mở transaction/lock; thống nhất freshness helper và lock order với Quyen. Tracker in-memory cần xem lại khi scale-out.
- Gán bằng Trip/DriverId trong transaction, cùng precondition + constraint chống hai tài xế gán một trip hoặc một tài xế nhận hai chuyến; recheck trước commit và publish sau commit. Không cần FK tới session để kiểm tra eligibility. Chi tiết reassign/offer audit và lock order chốt Phase 07.
- Stop online/heartbeat timeout dùng Fence hiện có: IsOnline=false, SessionStatus.Closing; không nhận chuyến mới. Chuyến đã gán/arrived/in-progress không tự hủy vì offline; tiếp tục theo Trip state/actor/policy. Gateway HasInProgressTrip phải xét mọi chuyến đã gán chưa terminal của DriverId, không chỉ trạng thái tên InProgress; offer chưa nhận không giữ phiên.
- Khi Trip terminal Completed/Cancelled (hoặc driver được giải phóng khi reassign), commit trước, phối hợp Quyen gọi TripSettledAsync(driverId, sessionId) với **phiên đang Closing tra theo DriverId** nếu phù hợp, không lấy sessionId từ Trip. Kiểm tra lại phiên/điều kiện khi callback và bảo đảm idempotent/retry/monitor reconcile; không gọi trong driver lock. Khi không còn trip, DriverSessionService hiện có sẽ finalize và lưu CompletedTripCount, TotalOnlineSeconds. Không chốt 0 giả khi Gateway unavailable.
- Không tự sửa phần Quyen: chữ ký gateway hiện tại có thể giữ, nhưng comment yêu cầu đọc Trips qua DriverSessionId cần thay đổi có phối hợp. Chốt truy vấn, thời điểm tính tổng, callback và DI khi làm tích hợp thật (D-021). Demo gateway chỉ dùng demo, không UAT thật.

### Những tình huống cần test khi code Phase 06–07
1. Bike/Car4/Car7 mapping, Car SeatCount=4 hoặc 7; 5/null/khác không tự map. Trip schema/DTO không chứa DriverSessionId, không tạo bảng nối Trip–Session.
2. Driver offline/suspended, xe không approved, phiên Closing/expired, heartbeat hết hạn: từ chối, kể cả sweep chậm.
3. Race stop/assign, double accept/double booking: chỉ commit hợp lệ; không gán sau fence.
4. Stop/timeout lúc assigned/arrived/in-progress: Closing + no new rides; gateway giữ phiên đến terminal; after-commit notify/finalize đúng, không mở phiên mới khi còn Closing.
5. CompletedTripCount đúng theo DriverId và cửa sổ tổng hợp phiên, canceled/reassign không đếm sai, không double count khi retry, session qua nửa đêm; completion sau timeout nhưng trước finalize theo quy ước chốt. TotalOnlineSeconds giữ chính sách Driver độc lập. Daily count theo ngày, không theo session counter; gateway unavailable không giả 0.
6. Demo adapter chỉ test demo không có trip; integration thật dùng dữ liệu Trip thật. Source review chưa phải build/UAT.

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
- Không tạo liên kết Trip–Session; idempotent transaction, release/reassign, gateway active-trip lookup và aggregate counts theo DriverId/thời gian; test unavailable không dùng số 0 giả. Không đánh dấu DONE nếu mới chỉ mock.

## F. Hoãn chi tiết đến Phase tương ứng
- Phase 07: endpoint nhận/từ chối, auto-accept preference contract, TTL/retry/invalidation, state/event contract, thứ tự khóa, radius/tolerance và cách fallback khi dữ liệu thiếu, phân công API Driver.
- Phase 08: location payload/interval/privacy, Customer/Driver SignalR, reconnect lấy snapshot REST, actor chuyển trạng thái.
- Phase 09: thanh toán và rating. Không chốt provider, fare cụ thể hay payment state ở đây.

## G. Xác nhận / việc cần tiếp tục
- [x] Tân chốt SeatCount trên Car chỉ 4 hoặc 7 tương ứng nhãn xe 4 chỗ/7 chỗ; không quy đổi thành tên 3/6 chỗ (D-015).
- [x] Tân chốt loại bỏ DriverSessionId trực tiếp khỏi Trip (D-017).
- [ ] Quyen xác nhận mapping Car4/Car7 với dữ liệu Driver, không thay enum.
- [ ] Tân/Quyen thống nhất Trip/dispatch do Tân sở hữu, Driver adapter/endpoint thuộc Driver, shared files phối hợp (D-016).
- [x] Theo Tân trao đổi về phạm vi Quyen: phiên chỉ hiển thị tổng số chuyến và tổng thời gian, bỏ đề xuất bảng nối Trip–Session (D-020; D-018 superseded).
- [ ] Tân/Quyen thống nhất gateway aggregate theo DriverId/thời gian, same lock/heartbeat, Closing/TripSettled callback và quy ước completion sau timeout (D-021).
- [ ] Tân/Quyen thống nhất phương án ưu tiên auto-accept (D-019), thông số và chi tiết triển khai Phase 07.
Tân đã chốt các ràng buộc sản phẩm trên và thông báo phạm vi Quyen; chưa có xác nhận trực tiếp của Quyen về phương án kỹ thuật. 00-004 vẫn IN_PROGRESS đến khi chốt phân công và integration contract tối thiểu. D-011/chi tiết offer/location/realtime vẫn OPEN đến Phase 07–08. Không tự đánh DONE chỉ vì có draft.
